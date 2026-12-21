"""널스웨이 신규쌤 노트 #17 '처방 받을 때 되묻는 법'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #17"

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
<div class="kick">전화로 처방 받고 나서 헷갈린 적 있다면</div>
<h1><b>처방 받을 때</b><br>되묻는 법</h1>
<p class="lead">적고 · 되읽고 · 확인 받기.<br>되묻는 건 실례가 아니라 안전이에요.</p>
<div class="chat">
{bub("의사", "푸로세미드 20 IV로 주세요.")}
{bub("나", "네…! (20이 mg 맞나?) 😥", me=True)}
</div>
<div class="cta" style="margin-top:40px"><span class="l">✍️ 적기</span><span class="l">🔁 되읽기</span><span class="l">✅ 확인</span></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "구두 처방 기본", "Verbal order basics")}
{item("🚨","허용된 상황만","응급 · 시술 중","병원이 정한 상황에서만 받고, 평소엔 전산 처방을 요청해요.")}
{item("✍️","들으면서 바로 적기","기억 금지","펜과 메모지를 먼저 들고, 들은 그대로 적어요.")}
{item("🔁","되읽기","read-back","적은 내용을 처음부터 끝까지 소리 내어 다시 읽어요.")}
{item("👂","같이 듣기","가능하면","다른 간호사가 같이 들으면 실수를 한 번 더 막아요.")}
<div class="note">"네, 알겠습니다"로 끝내지 말고 <b>꼭 되읽고 확인</b>받아요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "꼭 확인할 것", "Check every order")}
{item("🪪","환자","이름 · 등록번호","병실 번호만 말고 이름과 등록번호로 확인해요.")}
{item("💊","약 이름","비슷한 이름 주의","헷갈리면 철자나 성분명을 다시 물어요.")}
{item("🔢","용량 · 단위","mg ↔ mcg","숫자는 하나씩, 단위는 꼭 같이 말해요.")}
{item("💉","경로 · 속도 · 시간","IV · PO · 지금?","어디로, 얼마나 빨리, 언제 줄지까지 확인해요.")}
<div class="note">하나라도 빠졌으면 <b>투약 전에 다시</b> 물어봐요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "되묻는 문장 모음", "Phrases to use")}
<div class="memo ph">
<div class="row"><span class="k">되읽기</span><span>"305호 김OO님, 푸로세미드 20 mg 정맥 주사, 지금 바로 맞습니까?"</span></div>
<div class="row"><span class="k">숫자</span><span>"일 점 오(1.5) 밀리그램 맞나요?"</span></div>
<div class="row"><span class="k">비슷한 약</span><span>"하이드랄라진 맞나요? 하이드록시진 아니고요?"</span></div>
<div class="row"><span class="k">모호할 때</span><span>"필요 시라고 하셨는데, 기준을 알려 주시겠어요?"</span></div>
<div class="row"><span class="k red">걸릴 때</span><span>"이 환자 해당 약 알레르기가 있는데, 그대로 진행할까요?"</span></div>
</div>
<div class="note" style="margin-top:24px">바쁜 목소리여도 괜찮아요. <b>확인은 간호사의 일</b>이에요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "받은 뒤 할 일", "After the call")}
<div class="memo">
<div class="row"><span class="k">1</span><span>되읽고 <b>"맞습니다"</b> 확인 받기</span></div>
<div class="row"><span class="k">2</span><span>전산 처방 입력 요청하기</span></div>
<div class="row"><span class="k">3</span><span>투약 전 처방과 다시 대조하기</span></div>
<div class="row"><span class="k">4</span><span>받은 시각 · 처방의 · 되읽기 기록</span></div>
<div class="row"><span class="k">5</span><span>의문이 남으면 투약 전에 다시 확인</span></div>
</div>
<div class="note">고위험 약은 구두 처방을 <b>제한하는 병원</b>이 많아요.</div>
<div class="note warn" style="margin-top:20px">구두 처방 가능 범위와 서명 시간은 <b>병원 프로토콜</b>을 따라요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>처방 받을 때 되묻는 법</h3>
<p>✅ 구두 처방은 병원이 허용한 상황에서만<br>✅ 들으면서 바로 적고 소리 내어 되읽기<br>✅ 환자 · 약 이름 · 용량+단위 · 경로 · 속도<br>✅ 비슷한 약 이름, 숫자는 하나씩 확인<br>✅ 전산 처방 입력 요청 · 기록<br>✅ 의문이 남으면 투약 전에 다시 묻기</p>
</div>
<div class="note">선생님이 쓰는 <b>되묻기 문장</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>입원 환자 받는 순서</b></div>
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
