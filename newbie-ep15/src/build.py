"""널스웨이 신규쌤 노트 #15 '욕창 예방 체위 변경 루틴'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #15"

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
<div class="kick">돌려 눕혔는데 왜 또 빨개질까</div>
<h1><b>욕창 예방</b><br>체위 변경 루틴</h1>
<p class="lead">각도 · 부위 · 피부 확인까지<br>한 번에 루틴으로 만들어요.</p>
<div class="chat">
{bub("선배", "체위 바꾸면서 엉치 피부 봤어?")}
{bub("나", "돌려 눕히기만 하고<br>못 봤어요… 😥", me=True)}
</div>
<div class="cta" style="margin-top:40px"><span class="l">🔄 체위</span><span class="l">👀 피부</span><span class="l">🛏️ 지지</span></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "체위 변경 기본", "Repositioning basics")}
{item("⏰","정해진 간격","보통 2시간","병원 기준과 환자 상태에 맞춰 간격을 정하고 지켜요.")}
{item("📐","30도 옆으로","90도는 피하기","완전히 옆으로 눕히면 엉덩이 옆 뼈에 압력이 몰려요.")}
{item("🛏️","침상 머리 높이","가능하면 30도 이하","높을수록 몸이 미끄러져 엉치가 쓸려요. 처방이 있으면 처방대로.")}
{item("🦶","발뒤꿈치 띄우기","종아리 아래 베개","발뒤꿈치가 침대에 닿지 않게 받쳐 줘요.")}
<div class="note">체위를 바꿀 때마다 <b>피부 확인</b>까지가 한 세트예요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "꼭 보는 부위", "Check these spots")}
{item("🦴","천골 · 꼬리뼈","제일 많이 생기는 곳","바로 누운 환자는 엉치부터 확인해요.")}
{item("🦶","발뒤꿈치","놓치기 쉬움","이불 속이라 잘 안 보여요. 꼭 들춰서 봐요.")}
{item("🔄","엉덩이 옆 · 어깨 · 귀","옆으로 누운 환자","옆으로 누우면 바닥에 닿는 뼈 부위를 봐요.")}
{item("😷","의료기기 아래","튜브 · 마스크 · 콧줄","산소 튜브, 마스크 끈, 콧줄이 누르는 자리도 확인해요.")}
<div class="note">뼈가 튀어나온 곳 = <b>눌리는 곳</b>이라고 기억해요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "자주 하는 실수", "Common mistakes")}
<div class="memo">
<div class="row"><span class="k red">✕</span><span>침대 위로 질질 끌어올리기</span></div>
<div class="row"><span class="k">○</span><span>두 명이 시트로 들어 올리기</span></div>
<div class="row"><span class="k red">✕</span><span>빨개진 뼈 부위를 문질러 마사지</span></div>
<div class="row"><span class="k">○</span><span>문지르지 않고 압력부터 빼 주기</span></div>
<div class="row"><span class="k red">✕</span><span>젖은 기저귀 · 시트 그대로 두기</span></div>
<div class="row"><span class="k">○</span><span>바로 갈고 피부 보호제 쓰기</span></div>
<div class="row"><span class="k red">✕</span><span>주름지고 부스러기 있는 시트</span></div>
<div class="row"><span class="k">○</span><span>팽팽하게 펴고 깨끗하게</span></div>
</div>
<div class="note" style="margin-top:24px">영양 · 수분이 부족해도 잘 생겨요. <b>식사량</b>도 같이 봐요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "체위 변경 예시", "Every 2 hours")}
<div class="note" style="margin-top:26px">돌릴 때마다 <b>방금까지 눌려 있던 곳</b>을 확인해요.</div>
<div class="memo">
<div class="row"><span class="k">08:00</span><span>바로 누움 · 발뒤꿈치 띄우기</span></div>
<div class="row"><span class="k">10:00</span><span>오른쪽 30도 · 엉치 · 발뒤꿈치 확인</span></div>
<div class="row"><span class="k">12:00</span><span>왼쪽 30도 · 오른쪽 엉덩이 옆 · 어깨 확인</span></div>
<div class="row"><span class="k">14:00</span><span>바로 누움 · 왼쪽 엉덩이 옆 · 어깨 확인</span></div>
<div class="row"><span class="k red">매번</span><span><b>시간 · 체위 · 피부 상태</b> 기록</span></div>
</div>
<div class="note">빨간 부위를 눌러도 <b>하얘지지 않으면</b> 바로 보고해요.</div>
<div class="note warn" style="margin-top:20px">체위 · 간격 · 각도는 <b>처방과 병원 프로토콜</b>을 따라요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>욕창 예방 체위 변경 루틴</h3>
<p>✅ 정해진 간격으로 30도 옆 눕히기<br>✅ 침상 머리는 가능하면 30도 이하<br>✅ 발뒤꿈치 띄우기 · 시트 팽팽하게<br>✅ 엉치 · 발뒤꿈치 · 엉덩이 옆 · 기기 아래 확인<br>✅ 끌지 말고 들어 올리기, 문지르지 않기<br>✅ 눌러도 안 하얘지면 보고 · 매번 기록</p>
</div>
<div class="note">선생님 병동의 <b>욕창 예방 꿀팁</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>V/S 이상할 때 먼저 할 일</b></div>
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
