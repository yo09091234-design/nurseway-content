"""널스웨이 신규쌤 노트 #16 'V/S 이상할 때 먼저 할 일'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #16"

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
<div class="kick">혈압이 낮게 떴을 때 머리가 하얘진다면</div>
<h1><b>V/S 이상할 때</b><br>먼저 할 일</h1>
<p class="lead">다시 재고 · 환자 보고 · 바로 보고.<br>순서만 알면 덜 당황해요.</p>
<div class="chat">
{bub("선배", "BP 82/50 나왔는데 뭐 했어?")}
{bub("나", "일단… 다시 재고<br>기록만 했어요 😥", me=True)}
</div>
<div class="cta" style="margin-top:40px"><span class="l">🔁 재측정</span><span class="l">👀 환자</span><span class="l">📞 보고</span></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "숫자보다 환자 먼저", "Check the patient")}
{item("👀","환자부터 보기","말 걸어 보기","의식 · 얼굴색 · 숨쉬는 모습을 먼저 봐요.")}
{item("🩺","기계 확인","커프 · 센서","커프 크기와 위치, 산소포화도 센서가 잘 붙었는지 봐요.")}
{item("🔁","직접 다시 재기","수동 측정","수동 혈압계로 재고, 맥박은 손으로 직접 세요.")}
{item("📈","전 값과 비교","흐름 보기","이전 기록과 비교해서 얼마나, 얼마나 빨리 변했는지 봐요.")}
<div class="note">기계 숫자만 믿지 말고 <b>환자 얼굴</b>을 먼저 봐요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "같이 볼 것", "Look for related signs")}
{item("🧠","의식","평소와 다른지","처지거나, 헷갈려하거나, 말이 어눌하지 않은지 봐요.")}
{item("🫁","호흡","호흡수 · SpO2","숨이 빠르거나 힘들어하는지, 산소포화도는 어떤지 봐요.")}
{item("🖐️","피부","창백 · 식은땀","차갑고 축축하거나 얼굴이 창백하지 않은지 봐요.")}
{item("📋","그 밖의 증상","통증 · 출혈 · 소변량","가슴 통증, 출혈, 줄어든 소변량도 같이 확인해요.")}
<div class="note">보고할 때 쓸 수 있게 <b>본 것을 바로 메모</b>해요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "자주 하는 실수", "Common mistakes")}
<div class="memo">
<div class="row"><span class="k red">✕</span><span>숫자만 기록하고 넘어가기</span></div>
<div class="row"><span class="k">○</span><span>재측정 → 환자 확인 → 보고</span></div>
<div class="row"><span class="k red">✕</span><span>혼자 해결하려고 시간 끌기</span></div>
<div class="row"><span class="k">○</span><span>선배 · 담당의에게 바로 알리기</span></div>
<div class="row"><span class="k red">✕</span><span>숫자 하나만 말하기</span></div>
<div class="row"><span class="k">○</span><span>이전 값 · 증상까지 같이 말하기</span></div>
<div class="row"><span class="k red">✕</span><span>보고하고 잊어버리기</span></div>
<div class="row"><span class="k">○</span><span>다시 잴 시간 정해서 꼭 보기</span></div>
</div>
<div class="note" style="margin-top:24px">애매하면 <b>보고하는 쪽</b>이 언제나 맞아요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "보고 예시", "SBAR")}
<div class="memo">
<div class="row"><span class="k">S</span><span>305호 김OO님, 다시 재도 <b style="white-space:nowrap">BP 82/50, HR 118</b>입니다.</span></div>
<div class="row"><span class="k">B</span><span>어제 수술하고 1일째인 환자예요.</span></div>
<div class="row"><span class="k">A</span><span>2시간 전 BP 120/70이었고, 식은땀 · 어지러움이 있고 소변량이 줄었어요.</span></div>
<div class="row"><span class="k">R</span><span>확인 부탁드립니다. 필요한 처방 있으실까요?</span></div>
</div>
<div class="note">받은 처방은 <b>되읽고</b>, 시행 후 다시 재서 기록해요.</div>
<div class="note warn" style="margin-top:20px">의식 저하 · 호흡 곤란처럼 급하면 <b>병원 프로토콜</b>대로 바로 응급 호출, 모든 조치는 <b>처방</b>을 따라요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>V/S 이상할 때 먼저 할 일</h3>
<p>✅ 숫자보다 환자 먼저 보기<br>✅ 기계 확인하고 직접 다시 재기<br>✅ 의식 · 호흡 · 피부 · 증상 같이 보기<br>✅ 이전 값과 비교해서 SBAR로 보고<br>✅ 다시 잴 시간 정하고 기록하기<br>✅ 급하면 병원 프로토콜대로 응급 호출</p>
</div>
<div class="note">선생님만의 <b>V/S 이상 대처 팁</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>처방 받을 때 되묻는 법</b></div>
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
