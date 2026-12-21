"""널스웨이 신규쌤 노트 #11 '선배에게 질문할 때 쓰는 문장 모음'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #11"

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
<div class="kick">물어보고 싶은데 말을 못 꺼내겠다면</div>
<h1>선배에게<br><b>질문할 때</b> 쓰는 문장</h1>
<p class="lead">말 꺼내는 문장만 정해 두면<br>질문이 훨씬 쉬워져요.</p>
<div class="chat">
{bub("나 (속마음)", "지금 물어봐도 되나…<br>너무 바빠 보이는데 😥", me=True)}
{bub("선배", "궁금한 거 있으면 바로 말해!")}
</div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "말 걸기", "Start the question")}
<div class="chat tight">
{bub("시간 묻기", "선생님, 지금 1분 괜찮으세요?", me=True)}
{bub("바빠 보일 때", "바쁘시면 이따 여쭤봐도 될까요?", me=True)}
{bub("급하지 않을 때", "급한 건 아니고, 오늘 안에만 알면 돼요.", me=True)}
{bub("급할 때", "환자 상태 때문에 지금 바로 여쭤봐요.", me=True)}
</div>
<div class="check" style="padding:24px 36px;margin-top:28px"><h3>잠깐 기다릴 타이밍</h3><p>투약 준비 중 · 통화 중 · 다른 환자 처치 중. 단, 환자 상태가 급하면 바로 말해요.</p></div>
<div class="note" style="margin-top:22px"><b>급한 정도</b>를 먼저 말하면 선배가 순서를 정하기 쉬워요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "질문 틀", "Ask in 4 steps")}
<div class="memo">
<div class="row"><span class="k">상황</span><span>"7호 환자분 식전 혈당이 280이 나왔어요."</span></div>
<div class="row"><span class="k">한 것</span><span>"다시 재 봤는데 같은 값이에요."</span></div>
<div class="row"><span class="k">확인</span><span>"처방에 혈당 기준이 있는 건 확인했어요."</span></div>
<div class="row"><span class="k red">질문</span><span>"이 경우 바로 보고해야 할까요?"</span></div>
</div>
<div class="note">상황 → 한 것 → 확인 → 질문. <b>30초 안에</b> 끝나요.</div>
<div class="check" style="padding:24px 36px;margin-top:20px"><h3>이렇게 물으면 헷갈려요</h3><p>"선생님, 7호 혈당이요…" → 무엇을 묻는지 선배가 다시 물어봐야 해요.</p></div>
<div class="note warn" style="margin-top:20px">판단 기준은 <b>처방과 병원 프로토콜</b>을 따라요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "상황별 문장", "Phrases by situation")}
{item("🆕","처음 하는 처치","보여 주세요","'처음 해 보는데, 한 번 보여 주실 수 있을까요?'")}
{item("🔁","이해가 안 될 때","되짚기","'제가 이해한 게 맞는지 다시 말해 볼게요.'")}
{item("✅","확인받을 때","내 계획 말하기","'이렇게 하려고 하는데, 맞을까요?'")}
{item("🙏","다시 물을 때","부분만 콕","'아까 알려 주신 것 중에 이 부분만 다시 여쭤봐요.'")}
<div class="note">'모르겠어요'보다 <b>어디까지 알고 있는지</b> 말하는 게 좋아요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "질문하고 나서", "After you ask")}
{item("📝","바로 메모","같은 질문 줄이기","메모장 '질문 칸'에 답을 적어 두면 다음엔 혼자 할 수 있어요.")}
{item("💙","고맙다고 말하기","한 마디","'바쁘신데 알려 주셔서 감사해요.'")}
{item("📣","결과 알려 드리기","끝까지","'말씀해 주신 대로 했더니 괜찮아졌어요.' 선배도 안심해요.")}
{item("📚","퇴근 후 찾아보기","내 것으로","배운 걸 짧게 다시 찾아보면 오래 남아요.")}
<div class="note">질문 잘하는 신규는 <b>배우는 속도</b>가 달라요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>선배에게 질문하는 법</h3>
<p>✅ 말 걸기: 시간 묻기 + 급한 정도 먼저<br>✅ 질문 틀: 상황 → 한 것 → 확인 → 질문<br>✅ 상황별: 보여 주세요 · 되짚기 · 내 계획 확인<br>✅ 질문 후: 메모 · 감사 · 결과 알려 드리기<br>✅ 환자 상태가 급하면 망설이지 말고 바로</p>
</div>
<div class="note">선생님이 자주 쓰는 <b>질문 문장</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>I/O 계산 실수 줄이기</b></div>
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
