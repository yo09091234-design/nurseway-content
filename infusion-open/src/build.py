"""널스웨이 인퓨전 펌프 실습 오픈 알림: 게시물 3장(01~03.png) + 스토리 1장(story.png)
실행: python3 build.py (node + playwright 필요). 스타일은 ../../newbie-ep02/src/build.py 를 그대로 가져와 써요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
_src = open(os.path.join(HERE, "..", "..", "newbie-ep02", "src", "build.py"), encoding="utf-8").read().split("PAGES = {}")[0]
_ns = {"__file__": os.path.abspath(__file__)}
exec(_src, _ns)
N, EP = 3, "새 실습 오픈"
_ns.update(N=N, EP=EP)
hd, ft, item, sec, SITE = _ns["hd"], _ns["ft"], _ns["item"], _ns["sec"], _ns["SITE"]
STYLE = _ns["STYLE"] + """<style>
.shot.fit img{height:560px;object-fit:cover;object-position:50% 40%}
.mini{display:flex;gap:18px;margin-top:26px;align-items:center}
.mini img{width:470px;border-radius:20px;box-shadow:0 10px 28px rgba(42,110,170,.16);display:block}
.mini p{font-size:28px;line-height:1.5;color:var(--ink);margin:0}
.mini p b{color:var(--teal)}
.card.story{height:1920px;padding:150px 80px 120px}
.story .kick{font-size:40px}
.story h1{font-size:124px}
.story .lead{font-size:40px}
.story .shot img{height:470px;object-fit:cover;object-position:50% 40%}
.story .pumpimg{margin-top:28px;border-radius:28px;box-shadow:0 12px 34px rgba(42,110,170,.16);width:100%;display:block}
.story .go{margin-top:40px;text-align:center;background:var(--teal);color:#fff;font-weight:900;font-size:44px;padding:28px 0;border-radius:60px}
.story .sticker{margin:22px auto 0;width:560px;height:96px;border:4px dashed #9CC8E8;border-radius:28px;display:flex;align-items:center;justify-content:center;font-size:28px;color:#7DA9C8;font-weight:700}
.story .foot{justify-content:center}
</style>"""

PAGES = {}
PAGES["01"] = f"""<div class="card cv">{hd(1)}
<div class="kick">새 실습이 열렸어요 🎉</div>
<h1>인퓨전 펌프<br><b>실습 오픈</b></h1>
<p class="lead">수액 준비부터 알람 대처까지 3D 병실에서 직접 눌러 봐요.</p>
<div class="shot fit"><img src="scene.png"></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "이렇게 연습해요", "How it works")}
{item("💧","수액 준비","클램프 · 스파이크","롤러 클램프를 잠그고 스파이크를 꽂아 점적통을 1/3~1/2 채운 뒤 프라이밍해요.")}
{item("⚙️","펌프 세팅","튜브 · 속도 · 주입량","문을 열고 튜브를 끼운 뒤 다이얼로 속도와 주입량을 맞춰요. 주입량 ______ 연속 주입도 있어요.")}
{item("🚨","연결과 알람","소독 · 막힘 찾기","알코올 솜으로 허브를 닦고 연결해요. 막힘 알람이 울리면 원인을 찾아 해결해요.")}
<div class="note">연습 모드에서는 <b>노란 띠</b>가 지금 할 일을 알려 줘요. 처음이어도 따라올 수 있어요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "기본편과 심화편", "Basic &amp; Advanced")}
{item("🧪","기본편","mL/h","0.9% NaCl 1,000 mL를 80 mL/h로. 속도와 주입량 입력의 기본이에요.")}
{item("💉","심화편","Dose 모드","Norepinephrine 40 mg/500 mL, 1 µg/kg/min. 약 정보를 넣으면 펌프가 mL/h를 계산해요.")}
<div class="mini"><img src="lcd-run.png"><p>용량 <b>1.00 µg/kg/min</b><br>→ 펌프가 <b>45 mL/h</b>로<br>알아서 계산</p></div>
<div class="note"><b>지금 모두 무료예요.</b> 프로필 링크 {SITE} 에서 바로 시작해 보세요.</div>
{ft(3)}</div>"""

PAGES["story"] = f"""<div class="card cv story"><div class="hd"><div class="brand"><span class="logo">NURSE<b>WAY</b></span><span class="ep">{EP}</span></div></div>
<div class="kick">새 실습이 열렸어요 🎉</div>
<h1>인퓨전 펌프<br><b>실습 오픈</b></h1>
<p class="lead">수액 준비 · 속도 입력 · 알람 대처<br>심화편은 Dose 모드(µg/kg/min)까지</p>
<div class="shot"><img src="scene.png"></div>
<img class="pumpimg" src="pump-run.png">
<div class="go">지금 무료로 체험하기 👆</div>
<div class="sticker">여기에 링크 스티커를 붙여요</div>
<div class="foot"><span class="src">{SITE}</span></div></div>"""


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)

main()
