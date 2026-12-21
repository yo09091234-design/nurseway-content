"""캐릭터 움직임(안정화 버전): 입 모양 시간표 + 부드러운 자세.
- 입: 단어 시간 안에서 글자를 나누고 모음으로 입을 골라요. 한 입 모양은 최소 3프레임 유지(깜빡임 방지).
- 고개: 글자마다 튀지 않게, 말소리 크기를 부드럽게 따라가는 끄덕임.
- 손: 문장마다 제스처 하나를 천천히 들었다가 내려요."""
import json, math, subprocess
import numpy as np

FPS = 30
VCLS = "A E A E EO E EO E O A E O O U U E I U EU I I".split()   # ㅏ~ㅣ
VNAME = dict(A="A_open", E="E_wide", O="O_round", U="U_small", EO="rest_small", I="E_wide", EU="rest_small", X="rest_small")


def envelope(f, n):
    pcm = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'])
    x = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    hop = 16000 // FPS
    e = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(x) else 0 for i in range(n)])
    ref = np.percentile(e[e > 0], 90) if (e > 0).any() else 1
    return np.clip((e / ref - 0.10) / 0.8, 0, 1)


def syl(ch):
    c = ord(ch)
    if 0xAC00 <= c <= 0xD7A3:
        k = c - 0xAC00
        return VCLS[(k % 588) // 28], (k % 28) in (16, 17, 26), (k // 588) in (6, 7, 17)  # 받침 ㅁㅂㅍ, 첫소리 ㅁㅂㅍ
    return "X", False, False


def mouth_track(wbfile, n_talk, env):
    """말 시작(0초)부터 n_talk 프레임의 입 모양 이름 목록."""
    try:
        wb = json.load(open(wbfile))
    except Exception:
        wb = []
    spans = []
    for off, du, text in wb:
        sy = [c for c in text if c.strip() and (0xAC00 <= ord(c) <= 0xD7A3 or c.isalnum())]
        if not sy:
            continue
        st = du / len(sy)
        for k, c in enumerate(sy):
            v, close_end, close_start = syl(c)
            spans.append((off + k * st, st, VNAME[v], close_end, close_start))
    raw = []
    for i in range(n_talk):
        t = i / FPS
        v = "MBP_closed"
        for s0, du, name, ce, cs in spans:
            if s0 <= t < s0 + du:
                r = (t - s0) / du
                v = "MBP_closed" if (ce and r > 0.72) or (cs and r < 0.18) else name
                break
        if (env[i] if i < len(env) else 0) < 0.08:
            v = "MBP_closed"
        raw.append(v)
    # 최소 3프레임 유지
    out = raw[:]; i = 0
    while i < len(out):
        j = i
        while j < len(out) and raw[j] == raw[i]:
            j += 1
        if j - i < 3 and i > 0:
            for k in range(i, j):
                out[k] = out[i - 1]
        i = j
    return out


def smooth(x, a):
    y = np.zeros_like(x); v = 0.0
    for i, s in enumerate(x):
        v += (s - v) * a; y[i] = v
    return y


def ease(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


GEST = {"cat": [dict(upper_arm_L=-14, forearm_L=-12, hand_L=5), dict(upper_arm_R=20, forearm_R=-24), dict(upper_arm_L=-6, forearm_L=6, upper_arm_R=10, forearm_R=-10)],
        "owl": [dict(upper_arm_L=-12, forearm_L_prop=-18), dict(upper_arm_R=18, forearm_R=-20), dict(upper_arm_L=-5, forearm_L_prop=8, upper_arm_R=8, forearm_R=-8)]}


def idle_pose(who, gt, listen_dir=0.0):
    ph = 0.0 if who == "cat" else 1.3
    p = {"breath": 0.008 * math.sin((gt + ph) * 2 * math.pi / 3.2)}
    sway = math.sin((gt + ph) * 2 * math.pi / 5.0)
    p["root"] = (sway * 2.0, 0.0, sway * 0.5)
    p["head"] = math.sin((gt + ph) * 2 * math.pi / 6.0) * 1.2 + listen_dir * 3.0
    p["head_dy"] = 0.0
    if who == "cat":
        p["tail"] = math.sin(gt * 2 * math.pi / 2.8) * 6
        p["hand_L"] = 2 * math.sin(gt * 1.1)
    else:
        p["forearm_L_prop"] = 2 * math.sin(gt * 0.9)
    return p


def talk_pose(who, gt, tt, d, nod, gesture, hop=0.0):
    """tt: 말 시작 뒤 시간, d: 말 길이, nod: 0~1 부드러운 말소리 크기."""
    p = idle_pose(who, gt)
    env = ease((tt + 0.15) / 0.6) * ease((d - tt + 0.25) / 0.6)
    p["head"] += 2.0 * nod + 1.2 * math.sin(tt * 2.4) * env
    p["head_dy"] += 4.0 * nod
    p["torso"] = 1.0 * math.sin(tt * 1.5) * env
    for k, v in GEST[who][gesture % 3].items():
        p[k] = p.get(k, 0) + v * env
    beat = math.sin(tt * 2 * math.pi * 1.2) * env
    if who == "cat":
        p["hand_L"] += 5 * beat
    else:
        p["forearm_L_prop"] += 4 * beat
    dx, dy, rd = p["root"]
    p["root"] = (dx, dy - hop, rd)
    return p


def blink(gt, seed):
    ph = (gt + seed) % 4.1
    return 1 - abs(ph - 0.1) / 0.1 if ph < 0.2 else 0.0
