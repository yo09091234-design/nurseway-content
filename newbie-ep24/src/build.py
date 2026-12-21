"""널스웨이 신규쌤 노트 #24 '석션(흡인) 순서와 주의점'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #24"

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
<div class="kick">석션, 몇 초까지 해도 될까?</div>
<h1><b>석션(흡인)</b><br>순서와 주의점</h1>
<p class="lead">준비 · 흡인 · 관찰 · 기록.<br>짧고 부드럽게가 핵심이에요.</p>
<div class="chat">
{bub("선배", "가래 소리 나네. 석션 좀 해 줄래?")}
{bub("나", "압력은 얼마로 맞춰요? 😥", me=True)}
</div>
<div class="cta" style="margin-top:40px"><span class="l">🧤 준비</span><span class="l">⏱️ 흡인</span><span class="l">👀 관찰</span></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "석션 전 준비", "Before suctioning")}
{item("🧤","손위생 · 보호구","장갑 · 마스크 · 보안경","가래가 튈 수 있어요. 기관 흡인은 멸균 장갑으로.")}
{item("🎚️","흡인 압력","병원 기준대로","성인은 보통 150 mmHg를 넘지 않게 맞춰요.")}
{item("📏","카테터 크기","튜브의 절반 이하","기관 튜브 안지름의 절반을 넘지 않는 굵기로.")}
{item("🫁","산소 미리","처방 · 기준대로","떨어지기 쉬운 환자는 미리 산소를 올려 둬요.")}
<div class="note">환자에게 <b>"가래 빼 드릴게요"</b> 먼저 설명하고 시작해요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "석션 순서", "Step by step")}
<div class="memo">
<div class="row"><span class="k">1</span><span>자세 잡기 · 산소포화도 · 심박 확인</span></div>
<div class="row"><span class="k">2</span><span>넣을 땐 <b>흡인하지 않고</b> 부드럽게</span></div>
<div class="row"><span class="k">3</span><span>빼면서 흡인, 카테터를 살살 돌리며</span></div>
<div class="row"><span class="k red">4</span><span>한 번에 <b>10~15초 이내</b></span></div>
<div class="row"><span class="k">5</span><span>쉬면서 산소포화도 회복 확인 후 반복</span></div>
<div class="row"><span class="k">6</span><span>입 안은 기관 다음에 해요</span></div>
</div>
<div class="memo" style="font-size:28px;padding:24px 34px"><b style="color:var(--teal)">왜 이렇게 해요?</b><br>넣으면서 흡인하면 → 점막 손상 · 산소까지 빨려 나가요<br>오래 흡인하면 → 산소포화도가 떨어져요</div>
<div class="note" style="margin-top:24px">같은 카테터로 <b>입 먼저, 기관 나중</b>은 안 돼요. 오염돼요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "이럴 땐 바로 멈춰요", "Stop if you see")}
{item("📉","산소포화도 저하","숫자가 뚝","멈추고 산소를 주며 회복을 기다려요.")}
{item("💓","심박 변화","느려지거나 빨라짐","서맥 · 빈맥 · 부정맥이 보이면 멈춰요.")}
{item("🩸","피 섞인 가래","점막 손상 신호","압력 · 횟수 · 넣는 깊이를 다시 봐요.")}
{item("😣","환자 반응","청색증 · 심한 불안","숨이 너무 차 보이면 멈추고 보고해요.")}
<div class="note">멈춘 뒤에도 회복이 안 되면 <b>바로 보고</b>해요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "끝나고 확인 · 기록", "After suctioning")}
<div class="memo ph">
<div class="row"><span class="k">객담</span><span>양 · 색 · 묽기</span></div>
<div class="row"><span class="k">폐음</span><span>석션 전후 변화</span></div>
<div class="row"><span class="k">활력징후</span><span>산소포화도 · 심박 · 호흡</span></div>
<div class="row"><span class="k">산소</span><span>올렸다면 원래대로 돌려놓기</span></div>
<div class="row"><span class="k">환자</span><span>기침 · 표정 · 편안해졌는지</span></div>
</div>
<div class="memo" style="font-size:28px;padding:24px 34px"><b style="color:var(--teal)">기록 예시</b><br>Suction 시행, thick · yellow 객담 moderate 양 배출.<br>시행 후 거친 폐음 줄어듦, 산소포화도 92 → 97%</div>
<div class="note warn" style="margin-top:22px">압력 · 횟수 · 산소는 <b>처방과 병원 프로토콜</b>을 따라요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>석션(흡인) 순서와 주의점</h3>
<p>✅ 보호구 · 압력 · 카테터 크기 확인<br>✅ 필요하면 미리 산소, 먼저 설명<br>✅ 넣을 땐 흡인 X, 빼면서 흡인<br>✅ 한 번에 10~15초 이내, 쉬었다 반복<br>✅ 산소포화도 · 심박 떨어지면 멈춤<br>✅ 객담 양 · 색 · 묽기, 전후 변화 기록</p>
</div>
<div class="note">선생님만의 <b>석션 꿀팁</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>수액 펌프 알람 대처</b></div>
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
