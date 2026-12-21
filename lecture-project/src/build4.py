"""v2: 빠른 목소리 + 움직이는 프리셉터(몸짓·손·눈 깜빡임·입 모양).  python3 build2.py <0|1>"""
import os as _os
ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys, os, subprocess, asyncio, json, math
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from scripts import LECTURES
from walk import walk
import render, rig

RATE = {"cat": ("ko-KR-SunHiNeural", "+25%", "+0Hz"), "owl": ("ko-KR-InJoonNeural", "+22%", "-2Hz")}
FPS = 30
RX, RY, RW, RH = 1120, 240, 800, 640          # 캐릭터 영역
li = int(sys.argv[1]); lec = LECTURES[li]; ls = walk(lec)
out = _os.path.join(ROOT, 'audio', lec['id'])  # 음성(mp3)·단어 시간(json). 없으면 새로 만들어요
vout = _os.path.join(ROOT, 'build', lec['id']); os.makedirs(vout, exist_ok=True); os.makedirs(out, exist_ok=True)


async def tts_all():
    import edge_tts
    sem = asyncio.Semaphore(4)

    async def one(i, who, say):
        f = f'{out}/a{i:03d}.mp3'
        if os.path.exists(f) and os.path.getsize(f) > 0:
            return
        v, r, p = RATE[who]
        async with sem:
            for k in range(5):
                try:
                    c = edge_tts.Communicate(say, v, rate=r, pitch=p, boundary="WordBoundary", proxy=os.environ.get("HTTPS_PROXY"))
                    wb = []
                    with open(f, "wb") as fh:
                        async for ch in c.stream():
                            if ch["type"] == "audio":
                                fh.write(ch["data"])
                            elif ch["type"] == "WordBoundary":
                                wb.append([ch["offset"] / 1e7, ch["duration"] / 1e7, ch["text"]])
                    if os.path.getsize(f) > 0:
                        json.dump(wb, open(f[:-4] + ".json", "w"), ensure_ascii=False)
                        return
                except Exception as e:
                    print('retry', i, e)
                await asyncio.sleep(2)
    await asyncio.gather(*[one(i, l[3], l[5]) for i, l in enumerate(ls)])


def over(dst, src, x, y):
    h, w = src.shape[:2]
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(dst.shape[1], x + w), min(dst.shape[0], y + h)
    sr = src[y0 - y:y1 - y, x0 - x:x1 - x]; d = dst[y0:y1, x0:x1]
    d[:] = sr + d * (1 - sr[..., 3:4] / 255.0)


def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))


def envelope(f, n):
    pcm = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'])
    x = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    hop = 16000 // FPS
    e = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(x) else 0 for i in range(n)])
    ref = np.percentile(e[e > 0], 90) if (e > 0).any() else 1
    e = np.clip((e / ref - 0.12) / 0.75, 0, 1)
    sm = np.zeros_like(e); v = 0
    for i, a in enumerate(e):            # 빨리 열고 천천히 닫기
        v = v + (a - v) * (0.75 if a > v else 0.45); sm[i] = v
    return sm


PUP = {}
VAR = {}
# 모음 → 입 모양 번호 (보내 주신 그림 순서: 윗줄 1·2·3, 아랫줄 4·5·6 → 0~5)
VMAP = {w: dict(A="A_open", E="E_wide", O="O_round", U="U_small", EO="rest_small", I="E_wide", EU="rest_small", X="rest_small") for w in ("cat", "owl")}
#        ㅏ ㅐ ㅑ ㅒ ㅓ  ㅔ ㅕ  ㅖ ㅗ ㅘ ㅙ ㅚ ㅛ ㅜ ㅝ ㅞ ㅟ ㅠ ㅡ  ㅢ ㅣ
VCLS = "A E A E EO E EO E O A E O O U U E I U EU I I".split()


