"""널스웨이 2D 컷아웃 리그(rig_manifest.json). 부위별 PNG를 관절 회전으로 조립해요.
각 부위는 manifest의 x,y(캔버스 좌상단 기준)와 pivot(PNG 내부 좌표), parent를 따라요.
각도 단위는 도, 양수 = 화면에서 시계 방향."""
import os as _os
ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import json, math
import numpy as np, cv2
from PIL import Image

PACK = _os.path.join(ROOT, "assets/puppet")


def load(path, erode=2):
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
        m = json.load(open(f"{PACK}/{who}/rig_manifest.json"))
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
        for k in (0.5, 1.0):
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
        """pose: {'root': (dx, dy, deg), 'breath': v, layer_name: deg, 'head_dy': v}"""
        W = {}
        dx, dy, rd = pose.get("root", (0, 0, 0))
        fx = (self.bb[0] + self.bb[2]) / 2; fy = self.bb[3]
        W["root"] = T(dx, dy) @ T(fx, fy) @ R(rd) @ T(-fx, -fy)

        def get(n):
            if n in W:
                return W[n]
            l = self.by[n]
            px, py = l["x"] + l["pivot"]["x"], l["y"] + l["pivot"]["y"]
            M = T(px, py) @ R(pose.get(n, 0.0)) @ T(-px, -py)
            if n == "torso" and pose.get("breath"):
                b = pose["breath"]
                M = M @ T(px, py) @ S(1 - b * 0.4, 1 + b) @ T(-px, -py)
            if n == "head" and pose.get("head_dy"):
                M = T(0, pose["head_dy"]) @ M
            W[n] = get(l["parent"]) @ M
            return W[n]
        for l in self.layers:
            get(l["name"])
        return W

    def _draw(self, out, img, A):
        h, w = out.shape[:2]
        warped = cv2.warpAffine(img, A[:2], (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        out *= (1 - warped[..., 3:4] / 255.0)
        out += warped

    def render(self, pose, mouth=None, blink=0.0):
        W = self.world(pose)
        out = np.zeros((self.H, self.W, 4), np.float32)
        for l in self.layers:
            n = l["name"]
            A = self.Sout @ W[n] @ T(l["x"], l["y"])
            self._draw(out, self.img[n], A)
            if n == "head":
                if mouth:
                    o, im = self.mouth[mouth]
                    self._draw(out, im, self.Sout @ W["head"] @ T(o["x"], o["y"]))
                if blink > 0.2:
                    for im, x, y in self.lids[1.0 if blink > 0.75 else 0.5]:
                        self._draw(out, im, self.Sout @ W["head"] @ T(x, y))
        return out
