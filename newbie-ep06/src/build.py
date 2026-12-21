"""널스웨이 신규쌤 노트 #6 '신규 메모장 정리법'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #6"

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
<div class="kick">적긴 했는데 어디 적었는지 모르겠다면</div>
<h1>신규<br><b>메모장</b> 정리법</h1>
<p class="lead">칸과 기호만 정해 두면<br>바쁠 때도 한눈에 보여요.</p>
<div class="chat">
{bub("선배", "아까 말한 거 적어 뒀어?")}
{bub("나", "적었는데…<br>어디였더라 😥", me=True)}
</div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "도구 고르기", "Pick your tools")}
{item("📒","손바닥 수첩","주머니에 쏙","근무복 주머니에 들어가는 크기. 한 근무에 한 쪽씩.")}
{item("📄","환자별 인계지","한 장에 모으기","담당 환자를 칸으로 나눈 종이 한 장. 병동 양식이 있으면 그걸 써요.")}
{item("🖍️","색깔 펜 3개","색으로 구분","검정은 기본, 빨강은 주의 · 보고, 파랑은 할 일.")}
{item("🟨","포스트잇","잠깐 메모","전화로 받은 내용은 포스트잇에 받고 바로 옮겨 적어요.")}
<div class="note">도구는 <b>매일 같은 걸</b> 써야 손이 먼저 찾아가요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "환자 한 칸 틀", "One box per patient")}
<div class="memo">
<div class="row"><span class="k">맨 윗줄</span><span>5호 K.○○ 68/M 폐렴 <span class="red">⚠ PCN 알레르기 · 낙상</span></span></div>
<div class="row"><span class="k">상태</span><span>V/S 10시 ___ 14시 ___ · O2 2 L</span></div>
<div class="row"><span class="k">할 일</span><span>□ 10시 항생제 &nbsp;□ 14시 혈당 &nbsp;□ 흉부 X-ray</span></div>
<div class="row"><span class="k">보고</span><span><span class="red">★</span> 13:20 SpO2 91% → 주치의 보고, O2 3 L 처방</span></div>
</div>
<div class="memo" style="margin-top:20px">
<div class="row"><span class="k">맨 윗줄</span><span>7호 L.○○ 75/F 뇌경색 <span class="red">⚠ 흡인 주의</span></span></div>
<div class="row"><span class="k">할 일</span><span>□ 12시 위관영양 &nbsp;□ 2시간마다 체위 변경</span></div>
</div>
<div class="note">칸 순서를 <b>인계 순서와 똑같이</b> 맞추면 인계 때 그대로 읽으면 돼요.</div>
<div class="note warn" style="margin-top:20px">처방 내용은 메모 말고 <b>EMR 처방과 병원 프로토콜</b>로 다시 확인해요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "시간 줄 만들기", "Timeline")}
{item("🕘","시간 칸 먼저","왼쪽에 세로로","08 · 10 · 12 · 14시처럼 시간을 먼저 쓰고 일을 넣어요.")}
{item("🔁","반복 일은 미리","근무 시작 때","V/S, 혈당, 체위 변경, I/O처럼 정해진 일은 처음에 다 채워요.")}
{item("➡️","못 한 일은 화살표","다음 칸으로","못 한 일은 지우지 말고 다음 시간으로 넘겨요.")}
{item("⭕","남은 일 동그라미","인계 전에","끝까지 못 한 일에 동그라미 치고 인계 때 꼭 말해요.")}
<div class="note">시간 줄 하나면 <b>지금 뭘 해야 하는지</b> 바로 보여요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "나만의 기호", "Symbols")}
<div class="memo">
<div class="row"><span class="k">□</span><span>해야 할 일</span></div>
<div class="row"><span class="k">☑</span><span>끝낸 일</span></div>
<div class="row"><span class="k">→</span><span>다음 시간으로 넘긴 일</span></div>
<div class="row"><span class="k red">★</span><span>보고가 필요한 것</span></div>
<div class="row"><span class="k red">⚠</span><span>알레르기 · 낙상 · 격리 같은 주의</span></div>
</div>
<div class="check"><h3>색깔 펜이랑 같이 쓰면</h3><p>🔴 빨강: ★ 보고 · ⚠ 주의 &nbsp;&nbsp;🔵 파랑: □ 할 일 &nbsp;&nbsp;⚫ 검정: 나머지</p></div>
<div class="note warn" style="margin-top:26px">환자 이름은 <b>이니셜</b>로 쓰고, 근무가 끝나면 <b>파쇄함</b>에 버려요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>신규 메모장 정리법</h3>
<p>✅ 도구: 수첩 · 인계지 · 색깔 펜 3개 · 포스트잇<br>✅ 환자 한 칸: 맨 윗줄 → 상태 → 할 일 → 보고<br>✅ 시간 줄: 반복 일은 미리, 못 한 일은 화살표<br>✅ 기호: □ ☑ → ★ ⚠<br>✅ 이름은 이니셜, 끝나면 파쇄</p>
</div>
<div class="note">선생님만의 <b>메모 꿀팁</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>투약 전 꼭 확인하는 습관</b></div>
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
