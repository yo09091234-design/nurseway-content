"""v2: 빠른 목소리 + 움직이는 프리셉터(몸짓·손·눈 깜빡임·입 모양).  python3 build2.py <0|1>"""
import sys, os, subprocess, asyncio, json, math
sys.path.insert(0, '/tmp/lec')
import numpy as np
from multiprocessing import Pool
from scripts import LECTURES
from walk import walk
import render, anim

RATE = {"cat": ("ko-KR-SunHiNeural", "+25%", "+0Hz"), "owl": ("ko-KR-InJoonNeural", "+22%", "-2Hz")}
FPS = 30
RX, RY, RW, RH = 1120, 240, 800, 640          # 캐릭터 영역
li = int(sys.argv[1]); lec = LECTURES[li]; ls = walk(lec)
out = f'/tmp/lec/out2/{lec["id"]}'; os.makedirs(out, exist_ok=True)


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
                    await edge_tts.Communicate(say, v, rate=r, pitch=p, proxy=os.environ.get("HTTPS_PROXY")).save(f)
                    if os.path.getsize(f) > 0:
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


def pup(who, big):
    k = (who, big)
    if k not in PUP:
        PUP[k] = anim.Puppet(who, int(render.CH[who]["h"] * (1.06 if big else 0.94)))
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
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(n):
        t = f / FPS; gt = t0 + t
        j = int((t - lead) * FPS)
        m = float(env[j]) if 0 <= j < len(env) else 0.0
        talk = 1.0 if lead - 0.1 <= t <= lead + d + 0.1 else 0.0
        if who == 'cat' and talk == 0: m = 0.6
        hop = 0
        if newslide and t < 0.4:
            hop = int(-18 * math.sin(math.pi * t / 0.4))
        canvas = np.zeros((RH, RW, 4), np.float32)
        anim.over(canvas, po.frame(gt, 0.6 if other == 'cat' else 0.0, 0.0, seed=1.7), xo, yo)
        anim.over(canvas, ps.frame(gt, m, talk, seed=0.0 if who == "cat" else 0.9), xs, ys + hop)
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
        final = f'/tmp/lec/{lec["id"]}-v2.mp4'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{out}/list.txt', '-c', 'copy', '-movflags', '+faststart', final], check=True)
        json.dump({"total": t, "chapters": chapters}, open(f'{out}/meta.json', 'w'), ensure_ascii=False)
        print(final, round(t, 1), chapters)
