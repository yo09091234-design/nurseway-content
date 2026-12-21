"""널스웨이 신규쌤 노트 #27 '억제대 쓸 때 확인할 것'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #27"
# 프리셉터 캐릭터(사용자 요청 2026-12-21): 홀수 편 고양이, 짝수 편 부엉이. 그림은 ../../assets/preceptor/
PRE = "cat"
PRE_NAME = {"cat": "고양이 선생님", "owl": "부엉이 선생님"}[PRE]
PRE_IMG = os.path.relpath(os.path.join(HERE, "..", "..", "assets", "preceptor", PRE + ".png"), HERE)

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
.card{{position:relative}}
.pre-cv{{position:absolute;right:64px;top:150px;width:330px;filter:drop-shadow(0 14px 22px rgba(42,110,170,.18))}}
.cv .lead,.cv .kick,.cv h1{{max-width:600px}}
.pre-say{{display:flex;gap:22px;align-items:center;background:#fff;border-radius:32px;padding:20px 30px;margin-top:26px;box-shadow:0 8px 26px rgba(42,110,170,.10)}}
.pre-say .face{{flex:0 0 120px;height:120px;border-radius:50%;background:#E6F4FD;overflow:hidden;display:flex;align-items:flex-start;justify-content:center}}
.pre-say .face img{{width:150%;margin-top:4px}}
.pre-say small{{display:block;font-size:24px;font-weight:900;color:var(--teal);margin-bottom:4px}}
.pre-say p{{margin:0;font-size:29px;line-height:1.45;color:var(--ink)}}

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


def pre_cv():
    return f'<img class="pre-cv" src="{PRE_IMG}" alt="">'


def pre_say(text):
    return (f'<div class="pre-say"><div class="face"><img src="{PRE_IMG}" alt=""></div>'
            f'<div><small>{PRE_NAME} 한마디</small><p>{text}</p></div></div>')


def sec(no, ko, en):
    return f'<div class="sec"><span class="no">{no}</span><div><h1>{ko}</h1><div class="en2">{en}</div></div></div>'


def bub(who, text, me=False):
    return f'<div class="bub{" me" if me else ""}"><small>{who}</small>{text}</div>'


PAGES = {}

PAGES["01"] = f"""<div class="card cv">{hd(1)}
{pre_cv()}
<div class="kick">"자꾸 라인을 빼세요…" 그럴 때</div>
<h1 style="font-size:96px"><b>억제대</b> 쓸 때<br>확인할 것</h1>
<p class="lead">묶기 전 · 묶을 때 · 묶은 뒤<br>세 번 확인해요.</p>
<div class="chat">
{bub("나", "환자분이 또 L-tube를 잡으세요 😥", me=True)}
{bub("선배", "억제대 처방이랑 동의서는 확인했어?")}
{bub(PRE_NAME, "순서대로 같이 볼까요? 😊")}
</div>
<div class="cta" style="margin-top:40px"><span class="l">📋 묶기 전</span><span class="l">🎗️ 묶을 때</span><span class="l">👀 묶은 뒤</span></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "묶기 전에 확인", "Before you apply")}
{item("📋","처방","종류 · 부위 · 기간","의사 처방이 있는지, 언제까지인지 확인해요.")}
{item("✍️","동의서","환자 · 보호자","병원 양식대로 설명하고 동의를 받았는지 봐요.")}
{item("🔍","이유","왜 필요한지","라인 · 튜브 제거, 낙상 위험 등 이유를 분명히 해요.")}
{item("🤝","대안 먼저","덜 묶는 방법","보호자 상주 · 장갑형 · 라인 가리기를 먼저 생각해요.")}
<div class="note">억제대는 <b>마지막 방법</b>이에요. 대안을 써 봤는지 기록해요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "묶을 때 지킬 것", "While applying")}
<div class="memo ph">
<div class="row"><span class="k">설명</span><span>"OO 빠지지 않게 잠깐 도와 드릴게요"</span></div>
<div class="row"><span class="k">여유</span><span>억제대와 피부 사이 <b>손가락 1~2개</b></span></div>
<div class="row"><span class="k">묶는 곳</span><span>침대 <b>프레임</b>에, 사이드레일 X</span></div>
<div class="row"><span class="k">매듭</span><span>한 번에 풀리는 <b>빠른 매듭</b></span></div>
<div class="row"><span class="k">자세</span><span>바른 자세 · 뼈 돌출 부위 패드</span></div>
<div class="row"><span class="k">콜벨</span><span>손 닿는 곳에, 쓰는 법 다시 알려 드리기</span></div>
</div>
<div class="note" style="margin-top:24px">사이드레일에 묶으면 레일을 내릴 때 <b>팔이 당겨져</b> 다칠 수 있어요.</div>
<div class="note warn" style="margin-top:20px">묶는 방법 · 종류는 <b>처방과 병원 프로토콜</b>을 따라요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "묶은 뒤 살펴볼 것", "After applying")}
<div class="memo ph">
<div class="row"><span class="k red">순환</span><span>손끝 색 · 차가움 · 붓기 · 맥박</span></div>
<div class="row"><span class="k red">피부</span><span>붉어짐 · 까짐 · 눌린 자국</span></div>
<div class="row"><span class="k">감각</span><span>저림 · 통증 · 움직임 확인</span></div>
<div class="row"><span class="k">풀어 주기</span><span>정해진 간격마다 풀고 관절 움직이기</span></div>
<div class="row"><span class="k">기본 돌봄</span><span>물 · 식사 · 배설 · 체위 변경 챙기기</span></div>
</div>
<div class="memo" style="font-size:28px;padding:24px 34px"><b style="color:var(--teal)">이럴 땐 바로 풀어요</b><br>손끝이 파래지거나 차가울 때 · 심하게 저리다고 할 때</div>
<div class="note">손끝 상태가 이상하면 <b>바로 풀고</b> 보고해요.</div>
<div class="note warn" style="margin-top:20px">확인 간격 · 풀어 주는 시간은 <b>처방과 병원 프로토콜</b>을 따라요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "기록과 해제", "Chart and remove")}
{item("💻","기록","시간마다 남기기","이유 · 부위 · 관찰 결과 · 풀어 준 시간을 적어요.")}
{item("🔁","인계","다음 근무에게","처방 기간 · 피부 상태 · 환자 반응을 넘겨요.")}
{item("✅","해제 검토","매 근무","이유가 없어졌는지 매번 다시 봐요.")}
{item("💬","보호자 설명","면회 때","왜 쓰는지, 언제 풀 수 있는지 알려 드려요.")}
<div class="note">처방 기간이 끝나면 <b>다시 평가</b>해서 이어 쓸지 결정해요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>억제대 쓸 때 확인할 것</h3>
<p>✅ 처방 · 동의서 · 이유 확인<br>✅ 대안을 먼저 써 보기<br>✅ 손가락 1~2개 여유, 프레임에 빠른 매듭<br>✅ 순환 · 피부 · 감각 자주 살피기<br>✅ 정해진 간격마다 풀어 주기<br>✅ 기록 · 인계 · 매 근무 해제 검토</p>
</div>
{pre_say("묶는 것보다 <b>자주 보는 것</b>이 더 중요해요. 억제대 쪽 손끝은 지나갈 때마다 한 번씩 봐 주세요.")}
<div class="note">선생님 병동만의 <b>억제대 대안</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>손위생 5가지 순간</b></div>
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
