"""널스웨이 신규쌤 노트 #4 '빠뜨리지 않는 인계 순서 틀'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #4"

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
<div class="kick">인계 때마다 "그건?" 소리 듣는다면</div>
<h1>빠뜨리지 않는<br><b>인계 순서</b> 틀</h1>
<p class="lead">매번 같은 순서로 말하면<br>빠지는 게 줄어요.</p>
<div class="chat">
{bub("선배 👩‍⚕️", "그래서 수액은 뭐 들어가고 있어?")}
{bub("신규 😥", "아… 잠시만요,<br>확인해 볼게요.", me=True)}
</div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "환자 소개", "Who is the patient")}
{item("🪪","기본 정보","10초","이름, 나이, 성별, 진단명, 입원일(수술했다면 POD), 주치의.")}
{item("⚠️","주의할 것","먼저 말하기","알레르기, 격리, 낙상 · 욕창 고위험, DNR 여부.")}
{item("📈","오늘의 흐름","한 줄 요약","'어제보다 열이 내렸고, 산소를 줄여 가는 중이에요.'")}
<div class="note">처음 10초에 <b>이 환자가 어떤 분인지</b> 그려지게 해요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "머리부터 발끝까지", "Head to toe")}
{item("🧠","의식 · 활력징후","지금 상태","의식 수준, 최근 V/S와 변화, 통증 점수.")}
{item("🫁","호흡 · 라인","들어가는 것","산소 방법과 양, 수액 · 약물 종류와 속도, 라인 위치.")}
{item("🚽","먹고 · 나오고 · 피부","I/O","식이, I/O, 소변줄 · 배액관, 욕창 · 상처.")}
{item("🛏️","활동 · 안전","낙상 예방","보행 가능 여부, 침상 난간, 억제대, 체위 변경 시간.")}
<div class="note">위에서 아래로 내려가면 <b>순서를 외울 필요가 없어요.</b></div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "남은 일", "What's left to do")}
{item("⏰","시간이 정해진 일","놓치기 쉬움","다음 투약 시간, 검사 · 시술 예약, 금식 시작 시간.")}
{item("📋","아직 안 한 처방","결과 대기","받았지만 아직 못 한 처방, 기다리고 있는 검사 결과.")}
{item("👨‍👩‍👧","보호자와 약속","전달할 것","안내하기로 한 것, 주치의 면담 예정 시간.")}
{item("🔍","침상에서 같이 보기","Bedside","수액 속도, 펌프, 라인 위치는 환자 옆에서 함께 확인해요.")}
<div class="note warn"><b>남은 일은 따로 적어</b> 인계 마지막에 한 번 더 말해요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "이렇게 말해요", "Sample handover")}
<div class="chat tight">
{bub("① 환자 소개", "5호실 김OO 님, 68세 남자, 폐렴으로 11월 3일 입원하셨어요.", me=True)}
{bub("② 주의할 것", "페니실린 알레르기 있고, 낙상 고위험이에요.", me=True)}
{bub("③ 머리부터 발끝까지", "의식 명료, 열은 38.5에서 37.2로 내렸어요. 비강 캐뉼라 2 L, 수액 80 mL/hr예요.", me=True)}
{bub("④ 남은 일", "10시 항생제, 오후에 흉부 X-ray 예정이에요.", me=True)}
</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>인계 순서 틀</h3>
<p>✅ 환자 소개: 누구, 왜 입원, 언제<br>✅ 주의할 것: 알레르기 · 격리 · 고위험<br>✅ 머리부터 발끝까지: 의식 → 호흡 · 라인 → I/O · 피부 → 안전<br>✅ 남은 일: 시간 · 처방 · 보호자<br>✅ 침상에서 같이 보고, 남은 일 한 번 더</p>
</div>
<div class="note">선생님 병동만의 <b>인계 꿀팁</b>은 뭐예요? 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>첫 독립 근무 전날 체크리스트</b></div>
<div class="cta"><span class="l">🔖 저장하고 인계 전에 보기</span><span>➕ 팔로우</span></div>
{ft(6)}</div>"""


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    open(os.path.join(HERE, "_profile.html"), "w", encoding="utf-8").write("<!doctype html><html><body></body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)
    os.remove(os.path.join(OUT, "profile.png"))

main()
