"""널스웨이 신규쌤 노트 #2 '신규가 자주 혼나는 순간 5가지'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #2"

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
<div class="kick">미리 알면 피할 수 있어요</div>
<h1>신규가 자주<br><b>혼나는</b> 순간 5</h1>
<p class="lead">혼나는 이유를 알면<br>무엇을 바꿔야 할지 보여요.</p>
<div class="chat">
{bub("선배 👩‍⚕️", "이거 왜 지금 말해?<br>아까 봤다며.")}
{bub("신규 😥", "죄송합니다…<br>하던 거 먼저 끝내려고요.", me=True)}
</div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "혼나는 순간 ①②③", "When it goes wrong")}
{item("📉","보고가 늦을 때","왜 지금 말해?","이상한 값을 보고도 하던 일부터 끝낼 때. 👉 보이면 바로, 애매해도 먼저 말해요.")}
{item("🤫","모르는데 그냥 할 때","물어보지 그랬어","처음 하는 처치를 짐작으로 할 때. 👉 '처음이라 같이 봐 주실 수 있을까요?'")}
{item("📝","기록을 미룰 때","한 건 적어야지","투약·처치는 했는데 기록은 나중에 할 때. 👉 하고 나서 바로, 바쁘면 시간만이라도 메모.")}
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "혼나는 순간 ④⑤", "When it goes wrong")}
{item("🔁","인계에서 빠뜨릴 때","그건 안 했어?","남은 일, 새 처방을 인계에서 빼먹을 때. 👉 인계 전에 '남은 일'만 따로 적어 둬요.")}
{item("😶","실수를 숨길 때","가장 크게 혼나요","작은 실수라도 말하지 않고 넘어갈 때. 👉 바로 말하면 해결, 숨기면 사고가 돼요.")}
<div class="chat tight">
{bub("실수를 말할 땐 이렇게 🙋", "선생님, 2시 항생제를 30분 늦게 들어갔어요.<br>지금 어떻게 하면 될까요?", me=True)}
</div>
<div class="note warn"><b>혼나는 이유</b>는 대부분 내가 아니라 <b>환자 안전</b> 때문이에요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "혼났을 때는", "After you get scolded")}
{item("🙇","변명보다 확인","짧게","'네, 다음엔 바로 보고할게요.' 이유 설명은 상황이 끝난 뒤에 해요.")}
{item("📒","그날 바로 적기","다시 안 하게","무엇이 문제였고 다음엔 어떻게 할지 메모장에 한 줄로.")}
{item("🌙","퇴근 후엔 내려놓기","나를 지키기","혼난 건 그날의 행동이지 내가 아니에요. 같은 실수만 안 하면 돼요.")}
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "선배 속마음", "What seniors really mean")}
<div class="chat tight">
{bub("보고가 늦었을 때", "늦으면 환자가 위험해서 그래.")}
{bub("모르고 혼자 했을 때", "모르는 건 괜찮아. 혼자 하는 게 무서운 거야.")}
{bub("같은 걸 또 물어볼 때", "적어 두고 다음엔 확인만 받자.")}
{bub("실수를 말했을 때", "말해 줘서 고마워. 같이 해결하자.")}
</div>
<div class="note">혼내는 말 뒤에는 대부분 <b>'환자'</b>가 있어요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>이렇게 바꿔요</h3>
<p>✅ 이상한 값은 보이면 바로 보고<br>✅ 처음 하는 건 같이 봐 달라고 하기<br>✅ 하고 나서 바로 기록<br>✅ 인계 전 '남은 일' 따로 적기<br>✅ 실수는 바로 말하기</p>
</div>
<div class="note">선생님은 <b>언제 가장 많이 혼났나요?</b> 댓글로 나눠 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>첫 노티 전화, 이렇게 말해요</b> (그대로 읽는 대본)</div>
<div class="cta"><span class="l">🔖 저장하고 출근 전에 보기</span><span>➕ 팔로우</span></div>
{ft(6)}</div>"""


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    open(os.path.join(HERE, "_profile.html"), "w", encoding="utf-8").write("<!doctype html><html><body></body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)
    os.remove(os.path.join(OUT, "profile.png"))

main()
