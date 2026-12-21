"""널스웨이 신규쌤 노트 #18 '입원 환자 받는 순서'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #18"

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
<div class="kick">새 입원 왔는데 뭐부터 할지 모르겠다면</div>
<h1><b>입원 환자</b><br>받는 순서</h1>
<p class="lead">준비 → 확인 → 사정 → 안내.<br>순서대로 하면 빠뜨리지 않아요.</p>
<div class="chat">
{bub("선배", "입원 올라온대, 받을 수 있지?")}
{bub("나", "네…! (뭐부터 하지?) 😥", me=True)}
</div>
<div class="cta" style="margin-top:40px"><span class="l">🛏️ 준비</span><span class="l">🪪 확인</span><span class="l">📋 사정</span></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "오기 전 준비", "Before arrival")}
{item("🛏️","병실 · 침대","산소 · 흡인기","침대를 정리하고 산소 · 흡인기가 작동하는지 봐요.")}
{item("📞","인계 받기","진단 · V/S · 라인","보내는 곳에서 진단, 활력징후, 라인, 투약을 들어요.")}
{item("📋","처방 확인","입원 처방","입원 처방이 났는지, 바로 할 것이 있는지 확인해요.")}
{item("🧺","물품","환자복 · 팔찌","환자복, 환자 팔찌, 혈압계, 기록지를 미리 챙겨요.")}
<div class="note">미리 준비해 두면 도착 후 <b>10분이 여유</b>로워져요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "도착하면 바로", "On arrival")}
{item("🪪","환자 확인","이름 · 등록번호","팔찌와 이름 · 등록번호를 맞춰 봐요.")}
{item("🩺","활력징후 · 의식","첫 값 남기기","도착 직후 값이 앞으로의 기준이 돼요.")}
{item("💧","라인 · 관","속도 · 위치","수액 종류와 속도, 관 위치와 배액을 확인해요.")}
{item("🔔","안전","침대 · 콜벨","침대는 낮게, 콜벨은 손 닿는 곳, 낙상 위험을 봐요.")}
<div class="note">상태가 안 좋아 보이면 <b>사정보다 보고</b>가 먼저예요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "입원 사정 체크", "Admission assessment")}
<div class="memo ph">
<div class="row"><span class="k">병력</span><span>지금 온 이유 · 과거 병력 · 수술력</span></div>
<div class="row"><span class="k red">알레르기</span><span>약 · 음식 · 라텍스, 꼭 물어보고 표시</span></div>
<div class="row"><span class="k">복용 약</span><span>집에서 먹던 약, 마지막 복용 시간</span></div>
<div class="row"><span class="k">위험 사정</span><span>낙상 · 욕창 · 통증 · 영양</span></div>
<div class="row"><span class="k">피부</span><span>상처 · 욕창 · 멍, 입원 때 있던 것 기록</span></div>
<div class="row"><span class="k">기능</span><span>의식 · 거동 · 식사 · 배설</span></div>
<div class="row"><span class="k">보호자</span><span>연락처 · 주 보호자 · 연락 가능 시간</span></div>
</div>
<div class="note" style="margin-top:24px">가져온 약은 <b>병원 기준대로</b> 확인하고 보관해요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "안내하고 마무리", "Orientation &amp; wrap-up")}
<div class="memo">
<div class="row"><span class="k">1</span><span>병실 안내: 콜벨 · 화장실 · 식사 시간</span></div>
<div class="row"><span class="k">2</span><span>면회 규칙 · 귀중품 관리 안내</span></div>
<div class="row"><span class="k">3</span><span>담당의에게 도착 알리기</span></div>
<div class="row"><span class="k">4</span><span>입원 처방 시행 · 검사 일정 확인</span></div>
<div class="row"><span class="k">5</span><span>간호기록 남기기</span></div>
</div>
<div class="note">안내는 <b>보호자에게도</b> 같이 해야 다시 안 물어요.</div>
<div class="note warn" style="margin-top:20px">입원 절차와 사정 도구는 <b>병원 프로토콜</b>을, 처치는 <b>처방</b>을 따라요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>입원 환자 받는 순서</h3>
<p>✅ 준비: 침대 · 산소 · 흡인기 · 인계 · 처방<br>✅ 도착: 환자 확인 · 첫 활력징후 · 라인<br>✅ 안전: 침대 낮게 · 콜벨 · 낙상 위험<br>✅ 사정: 병력 · 알레르기 · 복용 약 · 위험<br>✅ 안내: 병실 · 면회 · 귀중품<br>✅ 마무리: 도착 보고 · 처방 시행 · 기록</p>
</div>
<div class="note">선생님 병동의 <b>입원 받기 꿀팁</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>퇴원 교육 이렇게 해요</b></div>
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
