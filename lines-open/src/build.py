"""널스웨이 3-way · A-line 실습 오픈 알림: 게시물 3장(01~03.png) + 스토리 1장(story.png)
실행: python3 build.py (node + playwright 필요). 스타일은 ../../newbie-ep02/src/build.py 를 그대로 가져와 써요.
실습 캡처(tw-*.png, al-*.png)는 grab.js 로 다시 찍어요."""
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
.shot.fit img{height:600px;object-fit:cover;object-position:50% 45%}
.shot.sm{margin-top:28px;padding:10px}
.shot.sm img{height:470px;object-fit:cover;object-position:50% 40%}
.mon{margin-top:22px;border-radius:24px;overflow:hidden;box-shadow:0 10px 28px rgba(42,110,170,.16)}
.mon img{display:block;width:100%;height:120px;object-fit:cover;object-position:50% 50%}
.item .desc b{color:var(--teal)}
.flow{display:flex;flex-wrap:wrap;gap:10px;margin-top:10px}
.flow span{background:var(--teal-soft);color:var(--navy);font-weight:800;font-size:24px;padding:6px 14px;border-radius:18px}
.card.story{height:1920px;padding:150px 80px 120px}
.story .kick{font-size:40px}
.story h1{font-size:118px}
.story .lead{font-size:40px}
.story .shot img{height:430px;object-fit:cover;object-position:50% 45%}
.story .duo{display:flex;gap:22px;margin-top:26px}
.story .duo img{flex:1;min-width:0;height:300px;object-fit:cover;border-radius:28px;box-shadow:0 12px 34px rgba(42,110,170,.16);background:#fff}
.story .go{margin-top:40px;text-align:center;background:var(--teal);color:#fff;font-weight:900;font-size:44px;padding:28px 0;border-radius:60px}
.story .sticker{margin:22px auto 0;width:560px;height:96px;border:4px dashed #9CC8E8;border-radius:28px;display:flex;align-items:center;justify-content:center;font-size:28px;color:#7DA9C8;font-weight:700}
.story .foot{justify-content:center}
</style>"""

PAGES = {}
PAGES["01"] = f"""<div class="card cv">{hd(1)}
<div class="kick">새 실습 2개가 열렸어요 🎉</div>
<h1>3-way · A-line<br><b>실습 오픈</b></h1>
<p class="lead">손잡이를 직접 돌려 보며<br>수액과 피가 어디로 흐르는지 눈으로 봐요.</p>
<div class="shot fit"><img src="tw-flow.png"></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "3-way 조작", "Three-way stopcock")}
{item("🔄","기본편","방향 익히기","손잡이를 잡고 돌리면 <b>어느 쪽이 막히는지</b>, 수액이 어디로 가는지 바로 보여요. 수액이 멈췄을 때 고치기까지.")}
{item("💉","심화편","IV 측주","측관으로 약을 넣고 식염수로 밀어 줘요. <b>약이 라인을 따라</b> 환자에게 들어가는 모습이 보여요.")}
<div class="shot sm"><img src="tw-ivs.png"></div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "A-line 조작", "Arterial line")}
{item("🎯","영점 맞추기","압력백 · 높이","압력백 300 mmHg, 변환기 높이(phlebostatic axis)를 맞추고 공기에 열어 영점을 맞춰요.")}
{item("🩸","ABGA 채혈","변환기 3-way","<div class='flow'><span>환자 쪽 막고 주사기</span><span>변환기 쪽 막고 5 mL 버림</span><span>ABGA 1 mL</span><span>포트의 피 빼기</span></div>")}
{item("📈","파형과 알람","사각파 검사","파형이 눌리면 압력백, 손목 꺾임부터 찾아요.")}
<div class="mon"><img src="al-mon.png"></div>
<div class="note"><b>지금 모두 무료예요.</b> 프로필 링크 {SITE} 에서 바로 시작해 보세요.</div>
{ft(3)}</div>"""

PAGES["story"] = f"""<div class="card cv story"><div class="hd"><div class="brand"><span class="logo">NURSE<b>WAY</b></span><span class="ep">{EP}</span></div></div>
<div class="kick">새 실습 2개가 열렸어요 🎉</div>
<h1>3-way · A-line<br><b>실습 오픈</b></h1>
<p class="lead">손잡이를 직접 돌려 보세요<br>IV 측주부터 A-line ABGA 채혈까지</p>
<div class="shot"><img src="tw-flow.png"></div>
<div class="duo"><img src="tw-ivs.png" style="object-position:70% 50%"><img src="al-cock.png" style="object-position:50% 60%"></div>
<div class="go">지금 무료로 체험하기 👆</div>
<div class="sticker">여기에 링크 스티커를 붙여요</div>
<div class="foot"><span class="src">{SITE}</span></div></div>"""


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)

main()
