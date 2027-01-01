"""널스웨이 오픈 캐러셀 3종 공통 틀 (style-2027 민트 카드). build_open.py · build_labs.py · build_lounge.py 가 씀."""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "www.nurseway.co.kr"
IMG = lambda k: f"assets/{k}.png"
SHOT = lambda k: f"assets/shots/{k}.png"
NAME = {"cat": "웨이 선생님", "owl": "나이 선생님"}
exec(open(os.path.join(HERE, "style_part.py"), encoding="utf-8").read())
STYLE = STYLE.replace("</style>", """
.shot{margin:26px auto 0;width:820px;border-radius:34px;overflow:hidden;border:4px solid var(--line);background:#fff;position:relative}
.shot img{display:block;width:100%;height:100%;object-fit:cover;object-position:top}
.shot .cap{position:absolute;left:18px;top:18px;background:var(--ink);color:#fff;font-size:24px;font-weight:900;padding:8px 18px;border-radius:999px}
.shot .cap.m{background:var(--mint)}
.shot .cap.b{top:auto;bottom:18px}
.trio{display:flex;gap:14px;margin-top:26px}
.trio .shot{margin:0;flex:1;width:auto;min-width:0}
.trio .shot .cap{left:50%;transform:translateX(-50%);top:auto;bottom:14px;white-space:nowrap;font-size:24px}
.tags{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:22px}
.tags span{background:var(--soft);color:var(--ink);font-size:27px;font-weight:700;padding:10px 22px;border-radius:999px}
.tags span b{color:var(--mint)}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:24px;text-align:left}
.grid div{background:var(--soft);border-radius:28px;padding:18px 26px;position:relative}
.grid h3{font-size:35px;font-weight:900;color:var(--ink)}
.grid h3 b{color:var(--mint);margin-right:8px}
.grid p{font-size:25px;color:var(--sub);font-weight:500;line-height:1.4;margin-top:6px}
.soon{display:inline-block;background:#FFF3D6;color:#B7791F;font-size:22px;font-weight:900;padding:4px 14px;border-radius:999px;vertical-align:middle;margin-left:8px}
.grid .soon{position:absolute;right:16px;top:16px;margin:0}
.url{display:inline-block;margin-top:30px;background:var(--mint);color:#fff;font-size:46px;font-weight:900;padding:22px 46px;border-radius:999px}
.date{display:inline-block;margin-top:34px;background:var(--soft);color:var(--mint);font-size:36px;font-weight:900;padding:14px 34px;border-radius:999px}
.plan{margin-top:20px;text-align:left;background:var(--soft);border-radius:34px;padding:20px 26px}
.plan .hd{display:flex;justify-content:space-between;align-items:center;font-size:29px;font-weight:900;color:var(--ink);margin-bottom:6px}
.plan .hd span{font-size:24px;color:var(--mint);background:#fff;border-radius:999px;padding:6px 16px}
.pd{display:flex;align-items:center;gap:16px;background:#fff;border-radius:20px;padding:9px 18px;margin-top:8px}
.pd .d{flex:0 0 auto;font-size:24px;font-weight:900;color:#fff;background:var(--mint);border-radius:14px;padding:6px 12px}
.pd .d.off{background:#CFE3DC;color:var(--ink)}
.pd .t{flex:1;font-size:27px;font-weight:900;color:var(--ink)}
.pd .t small{display:block;font-size:22px;font-weight:500;color:var(--sub);margin-top:2px}
.pd .m{font-size:23px;font-weight:700;color:var(--sub)}
.pd .ck{width:36px;height:36px;border-radius:50%;border:3px solid var(--line)}
.pd .ck.on{background:var(--mint);border-color:var(--mint)}
.post{margin-top:22px;text-align:left;background:#fff;border:3px solid var(--line);border-radius:30px;padding:22px 28px;position:relative}
.post .ex{position:absolute;right:18px;top:18px;margin:0;border:0;padding:4px 14px;background:var(--soft);color:var(--sub);font-size:22px;font-weight:900;border-radius:999px}
.post .bd{display:inline-block;font-size:22px;font-weight:900;color:var(--mint);background:var(--soft);border-radius:999px;padding:4px 14px}
.post h4{font-size:32px;font-weight:900;color:var(--ink);margin-top:10px;line-height:1.3}
.post p{font-size:25px;color:var(--sub);line-height:1.45;margin-top:6px}
.post .who{display:flex;align-items:center;gap:12px;margin-top:12px;font-size:24px;font-weight:700;color:var(--ink)}
.post .who i{width:44px;height:44px;border-radius:50%;background:var(--mint2);display:inline-block}
.post .who .mb{background:var(--mint);color:#fff;font-size:20px;font-weight:900;padding:3px 12px;border-radius:999px;font-style:normal}
.link{display:flex;align-items:center;gap:12px;margin-top:12px;background:var(--soft);border-radius:18px;padding:12px 18px;font-size:25px;font-weight:900;color:var(--ink)}
.link b{color:var(--mint)}
</style>""")


class Deck:
    def __init__(self, ep, n, out):
        self.ep, self.n, self.out, self.pages = ep, n, out, {}

    def top(self):
        return f'<div class="brand"><img src="assets/logo.png" alt=""><span class="label">NURSE WAY</span></div><div class="ep">{self.ep}</div>'

    def card(self, i, inner, extra="", stage_top=296):
        self.pages[f"{i:02d}"] = (f'<div class="card"><div class="panel">{self.top()}<div class="body">{inner}</div>{extra}'
                f'<div class="limit" style="bottom:{stage_top}px"></div><div class="pgno">{i} / {self.n}</div></div>'
                f'<div class="site">{SITE}</div></div>')

    def build(self, prefix):
        os.makedirs(self.out, exist_ok=True)
        names = []
        for name, body in self.pages.items():
            nm = f"{prefix}{name}"
            open(os.path.join(HERE, f"_{nm}.html"), "w", encoding="utf-8").write(
                f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
            names.append(nm)
        subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, self.out, *names], check=True)


def corner(who, text, title=None):
    t = title or f"{NAME[who]} 한마디"
    return (f'<div class="corner sm"><div class="say"><small>{t}</small><p>{text}</p></div>'
            f'<img src="{IMG(who)}" alt=""></div>')


def duo(who, text, cat=370, owl=320, bottom=190):
    return f"""<div class="stage">
<img src="{IMG('cat')}" style="left:60px;height:{cat}px" alt="">
<img src="{IMG('owl')}" style="right:70px;height:{owl}px" alt="">
<div class="say r" style="position:absolute;left:330px;right:300px;bottom:{bottom}px;margin:0;padding:18px 24px">
<small>{NAME[who]}</small><p>{text}</p></div></div>"""


def row(n, t, s):
    return f'<div class="row"><span class="n">{n}</span><div class="t">{t}<small>{s}</small></div></div>'


def shot(k, h, cap=None, pos="top", m=False, bot=False):
    c = f'<span class="cap{" m" if m else ""}{" b" if bot else ""}">{cap}</span>' if cap else ""
    return f'<div class="shot" style="height:{h}px"><img src="{SHOT(k)}" style="object-position:{pos}" alt="">{c}</div>'
