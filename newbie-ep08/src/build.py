"""널스웨이 신규쌤 노트 #8 '보호자 응대, 이렇게 말해요'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #8"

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
<div class="kick">보호자 질문에 말문이 막힌다면</div>
<h1>보호자 응대,<br><b>이렇게</b> 말해요</h1>
<p class="lead">문장 몇 개만 준비해 두면<br>당황하지 않고 답할 수 있어요.</p>
<div class="chat">
{bub("보호자", "검사 결과 나왔어요?<br>왜 아무도 말을 안 해 줘요?")}
{bub("나", "아… 그게… 😥", me=True)}
</div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "첫 만남", "First impression")}
{item("🪪","내 소개부터","이름과 역할","'오늘 낮 근무 담당 간호사 OOO입니다.'")}
{item("👂","끝까지 듣기","말 끊지 않기","눈을 맞추고, 질문이 끝날 때까지 기다려요.")}
{item("💬","먼저 공감","한 문장","'많이 걱정되셨죠.' 한 마디로 분위기가 달라져요.")}
{item("🔒","누구인지 확인","개인정보","환자 정보는 확인된 보호자에게만, 병원 규정 범위 안에서 알려요.")}
<div class="note">처음 30초에 <b>믿을 수 있는 사람</b>이라는 느낌을 줘요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "곤란한 질문", "Tricky questions")}
<div class="chat tight">
{bub("보호자", "검사 결과는 어때요? 괜찮은 거죠?")}
{bub("나", "결과 설명은 주치의 선생님이 해 주실 거예요. 면담 시간 바로 알아봐 드릴게요.", me=True)}
{bub("보호자", "이 약은 왜 바뀐 거예요?")}
{bub("나", "정확히 확인하고 다시 말씀드릴게요. 몇 시쯤 괜찮으세요?", me=True)}
</div>
<div class="note warn" style="margin-top:28px">진단 · 치료 설명은 <b>주치의</b>가 해요. 간호사는 <b>병원 규정</b> 안에서 안내해요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "화가 난 보호자", "Upset family")}
{item("🤐","말 끊지 않기","먼저 다 듣기","변명보다 듣는 게 먼저예요. 중간에 고치려 하지 않아요.")}
{item("🫶","감정 받아 주기","사과는 짧게","'오래 기다리시게 해서 죄송해요.' 감정에 먼저 답해요.")}
{item("📌","사실만 짧게","약속은 지킬 것만","'30분 안에 다시 와서 알려 드릴게요.' 지킬 수 있는 것만 말해요.")}
{item("📣","혼자 감당하지 않기","바로 알리기","선배 · 책임간호사에게 알리고, 폭언 · 위협은 병원 절차를 따라요.")}
<div class="note">화난 건 <b>내가 아니라 상황</b> 때문이에요. 마음에 담아 두지 않기 💙</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "이렇게 바꿔 말해요", "Say this instead")}
<div class="memo">
<div class="row"><span class="k red">✕</span><span>"그건 잘 모르겠어요."</span></div>
<div class="row"><span class="k">○</span><span>"확인하고 바로 알려 드릴게요."</span></div>
<div class="row"><span class="k red">✕</span><span>"그건 제 담당이 아니에요."</span></div>
<div class="row"><span class="k">○</span><span>"담당 선생님께 바로 전달할게요."</span></div>
<div class="row"><span class="k red">✕</span><span>"괜찮을 거예요."</span></div>
<div class="row"><span class="k">○</span><span>"계속 지켜보고, 변화가 있으면 바로 알려 드릴게요."</span></div>
<div class="row"><span class="k red">✕</span><span>"아까 말씀드렸잖아요."</span></div>
<div class="row"><span class="k">○</span><span>"다시 한 번 천천히 설명드릴게요."</span></div>
</div>
<div class="note" style="margin-top:24px">모를 땐 <b>언제 알려 줄지</b>까지 말하면 보호자가 덜 불안해요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>보호자 응대 순서</h3>
<p>✅ 내 소개 → 끝까지 듣기 → 먼저 공감<br>✅ 환자 정보는 확인된 보호자에게만<br>✅ 설명이 어려운 건 "확인하고 알려 드릴게요"<br>✅ 진단 · 치료 설명은 주치의에게 연결<br>✅ 화난 보호자: 듣기 → 감정 → 사실 → 혼자 감당 안 하기</p>
</div>
<div class="note">선생님만의 <b>보호자 응대 문장</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>근무 시간표 짜는 법</b></div>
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
