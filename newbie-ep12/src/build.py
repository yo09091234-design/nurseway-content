"""널스웨이 신규쌤 노트 #12 'I/O 계산 실수 줄이기'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #12"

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
<div class="kick">I/O 합계가 매번 안 맞는다면</div>
<h1><b>I/O 계산</b><br>실수 줄이기</h1>
<p class="lead">무엇을 넣고 언제 재는지만 정하면<br>숫자가 맞기 시작해요.</p>
<div class="chat">
{bub("선배", "I/O 합계가 왜 이렇게 나왔어?")}
{bub("나", "아까 수액을<br>빠뜨렸나 봐요… 😥", me=True)}
</div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "Intake 넣는 것", "What goes in")}
{item("🥤","먹고 마신 것","병원 환산표","식사 · 물 · 음료. 컵 · 그릇 용량은 병동 환산표를 따라요.")}
{item("💧","수액","펌프 누적량","IV 수액은 펌프의 들어간 양을 보고 적어요.")}
{item("💊","약 희석액 · 플러시","빠뜨리기 쉬움","항생제 희석액, 라인 플러시는 병원 기준에 따라 포함해요.")}
{item("🍼","관 영양 · 혈액","따로 적기","위관 영양과 세척 물, 수혈한 혈액제제도 들어가요.")}
<div class="note">Intake에서 제일 많이 빠뜨리는 건 <b>약 희석액</b>이에요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "Output 넣는 것", "What comes out")}
{item("🚽","소변","비우기 전에 재기","소변줄 주머니 · 소변기 양을 버리기 전에 먼저 재요.")}
{item("🧪","배액","관마다 따로","배액관 · 흉관은 종류별로 따로 재고 따로 적어요.")}
{item("🤢","구토 · 설사","잴 수 없으면","가능하면 재고, 어렵다면 병원 기준대로 횟수 · 양상을 적어요.")}
{item("➕","그 밖의 것","놓치기 쉬움","위관 배액, 출혈량 등도 병원 기준에 따라 포함해요.")}
<div class="note">Output은 <b>버리기 전에 재기</b>가 전부예요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "실수 잦은 순간", "Common mistakes")}
<div class="memo">
<div class="row"><span class="k red">✕</span><span>수액 남은 양을 눈대중으로 보기</span></div>
<div class="row"><span class="k">○</span><span>펌프에 표시된 들어간 양 확인하기</span></div>
<div class="row"><span class="k red">✕</span><span>내 근무 시작 시각을 안 적기</span></div>
<div class="row"><span class="k">○</span><span>시작 때 수치를 적거나 병원 기준대로 초기화</span></div>
<div class="row"><span class="k red">✕</span><span>재기 전에 먼저 비우기</span></div>
<div class="row"><span class="k">○</span><span>비우기 전에 재고 바로 적기</span></div>
<div class="row"><span class="k red">✕</span><span>앞 근무조 양과 섞어서 계산</span></div>
<div class="row"><span class="k">○</span><span>근무조별 칸 나눠 적기</span></div>
</div>
<div class="note" style="margin-top:24px">잴 때마다 <b>바로 적기</b>. 기억으로 합치면 꼭 틀려요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "계산 예시", "Example (8 hours)")}
<div class="memo">
<div class="row"><span class="k">Intake</span><span>식사 · 물 600 + IV 수액 800 + 희석액 100</span></div>
<div class="row"><span class="k"></span><span><b>= 1,500 mL</b></span></div>
<div class="row"><span class="k">Output</span><span>소변 1,100 + 배액 150</span></div>
<div class="row"><span class="k"></span><span><b>= 1,250 mL</b></span></div>
<div class="row"><span class="k red">균형</span><span><b>1,500 − 1,250 = +250 mL</b></span></div>
</div>
<div class="note">합계를 내기 전에 <b>항목 수</b>부터 맞는지 세어 봐요.</div>
<div class="note warn" style="margin-top:20px">소변량이 갑자기 줄면 <b>처방과 병원 프로토콜</b>에 따라 바로 보고해요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>I/O 계산 실수 줄이기</h3>
<p>✅ Intake: 먹은 것 · 수액 · 희석액 · 관 영양 · 혈액<br>✅ Output: 소변 · 배액(관마다) · 구토 · 설사 · 기타<br>✅ 수액은 펌프 누적량, Output은 버리기 전에 재기<br>✅ 근무 시작 시각 · 근무조별 칸 나누기<br>✅ 이상하면 처방 · 병원 프로토콜에 따라 보고</p>
</div>
<div class="note">선생님 병동의 <b>I/O 꿀팁</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>오프날 회복 루틴</b></div>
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
