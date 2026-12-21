"""널스웨이 신규쌤 노트 #14 '낙상 예방, 라운딩 때 보는 것'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #14"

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
<div class="kick">라운딩 때 어디를 봐야 할지 모르겠다면</div>
<h1><b>낙상 예방</b><br>라운딩 체크</h1>
<p class="lead">침대 · 환자 · 환경 세 군데만 보면<br>놓치는 게 확 줄어요.</p>
<div class="chat">
{bub("선배", "그 환자 낙상 위험 확인했어?")}
{bub("나", "점수만 적고<br>침대는 못 봤어요… 😥", me=True)}
</div>
<div class="cta" style="margin-top:40px"><span class="l">🛏️ 침대</span><span class="l">🩺 환자</span><span class="l">💡 환경</span></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "침대 주변 보기", "Bed check")}
{item("🛏️","침대 높이","가장 낮게","침대는 가장 낮게, 바퀴는 잠겨 있는지 확인해요.")}
{item("🚧","사이드레일","병원 기준대로","환자 상태와 병원 기준에 맞게 올려져 있는지 봐요.")}
{item("🔔","콜벨","손 닿는 곳","콜벨이 환자 손 닿는 곳에 있는지, 쓰는 법을 아는지 확인해요.")}
{item("👓","자주 쓰는 물건","손 닿는 곳","안경 · 물컵 · 휴대폰을 집으려다 넘어지는 경우가 많아요.")}
<div class="note">라운딩 때마다 <b>낮게 · 잠금 · 콜벨</b> 세 가지만 먼저 봐요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "환자 상태 보기", "Patient check")}
{item("📋","낙상 위험 점수","병원 사정 도구","병원에서 쓰는 도구로 사정하고, 상태가 바뀌면 다시 사정해요.")}
{item("💊","투약 후","수면제 · 진정제 · 이뇨제","이런 약을 쓴 뒤엔 어지럽거나 급하게 일어날 수 있어요.")}
{item("💫","어지러움","처음 일어날 때","누웠다 → 앉았다 → 섰다, 천천히 일어나도록 알려 줘요.")}
{item("🌙","화장실 자주 감","밤에 특히","배뇨 시간에 맞춰 먼저 들러 보고 도움을 드려요.")}
<div class="note">고위험 환자는 <b>표식 · 인계</b>로 모두가 알게 해요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "환경 보기", "Room check")}
<div class="memo">
<div class="row"><span class="k red">✕</span><span>젖은 바닥 그대로 두기</span></div>
<div class="row"><span class="k">○</span><span>바로 닦고, 마를 때까지 주의 표지</span></div>
<div class="row"><span class="k red">✕</span><span>미끄러운 슬리퍼 · 맨발</span></div>
<div class="row"><span class="k">○</span><span>미끄럼 방지 신발 신기</span></div>
<div class="row"><span class="k red">✕</span><span>밤에 불을 다 꺼 두기</span></div>
<div class="row"><span class="k">○</span><span>야간등 켜 두기</span></div>
<div class="row"><span class="k red">✕</span><span>수액줄 · 전선이 바닥에 늘어짐</span></div>
<div class="row"><span class="k">○</span><span>줄 정리, 지나가는 길 비우기</span></div>
</div>
<div class="note" style="margin-top:24px">보호자에게도 <b>혼자 일으키지 말고 콜벨</b>을 부탁해요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "넘어졌다면", "If a fall happens")}
<div class="memo">
<div class="row"><span class="k">1</span><span><b>바로 일으키지 않기</b>, 옆에 있기</span></div>
<div class="row"><span class="k">2</span><span>의식 · 통증 · 출혈 · 다친 곳 확인</span></div>
<div class="row"><span class="k">3</span><span>활력징후 재고 도움 요청</span></div>
<div class="row"><span class="k">4</span><span>담당 의사에게 보고</span></div>
<div class="row"><span class="k">5</span><span>간호기록 · 사고 보고서 작성</span></div>
<div class="row"><span class="k">6</span><span>이후 상태 관찰, 예방 계획 다시 세우기</span></div>
</div>
<div class="note">머리를 부딪쳤거나 <b>항응고제</b>를 쓰는 환자는 더 주의해서 봐요.</div>
<div class="note warn" style="margin-top:20px">구체적인 조치는 <b>처방과 병원 프로토콜</b>을 따라요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your rounds")}
<div class="check">
<h3>낙상 예방 라운딩 체크</h3>
<p>✅ 침대: 가장 낮게 · 바퀴 잠금 · 사이드레일<br>✅ 콜벨 · 자주 쓰는 물건은 손 닿는 곳<br>✅ 환자: 위험 점수 · 투약 후 · 어지러움 · 배뇨<br>✅ 환경: 마른 바닥 · 미끄럼 방지 신발 · 야간등<br>✅ 고위험 환자는 표식 · 인계로 모두 알게<br>✅ 넘어지면 바로 일으키지 말고 확인 → 보고 → 기록</p>
</div>
<div class="note">선생님 병동의 <b>낙상 예방 꿀팁</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>욕창 예방 체위 변경 루틴</b></div>
<div class="cta"><span class="l">🔖 저장하고 라운딩 전에 보기</span><span>➕ 팔로우</span></div>
{ft(6)}</div>"""


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    open(os.path.join(HERE, "_profile.html"), "w", encoding="utf-8").write("<!doctype html><html><body></body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)
    os.remove(os.path.join(OUT, "profile.png"))

main()
