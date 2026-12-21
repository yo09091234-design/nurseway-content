"""널스웨이 신규쌤 노트 #1 '선배에게 칭찬받는 신규간호사의 9가지 습관'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #1"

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
<div class="kick">선배한테 "오, 잘하네?" 듣는 신규의 비밀</div>
<h1>신규간호사가<br><b>칭찬받는</b> 습관 9</h1>
<p class="lead">보고할 때 · 물어볼 때 · 근무 끝날 때<br>딱 세 순간만 바꿔 보세요.</p>
<div class="chat">
{bub("신규 🙋", "선생님, 5번 환자 BP 85/50이에요.<br>1시간 전엔 110/70이었어요.", me=True)}
{bub("선배 👩‍⚕️", "오, 보고 깔끔하다 👍<br>바로 노티하자.")}
</div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "보고할 때", "When you report")}
{item("📊","숫자로 말하기","변화까지","'혈압이 낮아요' 대신 '85/50, 1시간 전엔 110/70'처럼 지금 값과 전 값을 같이 말해요.")}
{item("🗂️","노티 전 준비","한 번에","최근 V/S, I/O, 투약, 검사 결과를 펼쳐 놓고 전화하면 다시 찾느라 멈추지 않아요.")}
{item("💬","내 생각 붙이기","끝맺음","'수액 속도 올려도 될지 여쭤봐도 될까요?'처럼 무엇이 필요한지까지 말해요.")}
<div class="note"><b>SBAR 순서</b>로 말하면 짧아져요. 상황 → 배경 → 평가 → 요청.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "물어볼 때", "When you ask")}
{item("✋","하기 전에 묻기","하고 나서 말고","애매하면 '확인하고 할게요' 한 마디. 이 말이 실수를 막아요.")}
{item("📝","받아 적기","같은 질문은 한 번","들은 건 메모장에 적고, 다음엔 '이렇게 하면 될까요?'로 확인만 받아요.")}
{item("⏰","타이밍 보기","모아서 묻기","급하지 않은 질문은 모아 두었다가 선배가 한숨 돌릴 때 여쭤봐요.")}
<div class="note warn"><b>환자 안전에 관한 건</b> 선배가 바빠 보여도 바로 물어요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "근무 끝날 때", "Before you hand off")}
{item("🧹","자리 정리","다음 근무자 생각","라인 정리, 수액 남은 양 확인, 쓴 물품 채워 두기까지.")}
{item("📋","같은 순서로 인계","나만의 틀","매번 같은 순서로 인계하면 빠뜨리는 게 줄어요.")}
{item("🙋","실수는 바로 말하기","숨기지 않기","빨리 말할수록 환자도, 나도 지킬 수 있어요.")}
<div class="note">근무가 끝난 자리를 보면 <b>그날 일한 사람</b>이 보여요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "이런 말 듣게 돼요", "What seniors actually say")}
<div class="chat tight">
{bub("보고하고 나서", "보고 깔끔하다. 다음에도 이렇게만 해 줘.")}
{bub("어제 알려 준 걸 해냈을 때", "어제 말한 거 바로 하네? 👏")}
{bub("하기 전에 물어봤을 때", "물어보고 해 줘서 고마워. 그게 맞아.")}
{bub("인계 받는 선배", "자리 정리 잘 돼 있어서 인계 편했어.")}
</div>
<div class="note">칭찬은 '잘한다'보다 <b>'믿고 맡길 수 있다'</b>는 뜻이에요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>01 보고할 때</h3><p>✅ 숫자로, 변화까지 ✅ 자료 펼쳐 놓고 ✅ 필요한 것까지</p>
<h3>02 물어볼 때</h3><p>✅ 하기 전에 ✅ 적어 두고 한 번만 ✅ 급하지 않은 건 모아서</p>
<h3>03 근무 끝날 때</h3><p>✅ 자리 정리 ✅ 같은 순서로 인계 ✅ 실수는 바로 말하기</p>
</div>
<div class="note">선생님이 들었던 <b>가장 기억나는 칭찬</b>을 댓글로 남겨 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>신규가 자주 혼나는 순간 5가지</b>, 미리 알면 피할 수 있어요.</div>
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
