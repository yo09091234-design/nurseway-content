"""널스웨이 신규쌤 노트 #10 '실수했을 때 보고하는 법'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #10"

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
<div class="kick">실수했을 때, 숨기고 싶어진다면</div>
<h1>실수했을 때<br><b>보고하는 법</b></h1>
<p class="lead">빨리 말할수록<br>환자도, 나도 지킬 수 있어요.</p>
<div class="chat">
{bub("나", "선생님… 제가 약을<br>30분 늦게 드렸어요.", me=True)}
{bub("선배", "바로 말해 줘서 고마워.<br>환자부터 같이 보자.")}
</div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "알게 된 순간", "Right away")}
{item("🩺","환자 먼저","상태 확인","의식, 활력징후, 이상 반응이 있는지 바로 확인해요.")}
{item("📣","바로 알리기","혼자 두지 않기","선배 · 책임간호사에게 알리고, 병원 절차대로 주치의에게 보고해요.")}
{item("🧾","지시대로 조치","처방 따르기","받은 처방과 병원 프로토콜에 따라 조치하고 계속 관찰해요.")}
{item("✍️","사실대로 기록","있는 그대로","무슨 일이 언제 있었고, 무엇을 했는지 기록해요.")}
<div class="note">순서는 <b>환자 → 보고 → 조치 → 기록</b>이에요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "이렇게 말해요", "How to say it")}
<div class="chat tight">
{bub("① 무슨 일", "선생님, 제가 투약 실수를 해서 보고드려요.", me=True)}
{bub("② 언제 · 무엇을", "10시 항생제를 10시 30분에 늦게 드렸어요.", me=True)}
{bub("③ 지금 상태", "지금 활력징후는 안정적이고, 이상 반응은 없어요.", me=True)}
{bub("④ 도움 요청", "어떻게 조치하면 될지 알려 주세요.", me=True)}
</div>
<div class="check" style="padding:24px 36px;margin-top:28px"><h3>막아 낸 실수도 보고해요</h3><p>환자에게 가기 전에 발견한 '아차 사고'도 보고하면 다음 실수를 막을 수 있어요.</p></div>
<div class="note" style="margin-top:22px">변명보다 <b>사실과 환자 상태</b>를 먼저 말해요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "기록과 보고서", "Documentation")}
{item("📌","사실만 쓰기","추측 · 변명 빼기","'바빠서' 같은 이유 대신, 일어난 일과 시간만 적어요.")}
{item("🕒","시간 순서대로","흐름이 보이게","발견 → 환자 상태 → 보고 → 조치 → 결과 순으로 적어요.")}
{item("🛡️","환자안전 보고","병원 보고 시스템","처벌이 아니라 같은 일이 다시 없게 하려는 보고예요.")}
{item("🔍","원인 같이 찾기","다음 방법 정하기","선배와 무엇이 겹쳤는지 보고, 다음엔 어떻게 할지 정해요.")}
<div class="note">보고서는 <b>나를 지키는 기록</b>이기도 해요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "이것만은 하지 않기", "Never do this")}
<div class="memo">
<div class="row"><span class="k red">✕</span><span>아무도 모르게 넘어가기</span></div>
<div class="row"><span class="k">○</span><span>알게 된 순간 바로 알리기</span></div>
<div class="row"><span class="k red">✕</span><span>혼자 몰래 해결하려 하기</span></div>
<div class="row"><span class="k">○</span><span>선배와 함께 처방대로 조치하기</span></div>
<div class="row"><span class="k red">✕</span><span>기록을 지우거나 고치기</span></div>
<div class="row"><span class="k">○</span><span>병원 규정대로 사실을 추가로 기록하기</span></div>
<div class="row"><span class="k red">✕</span><span>자책만 하며 끙끙 앓기</span></div>
<div class="row"><span class="k">○</span><span>원인을 찾고 다음 방법 정하기</span></div>
</div>
<div class="note warn" style="margin-top:24px">모든 조치는 <b>처방과 병원 프로토콜</b>을 따라요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>실수했을 때 보고하는 법</h3>
<p>✅ 환자 먼저: 상태 확인<br>✅ 바로 알리기: 선배 · 책임간호사 · 주치의<br>✅ 말하는 순서: 무슨 일 → 언제 · 무엇 → 지금 상태 → 도움 요청<br>✅ 기록: 사실만, 시간 순서대로, 환자안전 보고<br>✅ 숨기지 않기, 지우지 않기, 혼자 하지 않기</p>
</div>
<div class="note">실수는 누구나 해요. <b>빨리 말한 용기</b>가 환자를 지켜요 💙</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>선배에게 질문할 때 쓰는 문장 모음</b></div>
<div class="cta"><span class="l">🔖 저장해 두고 꺼내 보기</span><span>➕ 팔로우</span></div>
{ft(6)}</div>"""


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    open(os.path.join(HERE, "_profile.html"), "w", encoding="utf-8").write("<!doctype html><html><body></body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)
    os.remove(os.path.join(OUT, "profile.png"))

main()
