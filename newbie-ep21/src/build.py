"""널스웨이 신규쌤 노트 #21 '근무 시작 30분 루틴'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #21"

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
<div class="kick">출근하자마자 정신없다면</div>
<h1><b>근무 시작</b><br>30분 루틴</h1>
<p class="lead">준비 · 인계 · 라운딩 · 계획.<br>첫 30분이 하루를 정해요.</p>
<div class="chat">
{bub("선배", "인계 끝났지? 라운딩 돌자.")}
{bub("나", "벌써요? 아직 메모도 못 했는데… 😥", me=True)}
</div>
<div class="cta" style="margin-top:40px"><span class="l">📋 준비</span><span class="l">🗣️ 인계</span><span class="l">🚶 라운딩</span></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "인계 전 10분", "Before handoff")}
{item("⏰","조금 일찍","10분이면 충분","옷 갈아입고 숨 돌릴 시간까지 챙겨요.")}
{item("📄","환자 리스트","메모장 준비","내 환자 이름 · 병실 · 진단을 한 장에 적어요.")}
{item("💻","EMR 훑어보기","새 처방 · 검사","밤사이 새 처방, 오늘 검사 · 시술 · 수술을 봐요.")}
{item("🖊️","필수품","주머니 체크","펜 · 가위 · 펜라이트 · 알코올 솜 · 시계.")}
<div class="note">궁금한 점을 <b>미리 표시</b>해 두면 인계가 빨라져요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "인계 받으며 적을 것", "During handoff")}
<div class="memo ph">
<div class="row"><span class="k">상태</span><span>진단 · 의식 · 활력징후 변화</span></div>
<div class="row"><span class="k">라인 · 관</span><span>정맥 라인 · 배액관 · 소변줄 · 산소</span></div>
<div class="row"><span class="k">투약</span><span>정시 약 · 고위험 약 · 수액 속도</span></div>
<div class="row"><span class="k">검사</span><span>금식 · 이송 시간 · 결과 확인할 것</span></div>
<div class="row"><span class="k red">주의</span><span>낙상 · 억제대 · 격리 · 알레르기</span></div>
<div class="row"><span class="k">남은 일</span><span>이전 근무에서 못 끝낸 것</span></div>
</div>
<div class="memo" style="font-size:29px;padding:24px 34px"><b style="color:var(--teal)">메모 예시</b><br>503호 폐렴 · 의식 명료 · 산소 2L<br>10시 CT <span class="red">금식 중</span> · 낙상 고위험 · 페니실린 알레르기</div>
<div class="note" style="margin-top:24px">모르는 건 <b>그 자리에서</b> 물어요. 끝나면 묻기 어려워요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "첫 라운딩에서 볼 것", "First round")}
{item("👀","환자 얼굴","가장 먼저","의식 · 호흡 · 피부색 · 통증을 눈으로 확인해요.")}
{item("💧","수액 · 펌프","라벨과 비교","종류 · 속도 · 남은 양 · 주사 부위를 봐요.")}
{item("🔌","기기 · 관","제대로 연결?","산소 유량, 배액관, 모니터 알람 설정을 봐요.")}
{item("🛏️","안전","낙상 예방","침대 높이 · 난간 · 콜벨이 손 닿는 곳에 있는지.")}
<div class="note">인계와 다르면 <b>바로 확인하고 보고</b>해요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "오늘 시간표 짜기", "Plan your shift")}
<div class="memo">
<div class="row"><span class="k">09:00</span><span>정시 투약 · 활력징후</span></div>
<div class="row"><span class="k">10:00</span><span>검사 이송 (금식 · 동의서 확인)</span></div>
<div class="row"><span class="k">11:00</span><span>혈당 측정 · 처방된 인슐린</span></div>
<div class="row"><span class="k">12:00</span><span>체위 변경 · I/O 중간 확인</span></div>
<div class="row"><span class="k">13:00</span><span>중간 차팅 · 남은 일 점검</span></div>
</div>
<div class="note">시간이 정해진 일부터 칸에 넣고, <b>빈칸에 차팅</b>을 넣어요.</div>
<div class="note warn" style="margin-top:20px">시간은 예시예요. 투약 · 검사는 <b>처방과 병원 프로토콜</b>을 따라요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>근무 시작 30분 루틴</h3>
<p>✅ 10분 일찍, 환자 리스트 · EMR 훑기<br>✅ 주머니 필수품 체크<br>✅ 인계: 상태 · 라인 · 투약 · 검사 · 주의<br>✅ 모르는 건 그 자리에서 묻기<br>✅ 첫 라운딩: 얼굴 → 수액 → 기기 → 안전<br>✅ 정해진 시간부터 시간표 채우기</p>
</div>
<div class="note">선생님만의 <b>출근 루틴</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>혈당 재고 인슐린 주기 전 확인</b></div>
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
