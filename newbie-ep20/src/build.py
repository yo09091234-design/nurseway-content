"""널스웨이 신규쌤 노트 #20 '수혈 전후 확인할 것'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #20"

STYLE = f"""<link rel="stylesheet" href="{CSS}"><style>
:root{{--teal:#2A86C6;--teal-soft:#E0EFFA;--mint:#8CCBF0}}
body{{background:#fff}}
.card{{background:linear-gradient(180deg,#CDE9FA 0%,#E6F4FD 38%,#F6FBFF 100%);padding-top:150px;margin:0}}
.logo{{font-family:'Jua','NSK';font-weight:400;font-size:28px;padding:8px 22px;gap:0}}
.logo b{{color:#8CCBF0;font-weight:400}}
.item,.box{{box-shadow:0 8px 26px rgba(42,110,170,.10)}}
.note{{background:#DCEBF6}}
.sec{{display:flex;gap:26px;align-items:center}}
.sec .no{{flex:0 0 auto;font-size:84px;font-weight:900;color:var(--teal);line-height:1;letter-spacing:-.03em}}
.sec h1{{font-size:62px}}
.en2{{font-size:30px;font-weight:500;color:var(--sub);margin-top:6px}}
.item{{padding:26px 34px;margin-top:20px;gap:28px}}
.item .ic{{flex:0 0 128px;height:112px;font-size:60px}}
.term{{font-size:40px}}
.desc{{font-size:28px}}
.cv{{padding-top:150px}}
.cv .kick{{font-size:34px;font-weight:700;color:var(--teal)}}
.cv h1{{font-family:'Jua','NSK';font-weight:400;font-size:108px;line-height:1.12;margin-top:14px}}
.cv h1 b{{color:var(--teal);font-weight:400}}
.cv .lead{{font-size:34px;color:var(--sub);margin-top:22px;line-height:1.5}}
.shot{{margin-top:44px;border-radius:32px;overflow:hidden;background:#fff;padding:14px;box-shadow:0 12px 34px rgba(42,110,170,.16)}}
.shot img{{display:block;width:100%;border-radius:22px}}
.free{{display:inline-block;margin-top:26px;background:var(--teal);color:#fff;font-weight:900;font-size:30px;padding:12px 26px;border-radius:40px}}
.certwrap{{position:absolute;right:88px;bottom:130px;width:430px;transform:rotate(3deg)}}
.certwrap img{{width:100%;border-radius:26px;box-shadow:0 18px 40px rgba(18,48,71,.22);display:block}}
.foot .src{{font-size:26px}}

.bub{{position:relative;max-width:760px;background:#fff;border-radius:34px;padding:26px 34px;font-size:34px;font-weight:700;color:var(--navy);box-shadow:0 10px 30px rgba(42,110,170,.14);line-height:1.4}}
.bub small{{display:block;font-size:24px;font-weight:700;color:var(--teal);margin-bottom:6px}}
.bub.me{{margin-left:auto;background:var(--teal);color:#fff}}
.bub.me small{{color:#CFE8F8}}
.chat{{display:flex;flex-direction:column;gap:22px;margin-top:56px}}
.chat.tight{{margin-top:34px;gap:18px}}
.chat.tight .bub{{font-size:31px;padding:22px 30px}}
.check{{background:#fff;border-radius:32px;padding:30px 40px;margin-top:30px;box-shadow:0 8px 26px rgba(42,110,170,.10)}}
.check h3{{font-size:30px;font-weight:900;color:var(--teal);margin:14px 0 6px}}
.check h3:first-child{{margin-top:0}}
.check p{{font-size:29px;line-height:1.6;color:var(--ink);margin:0}}
.cta{{display:flex;gap:16px;margin-top:28px}}
.cta span{{flex:1;text-align:center;background:var(--teal);color:#fff;font-weight:900;font-size:28px;padding:18px 0;border-radius:24px}}
.cta span.l{{background:#fff;color:var(--teal);box-shadow:0 8px 26px rgba(42,110,170,.10)}}
.lt{{font-family:"NSK";font-weight:900;font-size:76px;color:var(--teal)}}
.memo{{background:#fff;border-radius:32px;padding:30px 38px;margin-top:30px;box-shadow:0 8px 26px rgba(42,110,170,.10);font-size:32px;line-height:1.5;color:var(--ink)}}
.memo .row{{padding:18px 0;border-bottom:3px dashed #D7E8F5;display:flex;gap:18px}}
.memo .row:last-child{{border-bottom:0}}
.memo .k{{flex:0 0 120px;font-weight:900;color:var(--teal)}}
.memo.ph .k{{flex-basis:170px;white-space:nowrap}}
.memo .red{{color:#E0674F;font-weight:700}}
</style>"""


def hd(i):
    return (f'<div class="hd"><div class="brand"><span class="logo">NURSE<b>WAY</b></span>'
            f'<span class="ep">{EP}</span></div><span class="pg">{i:02d} / {N:02d}</span></div>')


def ft(i):
    dots = "".join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, N + 1))
    return f'<div class="foot"><span>간호사의 길잡이</span><span class="src">{SITE}</span><div class="dots">{dots}</div></div>'


def item(ic, term, sub, desc):
    return (f'<div class="item"><div class="ic">{ic}</div><div class="tx"><div class="term">{term} <small>{sub}</small></div>'
            f'<p class="desc">{desc}</p></div></div>')


def sec(no, ko, en):
    return f'<div class="sec"><span class="no">{no}</span><div><h1>{ko}</h1><div class="en2">{en}</div></div></div>'


def bub(who, text, me=False):
    return f'<div class="bub{" me" if me else ""}"><small>{who}</small>{text}</div>'


PAGES = {}

PAGES["01"] = f"""<div class="card cv">{hd(1)}
<div class="kick">첫 수혈 앞두고 손이 떨린다면</div>
<h1><b>수혈 전후</b><br>확인할 것</h1>
<p class="lead">준비 · 두 명 확인 · 관찰 · 대처.<br>순서만 지키면 안전해요.</p>
<div class="chat">
{bub("선배", "피 올라왔어. 확인하러 가자.")}
{bub("나", "네…! 뭐부터 보죠? 😥", me=True)}
</div>
<div class="cta" style="margin-top:40px"><span class="l">🩸 준비</span><span class="l">👀 확인</span><span class="l">⏱️ 관찰</span></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "수혈 전 준비", "Before transfusion")}
{item("📋","처방 · 동의서","먼저 확인","수혈 처방과 동의서가 있는지부터 봐요.")}
{item("🧪","혈액형 · 교차시험","결과 확인","검사 결과가 나왔는지, 처방과 맞는지 확인해요.")}
{item("💉","정맥 라인","생리식염수만","병원 기준 굵기로 잡고, 같은 라인엔 다른 수액 · 약을 섞지 않아요.")}
{item("🩺","기준 활력징후","시작 전 측정","체온 · 혈압 · 맥박 · 호흡을 재서 비교 기준으로 남겨요.")}
<div class="note">혈액을 받아 온 뒤엔 <b>병원 기준 시간 안에</b> 시작해요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "침상에서 두 명이 확인", "Double check at bedside")}
{item("🪪","환자","이름 · 등록번호","팔찌와 혈액 라벨의 이름 · 등록번호가 같은지 봐요.")}
{item("🩸","혈액 정보","혈액형 · 혈액 번호","혈액형, 혈액 번호, 제제 종류가 처방과 맞는지 봐요.")}
{item("🔎","혈액백 상태","유효기간 · 모양","유효기간, 새는 곳, 덩어리 · 변색이 없는지 봐요.")}
{item("✍️","서명","두 명 모두","확인한 두 사람이 병원 기준대로 기록하고 서명해요.")}
<div class="note">하나라도 다르면 <b>시작하지 말고</b> 혈액은행에 연락해요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "수혈 중 관찰", "During transfusion")}
<div class="memo ph">
<div class="row"><span class="k">처음 15분</span><span>천천히 시작하고 곁에서 지켜보기</span></div>
<div class="row"><span class="k">활력징후</span><span>시작 전 · 15분 후 · 병원 기준마다 · 끝난 후</span></div>
<div class="row"><span class="k red">이런 증상</span><span>열 · 오한 · 두드러기 · 가려움</span></div>
<div class="row"><span class="k red"></span><span>숨참 · 가슴 · 허리 통증 · 혈압 저하</span></div>
<div class="row"><span class="k">마칠 때</span><span>병원 기준 시간 안에 끝내기</span></div>
<div class="row"><span class="k">끝난 후</span><span>활력징후 · 들어간 양 · 시간 기록</span></div>
</div>
<div class="note" style="margin-top:24px">환자에게도 <b>이상하면 바로 콜벨</b>을 누르라고 알려요.</div>
<div class="note" style="margin-top:20px">반응은 <b>끝난 뒤에 늦게</b> 나타나기도 해요. 수혈 후에도 지켜봐요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "이상 반응이 의심되면", "If a reaction occurs")}
<div class="memo">
<div class="row"><span class="k">1</span><span><b>수혈 바로 멈추기</b></span></div>
<div class="row"><span class="k">2</span><span>생리식염수로 정맥 라인 유지</span></div>
<div class="row"><span class="k">3</span><span>활력징후 재고 환자 곁에 있기</span></div>
<div class="row"><span class="k">4</span><span>담당의 · 혈액은행에 바로 보고</span></div>
<div class="row"><span class="k">5</span><span>혈액백 · 세트는 버리지 말고 보관</span></div>
<div class="row"><span class="k">6</span><span>기록 · 보고서 작성</span></div>
</div>
<div class="note">숨이 차거나 혈압이 떨어지면 <b>응급 상황</b>으로 대처해요.</div>
<div class="note warn" style="margin-top:20px">구체적인 조치와 검체는 <b>처방과 병원 프로토콜</b>을 따라요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>수혈 전후 확인할 것</h3>
<p>✅ 처방 · 동의서 · 혈액형 · 교차시험<br>✅ 라인엔 생리식염수만, 시작 전 활력징후<br>✅ 침상에서 두 명이 환자 · 혈액 · 백 확인<br>✅ 처음 15분 곁에서, 기준마다 활력징후<br>✅ 이상하면 멈추고 → 라인 유지 → 보고<br>✅ 혈액백 보관 · 기록</p>
</div>
<div class="note">선생님 병동의 <b>수혈 체크 꿀팁</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>근무 시작 30분 루틴</b></div>
<div class="cta"><span class="l">🔖 저장하고 근무 전에 보기</span><span>➕ 팔로우</span></div>
{ft(6)}</div>"""


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    open(os.path.join(HERE, "_profile.html"), "w", encoding="utf-8").write("<!doctype html><html><body></body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)
    os.remove(os.path.join(OUT, "profile.png"))

main()
