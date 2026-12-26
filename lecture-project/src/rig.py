"""널스웨이 2D 컷아웃 리그(rig_manifest.json). 부위별 PNG를 관절 회전으로 조립해요.
각 부위는 manifest의 x,y(캔버스 좌상단 기준)와 pivot(PNG 내부 좌표), parent를 따라요.
각도 단위는 도, 양수 = 화면에서 시계 방향."""
import os as _os
ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import json, math
import numpy as np, cv2
from PIL import Image

PACK = _os.path.join(ROOT, "assets/puppet")


def load(path, erode=1):
    a = np.array(Image.open(path).convert("RGBA")).astype(np.float32)
    if erode:   # 오려 낸 가장자리의 흰 테두리 줄이기
        a[..., 3] = np.minimum(a[..., 3], cv2.erode(a[..., 3], np.ones((2 * erode + 1, 2 * erode + 1), np.uint8)))
    a[..., :3] *= a[..., 3:4] / 255.0
    return a


def T(x, y):
    return np.array([[1, 0, x], [0, 1, y], [0, 0, 1]], np.float64)


def R(deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], np.float64)


def S(sx, sy):
    return np.array([[sx, 0, 0], [0, sy, 0], [0, 0, 1]], np.float64)


class Rig:
    def __init__(self, who, content_h, pad=0.10):
        self.who = who
        with open(f"{PACK}/{who}/rig_manifest.json", encoding="utf-8") as f:
            m = json.load(f)
        self.m = m
        ref = np.array(Image.open(f"{PACK}/{who}/assembled_reference.png").convert("RGBA"))
        ys, xs = np.nonzero(ref[..., 3] > 10)
        self.bb = (xs.min(), ys.min(), xs.max(), ys.max())
        bh = self.bb[3] - self.bb[1]
        self.s = content_h / bh
        p = int(content_h * pad)
        self.pad = p
        self.W = int((self.bb[2] - self.bb[0]) * self.s) + 2 * p
        self.H = int(bh * self.s) + p + 4
        # 캔버스 → 출력
        self.Sout = T(p, p) @ S(self.s, self.s) @ T(-self.bb[0], -self.bb[1])
        self.layers = sorted(m["layers"], key=lambda l: l["z"])
        self.by = {l["name"]: l for l in self.layers}
        self.img = {l["name"]: load(f"{PACK}/{who}/{l['file']}") for l in self.layers}
        self.mouth = {o["name"]: (o, load(f"{PACK}/{who}/{o['file']}", 0)) for o in m["face"]["mouth_overlays"]}
        self.eyes = m["face"]["eyes_open_reference"]
        self.lids = self._make_lids()
        # 발 위치(바닥) 출력 좌표
        self.foot_y = self.H - 4

    # ---- 눈 깜빡임: 눈 위 털을 끌어내려 덮는 눈꺼풀 조각 (머리에 붙음) ----
    def _make_lids(self):
        head = self.by["head"]; hi = self.img["head"]
        out = {}
        for k in (0.25, 0.5, 0.75, 1.0):
            lids = []
            for e in self.eyes:
                ex, ey = e["x"] - head["x"], e["y"] - head["y"]
                w, h = e["width"], e["height"]
                padx = int(w * 0.12); x0, x1 = ex - padx, ex + w + padx
                y0 = ey - int(h * 0.05); y1 = ey + h + int(h * 0.05)
                hh = y1 - y0; lid = int(hh * k)
                src_y = max(0, y0 - lid - int(hh * 0.15))
                patch = hi[src_y:src_y + lid, x0:x1].copy()
                if patch.shape[0] < lid:
                    continue
                if self.who == "owl":   # 안경 테가 섞이지 않게 털색으로 채운 눈꺼풀
                    ring = hi[max(0, y0 - 40):y1 + 40, max(0, x0 - 40):x1 + 40]
                    a = ring[..., 3] > 200
                    rgb = ring[..., :3][a]
                    bright = rgb[rgb.sum(-1) > np.percentile(rgb.sum(-1), 60)]
                    col = np.median(bright, 0)
                    patch = np.zeros((lid, x1 - x0, 4), np.float32)
                    shade = np.linspace(0.92, 1.0, lid)[:, None, None]
                    patch[..., :3] = col * shade; patch[..., 3] = 255
                yy, xx = np.mgrid[0:lid, 0:x1 - x0].astype(np.float32)
                cx, cy, rx, ry = (x1 - x0) / 2, (y1 - y0) / 2, (x1 - x0) / 2, (y1 - y0) / 2
                ell = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
                m = np.clip((1.0 - ell) * 5, 0, 1)[..., None]
                im = np.zeros((hh, x1 - x0, 4), np.float32)
                im[:lid] = patch * m
                if k >= 1.0:   # 감은 눈 곡선
                    th = max(3, int(w * 0.06))
                    cv2.ellipse(im, (int(cx), int(lid - ry * 0.35)), (int(rx * 0.72), int(ry * 0.28)), 0, 15, 165,
                                (45, 45, 55, 255), th, cv2.LINE_AA)
                lids.append((im, x0 + head["x"], y0 + head["y"]))
            out[k] = lids
        return out

    def world(self, pose):
        """Rigid local pivot rotations, inherited from the manifest parent.

        Legacy breath/head_dy keys are accepted; no scale or detached head
        translation is applied. Static output sizing remains uniform.
        """
        W = {}
        dx, dy, rd = pose.get("root", (0, 0, 0))
        fx = (self.bb[0] + self.bb[2]) / 2; fy = self.bb[3]
        W["root"] = T(dx, dy) @ T(fx, fy) @ R(max(-24.0, min(24.0, rd))) @ T(-fx, -fy)

        def get(n):
            if n in W:
                return W[n]
            l = self.by[n]
            px, py = l["x"] + l["pivot"]["x"], l["y"] + l["pivot"]["y"]
            # All joints are rigid, including the chest. Keep legacy breath
            # as a tiny angular cue rather than stretching attached layers.
            a = float(pose.get(n, 0.0))
            if n == "torso":
                a += max(-0.4, min(0.4, float(pose.get("breath", 0.0)) * 30))
            M = T(px, py) @ R(max(-24.0, min(24.0, a))) @ T(-px, -py)
            W[n] = get(l["parent"]) @ M
            return W[n]
        for l in self.layers:
            get(l["name"])
        return W

    def _draw(self, out, img, A):
        # Warp the transformed sprite's bounding rectangle only. Pixel geometry
        # is identical to a full-size warp; the 2px margin covers interpolation.
        h, w = out.shape[:2]
        ih, iw = img.shape[:2]
        corners = A @ np.array([[0, iw, iw, 0], [0, 0, ih, ih], [1, 1, 1, 1]])
        x0 = max(0, int(math.floor(corners[0].min())) - 2)
        y0 = max(0, int(math.floor(corners[1].min())) - 2)
        x1 = min(w, int(math.ceil(corners[0].max())) + 2)
        y1 = min(h, int(math.ceil(corners[1].max())) + 2)
        if x0 >= x1 or y0 >= y1:
            return
        local = (T(-x0, -y0) @ A)[:2]
        warped = cv2.warpAffine(img, local, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR,
                                borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        dst = out[y0:y1, x0:x1]
        dst *= (1 - warped[..., 3:4] / 255.0)
        dst += warped

    def _draw_mouth(self, out, W, mouth):
        # The original head already smiles. Close the inactive speaker's mouth
        # using the existing overlay; never expose a second mouth underneath.
        name = mouth if mouth else "MBP_closed"
        if name not in self.mouth:
            return
        o, im = self.mouth[name]
        prev = getattr(mouth, "previous", None)
        mix = float(getattr(mouth, "mix", 1.0))
        if prev in self.mouth and 0.0 < mix < 1.0:
            po, pim = self.mouth[prev]
            if (po["x"], po["y"], pim.shape) == (o["x"], o["y"], im.shape):
                # Single premultiplied RGBA overlay, not two stacked patches.
                im = pim * (1 - mix) + im * mix
        self._draw(out, im, self.Sout @ W["head"] @ T(o["x"], o["y"]))

    def _draw_lids(self, out, W, blink):
        k = max(0.0, min(1.0, float(blink))) * 4
        if k <= 0:
            return
        lo = int(k)
        hi = min(4, lo + 1)
        f = k - lo
        a = self.lids.get(lo / 4, [])
        b = self.lids.get(hi / 4, [])
        if lo == 0:
            for im, x, y in b:
                self._draw(out, im * f, self.Sout @ W["head"] @ T(x, y))
            return
        for i, (im, x, y) in enumerate(a):
            if f > 0 and i < len(b):
                nxt, nx, ny = b[i]
                if (nx, ny, nxt.shape) == (x, y, im.shape):
                    im = im * (1 - f) + nxt * f
            self._draw(out, im, self.Sout @ W["head"] @ T(x, y))

    def render(self, pose, mouth=None, blink=0.0):
        """Same call contract; mouth is a name (or None for closed idle)."""
        W = self.world(pose)
        out = np.zeros((self.H, self.W, 4), np.float32)
        for l in self.layers:
            n = l["name"]
            A = self.Sout @ W[n] @ T(l["x"], l["y"])
            self._draw(out, self.img[n], A)
            if n == "head":
                self._draw_mouth(out, W, mouth)
                self._draw_lids(out, W, blink)
        return out
