"""강의 영상: 공통 motion.py 리그 동작. python src/build4.py <0|1>"""
import os as _os
ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys, os, subprocess, asyncio, json, math
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from scripts import LECTURES
from walk import walk
import render, rig, motion

RATE = {"cat": ("ko-KR-SunHiNeural", "+25%", "+0Hz"), "owl": ("ko-KR-InJoonNeural", "+22%", "-2Hz")}
FPS = motion.FPS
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


RIGS = {}


def getrig(who, big):
    # Fixed character scale across speaker changes. The name tag indicates
    # the active lecturer; never jump between 94% and 106% sized sprites.
    if who not in RIGS:
        RIGS[who] = rig.Rig(who, render.CH[who]["h"])
    return RIGS[who]


def place(r, who):
    c = render.CH[who]
    ch = r.H - 4 - r.pad
    cw = r.W - 2 * r.pad
    return c["cx"] - cw // 2 - r.pad - RX, render.FOOT - ch - r.pad - RY


def gesture_for_line(kind, reveal, text, index):
    """Choose a restrained gesture from existing cutouts using lecture cues."""
    if "?" in text or "까요" in text or "어떻게" in text:
        return 3  # think
    if any(w in text for w in ("꼭", "중요", "주의", "놓치", "핵심")):
        return 2  # emphasis
    if reveal or kind in ("patients", "flow", "calc", "table", "vs"):
        return 0  # slide
    return (1, 2, 0, 3)[index % 4]


def frame_character_poses(who, gt, tt, d, nod, gesture):
    """Shared and independently seekable poses, zero speech offset at boundaries."""
    other = "owl" if who == "cat" else "cat"
    look = 1.0 if other == "cat" else -1.0  # screen-side tilt, not actual 3D yaw
    return (motion.talk_pose(who, gt, tt, d, nod, gesture),
            motion.idle_pose(other, gt, look * motion.activity(tt, d)))


def seg(job):
    i, t0, lead, d, total, newslide = job
    k, kw, rv, who, txt, say, chap = ls[i]
    a = f'{out}/a{i:03d}.mp3'
    im, _, _ = render.frame(lec, k, kw, rv, who, txt, chap, (i + 1) / len(ls), chars=False)
    bg = f'{vout}/b{i:03d}.png'; im.save(bg)
    n = int(round(total * FPS))
    env = motion.envelope(a, int(math.ceil(d * FPS)) + 2)
    mouths = motion.mouth_track(a[:-4] + ".json", len(env), env)
    nods = motion.word_emphasis_track(a[:-4] + ".json", len(env), env)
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
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    gesture = gesture_for_line(k, rv, txt, i)
    for f in range(n):
        t = f / FPS; gt = t0 + t
        tt = t - lead
        j = int(math.floor(tt * FPS + 1e-8))
        talking = 0 <= tt < d and 0 <= j < len(mouths)
        nod = float(nods[j]) if talking else 0.0
        ps_pose, po_pose = frame_character_poses(who, gt, tt, d, nod, gesture)
        canvas = np.zeros((RH, RW, 4), np.float32)
        fo = po.render(po_pose, None, motion.blink(gt, 0.0 if other == "cat" else 1.9))
        fs = ps.render(ps_pose, mouths[j] if talking else None, motion.blink(gt, 0.0 if who == "cat" else 1.9))
        # Stable draw order at a change of speaker; no whole-sprite jumps.
        actors = {other: (fo, xo, yo), who: (fs, xs, ys)}
        for actor in ("cat", "owl"):
            over(canvas, *actors[actor])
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
        total = math.ceil((lead + d + 0.22) * FPS) / FPS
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