def syl_class(ch):
    c = ord(ch)
    if 0xAC00 <= c <= 0xD7A3:
        k = c - 0xAC00
        return VCLS[(k % 588) // 28], (k % 28) in (16, 17, 26)
    return "X", False


def viseme_track(who, n, lead, env, wbfile):
    """프레임마다 입 모양 번호. 단어 시간 안에서 글자를 고르게 나누고, 소리가 작으면 닫아요."""
    vm = VMAP[who]; tr = [0] * n
    try:
        wb = json.load(open(wbfile))
    except Exception:
        wb = []
    spans = []
    for off, du, text in wb:
        sy = [ch for ch in text if ch.strip() and (0xAC00 <= ord(ch) <= 0xD7A3 or ch.isalnum())]
        if not sy:
            continue
        step = du / len(sy)
        for k, ch in enumerate(sy):
            cls, close = syl_class(ch)
            spans.append((off + k * step, step, vm[cls], close))
    for i in range(n):
        t = i / FPS - lead
        j = int(t * FPS)
        e = float(env[j]) if 0 <= j < len(env) else 0.0
        v = "MBP_closed"
        for st, du, vis, close in spans:
            if st <= t < st + du:
                v = "MBP_closed" if (close and t > st + du * 0.72) else vis
                break
        if e < 0.10:
            v = "MBP_closed"
        tr[i] = v
    return tr


RIGS = {}


def getrig(who, big):
    k = (who, big)
    if k not in RIGS:
        RIGS[k] = rig.Rig(who, int(render.CH[who]["h"] * (1.06 if big else 0.94)))
    return RIGS[k]


def place(r, who):
    c = render.CH[who]
    ch = r.H - 4 - r.pad
    cw = r.W - 2 * r.pad
    return c["cx"] - cw // 2 - r.pad - RX, render.FOOT - ch - r.pad - RY


def ease(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


GEST = {"cat": [dict(upper_arm_L=-16, forearm_L=-14, hand_L=6), dict(upper_arm_R=24, forearm_R=-28), dict(upper_arm_L=-8, forearm_L=8, hand_L=-6, upper_arm_R=12, forearm_R=-12)],
        "owl": [dict(upper_arm_L=-14, forearm_L_prop=-22), dict(upper_arm_R=22, forearm_R=-24), dict(upper_arm_L=-6, forearm_L_prop=10, upper_arm_R=10, forearm_R=-10)]}


def pose_for(who, gt, talk_t, d, talking, onset, gesture, listen_dir, hop):
    """gt 전체 시간, talk_t 말 시작 뒤 시간, d 말 길이, onset 0~1 글자 시작 펄스."""
    ph = 0.0 if who == "cat" else 1.3
    p = {}
    br = math.sin((gt + ph) * 2 * math.pi / 3.0)
    p["breath"] = 0.010 * br
    p["root"] = (math.sin((gt + ph) * 2 * math.pi / 4.2) * 3, -hop, math.sin((gt + ph) * 2 * math.pi / 4.2) * 0.8)
    p["head"] = math.sin((gt + ph) * 2 * math.pi / 5.0) * 1.5
    p["head_dy"] = 0.0
    if who == "cat":
        p["tail"] = math.sin(gt * 2 * math.pi / 2.2) * 7
    if talking:
        # 고개 끄덕임: 글자 시작마다 살짝, 문장 앞에서 크게
        p["head"] += 2.2 * onset + 2.0 * math.sin(talk_t * 3.1)
        p["head_dy"] += 6 * onset
        p["torso"] = 1.2 * math.sin(talk_t * 1.7)
        # 설명 제스처: 말하는 동안 들었다가 끝에 내려요
        g = GEST[who][gesture % 3]
        env = ease(talk_t / 0.45) * ease((d - talk_t + 0.2) / 0.5)
        for k, v in g.items():
            p[k] = p.get(k, 0) + v * env
        # 손 박자
        beat = math.sin(talk_t * 2 * math.pi * 1.6) * env
        if who == "cat":
            p["hand_L"] = p.get("hand_L", 0) + 7 * beat
            p["forearm_L"] = p.get("forearm_L", 0) + 3 * beat
        else:
            p["forearm_L_prop"] = p.get("forearm_L_prop", 0) + 5 * beat
    else:
        p["head"] += listen_dir * 3.5   # 말하는 쪽으로 고개 기울이기
        if who == "cat":
            p["hand_L"] = 3 * math.sin(gt * 1.3)
        else:
            p["forearm_L_prop"] = 3 * math.sin(gt * 1.1)
    return p


def blink_at(gt, seed):
    ph = (gt + seed) % 3.9
    if ph < 0.2:
        return 1 - abs(ph - 0.1) / 0.1
    return 0.0


def seg(job):
    i, t0, lead, d, total, newslide = job
    k, kw, rv, who, txt, say, chap = ls[i]
    a = f'{out}/a{i:03d}.mp3'
    im, _, _ = render.frame(lec, k, kw, rv, who, txt, chap, (i + 1) / len(ls), chars=False)
    bg = f'{vout}/b{i:03d}.png'; im.save(bg)
    n = int(math.ceil(total * FPS))
    env = envelope(a, int(math.ceil(d * FPS)) + 2)
    other = "owl" if who == "cat" else "cat"
    ps, po = getrig(who, True), getrig(other, False)
    xs, ys = place(ps, who); xo, yo = place(po, other)
    vf = f'{vout}/s{i:03d}.mp4'
    cmd = ['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-framerate', str(FPS), '-i', bg,
           '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{RW}x{RH}', '-framerate', str(FPS), '-i', '-',
           '-itsoffset', f'{lead:.3f}', '-i', a,
           '-filter_complex', f'[0][1]overlay={RX}:{RY}:format=auto,format=yuv420p[v];[2]apad,aresample=48000[a]',
           '-map', '[v]', '-map', '[a]', '-t', f'{total:.3f}', '-r', str(FPS),
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-c:a', 'aac', '-b:a', '128k', '-ac', '1', vf]
    vt = viseme_track(who, n, lead, env, a[:-4] + ".json")
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    # 글자 시작 펄스
    try:
        wb = json.load(open(a[:-4] + ".json"))
    except Exception:
        wb = []
    onsets = []
    for off, du, text in wb:
        sy = [ch for ch in text if ch.strip()]
        for k in range(max(1, len(sy))):
            onsets.append(off + k * du / max(1, len(sy)))
    gesture = i
    listen = 1.0 if other == "owl" else -1.0   # 듣는 쪽이 말하는 쪽을 봐요
    for f in range(n):
        t = f / FPS; gt = t0 + t
        tt = t - lead
        talking = -0.05 <= tt <= d + 0.05
        on = 0.0
        for o in onsets:
            if 0 <= tt - o < 0.18:
                on = max(on, 1 - (tt - o) / 0.18)
        hop = 16 * math.sin(math.pi * t / 0.4) if (newslide and t < 0.4) else 0
        canvas = np.zeros((RH, RW, 4), np.float32)
        po_pose = pose_for(other, gt, 0, 0, False, 0, 0, -listen if other == "cat" else listen, 0)
        fo = po.render(po_pose, None, blink_at(gt, 1.7))
        ps_pose = pose_for(who, gt, tt, d, talking, on, gesture, 0, hop)
        fs = ps.render(ps_pose, vt[f] if talking else None, blink_at(gt, 0.0))
        over(canvas, fo, xo, yo)
        over(canvas, fs, xs, ys)
        al = canvas[..., 3:4]
        rgb = np.where(al > 0, canvas[..., :3] * 255.0 / np.maximum(al, 1e-3), 0)
        fr = np.concatenate([rgb, al], -1).clip(0, 255).astype(np.uint8)
        pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait()
    if pr.returncode:
        raise RuntimeError(f'ffmpeg {i}')
    return vf


if __name__ == '__main__':
    asyncio.run(tts_all())
    jobs = []; t = 0; prev = None; chapters = []
    for i, l in enumerate(ls):
        d = dur(f'{out}/a{i:03d}.mp3')
        newslide = id(l[1]) != prev; prev = id(l[1])
        lead = 0.35 if newslide else 0.06
        total = lead + d + 0.22
        if l[0] == "chapter":
            chapters.append((round(t, 1), l[1]['title']))
        jobs.append((i, t, lead, d, total, newslide)); t += total
    only = os.environ.get("ONLY")
    if only:
        jobs = [j for j in jobs if j[0] in [int(x) for x in only.split(',')]]
    with Pool(int(os.environ.get("PROCS", "3"))) as p:
        segs = p.map(seg, jobs, chunksize=1)
    if not only:
        open(f'{vout}/list.txt', 'w').write(''.join(f"file '{s}'\n" for s in segs))
        final = _os.path.join(ROOT, 'output', f'{lec["id"]}.mp4')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{vout}/list.txt', '-c', 'copy', '-movflags', '+faststart', final], check=True)
        json.dump({"total": t, "chapters": chapters}, open(f'{vout}/meta.json', 'w'), ensure_ascii=False)
        print(final, round(t, 1), chapters)
