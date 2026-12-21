"""널스웨이 신규쌤 노트 #19 '퇴원 교육 이렇게 해요'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #19"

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
<div class="kick">설명은 길게 했는데 다시 물어본다면</div>
<h1><b>퇴원 교육</b><br>이렇게 해요</h1>
<p class="lead">무엇을 · 쉽게 · 확인하며.<br>집에서도 기억나는 교육이 목표예요.</p>
<div class="chat">
{bub("보호자", "그래서 약은 언제 먹으라고요?")}
{bub("나", "아까 말씀드렸는데… 😥", me=True)}
</div>
<div class="cta" style="margin-top:40px"><span class="l">💊 약</span><span class="l">🚨 증상</span><span class="l">🗓️ 외래</span></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "꼭 알려줄 것", "What to teach")}
{item("💊","퇴원 약","이름 · 시간 · 용량","언제, 얼마나, 무엇과 같이 먹는지와 흔한 부작용을 알려요.")}
{item("🩹","상처 · 관 관리","드레싱 · 샤워","드레싱 방법, 샤워해도 되는 날, 관이 있다면 관리법까지.")}
{item("🍚","활동 · 식사","언제부터","운동 · 운전 · 식사 제한이 있는지, 언제 풀리는지 알려요.")}
{item("🗓️","외래 · 검사","날짜 · 장소","다음 외래 날짜와 그 전에 할 검사를 함께 확인해요.")}
<div class="note">한꺼번에 말하지 말고 <b>가장 중요한 것부터</b> 알려요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "바로 연락할 증상", "When to call or come back")}
{item("🌡️","열","담당의가 정한 기준","열이 나면 기준 온도와 연락할 곳을 알려 줘요.")}
{item("🩸","상처 변화","붓기 · 고름 · 출혈","상처가 붓거나 빨개지거나 고름 · 피가 나면 연락해요.")}
{item("🫁","숨 · 가슴","숨참 · 가슴 통증","숨이 차거나 가슴이 아프면 바로 응급실로 와요.")}
{item("📞","연락처","병동 · 외래 · 응급실","어디로 전화할지 번호를 종이에 적어 드려요.")}
<div class="note">증상별 기준은 <b>담당의 안내</b>대로 알려 줘요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "잘 전달하는 법", "Teach so they remember")}
<div class="memo">
<div class="row"><span class="k red">✕</span><span>퇴원 당일에 한 번에 몰아서</span></div>
<div class="row"><span class="k">○</span><span>퇴원 며칠 전부터 나눠서</span></div>
<div class="row"><span class="k red">✕</span><span>어려운 의학 용어</span></div>
<div class="row"><span class="k">○</span><span>환자가 쓰는 쉬운 말로</span></div>
<div class="row"><span class="k red">✕</span><span>"이해되셨죠?"로 끝내기</span></div>
<div class="row"><span class="k">○</span><span>"집에서 어떻게 하실지 말씀해 주세요"</span></div>
<div class="row"><span class="k red">✕</span><span>말로만 설명하기</span></div>
<div class="row"><span class="k">○</span><span>교육지 · 약 봉투에 표시해 드리기</span></div>
</div>
<div class="note" style="margin-top:24px">환자가 <b>직접 다시 말해 보면</b> 빠진 부분이 보여요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "퇴원 당일 순서", "Discharge day")}
<div class="memo">
<div class="row"><span class="k">1</span><span>퇴원 처방 · 퇴원 약 확인</span></div>
<div class="row"><span class="k">2</span><span>정맥 라인 등 제거 (처방대로)</span></div>
<div class="row"><span class="k">3</span><span>교육지 드리고 다시 말해 보게 하기</span></div>
<div class="row"><span class="k">4</span><span>외래 예약 · 서류 · 연락처 안내</span></div>
<div class="row"><span class="k">5</span><span>소지품 · 귀중품 챙겼는지 확인</span></div>
<div class="row"><span class="k">6</span><span>교육 내용 · 이해 정도 기록</span></div>
</div>
<div class="note">보호자가 있다면 <b>같이</b> 들어야 집에서 도와줄 수 있어요.</div>
<div class="note warn" style="margin-top:20px">퇴원 약과 교육 내용은 <b>처방과 병원 프로토콜</b>을 따라요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>퇴원 교육 이렇게 해요</h3>
<p>✅ 약 · 상처 · 활동 · 식사 · 외래<br>✅ 바로 연락할 증상과 연락처<br>✅ 며칠 전부터 나눠서, 쉬운 말로<br>✅ 환자가 직접 다시 말해 보게 하기<br>✅ 교육지 · 약 봉투에 표시해 드리기<br>✅ 보호자도 같이, 교육 내용 기록</p>
</div>
<div class="note">선생님만의 <b>퇴원 교육 꿀팁</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>수혈 전후 확인할 것</b></div>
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
