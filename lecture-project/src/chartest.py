import os as _os
ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys, os, json, math, asyncio, subprocess
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
import rig, motion, render
from motion import FPS
OUT = _os.path.join(ROOT, 'audio', 'test')
LINES = [("cat", "안녕하세요, 선생님! 널스웨이 프리셉터 고양이 선생님이에요.", None),
         ("owl", "부엉이 선생님이에요. 오늘은 가상병동에서 이브닝 근무 하루를 같이 따라가 볼 거예요.", None),
         ("cat", "처음 독립하면 뭐부터 해야 할지 막막하죠? 오늘 순서만 잡아 가도 충분해요.", None),
         ("owl", "활력징후를 봐요. 체온 38.4도, 산소포화도는 room air 상태에서 91퍼센트예요.", "활력징후를 봐요. 체온 삼십팔 점 사 도, 산소포화도는 룸에어 상태에서 구십일 퍼센트예요.")]
VO = {"cat": ("ko-KR-SunHiNeural", "+25%", "+0Hz"), "owl": ("ko-KR-InJoonNeural", "+22%", "-2Hz")}


async def tts():
    import edge_tts
    for i, (w, t, say) in enumerate(LINES):
        f = f'{OUT}/a{i}.mp3'
        if os.path.exists(f) and os.path.getsize(f):
            continue
        v, r, p = VO[w]; wb = []
        c = edge_tts.Communicate(say or t, v, rate=r, pitch=p, boundary="WordBoundary", proxy=os.environ.get("HTTPS_PROXY"))
        with open(f, 'wb') as fh:
            async for ch in c.stream():
                if ch["type"] == "audio": fh.write(ch["data"])
                elif ch["type"] == "WordBoundary": wb.append([ch["offset"] / 1e7, ch["duration"] / 1e7, ch["text"]])
        json.dump(wb, open(f[:-4] + '.json', 'w'), ensure_ascii=False)
asyncio.run(tts())


def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))


# 시간표
sched = []; t = 1.0
for i, (w, txt, say) in enumerate(LINES):
    d = dur(f'{OUT}/a{i}.mp3'); sched.append((i, w, t, d, txt)); t += d + 0.6
total = t + 0.6
N = int(total * FPS)
tracks = {}
for i, w, st, d, txt in sched:
    n = int(d * FPS) + 2
    env = motion.envelope(f'{OUT}/a{i}.mp3', n)
    tracks[i] = (motion.mouth_track(f'{OUT}/a{i}.json', n, env), motion.smooth(env, 0.18))

R = {"cat": rig.Rig("cat", 760), "owl": rig.Rig("owl", 700)}
CX = {"cat": 640, "owl": 1290}; FOOT = 960
bg = Image.new('RGB', (1920, 1080), render.SKY); d = ImageDraw.Draw(bg)
for w in R:
    d.ellipse((CX[w] - 190, FOOT - 14, CX[w] + 190, FOOT + 14), fill=(205, 224, 236))
bgA = np.array(bg).astype(np.float32)

def place(r, w):
    ch = r.H - 4 - r.pad; cw = r.W - 2 * r.pad
    return CX[w] - cw // 2 - r.pad, FOOT - ch - r.pad

audio_cmd = []
for i, w, st, d, txt in sched:
    audio_cmd += ['-itsoffset', f'{st:.3f}', '-i', f'{OUT}/a{i}.mp3']
fc = ''.join(f'[{k+1}]aresample=48000[a{k}];' for k in range(len(sched))) + ''.join(f'[a{k}]' for k in range(len(sched))) + f'amix=inputs={len(sched)}:normalize=0,apad[a]'
cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-framerate', str(FPS), '-i', '-',
       *audio_cmd, '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-t', f'{total:.3f}',
       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', _os.path.join(ROOT, 'output', 'character-test.mp4')]
pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for f in range(N):
    gt = f / FPS
    cur = None
    for i, w, st, d, txt in sched:
        if st - 0.05 <= gt <= st + d + 0.05: cur = (i, w, st, d, txt)
    frame = bgA.copy()
    for w in ("cat", "owl"):
        r = R[w]
        if cur and cur[1] == w:
            i, _, st, d, txt = cur; tt = gt - st
            mt, nod = tracks[i]; j = int(tt * FPS)
            mouth = mt[j] if 0 <= j < len(mt) else "MBP_closed"
            nv = float(nod[j]) if 0 <= j < len(nod) else 0.0
            pose = motion.talk_pose(w, gt, tt, d, nv, i)
        else:
            mouth = None
            other_talking = cur is not None
            pose = motion.idle_pose(w, gt, (1.0 if w == "cat" else -1.0) if other_talking else 0.0)
        img = r.render(pose, mouth, motion.blink(gt, 0.0 if w == "cat" else 1.9))
        x, y = place(r, w)
        h, ww = img.shape[:2]
        x0, y0 = max(0, x), max(0, y); x1, y1 = min(1920, x + ww), min(1080, y + h)
        s = img[y0 - y:y1 - y, x0 - x:x1 - x]; dd = frame[y0:y1, x0:x1]
        dd[:] = s[..., :3] + dd * (1 - s[..., 3:4] / 255.0)
    if cur:
        im = Image.fromarray(frame.clip(0, 255).astype(np.uint8)); dr = ImageDraw.Draw(im)
        f2 = render.font("SemiBold", 40); tw = dr.textlength(cur[4], font=f2)
        dr.rounded_rectangle((960 - tw / 2 - 40, 990, 960 + tw / 2 + 40, 1060), 30, fill=(255, 255, 255))
        dr.text((960, 1025), cur[4], font=f2, fill=render.INK, anchor="mm")
        pr.stdin.write(im.tobytes())
    else:
        pr.stdin.write(frame.clip(0, 255).astype(np.uint8).tobytes())
pr.stdin.close(); pr.wait(); print('done', total)
