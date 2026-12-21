"""널스웨이 신규쌤 노트 #3 '첫 노티 전화, 이렇게 말해요'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #3"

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
<div class="kick">전화 걸기 전 손이 떨린다면</div>
<h1>첫 노티 전화,<br><b>이렇게</b> 말해요</h1>
<p class="lead">그대로 읽어도 되는<br>SBAR 대본을 준비했어요.</p>
<div class="chat">
{bub("신규 📞", "선생님, 7병동 5호실<br>김OO 님 담당 간호사입니다.", me=True)}
{bub("당직 선생님", "네, 말씀하세요.")}
</div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "전화 걸기 전", "Before you call")}
{item("🗂️","환자 정보 펼치기","30초 준비","이름, 나이, 진단명, 입원일, 최근 V/S와 I/O를 눈앞에 두어요.")}
{item("💊","투약 · 검사 보기","질문 대비","지금 들어가는 약, 최근 검사 결과, 알레르기를 확인해요.")}
{item("📝","네 줄 적기","종이 한 장","S · B · A · R 네 줄을 먼저 적고 전화해요.")}
<div class="note"><b>무엇을 요청할지</b> 정하고 걸면 통화가 짧아져요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "SBAR 대본 ①", "Situation · Background")}
{item('<span class="lt">S</span>',"상황","Situation","'7병동 5호실 김OO 님(68/M), 30분 전부터 숨차다고 하시고 SpO2 88%입니다.'")}
{item('<span class="lt">B</span>',"배경","Background","'폐렴으로 어제 입원하셨고, 비강 캐뉼라 2 L 중이며 COPD 과거력이 있습니다.'")}
<div class="chat tight">
{bub("당직 선생님", "V/S는 어때요?")}
{bub("신규 📞", "BP 130/80, HR 110, RR 28, BT 37.8℃입니다.", me=True)}
</div>
<div class="note">S는 <b>한 문장</b>으로. 누가, 지금 무엇이 문제인지부터 말해요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "SBAR 대본 ②", "Assessment · Request")}
{item('<span class="lt">A</span>',"평가","Assessment","'호흡수 28회, 보조근을 쓰고 수포음이 들립니다. 상태가 나빠지고 있는 것 같습니다.'")}
{item('<span class="lt">R</span>',"요청","Request","'직접 봐 주시겠어요? 산소를 올려도 될지, ABGA를 할지 여쭤봐도 될까요?'")}
<div class="chat tight">
{bub("❌ 이렇게 말하면", "선생님… 환자분이 좀 이상한데요…")}
{bub("⭕ 이렇게 바꿔요", "숨찬 게 심해지고 있어요. 직접 봐 주시겠어요?", me=True)}
</div>
<div class="note warn"><b>산소 증량 같은 처치</b>는 처방을 받고 해요. 기준은 병원 프로토콜을 따라요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "끊기 전에", "Before you hang up")}
{item("🔁","처방 다시 읽기","Read back","'산소 4 L로 올리고 ABGA 시행, 맞으실까요?' 받아 적고 다시 읽어 확인해요.")}
{item("⏰","재평가 약속","언제 다시","'30분 뒤에 다시 보고 드리겠습니다.' 다음 보고 시간을 정해요.")}
{item("🖊️","바로 기록","빠짐없이","노티 시간, 받은 선생님, 받은 처방, 환자 반응을 기록해요.")}
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>전화 전</h3><p>✅ 환자 정보 · 투약 · 검사 펼치기 ✅ 네 줄 적기</p>
<h3>통화 중</h3><p>✅ S 상황 ✅ B 배경 ✅ A 평가 ✅ R 요청</p>
<h3>끊기 전</h3><p>✅ 처방 다시 읽기 ✅ 재평가 시간 ✅ 바로 기록</p>
</div>
<div class="note">첫 노티 때 <b>가장 떨렸던 순간</b>은 언제였나요? 댓글로 나눠 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>빠뜨리지 않는 인계 순서 틀</b></div>
<div class="cta"><span class="l">🔖 저장하고 전화 전에 보기</span><span>➕ 팔로우</span></div>
{ft(6)}</div>"""


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    open(os.path.join(HERE, "_profile.html"), "w", encoding="utf-8").write("<!doctype html><html><body></body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)
    os.remove(os.path.join(OUT, "profile.png"))

main()
