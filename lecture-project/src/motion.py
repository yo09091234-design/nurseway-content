"""Deterministic, bounded cutout motion (degrees, seconds, source-pixel root).
No state from a preceding render is needed: segments can be rendered in parallel.
L/R are screen left/right, per rig_manifest.json.
"""
import json
import math
import random
import subprocess
from bisect import bisect_right
from functools import lru_cache

import numpy as np

FPS = 30
CLOSED = "MBP_closed"
REST = "rest_small"
VCLS = "A E A E EO E EO E O A E O O U U E I U EU I I".split()
VNAME = dict(A="A_open", E="E_wide", O="O_round", U="U_small",
             EO=REST, I="E_wide", EU=REST, X=REST)

# Adjust these for calmer/faster animation. Angles stay deliberately conservative:
# the PNGs have no hidden joint surfaces, so a large rotation exposes gaps.
MOTION = dict(
    attack=0.48, release=0.32, shoulder_delay=0.065,
    forearm_delay=0.13, hand_delay=0.19, head_delay=0.09,
    tail_delay=0.22, spring_overshoot=0.045,
    sway_deg=0.30, sway_px=1.6, breath_deg=0.24,
    head_idle_deg=0.85, head_nod_deg=2.0, listener_turn_deg=2.6,
    listener_nod_deg=1.35, tail_deg=3.6, beat_deg=2.0,
)
LIMITS = dict(torso=1.5, head=6.5, hips=2, tail=6, upper_arm_L=9,
              upper_arm_R=7, forearm_L=8, forearm_L_prop=9,
              forearm_R=7, hand_L=5, leg_L=3, leg_R=3,
              shoe_L=2, shoe_R=2, foot_L=2, foot_R=2)
# Gesture intent: slide to the screen left / offering / emphasis / thoughtful.
# Open palm and pointing are suggestions with the existing fixed hand sprites;
# we cannot unbend fingers or turn a palm in depth.
GESTURE_NAMES = ("slide", "present", "emphasis", "think")
GEST = {
    "cat": [
        dict(upper_arm_L=-6, forearm_L=-5, hand_L=2, head=-1.0),
        dict(upper_arm_L=2, forearm_L=4, upper_arm_R=-5, forearm_R=4),
        dict(upper_arm_L=4, forearm_L=-3, hand_L=2),
        dict(upper_arm_L=-3, forearm_L=-5, hand_L=-2, head=3.0),
    ],
    "owl": [
        dict(upper_arm_L=-5, forearm_L_prop=-7, head=-1.0),
        dict(upper_arm_L=3, forearm_L_prop=2, upper_arm_R=-5, forearm_R=4),
        dict(upper_arm_L=4, forearm_L_prop=-3),
        dict(upper_arm_L=-3, forearm_L_prop=-5, head=3.0),
    ],
}
LIP = dict(vowel_hold=5, closure_hold=2, enter=0.12, leave=0.065,
           silence_frames=2, word_lead=0.035, word_tail=0.025,
           blend_frames=2)
BLINK = dict(first_min=0.8, first_max=3.0, interval_min=2.7,
             interval_max=6.8, min_duration=0.18, max_duration=0.25,
             double_probability=0.16, double_gap=0.17)


def envelope(f, n):
    """30fps normalized RMS, using exact sample boundaries (no long-term drift)."""
    pcm = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1',
                                   '-ar', '16000', '-f', 's16le', '-'])
    x = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    e = np.zeros(n, dtype=np.float32)
    for i in range(n):
        a, b = round(i * 16000 / FPS), round((i + 1) * 16000 / FPS)
        s = x[a:b]
        if len(s):
            e[i] = np.sqrt(np.mean(s * s))
    ref = np.percentile(e[e > 0], 90) if (e > 0).any() else 1
    return np.clip((e / max(float(ref), 1e-6) - 0.10) / 0.8, 0, 1)


