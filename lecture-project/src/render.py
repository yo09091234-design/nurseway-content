"""널스웨이 강의 영상 화면 그리기 (1920x1080).
frame(lecture, slide, reveal, speaker, subtitle, chapter_label, progress) -> (배경 RGB, 말하는 캐릭터 RGBA, 위치)
"""
import os as _os
ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1920, 1080
F = _os.path.join(ROOT, "assets/fonts/Pretendard-%s.otf")
INK = (14, 42, 61); SUB = (90, 113, 132); LINE = (226, 236, 242); SKY = (234, 245, 252)
BLUE = (21, 118, 191); AQUA = (43, 176, 204); WHITE = (255, 255, 255); FAINT = (196, 210, 220)
RED = (214, 69, 65); GREEN = (22, 146, 110); YEL = (255, 244, 204)
WHO = {"cat": ("고양이 선생님", AQUA), "owl": ("부엉이 선생님", BLUE)}
_fc = {}


def font(w, s):
    k = (w, s)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(F % w, s)
    return _fc[k]


def wrap(d, text, f, maxw):
    out = []
    for para in text.split("\n"):
        line = ""
        for word in para.split(" "):
            t = (line + " " + word).strip()
            if d.textlength(t, font=f) <= maxw:
                line = t
            else:
                if line:
                    out.append(line)
                while d.textlength(word, font=f) > maxw:  # 아주 긴 단어
                    k = len(word)
                    while d.textlength(word[:k], font=f) > maxw:
                        k -= 1
                    out.append(word[:k]); word = word[k:]
                line = word
        out.append(line)
    return out


def text_block(d, xy, text, f, fill, maxw, gap=1.4):
    x, y = xy
    for ln in wrap(d, text, f, maxw):
        d.text((x, y), ln, font=f, fill=fill)
        y += int(f.size * gap)
    return y


