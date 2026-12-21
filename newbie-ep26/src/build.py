"""널스웨이 신규쌤 노트 #26 '검사 전 금식 안내'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #26"
# 프리셉터 캐릭터(사용자 요청 2026-12-21): 홀수 편 고양이, 짝수 편 부엉이. 그림은 ../../assets/preceptor/
PRE = "owl"
PRE_NAME = {"cat": "고양이 선생님", "owl": "부엉이 선생님"}[PRE]
PRE_IMG = os.path.relpath(os.path.join(HERE, "..", "..", "assets", "preceptor", PRE + ".png"), HERE)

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
.card{{position:relative}}
.pre-cv{{position:absolute;right:64px;top:150px;width:330px;filter:drop-shadow(0 14px 22px rgba(42,110,170,.18))}}
.cv .lead,.cv .kick,.cv h1{{max-width:600px}}
.pre-say{{display:flex;gap:22px;align-items:center;background:#fff;border-radius:32px;padding:20px 30px;margin-top:26px;box-shadow:0 8px 26px rgba(42,110,170,.10)}}
.pre-say .face{{flex:0 0 120px;height:120px;border-radius:50%;background:#E6F4FD;overflow:hidden;display:flex;align-items:flex-start;justify-content:center}}
.pre-say .face img{{width:150%;margin-top:4px}}
.pre-say small{{display:block;font-size:24px;font-weight:900;color:var(--teal);margin-bottom:4px}}
.pre-say p{{margin:0;font-size:29px;line-height:1.45;color:var(--ink)}}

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
.memo.cmp .k{{flex-basis:250px;white-space:nowrap}}
.memo.cmp .v{{flex:0 0 150px;font-weight:700}}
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


def pre_cv():
    return f'<img class="pre-cv" src="{PRE_IMG}" alt="">'


def pre_say(text):
    return (f'<div class="pre-say"><div class="face"><img src="{PRE_IMG}" alt=""></div>'
            f'<div><small>{PRE_NAME} 한마디</small><p>{text}</p></div></div>')


def sec(no, ko, en):
    return f'<div class="sec"><span class="no">{no}</span><div><h1>{ko}</h1><div class="en2">{en}</div></div></div>'


def bub(who, text, me=False):
    return f'<div class="bub{" me" if me else ""}"><small>{who}</small>{text}</div>'


PAGES = {}

PAGES["01"] = f"""<div class="card cv">{hd(1)}
{pre_cv()}
<div class="kick">"물도 안 돼요?" 라는 질문에</div>
<h1><b>검사 전</b><br>금식 안내</h1>
<p class="lead">언제부터 · 무엇까지 · 약은?<br>세 가지만 정확히 말해요.</p>
<div class="chat">
{bub("환자분", "내일 검사라던데, 물은 마셔도 돼요?")}
{bub("나", "음… 확인하고 알려 드릴게요 😥", me=True)}
{bub(PRE_NAME, "괜찮아요, 같이 정리해 봐요 😊")}
</div>
<div class="cta" style="margin-top:40px"><span class="l">⏰ 언제부터</span><span class="l">🚫 무엇까지</span><span class="l">💊 약은?</span></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "안내 전에 확인할 것", "Before you explain")}
{item("📋","처방","검사 이름 · 시간","어떤 검사인지, 몇 시인지 먼저 확인해요.")}
{item("🍽️","금식 범위","음식만? 물까지?","검사마다 달라요. 처방과 병원 기준을 확인해요.")}
{item("💊","먹던 약","끊을 약 · 먹을 약","당뇨약 · 항응고제는 특히 꼭 확인해요.")}
{item("💧","수액","금식 중 처방","오래 굶는 환자는 수액 처방이 있는지 봐요.")}
<div class="note">모르면 <b>추측해서 말하지 말고</b> 확인한 뒤 알려 드려요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "이렇게 말해요", "How to explain")}
<div class="memo ph">
<div class="row"><span class="k">언제부터</span><span>"오늘 <b>밤 12시</b>부터 드시면 안 돼요"</span></div>
<div class="row"><span class="k">무엇까지</span><span>"밥 · 간식 · 껌 · 사탕 모두요"</span></div>
<div class="row"><span class="k">물</span><span>"물은 OO시까지만 괜찮아요"</span></div>
<div class="row"><span class="k">약</span><span>"아침 약은 OO만 물 조금이랑 드세요"</span></div>
<div class="row"><span class="k">언제까지</span><span>"검사 끝나고 말씀드리면 드셔도 돼요"</span></div>
</div>
<div class="memo" style="font-size:28px;padding:24px 34px"><b style="color:var(--teal)">한 번 더 확인</b><br>"제가 말씀드린 거 한 번 말해 주시겠어요?"<br>→ 이해했는지 직접 들어 봐요.</div>
<div class="note" style="margin-top:22px">보호자에게도 같이 알려요. <b>간식 몰래 드리는 일</b>이 많아요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "눈에 보이게 표시", "Make it visible")}
{item("🪧","금식 표시","침대 · 문 앞","병원 방식대로 금식 표지판을 걸어요.")}
{item("🍱","식사 보류","식이 확인","식사가 올라오지 않게 처방 · 식이 변경을 확인해요.")}
{item("💻","EMR · 인계","기록 남기기","금식 시작 시간과 안내한 내용을 남기고 인계해요.")}
{item("🔁","다음 근무 확인","라운딩 때","\"혹시 드신 거 있으세요?\" 다시 물어봐요.")}
<div class="note">드셨다면 숨기지 말고 <b>바로 보고</b>해요. 검사가 미뤄질 수 있어요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "금식 중 살펴볼 것", "While fasting")}
<div class="memo">
<div class="row"><span class="k red">당뇨</span><span>저혈당 증상 · 혈당 확인, 인슐린 처방</span></div>
<div class="row"><span class="k red">어르신</span><span>어지러움 · 탈수 · 낙상 주의</span></div>
<div class="row"><span class="k">입마름</span><span>입 헹구기 가능한지 확인</span></div>
<div class="row"><span class="k">지연</span><span>검사가 늦어지면 금식 연장 여부 문의</span></div>
<div class="row"><span class="k">끝나면</span><span>식사 시작 시점 처방 확인 · 안내</span></div>
</div>
<div class="note">금식이 길어지면 <b>담당의에게 먼저</b> 물어봐요.</div>
<div class="note warn" style="margin-top:20px">금식 시간과 약 복용은 검사마다 달라요. <b>처방과 병원 프로토콜</b>을 따라요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>검사 전 금식 안내</h3>
<p>✅ 처방: 검사 이름 · 시간 · 금식 범위<br>✅ 먹던 약 · 수액 처방 확인<br>✅ 언제부터 · 무엇까지 · 약 · 언제까지<br>✅ 환자에게 다시 말해 보게 하기<br>✅ 표지판 · 식사 보류 · 기록 · 인계<br>✅ 당뇨 · 어르신은 더 자주 살피기</p>
</div>
{pre_say("모르는 건 \"확인하고 알려 드릴게요\"가 정답이에요. 추측해서 말하는 게 제일 위험해요.")}
<div class="note">선생님만의 <b>금식 안내 멘트</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>억제대 쓸 때 확인할 것</b></div>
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
