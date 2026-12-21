"""프리셉터 캐릭터 움직임: 한 장 그림을 부드럽게 휘게(warp) 해서 몸짓·고개 끄덕임·손 흔들기·눈 깜빡임·입 모양을 만들어요.
좌표는 원본 그림(instagram/assets/preceptor/*.png) 기준."""
import numpy as np, cv2, math
from PIL import Image

SRC = "/mnt/project-files/nurseway/instagram/assets/preceptor/{}.png"
RIG = {
    "cat": dict(foot=790, neck=355, mouth=(325, 276, 34, 26), mouth_mode="close",
                eyes=[(236, 230, 30, 26), (384, 190, 30, 26)],
                hand=(95, 330, 85), pivot=(200, 430), wave=7.0),
    "owl": dict(foot=640, neck=285, mouth=(243, 204, 34, 9), mouth_mode="open",
                eyes=[(182, 150, 36, 30), (328, 160, 40, 32)],
                hand=(62, 290, 95), pivot=(140, 420), wave=6.0),
}


class Puppet:
    def __init__(self, who, h, variants=None):
        im = variants[0] if variants else Image.open(SRC.format(who)).convert("RGBA")
        self.s = h / im.height
        w = int(round(im.width * self.s))
        self.pad = int(h * 0.08)
        a = np.array(im.resize((w, h), Image.LANCZOS))
        # 위·옆 여백(손 흔들기·흔들림으로 밖으로 나가는 부분)
        self.img = cv2.copyMakeBorder(a, self.pad, 0, self.pad, self.pad, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
        # 미리 곱한 알파(가장자리 번짐 방지)
        f = self.img.astype(np.float32)
        f[..., :3] *= f[..., 3:4] / 255.0
        self.pm = f
        self.vars = [self.pm]
        if variants:
            self.vars = []
            for v in variants:
                b = cv2.copyMakeBorder(np.array(v.resize((w, h), Image.LANCZOS)), self.pad, 0, self.pad, self.pad, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)).astype(np.float32)
                b[..., :3] *= b[..., 3:4] / 255.0
                self.vars.append(b)
            self.pm = self.vars[0]
        self.H, self.W = self.img.shape[:2]
        self.r = RIG[who]; self.who = who
        yy, xx = np.mgrid[0:self.H, 0:self.W].astype(np.float32)
        self.xx, self.yy = xx, yy
        s = self.s; p = self.pad
        self.P = lambda x, y: (x * s + p, y * s + p)
        r = self.r
        fy = r["foot"] * s + p; ny = r["neck"] * s + p
        self.up = np.clip((fy - yy) / (fy - p), 0, 1.2)                     # 발=0, 머리 위=1
        self.headw = 1 / (1 + np.exp((yy - ny) / (10 * s * 2)))             # 목 위쪽 = 1
        hx, hy = self.P(*r["hand"][:2]); hr = r["hand"][2] * s
        self.handw = np.exp(-(((xx - hx) ** 2 + (yy - hy) ** 2) / (2 * (hr * 1.15) ** 2)))
        self.piv = self.P(*r["pivot"])
        mx, my = self.P(*r["mouth"][:2]); mw, mh = r["mouth"][2] * s, r["mouth"][3] * s
        self.mouthw = np.exp(-((xx - mx) ** 2) / (2 * (mw * 1.1) ** 2)) * np.exp(-((yy - my) ** 2) / (2 * (mh * 1.05) ** 2))
        self.my = my
        self.eyes = []
        for (ex, ey, ew, eh) in r["eyes"]:
            cx, cy = self.P(ex, ey)
            w_ = np.exp(-((xx - cx) ** 2) / (2 * (ew * s * 1.1) ** 2)) * np.exp(-((yy - cy) ** 2) / (2 * (eh * s * 1.2) ** 2))
            self.eyes.append((cy, w_))

    def frame(self, t, mouth=0.0, talk=0.0, seed=0.0, vis=None, lean=0.0):
        """t 초, mouth 0~1 입 벌림, talk 0~1 말하는 중(몸짓 크게)."""
        s = self.s; xx, yy = self.xx, self.yy
        tt = t + seed
        # 1) 숨쉬기 + 좌우 흔들림(발 고정)
        breathe = math.sin(tt * 2 * math.pi / 2.6)
        sway = math.sin(tt * 2 * math.pi / 3.4) * (5.0 + 7.0 * talk) * s * 2 + lean * 14 * s * 2
        dx = sway * self.up ** 1.6
        dy = -breathe * 6.0 * s * 2 * self.up
        # 2) 말할 때 고개 끄덕임(입 움직임 따라)
        nod = (4.0 + 9.0 * mouth) * talk * s * 2
        dy = dy + nod * self.headw * math.sin(tt * 7.0) * 0.5 + nod * 0.5 * self.headw * mouth
        # 3) 손 흔들기(어깨 기준 회전)
        ang = math.radians(self.r["wave"] * (0.5 + 1.5 * talk) * math.sin(tt * (3.0 + 2.2 * talk)))
        px, py = self.piv
        rx = (xx - px) * math.cos(ang) - (yy - py) * math.sin(ang) + px
        ry = (xx - px) * math.sin(ang) + (yy - py) * math.cos(ang) + py
        mapx = xx - dx + (rx - xx) * self.handw
        mapy = yy - dy + (ry - yy) * self.handw
        # 4) 입 모양: 입 가운데 줄을 기준으로 세로로 늘리고 줄임
        if vis is not None:
            f = 1.0
        elif self.r["mouth_mode"] == "close":   # 고양이: 원래 벌린 입 → 닫으려면 줄임
            f = 0.55 + 0.55 * mouth
        else:                                   # 부엉이: 부리 사이 줄을 늘려 벌림
            f = 1.0 + 3.6 * mouth
        mapy = mapy + (yy - self.my) * (1 / f - 1) * self.mouthw
        self.pm = self.vars[vis or 0] if vis is not None else self.vars[0]
        src = self.blinked(tt)
        out = cv2.remap(src, mapx.astype(np.float32), mapy.astype(np.float32), cv2.INTER_LINEAR,
                        borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        return out  # premultiplied float32 RGBA


def _blink_src(self, k):
    """k 0~1: 눈꺼풀이 내려온 정도. 눈 위쪽 털을 눈 위에 덮고 속눈썹 줄을 그려요."""
    img = self.pm.copy(); s = self.s
    for (ex, ey, ew, eh) in self.r["eyes"]:
        cx, cy = self.P(ex, ey); w = ew * s * 1.25; h = eh * s * 1.3
        x0, x1 = int(cx - w), int(cx + w); y0, y1 = int(cy - h), int(cy + h)
        lid = int(h * 2 * k)                       # 위에서부터 덮이는 높이
        if lid < 2: continue
        src = self.pm[y0 - int(h * 1.6):y0 - int(h * 1.6) + lid, x0:x1]
        if src.shape[0] < lid: continue
        yy, xx = np.mgrid[0:lid, 0:x1 - x0].astype(np.float32)
        ell = ((xx - w) / w) ** 2 + ((yy + y0 - cy) / h) ** 2
        m = np.clip((1.0 - ell) * 6, 0, 1)[..., None]
        img[y0:y0 + lid, x0:x1] = src * m + img[y0:y0 + lid, x0:x1] * (1 - m)
        # 속눈썹 줄
        yl = y0 + lid
        if k > 0.55:
            th = max(2, int(3 * s * 2))
            cv2.ellipse(img, (int(cx), int(yl - h * 0.25)), (int(w * 0.8), int(h * 0.25)), 0, 10, 170, (50, 50, 60, 255), th, cv2.LINE_AA)
    return img


def _blinked(self, tt):
    ph = tt % 3.7
    if ph >= 0.18:
        return self.pm
    k = 1 - abs(ph - 0.09) / 0.09
    return _blink_src(self, min(1.0, k * 1.3))


Puppet.blinked = _blinked


def over(dst, src, x, y):
    """premultiplied src를 dst(float32 premultiplied RGBA)의 (x,y)에 얹기"""
    h, w = src.shape[:2]
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(dst.shape[1], x + w), min(dst.shape[0], y + h)
    s = src[y0 - y:y1 - y, x0 - x:x1 - x]
    d = dst[y0:y1, x0:x1]
    d[:] = s + d * (1 - s[..., 3:4] / 255.0)