def read_words(wbfile):
    """Read Edge TTS WordBoundary [offset seconds, duration seconds, text]."""
    try:
        with open(wbfile, encoding="utf-8") as f:
            raw = json.load(f)
    except (OSError, ValueError, TypeError):
        return []
    if not isinstance(raw, list):
        return []
    words = []
    for row in raw:
        try:
            off, du, txt = row
            off, du = float(off), float(du)
            if not (math.isfinite(off) and math.isfinite(du) and off >= 0 and du > 0
                    and isinstance(txt, str)):
                continue
            sy = [c for c in txt if c.isalnum()]
            if sy:
                words.append((off, du, sy))
        except (TypeError, ValueError):
            continue
    return sorted(words, key=lambda w: w[0])


def syl(ch):
    c = ord(ch)
    if 0xAC00 <= c <= 0xD7A3:
        k = c - 0xAC00
        return VCLS[(k % 588) // 28], (k % 28) in (16, 17, 26), (k // 588) in (6, 7, 17)
    return "X", False, False


def _runs(values):
    if not values:
        return []
    runs = []
    start = 0
    for i in range(1, len(values) + 1):
        if i == len(values) or values[i] != values[start]:
            runs.append((start, i, values[start]))
            start = i
    return runs


def _hold_speech(raw, active):
    """Remove micro-runs only inside speech islands; never extend into real silence."""
    out = raw[:]
    p = 0
    while p < len(out):
        if not active[p]:
            p += 1
            continue
        q = p + 1
        while q < len(out) and active[q]:
            q += 1
        island = out[p:q]
        # Recompute runs after each merge to avoid stale lengths. Each merge
        # removes at least one boundary, so termination is guaranteed.
        while True:
            runs = _runs(island)
            changed = False
            for i, (a, b, value) in enumerate(runs):
                minimum = LIP["closure_hold"] if value == CLOSED else LIP["vowel_hold"]
                if b - a >= minimum or len(runs) == 1:
                    continue
                neighbours = [r for j in (i - 1, i + 1)
                              if 0 <= j < len(runs) for r in [runs[j]]]
                # Prefer a non-closed neighbouring vowel for a short vowel;
                # keep genuine >=2-frame bilabial closures.
                choices = [r for r in neighbours if r[2] != CLOSED] or neighbours
                winner = max(choices, key=lambda r: r[1] - r[0])
                island[a:b] = [winner[2]] * (b - a)
                changed = True
                break
            if not changed:
                break
        out[p:q] = island
        p = q
    return out


class MouthFrame(str):
    """A string-compatible mouth name with optional short sprite blend metadata."""
    def __new__(cls, name, previous=None, mix=1.0):
        obj = str.__new__(cls, name)
        obj.previous, obj.mix = previous, float(mix)
        return obj


def mouth_track(wbfile, n_talk, env):
    """Word-timed visemes with silence hysteresis, hold, and 2-frame transitions.

    Word times are real; the syllable/phoneme timing inside each word is an
    estimate. Missing timing falls back to modest amplitude-based shapes.
    """
    n = max(0, int(n_talk))
    e = np.zeros(n, dtype=np.float32)
    src = np.asarray(env, dtype=np.float32).reshape(-1)
    count = min(n, len(src))
    e[:count] = np.nan_to_num(src[:count], nan=0, posinf=1, neginf=0)
    words = read_words(wbfile)
    starts = [w[0] for w in words]
    raw, active = [], []
    gate = False
    quiet = 0
    for i, a in enumerate(e):
        t = (i + 0.5) / FPS
        # Anticipate the next viseme slightly, but keep long word gaps silent.
        j = bisect_right(starts, t + LIP["word_lead"]) - 1
        word = words[j] if j >= 0 else None
        in_word = bool(word and word[0] - LIP["word_lead"] <= t < word[0] + word[1] + LIP["word_tail"])
        if words and not in_word:
            gate, quiet = False, 0
        elif a >= LIP["enter"]:
            gate, quiet = True, 0
        elif a < LIP["leave"]:
            quiet += 1
            if quiet >= LIP["silence_frames"]:
                gate = False
        else:
            quiet = 0
        voiced = gate and (in_word or not words)
        active.append(voiced)
        if not voiced:
            raw.append(CLOSED)
            continue
        if not in_word:
            raw.append("A_open" if a > 0.64 else REST)
            continue
        off, du, sy = word
        rel = min(len(sy) - 1e-6, max(0.0, (t + LIP["word_lead"] - off) / du * len(sy)))
        k = int(rel)
        frac = rel - k
        v, end_close, start_close = syl(sy[k])
        # Avoid one-frame closures at very fast syllables.
        syllable_duration = du / len(sy)
        closure = (start_close and frac < 0.20) or (end_close and frac >= 0.72)
        name = CLOSED if closure and syllable_duration >= 0.09 else VNAME[v]
        # A tiny soft vowel is better than a very wide opening during weak speech.
        if a < 0.25 and name == "A_open":
            name = REST
        raw.append(name)
    for a, b, voiced in _runs(active):
        if voiced and b - a < LIP["silence_frames"]:
            active[a:b] = [False] * (b - a)
            raw[a:b] = [CLOSED] * (b - a)
    names = _hold_speech(raw, active)
    result = []
    previous = CLOSED
    for start, end, name in _runs(names):
        for i in range(start, end):
            # Interpolate voiced transitions (including articulation closures).
            # Actual silent gaps still remain closed from the first quiet frame.
            mix = min(1.0, (i - start + 1) / LIP["blend_frames"])
            if active[i] and previous != name and mix < 1:
                result.append(MouthFrame(name, previous, mix))
            else:
                result.append(MouthFrame(name))
        previous = name
    return result


def smooth(x, a):
    x = np.asarray(x, dtype=np.float32)
    y = np.zeros_like(x)
    v = 0.0
    a = max(0.0, min(1.0, float(a)))
    for i, s in enumerate(x):
        v += (s - v) * a
        y[i] = v
    return y


def word_emphasis_track(wbfile, n, env):
    """Broad pulses on selected actual word onsets, not every letter."""
    t = np.arange(n) / FPS
    emphasis = np.zeros(n, np.float32)
    last = -100.0
    for off, du, _ in read_words(wbfile):
        if off - last < 0.70:
            continue
        center = off + min(0.13, du * 0.4)
        emphasis = np.maximum(emphasis, np.exp(-0.5 * ((t - center) / 0.12) ** 2))
        last = off
    level = np.zeros(n, np.float32)
    a = np.asarray(env, dtype=np.float32)
    level[:min(n, len(a))] = a[:n]
    level = smooth(level, 0.18)
    return np.clip(0.6 * emphasis + 0.4 * level, 0, 1)


def ease(x):
    x = min(1.0, max(0.0, float(x)))
    return x * x * (3 - 2 * x)


def spring_ease(x):
    """Smooth endpoint velocities plus a small damped follow-through."""
    x = min(1.0, max(0.0, float(x)))
    return (ease(x) + MOTION["spring_overshoot"] * math.sin(math.pi * x) ** 2
            * math.sin(2 * math.pi * x))


def activity(tt, d, delay=0.0):
    """A bounded onset/release. Always zero outside the actual speech interval."""
    if d <= 0 or tt <= 0 or tt >= d:
        return 0.0
    # Very short speech still reaches a useful pose and settles in time.
    rise = min(MOTION["attack"], d * 0.40)
    fall = min(MOTION["release"], d * 0.35)
    delay = min(delay, d * 0.12)
    return spring_ease((tt - delay) / max(rise, 0.01)) * ease((d - tt) / max(fall, 0.01))


def _wave(t, period, phase=0.0):
    return math.sin((t + phase) * 2 * math.pi / period)


def _limit(p):
    for key, limit in LIMITS.items():
        if key in p:
            p[key] = min(limit, max(-limit, float(p[key])))
    return p


def _delay(joint):
    if joint == "head":
        return MOTION["head_delay"]
    if joint.startswith("upper_arm"):
        return MOTION["shoulder_delay"]
    if joint.startswith("forearm"):
        return MOTION["forearm_delay"]
    if joint.startswith("hand"):
        return MOTION["hand_delay"]
    return 0.0


def idle_pose(who, gt, listen_dir=0.0):
    ph = 0.0 if who == "cat" else 1.3
    sway = _wave(gt, 5.4, ph)
    direction = max(-1.0, min(1.0, float(listen_dir)))
    # Rigid rotations only. A torso pivot rotation simulates breathing
    # without stretching the connected parts.
    p = dict(root=(MOTION["sway_px"] * sway, 0.0, MOTION["sway_deg"] * sway),
             breath=0.0, head_dy=0.0,
             torso=MOTION["breath_deg"] * _wave(gt, 3.6, ph),
             head=MOTION["head_idle_deg"] * _wave(gt - MOTION["head_delay"], 6.0, ph))
    # Look towards the other character intermittently, with a soft nod.
    glance = 0.5 + 0.5 * _wave(gt, 6.2, ph)
    nod = max(0.0, _wave(gt - 0.14, 3.7, ph)) ** 4
    p["head"] += direction * (0.30 + 0.70 * glance) * MOTION["listener_turn_deg"]
    p["head"] += abs(direction) * MOTION["listener_nod_deg"] * nod
    if who == "cat":
        p["tail"] = MOTION["tail_deg"] * _wave(gt - MOTION["tail_delay"], 3.8)
        p["hand_L"] = 0.7 * _wave(gt - MOTION["hand_delay"], 4.7, ph)
    else:
        p["forearm_L_prop"] = 0.6 * _wave(gt - MOTION["forearm_delay"], 5.1, ph)
    return _limit(p)


def talk_pose(who, gt, tt, d, nod, gesture, hop=0.0):
    """Speech pose; compatible with chartest.py. No jump or angle reset at a cut."""
    p = idle_pose(who, gt)
    gain = activity(tt, d)
    hgain = activity(tt, d, MOTION["head_delay"])
    nod = max(0.0, min(1.0, float(nod)))
    p["torso"] += 0.75 * gain * _wave(tt, 3.5)
    p["head"] += hgain * (MOTION["head_nod_deg"] * nod + 0.6 * _wave(tt - 0.09, 2.7))
    # One intentional gesture per phrase. Shoulder initiates, forearm and
    # wrist follow. Their release always ends at the same idle pose.
    idx = int(gesture) % len(GESTURE_NAMES)
    for key, angle in GEST[who][idx].items():
        p[key] = p.get(key, 0.0) + angle * activity(tt, d, _delay(key))
    beat = MOTION["beat_deg"] * nod * activity(tt, d, MOTION["hand_delay"])
    if idx == 2:  # emphasis: accent the existing hand/penlight once per word group.
        key = "hand_L" if who == "cat" else "forearm_L_prop"
        p[key] = p.get(key, 0.0) + beat
    if who == "cat":
        p["tail"] += 1.15 * activity(tt, d, MOTION["tail_delay"]) * _wave(tt - 0.22, 3.8)
    # Kept the hop argument for API compatibility; no jumping on slide changes.
    return _limit(p)


@lru_cache(maxsize=128)
def _blink_events(seed, minute):
    rng = random.Random(float(seed))
    events = []
    t = rng.uniform(BLINK["first_min"], BLINK["first_max"])
    while t < (minute + 1) * 60 + 1:
        duration = rng.uniform(BLINK["min_duration"], BLINK["max_duration"])
        events.append((t, duration))
        if rng.random() < BLINK["double_probability"]:
            t += duration + BLINK["double_gap"]
            events.append((t, rng.uniform(BLINK["min_duration"], BLINK["max_duration"])))
        t += rng.uniform(BLINK["interval_min"], BLINK["interval_max"])
    return tuple(e[0] for e in events), tuple(events)


def blink(gt, seed):
    """Deterministic independent, irregular single/double blinks; 0=open, 1=shut."""
    if gt < 0:
        return 0.0
    starts, events = _blink_events(float(seed), int(gt // 60))
    i = bisect_right(starts, gt) - 1
    if i < 0:
        return 0.0
    start, dur = events[i]
    x = (gt - start) / dur
    if not 0 <= x < 1:
        return 0.0
    if x < 0.42:
        return ease(x / 0.42)
    if x < 0.57:
        return 1.0
    return ease((1 - x) / 0.43)
