"""v2: 빠른 목소리 + 움직이는 프리셉터(몸짓·손·눈 깜빡임·입 모양).  python3 build2.py <0|1>"""
import sys, os, subprocess, asyncio, json, math
sys.path.insert(0, '/tmp/lec')
import numpy as np
from multiprocessing import Pool
from scripts import LECTURES
from walk import walk
import render, anim, mouths

RATE = {"cat": ("ko-KR-SunHiNeural", "+25%", "+0Hz"), "owl": ("ko-KR-InJoonNeural", "+22%", "-2Hz")}
FPS = 30
RX, RY, RW, RH = 1120, 240, 800, 640          # 캐릭터 영역
li = int(sys.argv[1]); lec = LECTURES[li]; ls = walk(lec)
out = f'/tmp/lec/out3/{lec["id"]}'; os.makedirs(out, exist_ok=True)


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
VMAP = {"cat": dict(A=1, E=2, O=3, EO=5, I=5, EU=4, X=5), "owl": dict(A=2, E=5, O=3, EO=1, I=5, EU=4, X=1)}
VCLS = "A E A E EO E EO E O A E O O O EO E O O EU I I".split()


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
        v = 0
        for st, du, vis, close in spans:
            if st <= t < st + du:
                v = 0 if (close and t > st + du * 0.7) else vis
                break
        if e < 0.12:
            v = 0
        tr[i] = v
    return tr


def variants(who):
    if who not in VAR:
        adj = (0, -2, 1.25) if who == "cat" else (4, 0, 0.6)
        base = mouths.clean_base(who)
        VAR[who] = [mouths.apply(base, p) for p in mouths.pieces(who, adj)]
    return VAR[who]


def pup(who, big):
    k = (who, big)
    if k not in PUP:
        PUP[k] = anim.Puppet(who, int(render.CH[who]["h"] * (1.06 if big else 0.94)), variants(who))
    return PUP[k]


def place(p, who):
    c = render.CH[who]
    w = p.W - 2 * p.pad
    h = p.H - p.pad
    return c["cx"] - w // 2 - p.pad - RX, render.FOOT - h - p.pad - RY


def seg(job):
    i, t0, lead, d, total, newslide = job
    k, kw, rv, who, txt, say, chap = ls[i]
    a = f'{out}/a{i:03d}.mp3'
    im, _, _ = render.frame(lec, k, kw, rv, who, txt, chap, (i + 1) / len(ls), chars=False)
    bg = f'{out}/b{i:03d}.png'; im.save(bg)
    n = int(math.ceil(total * FPS))
    env = envelope(a, int(math.ceil(d * FPS)) + 2)
    other = "owl" if who == "cat" else "cat"
    ps, po = pup(who, True), pup(other, False)
    xs, ys = place(ps, who); xo, yo = place(po, other)
    vf = f'{out}/s{i:03d}.mp4'
    cmd = ['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-framerate', str(FPS), '-i', bg,
           '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{RW}x{RH}', '-framerate', str(FPS), '-i', '-',
           '-itsoffset', f'{lead:.3f}', '-i', a,
           '-filter_complex', f'[0][1]overlay={RX}:{RY}:format=auto,format=yuv420p[v];[2]apad,aresample=48000[a]',
           '-map', '[v]', '-map', '[a]', '-t', f'{total:.3f}', '-r', str(FPS),
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-c:a', 'aac', '-b:a', '128k', '-ac', '1', vf]
    vt = viseme_track(who, n, lead, env, a[:-4] + ".json")
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(n):
        t = f / FPS; gt = t0 + t
        j = int((t - lead) * FPS)
        m = float(env[j]) if 0 <= j < len(env) else 0.0
        talk = 1.0 if lead - 0.1 <= t <= lead + d + 0.1 else 0.0
        lean = -min(1.0, max(0.0, (t - lead + 0.3) / 0.5)) * (1 if talk else 0.3)
        hop = 0
        if newslide and t < 0.4:
            hop = int(-18 * math.sin(math.pi * t / 0.4))
        canvas = np.zeros((RH, RW, 4), np.float32)
        anim.over(canvas, po.frame(gt, 0.0, 0.0, seed=1.7, vis=0 if other == 'owl' else 5), xo, yo)
        anim.over(canvas, ps.frame(gt, m, talk, seed=0.0 if who == "cat" else 0.9, vis=vt[f] if talk else (5 if who == 'cat' else 0), lean=lean), xs, ys + hop)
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
        open(f'{out}/list.txt', 'w').write(''.join(f"file '{s}'\n" for s in segs))
        final = f'/tmp/lec/{lec["id"]}-v3.mp4'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{out}/list.txt', '-c', 'copy', '-movflags', '+faststart', final], check=True)
        json.dump({"total": t, "chapters": chapters}, open(f'{out}/meta.json', 'w'), ensure_ascii=False)
        print(final, round(t, 1), chapters)
