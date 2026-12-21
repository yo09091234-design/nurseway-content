"""응급상황 실습 오픈 알림(제세동기·코드블루·루카스) 공통 빌더. 각 폴더 src/build.py가 이 파일을 실행해요.
실행: python3 build.py (node + playwright 필요). 스타일은 ../../newbie-ep02/src/build.py, 틀은 syringe-open 과 같아요.
실습 캡처(s-*.png)는 3D 실습을 자동으로 돌려 찍었어요."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SIM = os.path.basename(os.path.dirname(HERE)).replace("-open", "")
OUT = os.path.join(HERE, "..")
_src = open(os.path.join(HERE, "..", "..", "newbie-ep02", "src", "build.py"), encoding="utf-8").read().split("PAGES = {}")[0]
_ns = {"__file__": os.path.abspath(__file__)}
exec(_src, _ns)
N, EP = 3, "새 실습 오픈"
_ns.update(N=N, EP=EP)
hd, ft, item, sec, SITE = _ns["hd"], _ns["ft"], _ns["item"], _ns["sec"], _ns["SITE"]
STYLE = _ns["STYLE"] + """<style>
.shot.fit img{height:600px;object-fit:cover;object-position:50% 45%}
.shot.sm{margin-top:24px;padding:10px}
.shot.sm img{height:250px;object-fit:cover;object-position:50% 45%;background:#fff}
.mon{margin-top:20px;border-radius:24px;overflow:hidden;box-shadow:0 10px 28px rgba(42,110,170,.16)}
.mon img{display:block;width:100%;height:300px;object-fit:cover;object-position:50% 45%}
.item .desc b{color:var(--teal)}
.card.story{height:1920px;padding:150px 80px 120px}
.story .kick{font-size:40px}
.story h1{font-size:112px}
.story .lead{font-size:40px}
.story .shot img{height:520px;object-fit:cover;object-position:50% 45%}
.story .mon img{height:330px}
.story .go{margin-top:40px;text-align:center;background:var(--teal);color:#fff;font-weight:900;font-size:44px;padding:28px 0;border-radius:60px}
.story .sticker{margin:22px auto 0;width:560px;height:96px;border:4px dashed #9CC8E8;border-radius:28px;display:flex;align-items:center;justify-content:center;font-size:28px;color:#7DA9C8;font-weight:700}
.story .foot{justify-content:center}
</style>"""

C = {
"defib": dict(name="제세동기", h1="제세동기<br><b>실습 오픈</b>",
  lead="패드 붙이기부터 200 J 충격, 동기화 심율동전환,<br>경피적 심박조율까지 3D로 직접 해 봐요.",
  slead="패드 · 에너지 · 충전 · 충격,<br>동기화와 심박조율까지", cover="s-scene.png", p2img="s-dev.png", p3img="s-pace.png", p2pos="50% 72%", smon="s-dev.png",
  s1=("01", "제세동 (VF)", "Defibrillation"),
  i1=[("🩹","패드 붙이기","오른쪽 쇄골 아래 · 왼쪽 심첨부","전원을 켜고 패드를 <b>오른쪽 쇄골 아래</b>와 <b>왼쪽 심첨부</b>에 붙여요."),
      ("⚡","200 J 충전","충전하는 동안에도 압박","다이얼로 에너지를 맞추고 <b>압박을 계속하면서</b> 충전해요."),
      ("🙌","모두 물러나기 → 충격","충격 뒤 바로 압박","“모두 물러나세요!” 확인 뒤 충격, <b>리듬 확인 없이 바로 압박</b>을 이어 가요.")],
  s2=("02", "동기화 · 심박조율", "Cardioversion · Pacing"),
  i2=[("💓","동기화 심율동전환","A-fib RVR · Sync 켜기","진정 먼저, <b>Sync 표시</b>를 확인하고 처방 에너지로 충격 버튼을 꾹 눌러요."),
      ("🔁","경피적 심박조율","60 ppm · 2 mV · 10 mA 시작","출력을 10 mA씩 올려 <b>전기적 capture</b>를 찾고, <b>대퇴동맥 맥박</b>으로 기계적 capture까지 확인해요.")]),
"codeblue": dict(name="심정지 대응(코드 블루)", h1="코드 블루<br><b>실습 오픈</b>",
  lead="모니터 알람부터 코드 호출, 가슴압박, 리듬 판단,<br>약물과 회복 뒤 관리까지 3D 병실에서 해 봐요.",
  slead="알아차리기 · 코드 호출 · 가슴압박,<br>리듬 판단과 약물까지", cover="s-scene.png", p2img="s-team.png", p3img="s-mon.png",
  s1=("01", "알아차리고 부르기", "Recognize · Call"),
  i1=[("📟","급변 알아차리기","인수인계 · 모니터 알람","Full code를 확인하고, 모니터 알람과 <b>환자 상태</b>를 먼저 봐요."),
      ("🚨","코드 호출","반응 없음 → 바로 호출","반응이 없으면 <b>비상 호출</b>부터, 맥박·호흡은 <b>10초 안에</b> 확인해요."),
      ("🫀","가슴압박","등판 · 분당 100~120회","등판을 넣고 박자에 맞춰 <b>30번 누르기</b>, 앰부백으로 30:2 환기해요.")],
  s2=("02", "리듬 판단과 약물", "Rhythm · Drugs"),
  i2=[("📈","사례 3가지","VF · PEA · 무수축","<b>VF</b>는 제세동 → Epi → Amiodarone, <b>PEA·무수축</b>은 Epi 바로, 원인(5H5T)을 찾아요."),
      ("✅","회복 뒤 관리","ROSC 확인 · 코드 기록","맥박과 <b>EtCO₂ 상승</b>으로 회복을 확인하고, 코드 기록까지 정리해요.")]),
"lucas": dict(name="루카스(기계식 가슴압박기)", h1="루카스<br><b>실습 오픈</b>",
  lead="손 압박에서 넘겨받아 장착하고, 압박 멈춤은 짧게!<br>2분 리듬 확인과 문제 해결까지 3D로 해 봐요.",
  slead="백플레이트 · 상부 장착 · 흡착컵 위치,<br>연속 압박과 2분 리듬 확인까지", cover="s-scene.png", p2img="s-bag.png", p3img="s-zoom.png", p2pos="50% 62%", p3pos="50% 92%",
  s1=("01", "장착하기", "Set-up"),
  i1=[("🔌","전원 · 자가 점검","그동안 손 압박 계속","전원을 켜고 점검하는 동안 <b>동료는 압박을 멈추지 않아요.</b>"),
      ("🟨","백플레이트","겨드랑이 바로 아래","백플레이트를 <b>겨드랑이 바로 아래</b>, 가슴 뒤에 넣어요."),
      ("🎯","상부 · 흡착컵","가까운 쪽 다리부터","가까운 쪽 다리부터 딸깍, 흡착컵 <b>아래 끝이 명치 끝 바로 위</b>에 오게 맞춰요.")],
  s2=("02", "압박과 리듬 확인", "Compression · Rhythm"),
  i2=[("▶️","PAUSE → ACTIVE","기관내관 있으면 연속","흡착컵을 내려 PAUSE로 고정하고 <b>ACTIVE(연속)</b>로 시작해요. 스트랩도 둘러요."),
      ("⏱️","2분 리듬 · 문제 해결","흡착컵 밀림 · 배터리","2분마다 멈춰 리듬 확인, <b>압박 중 제세동</b>. 흡착컵이 밀리거나 배터리가 부족할 때도 대처해요.")]),
}[SIM]

PAGES = {}
PAGES["01"] = f"""<div class="card cv">{hd(1)}
<div class="kick">새 실습이 열렸어요 🎉</div>
<h1>{C['h1']}</h1>
<p class="lead">{C['lead']}</p>
<div class="shot fit"><img src="{C['cover']}"></div>
{ft(1)}</div>"""
PAGES["02"] = f"""<div class="card">{hd(2)}
{sec(*C['s1'])}
{''.join(item(*i) for i in C['i1'])}
<div class="shot sm"><img src="{C['p2img']}" style="object-position:{C.get('p2pos','50% 45%')}"></div>
{ft(2)}</div>"""
PAGES["03"] = f"""<div class="card">{hd(3)}
{sec(*C['s2'])}
{''.join(item(*i) for i in C['i2'])}
<div class="mon"><img src="{C['p3img']}" style="object-position:{C.get('p3pos','50% 45%')}"></div>
<div class="note"><b>지금 모두 무료예요.</b> 프로필 링크 {SITE} 에서 바로 시작해 보세요.</div>
{ft(3)}</div>"""
PAGES["story"] = f"""<div class="card cv story"><div class="hd"><div class="brand"><span class="logo">NURSE<b>WAY</b></span><span class="ep">{EP}</span></div></div>
<div class="kick">새 실습이 열렸어요 🎉</div>
<h1>{C['h1']}</h1>
<p class="lead">{C['slead']}</p>
<div class="shot"><img src="{C['cover']}"></div>
<div class="mon" style="margin-top:26px"><img src="{C.get('smon',C['p3img'])}" style="object-position:{C.get('p3pos','50% 45%') if 'smon' not in C else '50% 72%'}"></div>
<div class="go">지금 무료로 체험하기 👆</div>
<div class="sticker">여기에 링크 스티커를 붙여요</div>
<div class="foot"><span class="src">{SITE}</span></div></div>"""

for name, body in PAGES.items():
    open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
        f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)