def rr(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


# ---------- 캐릭터 ----------
_chars = {}


def char(who, h):
    k = (who, h)
    if k not in _chars:
        im = Image.open(_os.path.join(ROOT, f"assets/preceptor_flat/{who}.png")).convert("RGBA")
        bb = im.getbbox(); im = im.crop(bb)
        w = int(im.width * h / im.height)
        _chars[k] = im.resize((w, h), Image.LANCZOS)
    return _chars[k]


CH = {"cat": dict(cx=1385, h=450), "owl": dict(cx=1715, h=410)}
FOOT = 858


def char_pos(who, big):
    c = CH[who]; h = int(c["h"] * (1.06 if big else 0.94))
    im = char(who, h)
    return im, (c["cx"] - im.width // 2, FOOT - im.height)


_logo = None


def logo(s):
    global _logo
    if _logo is None:
        _logo = Image.open(_os.path.join(ROOT, "assets/brand/nw-heart-logo-app-icon.png")).convert("RGBA")
    return _logo.resize((s, s), Image.LANCZOS)


# ---------- 바탕 ----------
_base = None


def base():
    global _base
    if _base is None:
        im = Image.new("RGB", (W, H), SKY)
        d = ImageDraw.Draw(im)
        # 오른쪽 캐릭터 무대: 둥근 바닥 그림자
        sh = Image.new("L", (W // 4, H // 4), 0)
        ds = ImageDraw.Draw(sh)
        for who in ("cat", "owl"):
            cx = CH[who]["cx"] // 4
            ds.ellipse((cx - 36, FOOT // 4 - 5, cx + 36, FOOT // 4 + 5), fill=70)
        sh = sh.filter(ImageFilter.GaussianBlur(3)).resize((W, H))
        im.paste((150, 185, 205), (0, 0), sh)
        _base = im
    return _base.copy()


# ---------- 슬라이드 종류 ----------
PX0, PY0, PX1, PY1 = 70, 130, 1250, 860  # 왼쪽 흰 카드


def items_list(d, x, y, items, reveal, f, maxw, num=True, gap=26):
    for i, it in enumerate(items):
        on = reveal is None or i < reveal
        col = INK if on else FAINT
        if num:
            cy = y + f.size // 2 + 4
            d.ellipse((x, cy - 22, x + 44, cy + 22), fill=BLUE if on else LINE)
            d.text((x + 22, cy), str(i + 1), font=font("Bold", 26), fill=WHITE if on else FAINT, anchor="mm")
        y = text_block(d, (x + (66 if num else 0), y), it, f, col, maxw - 66) + gap
    return y


def head(d, title, x=PX0 + 60, y=PY0 + 50):
    d.text((x, y), title, font=font("Bold", 52), fill=INK)
    return y + 100


def slide(d, im, kind, kw, reveal, lec):
    x0 = PX0 + 60; mw = PX1 - PX0 - 120
    if kind == "cover":
        lg = logo(120); im.paste(lg, (x0, PY0 + 90), lg)
        d.text((x0 + 150, PY0 + 112), "NURSEWAY 강의", font=font("SemiBold", 34), fill=BLUE)
        d.text((x0 + 150, PY0 + 160), "신규간호사를 위한 임상 교육", font=font("Regular", 28), fill=SUB)
        y = text_block(d, (x0, PY0 + 290), kw["title"], font("ExtraBold", 92), INK, mw, 1.25)
        text_block(d, (x0, y + 20), kw["sub"], font("Medium", 42), SUB, mw)
        d.text((x0, PY1 - 90), "고양이 선생님 · 부엉이 선생님", font=font("SemiBold", 32), fill=AQUA)
    elif kind == "toc":
        y = head(d, "오늘 배울 것")
        for i, t in enumerate(kw["items"]):
            rr(d, (x0, y, x0 + mw, y + 112), 22, fill=SKY)
            d.text((x0 + 36, y + 56), f"{i+1}장", font=font("Bold", 36), fill=BLUE, anchor="lm")
            d.text((x0 + 140, y + 56), t, font=font("SemiBold", 40), fill=INK, anchor="lm")
            y += 136
    elif kind == "chapter":
        d.text((x0, PY0 + 190), f"{kw['n']}장", font=font("ExtraBold", 200), fill=BLUE)
        text_block(d, (x0, PY0 + 450), kw["title"], font("Bold", 72), INK, mw, 1.3)
    elif kind in ("bullets", "summary", "io"):
        y = head(d, kw["title"])
        items_list(d, x0, y + 10, kw["items"], reveal, font("Medium", 44), mw, gap=40)
    elif kind == "patients":
        y = head(d, kw["title"])
        for i, r in enumerate(kw["rows"]):
            on = reveal is None or reveal == 0 or i < reveal
            hl = reveal is not None and reveal == i + 1
            rr(d, (x0, y, x0 + mw, y + 130), 22, fill=YEL if hl else (SKY if on else WHITE), outline=LINE, width=2)
            col = INK if on else FAINT
            d.text((x0 + 30, y + 26), r[0], font=font("Bold", 34), fill=BLUE if on else FAINT)
            d.text((x0 + 170, y + 24), r[1], font=font("Bold", 38), fill=col)
            d.text((x0 + 170, y + 76), r[2], font=font("Regular", 32), fill=SUB if on else FAINT)
            d.text((x0 + mw - 30, y + 65), r[3], font=font("SemiBold", 34), fill=RED if hl else col, anchor="rm")
            y += 150
    elif kind == "flow":
        y = head(d, kw["title"]) + 140
        n = len(kw["items"]); bw = 220; gap = (mw - n * bw) // (n - 1)
        for i, t in enumerate(kw["items"]):
            on = reveal is None or i < reveal
            bx = x0 + i * (bw + gap)
            rr(d, (bx, y, bx + bw, y + 170), 28, fill=BLUE if on else LINE)
            d.text((bx + bw // 2, y + 85), t, font=font("Bold", 38), fill=WHITE if on else FAINT, anchor="mm")
            if i < n - 1:
                ax = bx + bw + gap // 2
                d.text((ax, y + 85), "›", font=font("Bold", 80), fill=BLUE if (reveal is None or i + 1 < reveal) else FAINT, anchor="mm")
        text_block(d, (x0, y + 260), "픽업하지 않은 처방은 수행 목록에 뜨지 않아요.", font("Medium", 38), SUB, mw)
    elif kind == "calc":
        y = head(d, kw["title"]) + 40
        y = text_block(d, (x0, y), kw["expr"], font("Bold", 64), INK, mw, 1.35) + 30
        rr(d, (x0, y, x0 + mw, y + 170), 28, fill=SKY)
        shown = reveal is not None and reveal >= 1
        d.text((x0 + mw // 2, y + 85), "= " + (kw["ans"] if shown else "?"), font=font("ExtraBold", 92), fill=BLUE, anchor="mm")
        d.text((x0, y + 220), kw["note"], font=font("Medium", 38), fill=SUB)
    elif kind == "tip":
        name, col = WHO[kw["who"]]
        rr(d, (x0, PY0 + 170, x0 + mw, PY1 - 170), 36, fill=YEL)
        d.text((x0 + 50, PY0 + 220), f"{name}의 팁", font=font("Bold", 40), fill=col)
        text_block(d, (x0 + 50, PY0 + 300), kw["text"], font("Bold", 52), INK, mw - 100, 1.45)
    elif kind == "vs":
        y = head(d, kw["title"])
        cols = ["시각", "BP", "HR", "RR", "BT", "SpO2"]; cw = mw // 6
        rr(d, (x0, y, x0 + mw, y + 90), 18, fill=SKY)
        for j, c in enumerate(cols):
            d.text((x0 + cw * j + cw // 2, y + 45), c, font=font("Bold", 36), fill=SUB, anchor="mm")
        y += 100
        for i, r in enumerate(kw["rows"]):
            for j, v in enumerate(r):
                bad = (j == 4 and float(v) >= 38.0) or (j == 5 and int(v) < 94) or (j == 2 and int(v) > 100)
                red = bad and reveal is not None and reveal >= 1
                d.text((x0 + cw * j + cw // 2, y + 55), v, font=font("Bold" if red else "Medium", 46), fill=RED if red else INK, anchor="mm")
            d.line((x0, y + 110, x0 + mw, y + 110), fill=LINE, width=2)
            y += 112
        d.text((x0, y + 50), kw["note"], font=font("Medium", 36), fill=RED if reveal else SUB)
    elif kind == "compare":
        y = head(d, kw["title"]) + 30
        rr(d, (x0, y, x0 + mw, y + 170), 28, fill=(250, 236, 235))
        d.text((x0 + 40, y + 40), "이게 아니라", font=font("SemiBold", 32), fill=RED)
        d.text((x0 + 40, y + 90), kw["bad"], font=font("Bold", 46), fill=INK)
        y += 210
        on = reveal is not None and reveal >= 1
        rr(d, (x0, y, x0 + mw, y + 170), 28, fill=(226, 245, 238) if on else SKY)
        d.text((x0 + 40, y + 40), "이거예요", font=font("SemiBold", 32), fill=GREEN if on else FAINT)
        d.text((x0 + 40, y + 90), kw["good"] if on else "?", font=font("Bold", 46), fill=INK if on else FAINT)
    elif kind in ("handover", "case"):
        y = head(d, kw["title"])
        for i, (k, v) in enumerate(kw["items"]):
            on = reveal is None or i < reveal
            if k:
                rr(d, (x0, y, x0 + 150, y + 64), 32, fill=BLUE if on else LINE)
                d.text((x0 + 75, y + 32), k, font=font("Bold", 32), fill=WHITE if on else FAINT, anchor="mm")
            y = text_block(d, (x0 + 180, y + 6), v, font("SemiBold", 42), INK if on else FAINT, mw - 180) + 34
    elif kind == "orders":
        y = head(d, kw["title"])
        for i, t in enumerate(kw["items"]):
            hl = reveal is not None and i < reveal
            rr(d, (x0, y, x0 + mw, y + 96), 18, fill=YEL if hl else WHITE, outline=LINE, width=2)
            d.text((x0 + 28, y + 48), "신규", font=font("Bold", 26), fill=RED, anchor="lm")
            d.text((x0 + 110, y + 48), t, font=font("SemiBold", 36), fill=INK, anchor="lm")
            y += 112
    elif kind == "call":
        d.text((x0, PY0 + 60), "콜벨이 울려요", font=font("Bold", 40), fill=RED)
        rr(d, (x0, PY0 + 140, x0 + mw, PY0 + 330), 40, fill=YEL)
        text_block(d, (x0 + 50, PY0 + 185), "“" + kw["quote"] + "”", font("Bold", 52), INK, mw - 100)
        d.text((x0, PY0 + 400), "관찰", font=font("Bold", 34), fill=SUB)
        d.text((x0, PY0 + 450), kw["obs"], font=font("SemiBold", 44), fill=INK)
        d.text((x0, PY0 + 540), "활력징후", font=font("Bold", 34), fill=SUB)
        d.text((x0, PY0 + 590), kw["vs"], font=font("SemiBold", 44), fill=INK)
    elif kind == "dodont":
        y0 = head(d, kw["title"]); half = mw * 3 // 5
        y = y0
        for i, t in enumerate(kw["do"]):
            on = reveal is None or i < reveal
            d.text((x0, y), "✓", font=font("Bold", 40), fill=GREEN if on else FAINT)
            y = text_block(d, (x0 + 56, y), t, font("SemiBold", 38), INK if on else FAINT, half - 80) + 26
        on = reveal is None or reveal > len(kw["do"])
        bx = x0 + half; rr(d, (bx, y0 - 10, x0 + mw, PY1 - 60), 28, fill=(250, 236, 235) if on else SKY)
        d.text((bx + 30, y0 + 20), "하지 않아요", font=font("Bold", 36), fill=RED if on else FAINT)
        y = y0 + 90
        for t in kw["dont"]:
            d.text((bx + 30, y), "×", font=font("Bold", 36), fill=RED if on else FAINT)
            y = text_block(d, (bx + 80, y), t, font("SemiBold", 36), INK if on else FAINT, mw - half - 110) + 30
    elif kind == "sbar":
        y = PY0 + 50
        for i, (k, n, t) in enumerate(kw["items"]):
            on = reveal is None or i < reveal
            hl = reveal is not None and reveal == i + 1
            rr(d, (x0, y, x0 + 110, y + 110), 24, fill=BLUE if on else LINE)
            d.text((x0 + 55, y + 55), k, font=font("ExtraBold", 64), fill=WHITE if on else FAINT, anchor="mm")
            d.text((x0 + 140, y + 4), n, font=font("Bold", 32), fill=BLUE if on else FAINT)
            yy = text_block(d, (x0 + 140, y + 46), t, font("Medium", 33), INK if on else FAINT, mw - 150, 1.35)
            if hl:
                d.rectangle((x0 - 24, y, x0 - 16, y + 110), fill=AQUA)
            y = max(y + 130, yy + 22)
    elif kind == "outro":
        lg = logo(140); im.paste(lg, (x0, PY0 + 110), lg)
        y = text_block(d, (x0, PY0 + 310), kw["text"], font("ExtraBold", 78), INK, mw, 1.25)
        text_block(d, (x0, y + 30), kw["sub"], font("Medium", 40), SUB, mw)


def reveal_io(r):
    # I/O 슬라이드: R(2)에서 처음 두 줄, 그 뒤 하나씩
    return r


def frame(lec, kind, kw, reveal, speaker, subtitle, chap, prog, chars=True):
    im = base(); d = ImageDraw.Draw(im)
    # 위 막대
    lg = logo(64); im.paste(lg, (PX0, 34), lg)
    d.text((PX0 + 84, 66), "널스웨이", font=font("Bold", 34), fill=INK, anchor="lm")
    d.text((PX0 + 84 + d.textlength("널스웨이", font=font("Bold", 34)) + 18, 66), lec["title"], font=font("Medium", 32), fill=SUB, anchor="lm")
    if chap:
        tw = d.textlength(chap, font=font("SemiBold", 30))
        rr(d, (W - 70 - tw - 48, 40, W - 70, 92), 26, fill=WHITE)
        d.text((W - 70 - 24 - tw, 66), chap, font=font("SemiBold", 30), fill=BLUE, anchor="lm")
    # 슬라이드 카드
    rr(d, (PX0, PY0, PX1, PY1), 40, fill=WHITE)
    slide(d, im, kind, kw, reveal, lec)
    # 쉬는 캐릭터
    other = "owl" if speaker == "cat" else "cat"
    oi, op = char_pos(other, False)
    if chars:
        faded = oi.copy(); a = faded.getchannel("A").point(lambda v: int(v * 0.9)); faded.putalpha(a)
        im.paste(faded, op, faded)
    # 이름표
    name, col = WHO[speaker]
    si, sp = char_pos(speaker, True)
    tw = d.textlength(name, font=font("Bold", 30))
    cx = CH[speaker]["cx"]
    rr(d, (cx - tw / 2 - 26, sp[1] - 70, cx + tw / 2 + 26, sp[1] - 18), 26, fill=col)
    d.text((cx, sp[1] - 44), name, font=font("Bold", 30), fill=WHITE, anchor="mm")
    # 자막
    rr(d, (PX0, 892, W - 70, 1040), 32, fill=WHITE, outline=LINE, width=2)
    d.rectangle((PX0 + 30, 922, PX0 + 38, 1010), fill=col)
    lines = wrap(d, subtitle, font("SemiBold", 42), W - 70 - PX0 - 120)
    fs = 42 if len(lines) <= 2 else 36
    lines = wrap(d, subtitle, font("SemiBold", fs), W - 70 - PX0 - 120)
    ty = 966 - (len(lines) - 1) * fs * 0.68
    for ln in lines:
        d.text((PX0 + 70, ty), ln, font=font("SemiBold", fs), fill=INK, anchor="lm"); ty += fs * 1.36
    # 진행 막대
    d.rectangle((0, H - 10, W, H), fill=LINE); d.rectangle((0, H - 10, int(W * prog), H), fill=AQUA)
    return im, si, sp
