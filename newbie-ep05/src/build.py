"""널스웨이 신규쌤 노트 #5 '첫 독립 근무 전날 체크리스트'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #5"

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
<div class="kick">내일 첫 독립 근무, 잠이 안 온다면</div>
<h1>첫 독립 근무<br>전날 <b>체크리스트</b></h1>
<p class="lead">오늘 밤 이것만 챙기면<br>내일 아침이 훨씬 덜 떨려요.</p>
<div class="chat">
{bub("동기", "내일부터 혼자야…<br>잠이 안 와 😭")}
{bub("나", "체크리스트만 끝내고<br>일찍 자자!", me=True)}
</div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "가방 챙기기", "Pack your bag")}
{item("🖊️","펜 · 메모장","여러 개","색깔 펜 2~3자루, 인계 메모지, 작은 수첩. 펜은 꼭 잃어버려요.")}
{item("🩺","내 도구","손에 익은 것","청진기, 펜라이트, 초침 있는 시계, 가위, 명찰.")}
{item("🍫","버틸 거리","밥 못 먹는 날 대비","물, 한입 간식, 여벌 양말 · 머리끈, 핸드크림.")}
{item("👟","편한 신발","하루 2만 보","새 신발 말고 길들인 신발. 근무복은 전날 걸어 두기.")}
<div class="note">아침에 찾느라 <b>5분 늦는 일</b>이 없게, 문 앞에 두고 자요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "미리 보고 가기", "Review before shift")}
{item("🚨","응급 상황","위치부터","응급카트 · 제세동기 위치, 코드 방송 번호, 산소 · 흡인기 점검 방법.")}
{item("💊","병동 자주 쓰는 약","고위험약","인슐린 · 헤파린 · 칼륨처럼 더블 체크하는 약 목록.")}
{item("📞","연락처","바로 걸 수 있게","당직의, 약제부, 검사실, 영상의학과 번호를 메모장 첫 장에.")}
{item("📘","병동 매뉴얼","자주 하는 처치","혈당 측정, 수혈, 입원 · 전동 순서를 한 번 더 훑기.")}
<div class="note warn">투약과 처치는 꼭 <b>처방과 병원 프로토콜</b>을 따라요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "근무 흐름 그려 보기", "Plan your shift")}
{item("⏰","15분 일찍","여유 만들기","환자 명단과 처방을 먼저 훑고 인계를 들어요.")}
{item("🗂️","시간표 한 줄","내 근무 틀","인계 → 라운딩 · V/S → 투약 → 처치 → 기록 → 인계 준비.")}
{item("✍️","남은 일 칸","따로 적기","시간 정해진 일과 못 한 일은 메모지 한 칸에 모아요.")}
{item("📝","기록은 틈틈이","몰아 쓰지 않기","한 일은 바로 적어야 퇴근 전에 덜 쫓겨요.")}
<div class="note">처음엔 늦어도 괜찮아요. <b>순서가 몸에 익는 게</b> 먼저예요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "막힐 때 쓰는 문장", "Phrases that save you")}
<div class="chat tight">
{bub("물어볼 때", "선생님, 30초만 여쭤봐도 될까요?", me=True)}
{bub("모를 때", "확인하고 바로 다시 말씀드릴게요.", me=True)}
{bub("처음 하는 처치", "처음이라 같이 봐 주실 수 있을까요?", me=True)}
{bub("이상할 때", "환자 상태가 평소와 달라서 먼저 말씀드려요.", me=True)}
</div>
<div class="check" style="padding:24px 36px"><h3>물어보기 전 10초 준비</h3><p>환자 이름 · 지금 상태 · 내가 확인한 것 · 궁금한 것 하나</p></div>
<div class="note" style="margin-top:24px">모르는 건 <b>혼자 하지 않기</b>. 물어보는 게 안전이에요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for tonight")}
<div class="check">
<h3>전날 밤 체크리스트</h3>
<p>✅ 가방: 펜 · 메모장 · 내 도구 · 간식<br>✅ 미리 보기: 응급카트 위치 · 고위험약 · 연락처<br>✅ 근무 흐름: 15분 일찍 · 시간표 한 줄 · 남은 일 칸<br>✅ 막힐 때 쓰는 문장 4개<br>✅ 알람 2개 맞추고 일찍 자기 😴</p>
</div>
<div class="note">첫날은 완벽하지 않아도 돼요. <b>안전하게 마치면 성공</b>이에요 💙</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>신규 메모장 정리법</b></div>
<div class="cta"><span class="l">🔖 저장하고 전날 밤 보기</span><span>➕ 팔로우</span></div>
{ft(6)}</div>"""


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    open(os.path.join(HERE, "_profile.html"), "w", encoding="utf-8").write("<!doctype html><html><body></body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)
    os.remove(os.path.join(OUT, "profile.png"))

main()
