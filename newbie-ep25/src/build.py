"""널스웨이 신규쌤 노트 #25 '수액 펌프 알람 대처'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #25"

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
.memo.cmp .k{{flex-basis:250px;white-space:nowrap}}
.memo.cmp .v{{flex:0 0 150px;font-weight:700}}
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
<div class="kick">삐삐삐! 펌프가 울리면?</div>
<h1><b>수액 펌프</b><br>알람 대처</h1>
<p class="lead">소리 끄기는 해결이 아니에요.<br>원인부터 찾아요.</p>
<div class="chat">
{bub("선배", "3번 방 펌프 울린다~")}
{bub("나", "일단 끄면 되나요? 😥", me=True)}
</div>
<div class="cta" style="margin-top:40px"><span class="l">🔍 원인</span><span class="l">🛠️ 해결</span><span class="l">✅ 재시작</span></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "알람이 울리면 먼저", "First steps")}
<div class="memo">
<div class="row"><span class="k">1</span><span>화면에 뜬 <b>알람 메시지</b> 읽기</span></div>
<div class="row"><span class="k">2</span><span><b>환자 상태</b> 먼저 보기</span></div>
<div class="row"><span class="k">3</span><span>소리만 잠깐 끄기 (무음)</span></div>
<div class="row"><span class="k">4</span><span>원인 찾아서 해결하기</span></div>
<div class="row"><span class="k">5</span><span>처방 속도 · 남은 양 확인 후 다시 시작</span></div>
</div>
<div class="note" style="margin-top:24px">무음은 <b>해결이 아니에요.</b> 원인을 꼭 찾아요.</div>
<div class="note warn" style="margin-top:20px">승압제처럼 <b>끊기면 안 되는 약</b>은 바로 해결하고, 안 되면 즉시 보고해요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "막힘 (폐색)", "Occlusion")}
{item("🔒","잠금 확인","클램프 · 3-way","환자 쪽, 백 쪽 모두 열려 있는지 봐요.")}
{item("〰️","줄 꺾임","팔 · 침대 밑","팔에 깔리거나 난간에 끼인 곳이 없는지 따라가 봐요.")}
{item("💪","주사 부위","붓기 · 통증","붓거나 아프면 새는 것일 수 있어요. 주입을 멈추고 봐요.")}
{item("🩸","라인 안","피 · 덩어리","피가 굳어 막혔을 수 있어요. 병원 기준대로 처리해요.")}
<div class="note">막힌 라인을 <b>억지로 밀어 넣지</b> 않아요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "공기 (기포)", "Air in line")}
{item("🫧","기포 위치","어디 있나","센서 근처, 줄 안 어디에 공기가 있는지 봐요.")}
{item("🫗","수액 백","비었나요?","백이 비면 공기가 들어가요. 미리 교체해요.")}
{item("💧","점적통","적당히 채우기","점적통이 너무 비면 공기가 내려가요.")}
{item("🛠️","공기 빼기","병원 방법대로","환자 쪽을 먼저 잠그고 공기를 빼요.")}
<div class="note">공기가 <b>환자 쪽으로</b> 가지 않게 하는 게 먼저예요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "그 밖의 알람", "Other alarms")}
<div class="memo ph">
<div class="row"><span class="k">거의 끝</span><span>다음 수액 · 처방 미리 확인</span></div>
<div class="row"><span class="k">문 열림</span><span>세트를 제자리에 다시 끼우기</span></div>
<div class="row"><span class="k">배터리</span><span>전원 코드 연결</span></div>
<div class="row"><span class="k">대기 초과</span><span>시작을 안 누름, 속도 확인 후 시작</span></div>
<div class="row"><span class="k red">기기 오류</span><span>펌프 교체 · 담당 부서에 알리기</span></div>
</div>
<div class="note">펌프를 바꾸면 <b>속도 · 약 이름 · 남은 양</b>을 다시 맞춰요.</div>
<div class="note warn" style="margin-top:20px">알람 이름과 처리 방법은 기종마다 달라요. <b>처방과 병원 프로토콜</b>을 따라요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>수액 펌프 알람 대처</h3>
<p>✅ 메시지 읽고, 환자 먼저 보기<br>✅ 무음은 해결이 아니에요<br>✅ 막힘: 잠금 · 꺾임 · 주사 부위<br>✅ 공기: 환자 쪽 잠그고 빼기<br>✅ 끝나 가면 다음 수액 미리 준비<br>✅ 다시 시작 전 속도 · 남은 양 확인</p>
</div>
<div class="note">인퓨전 펌프는 <b>널스웨이</b>에서 직접 눌러 보며 연습할 수 있어요.</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>검사 전 금식 안내</b></div>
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
