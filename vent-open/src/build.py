"""널스웨이 벤틸레이터 실습 오픈 알림: 게시물 3장(01~03.png) + 스토리 1장(story.png)
실행: python3 build.py (node + playwright 필요). 스타일은 ../../newbie-ep02/src/build.py 를 그대로 가져와 써요.
실습 캡처(v-*.png)는 grab.js 로 다시 찍어요."""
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
<h1>벤틸레이터 세팅<br><b>실습 오픈</b></h1>
<p class="lead">회로 조립부터 처방대로 설정하고<br>환자에게 연결하기까지 3D로 직접 해 봐요.</p>
<div class="shot fit"><img src="v-scene.png"></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "회로 준비 · 연결", "Circuit set-up")}
{item("🧩","회로 키트 조립","막 · 필터 · 센서","호기 밸브 막, 세균 필터, 유량 센서를 <b>제자리에 끼워요.</b>")}
{item("🔌","가스 · 가습기","산소 · 공기","초록 산소, 노란 공기 호스를 꽂고 가습기에 증류수를 연결해요.")}
{item("🫁","환자 연결","폐쇄형 흡인관","테스트 렁으로 점검한 뒤 <b>폐쇄형 흡인관</b>을 끼워 기관내관에 연결해요.")}
<div class="shot sm"><img src="v-tray.png"></div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "처방대로 설정", "Ventilator modes")}
{item("📋","처방 4가지","모드마다 다른 설정","<div class='flow'><span>VC-AC</span><span>PC-AC</span><span>SIMV</span><span>PSV</span></div>")}
{item("🎛️","설정값 맞추기","Vt · Pc · Rate · PEEP · O₂","다이얼을 돌려 처방값을 맞추고 <b>IBW</b>로 Vt를 확인해요.")}
{item("🚨","알람 대처","회로 분리 · 기도 압력 높음","실전 모드는 처방이 무작위로 나와요.")}
<div class="mon"><img src="v-row.png"></div>
<div class="note"><b>지금 모두 무료예요.</b> 프로필 링크 {SITE} 에서 바로 시작해 보세요.</div>
{ft(3)}</div>"""

PAGES["story"] = f"""<div class="card cv story"><div class="hd"><div class="brand"><span class="logo">NURSE<b>WAY</b></span><span class="ep">{EP}</span></div></div>
<div class="kick">새 실습이 열렸어요 🎉</div>
<h1>벤틸레이터 세팅<br><b>실습 오픈</b></h1>
<p class="lead">회로 조립부터 VC · PC · SIMV · PSV 설정,<br>폐쇄형 흡인관 연결까지</p>
<div class="shot"><img src="v-scene.png"></div>
<div class="duo"><img src="v-tray.png" style="object-fit:contain"><img src="v-wave.png" style="background:#0b1220"></div>
<div class="go">지금 무료로 체험하기 👆</div>
<div class="sticker">여기에 링크 스티커를 붙여요</div>
<div class="foot"><span class="src">{SITE}</span></div></div>"""


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)

main()
