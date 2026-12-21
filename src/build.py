"""널스웨이 공식 인스타 시작 세트. 실행: python3 build.py (node + playwright 필요) → ../ 에 PNG 생성
중간마 템플릿(card-news/joonganma/template/series.css)을 바탕으로, 머리 알약만 NURSEWAY로 바꿨어요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"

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
</style>"""


def hd(i, n, ep):
    return (f'<div class="hd"><div class="brand"><span class="logo">NURSE<b>WAY</b></span>'
            f'<span class="ep">{ep}</span></div><span class="pg">{i:02d} / {n:02d}</span></div>')


def ft(i, n):
    dots = "".join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, n + 1))
    return f'<div class="foot"><span>간호사의 길잡이</span><span class="src">{SITE}</span><div class="dots">{dots}</div></div>'


def item(ic, term, sub, desc):
    return (f'<div class="item"><div class="ic">{ic}</div><div class="tx"><div class="term">{term} <small>{sub}</small></div>'
            f'<p class="desc">{desc}</p></div></div>')


def sec(no, ko, en):
    return f'<div class="sec"><span class="no">{no}</span><div><h1>{ko}</h1><div class="en2">{en}</div></div></div>'


PAGES = {}

# ① 널스웨이 소개 (3장)
EP = "널스웨이를 소개해요"
PAGES["post1-01"] = f"""<div class="card cv">{hd(1,3,EP)}
<div class="kick">기계 앞에서 손이 멈춘 적 있나요?</div>
<h1>간호사의 길잡이,<br><b>널스웨이</b></h1>
<p class="lead">장비 세팅을 직접 눌러 보며 익히는<br>간호사 3D 실습실이에요.</p>
<div class="shot"><img src="machine.png"></div>
{ft(1,3)}</div>"""

PAGES["post1-02"] = f"""<div class="card">{hd(2,3,EP)}
{sec("01", "이런 선생님께", "Who it's for")}
{item("🩺","신규 간호사","처음 만나는 장비","선배 옆에서 한 번 본 세팅, 혼자 하려니 순서가 기억나지 않을 때.")}
{item("🔄","부서 이동","낯선 장비","새 부서의 장비가 손에 익지 않아 근무 전날 밤 걱정될 때.")}
{item("📚","간호학생","실습 전 예습","실습에서 보기만 했던 장비를 직접 만져 보고 싶을 때.")}
<div class="note"><b>하이플로(Airvo 2)</b>부터 열려 있고, OmniOx · CRRT · 벤틸레이터 · 인퓨전 펌프가 차례로 열려요.</div>
{ft(2,3)}</div>"""

PAGES["post1-03"] = f"""<div class="card">{hd(3,3,EP)}
{sec("02", "이렇게 연습해요", "How it works")}
{item("✨","연습 모드","힌트 따라","다음에 누를 곳이 반짝여요. 틀리면 왜 틀렸는지 바로 알려 줘요.")}
{item("⏱️","실전 모드","힌트 없이","처방 확인부터 알람 대처까지 혼자 끝내면 이수증을 받아요.")}
{item("📋","처방 사례","로그인 회원","폐렴, 발관 후, COPD, 중증 저산소 등 여러 처방으로 연습해요.")}
<div class="note"><b>지금은 모두 무료예요.</b> 프로필 링크 {SITE} 에서 바로 시작해 보세요.</div>
{ft(3,3)}</div>"""

# ③ 이수증 인증 안내 (2장)
EP3 = "이수증 인증"
PAGES["post3-01"] = f"""<div class="card cv">{hd(1,3,EP3)}
<div class="kick">실전 모드를 끝까지 해냈다면</div>
<h1>이수증을<br><b>드려요</b> 🎓</h1>
<p class="lead">인스타 스토리 크기라<br>바로 올릴 수 있어요.</p>
<span class="free">지금 무료</span>
<div class="certwrap"><img src="cert.png"></div>
{ft(1,3)}</div>"""

PAGES["post3-02"] = f"""<div class="card">{hd(2,3,EP3)}
{sec("01", "인증하는 법", "Share your certificate")}
{item("1","실전 모드 완료","힌트 없이","하이플로 14단계를 힌트 없이 끝까지 해요.")}
{item("2","30초 설문","3가지만","실습 전·후 자신감과 한 줄 후기를 남기면 이수증이 나와요.")}
{item("3","스토리에 올리기","태그","'인스타에 공유하기'를 눌러 스토리에 올리고 널스웨이 계정을 태그해 주세요.")}
<div class="note">태그해 주신 스토리는 널스웨이 계정에 소개할게요. <b>같이 공부하고 성장해요!</b></div>
{ft(2,3)}</div>"""

PAGES["post3-03"] = f"""<div class="card">{hd(3,3,EP3)}
{sec("02", "후기 이벤트", "Review event")}
{item("🎓","이수증 올리기","스토리","이수증을 스토리에 올리고 널스웨이 계정을 태그해 주세요.")}
{item("✍️","후기 한 줄","짧게","실습해 보니 어땠는지 짧은 후기 한 줄을 함께 남겨 주세요.")}
{item("☕","추첨 선물","총 3분","추첨을 통해 3분께 스타벅스 상품권을 보내드려요.")}
<div class="note">당첨되신 분께는 DM으로 연락드릴게요. <b>같이 공부하고 성장해요!</b></div>
{ft(3,3)}</div>"""

# 프로필 사진 (1080x1080, 원형으로 잘려도 안전하게 가운데에)
PROFILE = """<div style="width:1080px;height:1080px;background:linear-gradient(160deg,#EEF7FE,#9ED0F2);display:flex;align-items:center;justify-content:center;font-family:'Jua'">
<div style="font-size:430px;line-height:1;color:#123047;letter-spacing:-8px">N<span style="color:#2A86C6">W</span></div></div>"""


def main():
    # HTML을 쓰고 node 로 그려요 (render.js)
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    open(os.path.join(HERE, "_profile.html"), "w", encoding="utf-8").write(f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body style='margin:0'>{PROFILE}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)

main()
