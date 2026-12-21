"""널스웨이 신규쌤 노트 #9 '근무 시간표 짜는 법'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #9"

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
<div class="kick">할 일에 쫓기다 퇴근이 늦어진다면</div>
<h1>근무 <b>시간표</b><br>짜는 법</h1>
<p class="lead">근무 시작 10분만 투자하면<br>하루가 덜 꼬여요.</p>
<div class="chat">
{bub("선배", "아직 기록 안 끝났어?")}
{bub("나", "할 일이 끝이 없어요… 😵", me=True)}
</div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "시작 10분", "First 10 minutes")}
{item("📋","명단 훑기","한 바퀴","담당 환자 이름, 진단, 오늘 예정된 검사 · 수술을 먼저 봐요.")}
{item("⏰","시간 정해진 일","먼저 적기","투약 · 혈당 · 검사처럼 시간이 정해진 일부터 넣어요.")}
{item("⭐","급한 정도 표시","세 단계","★ 지금 / 오전 중 / 오늘 안에, 기호로 붙여 둬요.")}
{item("🚪","동선 묶기","같은 방 한 번에","같은 병실 일은 묶고, 물품은 한 번에 챙겨요.")}
<div class="note">처음 10분이 <b>남은 8시간</b>을 정해요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "데이 시간표 예시", "Sample day shift")}
<div class="memo">
<div class="row"><span class="k">07:00</span><span>인계 · 첫 라운딩 · 환자 상태 확인</span></div>
<div class="row"><span class="k">08:00</span><span>V/S · 혈당 · 아침 투약</span></div>
<div class="row"><span class="k">10:00</span><span>처치 · 드레싱 · 검사 준비 · 기록 한 번</span></div>
<div class="row"><span class="k">12:00</span><span>점심 투약 · 식사 교대</span></div>
<div class="row"><span class="k">14:00</span><span>V/S · I/O 정리 · 기록 마무리</span></div>
<div class="row"><span class="k red">15:00</span><span>남은 일 확인 · 인계 준비</span></div>
</div>
<div class="check" style="padding:24px 36px"><h3>이브닝 · 나이트도 똑같이</h3><p>시간 칸만 바꾸고, 정해진 일 → 처치 → 기록 → 인계 준비 순서는 그대로예요.</p></div>
<div class="note" style="margin-top:22px">병동마다 시간은 달라요. <b>우리 병동 루틴</b>에 맞춰 바꿔 써요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "우선순위 정하기", "What comes first")}
{item("🚨","지금 바로","1순위","환자 상태 변화, 응급 상황, 통증 · 호흡 문제.")}
{item("💊","시간 정해진 일","2순위","투약, 검사 · 시술 준비, 정해진 시간의 V/S.")}
{item("📝","조금 미뤄도 되는 일","3순위","물품 정리, 미리 해 두는 서류.")}
{item("🤝","함께할 수 있는 일","도움 요청","보조 인력에게 부탁할 수 있는 일은 병원 업무 범위 안에서 나눠요.")}
<div class="note warn">환자 상태 변화가 늘 1순위예요. 판단이 어려우면 <b>처방과 병원 프로토콜</b>을 따르고 바로 보고해요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "시간 도둑 막기", "Time savers")}
<div class="memo">
<div class="row"><span class="k red">✕</span><span>기록을 퇴근 전에 몰아 쓰기</span></div>
<div class="row"><span class="k">○</span><span>하고 나서 바로 짧게 적기</span></div>
<div class="row"><span class="k red">✕</span><span>물품 가지러 몇 번씩 왔다 갔다</span></div>
<div class="row"><span class="k">○</span><span>병실 들어가기 전에 필요한 것 한 번에 챙기기</span></div>
<div class="row"><span class="k red">✕</span><span>중간에 끼어든 일 잊어버리기</span></div>
<div class="row"><span class="k">○</span><span>바로 메모장 '남은 일' 칸에 적기</span></div>
<div class="row"><span class="k red">✕</span><span>막혀도 혼자 붙잡고 있기</span></div>
<div class="row"><span class="k">○</span><span>10분 넘게 막히면 선배에게 물어보기</span></div>
</div>
<div class="note" style="margin-top:24px">빨라지는 건 <b>손이 아니라 순서</b>예요. 처음엔 느려도 괜찮아요 💙</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>근무 시간표 짜는 법</h3>
<p>✅ 시작 10분: 명단 → 시간 정해진 일 → 급한 정도 → 동선<br>✅ 시간표: 우리 병동 루틴에 맞춰 칸 만들기<br>✅ 우선순위: 상태 변화 → 정해진 일 → 미뤄도 되는 일<br>✅ 기록은 바로, 물품은 한 번에, 끼어든 일은 메모<br>✅ 10분 넘게 막히면 도움 요청</p>
</div>
<div class="note">선생님만의 <b>시간 관리 꿀팁</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>실수했을 때 보고하는 법</b></div>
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
