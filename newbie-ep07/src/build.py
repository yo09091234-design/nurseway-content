"""널스웨이 신규쌤 노트 #7 '투약 전 꼭 확인하는 습관'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #7"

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
<div class="kick">약 들고 병실 가기 전에</div>
<h1>투약 전 꼭<br>확인하는 <b>습관</b></h1>
<p class="lead">매번 같은 순서로 확인하면<br>바쁠 때도 빠뜨리지 않아요.</p>
<div class="chat">
{bub("선배", "환자 확인은 어떻게 했어?")}
{bub("나", "침상 이름표 봤어요…!<br>(이걸로는 부족했다 😥)", me=True)}
</div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "환자 확인", "Right patient")}
{item("🪪","두 가지 이상","이름 + 하나 더","이름과 생년월일(또는 등록번호)처럼 두 가지 이상으로 확인해요.")}
{item("🗣️","환자가 직접 말하게","묻는 방식","'김OO 님 맞으시죠?' 말고 '성함과 생년월일 말씀해 주세요.'")}
{item("📿","팔찌와 처방 대조","눈으로 한 번 더","환자 팔찌와 투약 처방의 정보를 나란히 놓고 맞춰 봐요.")}
{item("👥","같은 이름 주의","동명이인","같은 병동에 비슷한 이름이 있으면 표시해 두고 더 꼼꼼히.")}
<div class="note">침상 이름표나 병실 번호만으로는 <b>환자 확인이 아니에요.</b></div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "투약 5 Right", "+ 기록까지")}
<div class="memo">
<div class="row"><span class="k">환자</span><span>처방된 그 환자가 맞나요?</span></div>
<div class="row"><span class="k">약</span><span>약 이름 · 제형이 처방과 같나요? 비슷한 이름 주의</span></div>
<div class="row"><span class="k">용량</span><span>단위(mg · mcg · unit)까지 처방과 같나요?</span></div>
<div class="row"><span class="k">경로</span><span>PO · IV · SC · IM, 처방된 경로가 맞나요?</span></div>
<div class="row"><span class="k">시간</span><span>정해진 시간에 맞나요? 이미 투약된 건 아닌가요?</span></div>
<div class="row"><span class="k red">기록</span><span>투약 후 바로 기록해요. 나중에 몰아 쓰지 않기</span></div>
</div>
<div class="check" style="padding:24px 36px"><h3>단위 실수 주의</h3><p>mg와 mcg는 1000배 차이예요. 'U'는 0으로 잘못 읽힐 수 있어 'unit'으로 써요.</p></div>
<div class="note" style="margin-top:22px">약을 <b>꺼낼 때 · 준비할 때 · 주기 직전</b>, 세 번 확인해요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "주기 전에 보기", "Assess before you give")}
{item("⚠️","알레르기","가장 먼저","EMR 알레르기 기록과 환자에게 한 번 더 확인해요.")}
{item("📊","약 주기 전 수치","병원 기준 따르기","예: 혈압약 전 혈압, 인슐린 전 혈당. 기준은 처방과 병원 프로토콜을 따라요.")}
{item("🍽️","먹을 수 있는지","PO 약","금식 여부, 삼키기 어려운지, 의식 상태를 확인해요.")}
{item("💉","라인 상태","IV 약","주사 부위가 붓거나 아프지 않은지, 수액이 잘 들어가는지 봐요.")}
<div class="note warn">수치가 기준을 벗어나면 <b>주지 말고 먼저 보고</b>해요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "멈춰야 할 때", "When to stop and check")}
<div class="chat tight">
{bub("용량이 이상할 때", "평소보다 용량이 커서, 확인하고 드릴게요.", me=True)}
{bub("환자가 말할 때", "‘이 약 처음 보는데요?’ → 바로 멈추고 확인", me=True)}
{bub("처방이 헷갈릴 때", "선생님, 이 처방 한 번만 같이 봐 주실 수 있을까요?", me=True)}
</div>
<div class="check" style="padding:24px 36px"><h3>고위험약은 더블 체크</h3><p>인슐린 · 헤파린 · 고농도 전해질 등은 두 사람이 함께 확인해요. 목록은 병원 기준을 따라요.</p></div>
<div class="note" style="margin-top:22px">애매하면 <b>투약 전에 멈추기</b>. 늦는 것보다 안전이 먼저예요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>투약 전 확인 습관</h3>
<p>✅ 환자 확인: 두 가지 이상, 환자가 직접 말하게<br>✅ 5 Right + 기록: 환자 · 약 · 용량 · 경로 · 시간<br>✅ 세 번 확인: 꺼낼 때 · 준비할 때 · 주기 직전<br>✅ 주기 전 보기: 알레르기 · 수치 · 삼킴 · 라인<br>✅ 애매하면 멈추고 확인, 고위험약은 더블 체크</p>
</div>
<div class="note">모든 투약은 <b>처방과 병원 프로토콜</b>을 따라요.</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>보호자 응대, 이렇게 말해요</b></div>
<div class="cta"><span class="l">🔖 저장하고 투약 전에 보기</span><span>➕ 팔로우</span></div>
{ft(6)}</div>"""


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    open(os.path.join(HERE, "_profile.html"), "w", encoding="utf-8").write("<!doctype html><html><body></body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)
    os.remove(os.path.join(OUT, "profile.png"))

main()
