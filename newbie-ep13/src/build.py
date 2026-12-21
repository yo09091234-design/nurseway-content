"""널스웨이 신규쌤 노트 #13 '오프날 회복 루틴'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #13"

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
<div class="kick">하루 종일 잤는데 더 피곤하다면</div>
<h1><b>오프날</b><br>회복 루틴</h1>
<p class="lead">잠 · 몸 · 마음 순서로 챙기면<br>다음 근무가 훨씬 가벼워져요.</p>
<div class="chat">
{bub("동기", "오프 잘 쉬었어?")}
{bub("나", "눈 떠 보니 저녁 7시…<br>쉰 것 같지가 않아 😵", me=True)}
</div>
<div class="cta" style="margin-top:40px"><span class="l">🌙 잠</span><span class="l">🥗 몸</span><span class="l">💙 마음</span></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "잠 먼저 챙기기", "Sleep first")}
{item("🌙","나이트 끝난 날","짧게 자기","오전에 3~4시간만 자고 일어나면 밤잠이 덜 무너져요.")}
{item("🕶️","어둡고 조용하게","잠 환경","퇴근길 선글라스, 암막 커튼 · 귀마개 · 휴대폰 방해 금지.")}
{item("☕","카페인 끊는 시간","퇴근 전부터","근무 끝나기 몇 시간 전부터는 커피 · 에너지 음료를 멈춰요.")}
{item("☀️","일어나면 햇빛","몸 시계 맞추기","오후에 밖에서 햇빛을 쬐면 그날 밤 잠들기가 쉬워져요.")}
<div class="note">오프 첫날은 <b>길게 자기보다 끊어 자기</b>가 회복이 빨라요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "몸 회복하기", "Body care")}
{item("🥗","제대로 한 끼","거르지 않기","근무 중 못 먹은 만큼 따뜻한 식사 한 끼를 챙겨요.")}
{item("💧","물 충분히","근무 중 못 마신 물","마실 틈 없던 날일수록 오프에 물을 자주 마셔요.")}
{item("🦵","다리 쉬게 하기","붓기 · 피로","하루 종일 서 있던 다리는 높이 올리고 가볍게 풀어 줘요.")}
{item("🌿","가볍게 움직이기","20~30분","산책 · 스트레칭 정도면 충분해요. 무리한 운동은 다음에.")}
<div class="note">쉬는 날도 <b>누워만 있으면</b> 몸이 더 무거워져요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "마음 회복하기", "Mind care")}
<div class="memo">
<div class="row"><span class="k red">✕</span><span>병동 단톡방 알림 계속 보기</span></div>
<div class="row"><span class="k">○</span><span>오프엔 알림 끄기 (급한 건 전화로)</span></div>
<div class="row"><span class="k red">✕</span><span>근무 때 실수를 하루 종일 곱씹기</span></div>
<div class="row"><span class="k">○</span><span>메모 한 줄로 적고 다음 근무에 정리하기</span></div>
<div class="row"><span class="k red">✕</span><span>침대에서 휴대폰만 보다 하루 끝</span></div>
<div class="row"><span class="k">○</span><span>좋아하는 일 하나만 정해서 하기</span></div>
<div class="row"><span class="k red">✕</span><span>힘든 마음을 혼자 삼키기</span></div>
<div class="row"><span class="k">○</span><span>동기 · 친구와 수다 떨기</span></div>
</div>
<div class="note" style="margin-top:24px">오프는 <b>병원 생각을 내려놓는 연습</b>을 하는 날이에요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "하루 시간표 예시", "Off day after night shift")}
<div class="memo">
<div class="row"><span class="k">09:00</span><span>퇴근 · 따뜻한 샤워</span></div>
<div class="row"><span class="k">09:30</span><span>암막 커튼 치고 <b>짧게 잠</b> (3~4시간)</span></div>
<div class="row"><span class="k">14:00</span><span>밖에서 햇빛 산책 + 점심</span></div>
<div class="row"><span class="k">16:00</span><span>좋아하는 일 하나 (카페 · 운동 · 드라마)</span></div>
<div class="row"><span class="k">19:00</span><span>저녁 · 다리 올리고 스트레칭</span></div>
<div class="row"><span class="k red">23:00</span><span><b>평소 시간에 잠들기</b></span></div>
</div>
<div class="note">근무표에 맞게 시간만 바꿔서 써 보세요.</div>
<div class="note warn" style="margin-top:20px">잠을 못 자는 날이 <b>2주 넘게</b> 이어지면 혼자 버티지 말고 전문의와 상담해요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your off day")}
<div class="check">
<h3>오프날 회복 루틴</h3>
<p>✅ 잠: 나이트 후엔 짧게 자고 오후엔 햇빛<br>✅ 잠 환경: 암막 · 귀마개 · 카페인 끊는 시간<br>✅ 몸: 제대로 한 끼 · 물 · 다리 올리기 · 가벼운 산책<br>✅ 마음: 단톡 알림 끄기 · 좋아하는 일 하나<br>✅ 밤엔 평소 시간에 잠들기<br>✅ 2주 넘게 못 자면 전문의와 상담</p>
</div>
<div class="note">선생님만의 <b>오프날 회복법</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>낙상 예방, 라운딩 때 보는 것</b></div>
<div class="cta"><span class="l">🔖 저장하고 오프날에 보기</span><span>➕ 팔로우</span></div>
{ft(6)}</div>"""


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    open(os.path.join(HERE, "_profile.html"), "w", encoding="utf-8").write("<!doctype html><html><body></body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)
    os.remove(os.path.join(OUT, "profile.png"))

main()
