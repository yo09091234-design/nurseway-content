"""널스웨이 신규쌤 노트 #23 '산소 요법 기구별 차이'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #23"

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
<div class="kick">캐뉼라로 몇 L까지 될까?</div>
<h1><b>산소 요법</b><br>기구별 차이</h1>
<p class="lead">유량 · 농도 · 주의할 점.<br>기구마다 달라요.</p>
<div class="chat">
{bub("선배", "산소포화도 떨어지네. 산소 올려야겠다.")}
{bub("나", "캐뉼라로 몇 L까지 되죠? 😥", me=True)}
</div>
<div class="cta" style="margin-top:40px"><span class="l">👃 캐뉼라</span><span class="l">😷 마스크</span><span class="l">🌬️ 하이플로</span></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "캐뉼라 · 단순 마스크", "Low-flow devices")}
{item("👃","비강 캐뉼라","1~6 L/분","농도 약 24~44%. 말하고 먹기 편해요.")}
{item("😷","단순 마스크","5~10 L/분","농도 약 35~55%. 5 L 이상으로 내쉰 공기를 씻어 내요.")}
{item("💧","가습","병원 기준대로","유량이 높으면 코 · 입이 말라요. 가습 기준을 확인해요.")}
{item("🩹","피부","귀 · 코 · 볼","줄과 마스크가 닿는 곳에 눌린 자국이 없는지 봐요.")}
<div class="note">캐뉼라는 <b>입으로 숨 쉬는</b> 환자에겐 효과가 떨어질 수 있어요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "리저버 · 벤투리 마스크", "Reservoir & Venturi")}
{item("🎈","리저버 마스크","10~15 L/분","높은 농도가 필요할 때. 주머니를 먼저 채우고 씌워요.")}
{item("👀","주머니 확인","납작해지면 X","숨 쉴 때 주머니가 다 쪼그라들지 않게 유량을 맞춰요.")}
{item("🎨","벤투리 마스크","정해진 농도","색깔 어댑터마다 농도가 정해져 있어요 (약 24~50%).")}
{item("🔢","어댑터 유량","적힌 대로","어댑터에 적힌 유량을 맞춰야 그 농도가 나와요.")}
<div class="note">벤투리는 <b>정확한 농도</b>가 필요할 때 써요. (예: 만성 폐질환)</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "고유량 비강 캐뉼라", "High-flow nasal cannula")}
{item("🌬️","유량","최대 약 60 L/분","높은 유량으로 숨 쉬는 힘을 덜어 줘요.")}
{item("🎚️","농도 따로","21~100%","유량과 산소 농도를 따로 맞춰요.")}
{item("♨️","가온 가습","따뜻하고 촉촉","높은 유량에도 코 · 입이 덜 말라요.")}
{item("🔍","확인할 것","물통 · 회로","물 보충, 회로 물 고임, 캐뉼라 크기를 봐요.")}
<div class="note">하이플로 세팅은 <b>널스웨이</b>에서 직접 눌러 보며 연습할 수 있어요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "한눈에 비교", "Quick comparison")}
<div class="memo cmp">
<div class="row"><span class="k">비강 캐뉼라</span><span class="v">1~6 L</span><span>약 24~44%</span></div>
<div class="row"><span class="k">단순 마스크</span><span class="v">5~10 L</span><span>약 35~55%</span></div>
<div class="row"><span class="k">리저버 마스크</span><span class="v">10~15 L</span><span>높은 농도</span></div>
<div class="row"><span class="k">벤투리 마스크</span><span class="v">어댑터</span><span>약 24~50% 고정</span></div>
<div class="row"><span class="k">하이플로</span><span class="v">~60 L</span><span>21~100% 설정</span></div>
</div>
<div class="note">기구를 바꾼 뒤엔 <b>산소포화도 · 호흡 수 · 숨참</b>을 다시 봐요.</div>
<div class="note warn" style="margin-top:20px">수치는 대략적인 참고값이에요. 기구와 목표 산소포화도는 <b>처방과 병원 프로토콜</b>을 따라요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>산소 요법 기구별 차이</h3>
<p>✅ 캐뉼라 1~6 L, 단순 마스크 5 L 이상<br>✅ 리저버는 주머니가 안 쪼그라들게<br>✅ 벤투리는 어댑터 색 · 유량 그대로<br>✅ 하이플로는 유량 · 농도 따로, 가온 가습<br>✅ 가습 · 피부 눌림 확인<br>✅ 바꾼 뒤 산소포화도 · 호흡 다시 보기</p>
</div>
<div class="note">선생님 병동에서 <b>자주 쓰는 산소 기구</b>는 뭐예요? 댓글로 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>석션(흡인) 순서와 주의점</b></div>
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
