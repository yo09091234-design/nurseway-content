"""널스웨이 실린지 펌프 실습 오픈 알림: 게시물 3장(01~03.png) + 스토리 1장(story.png)
실행: python3 build.py (node + playwright 필요). 스타일은 ../../newbie-ep02/src/build.py 를 그대로 가져와 써요.
실습 캡처(s-*.png)는 실습을 자동으로 돌려 찍었어요."""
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
.shot.fit img{height:600px;object-fit:cover;object-position:50% 40%}
.shot.sm{margin-top:24px;padding:10px}
.shot.sm img{height:290px;object-fit:contain;background:#fff}
.mon{margin-top:20px;border-radius:24px;overflow:hidden;box-shadow:0 10px 28px rgba(42,110,170,.16)}
.mon img{display:block;width:100%;height:auto}
.item .desc b{color:var(--teal)}
.flow{display:flex;flex-wrap:wrap;gap:10px;margin-top:10px}
.flow span{background:var(--teal-soft);color:var(--navy);font-weight:800;font-size:24px;padding:6px 14px;border-radius:18px}
.card.story{height:1920px;padding:150px 80px 120px}
.story .kick{font-size:40px}
.story h1{font-size:118px}
.story .lead{font-size:40px}
.story .shot img{height:520px;object-fit:cover;object-position:50% 40%}
.story .duo{display:flex;gap:22px;margin-top:26px}
.story .duo img{flex:1;min-width:0;height:300px;object-fit:cover;border-radius:28px;box-shadow:0 12px 34px rgba(42,110,170,.16);background:#fff}
.story .go{margin-top:40px;text-align:center;background:var(--teal);color:#fff;font-weight:900;font-size:44px;padding:28px 0;border-radius:60px}
.story .sticker{margin:22px auto 0;width:560px;height:96px;border:4px dashed #9CC8E8;border-radius:28px;display:flex;align-items:center;justify-content:center;font-size:28px;color:#7DA9C8;font-weight:700}
.story .foot{justify-content:center}
</style>"""

PAGES = {}
PAGES["01"] = f"""<div class="card cv">{hd(1)}
<div class="kick">새 실습이 열렸어요 🎉</div>
<h1>실린지 펌프<br><b>실습 오픈</b></h1>
<p class="lead">주사기 끼우고 고정하기부터 속도 입력,<br>막힘 알람 대처까지 3D로 직접 해 봐요.</p>
<div class="shot fit"><img src="s-scene.png"></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "주사기 준비 · 장착", "Syringe set-up")}
{item("🏷️","라벨 · 연장선","공기 빼기","헤파린 라벨을 확인하고 연장선을 연결해 <b>공기를 빼요.</b>")}
{item("🔒","클램프 고정","올리고 · 놓고 · 내리고","고정 클램프를 올려 주사기를 홈에 놓고, <b>날개를 틈에 맞춰</b> 내려요.")}
{item("🤏","밀대 붙이기","클러치 잡고 밀기","클러치를 잡고 밀대를 밀어 <b>플런저 끝에 딱 붙여요.</b>")}
<div class="shot sm"><img src="s-bed.png"></div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "설정하고 시작", "Rate · Alarm")}
{item("🎛️","크기 확인 · 속도 입력","50 mL · 2.0 mL/hr","주사기 크기를 확인하고 <b>다이얼로 속도</b>를 맞춰요. (Heparin 25,000 IU / 50 mL)")}
{item("🚨","막힘 알람","소리 끄고 원인 찾기","3-way가 잠겼는지, 연장선 집게가 닫혔는지 찾아 풀어요.")}
<div class="mon"><img src="s-alarm-top.png"></div>
<div class="note"><b>지금 모두 무료예요.</b> 프로필 링크 {SITE} 에서 바로 시작해 보세요.</div>
{ft(3)}</div>"""

PAGES["story"] = f"""<div class="card cv story"><div class="hd"><div class="brand"><span class="logo">NURSE<b>WAY</b></span><span class="ep">{EP}</span></div></div>
<div class="kick">새 실습이 열렸어요 🎉</div>
<h1>실린지 펌프<br><b>실습 오픈</b></h1>
<p class="lead">주사기 장착 · 클램프 고정 · 밀대 붙이기,<br>속도 입력과 막힘 알람까지</p>
<div class="shot"><img src="s-scene.png"></div>
<div class="mon" style="margin-top:26px"><img src="s-alarm-top.png"></div>
<div class="go">지금 무료로 체험하기 👆</div>
<div class="sticker">여기에 링크 스티커를 붙여요</div>
<div class="foot"><span class="src">{SITE}</span></div></div>"""


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)

main()
