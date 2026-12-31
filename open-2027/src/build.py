"""널스웨이 오픈 홍보 캐러셀 (2027-01-01 10:00 KST 오픈, 8장, 1080x1350)
스타일: style-2027(민트 카드). 실제 사이트 화면은 assets/screens (운영 사이트 ?test 키 · 실습 화면 캡처).
실행: python3 build.py → ../01~08.png (node + playwright 필요)
넣은 기능은 2026-12-31 기준 nurseway main lib/labs.ts 에서 status:open 인 것만. 가격·문항 수·케이스 수는 쓰지 않음."""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
SITE = "www.nurseway.co.kr"
N = 8
EP = "2027.01.01 GRAND OPEN"
IMG = lambda k: f"assets/{k}.png"
NAME = {"cat": "웨이 선생님", "owl": "나이 선생님"}
exec(open(os.path.join(HERE, "style_part.py"), encoding="utf-8").read())
STYLE = STYLE.replace("</style>", """
.phones{display:flex;justify-content:center;gap:28px;margin-top:30px}
.ph{width:300px;height:510px;border-radius:44px;border:10px solid #223A34;overflow:hidden;background:#fff;box-shadow:0 10px 0 var(--line)}
.ph img{width:100%;height:100%;object-fit:cover;object-position:top}
.ph.w{width:380px}
.tags{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:22px}
.tags span{background:var(--soft);color:var(--ink);font-size:27px;font-weight:700;padding:10px 22px;border-radius:999px}
.tags span b{color:var(--mint)}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:24px;text-align:left}
.grid div{background:var(--soft);border-radius:28px;padding:18px 26px}
.grid h3{font-size:36px;font-weight:900;color:var(--ink)}
.grid h3 b{color:var(--mint);margin-right:8px}
.grid p{font-size:25px;color:var(--sub);font-weight:500;line-height:1.4;margin-top:6px}
.url{display:inline-block;margin-top:30px;background:var(--mint);color:#fff;font-size:46px;font-weight:900;padding:22px 46px;border-radius:999px}
.date{display:inline-block;margin-top:34px;background:var(--soft);color:var(--mint);font-size:36px;font-weight:900;padding:14px 34px;border-radius:999px}
</style>""")


def top():
    return f'<div class="brand"><img src="assets/logo.png" alt=""><span class="label">NURSE WAY</span></div><div class="ep">{EP}</div>'


def card(i, inner, extra="", stage_top=296):
    return (f'<div class="card"><div class="panel">{top()}<div class="body">{inner}</div>{extra}'
            f'<div class="limit" style="bottom:{stage_top}px"></div><div class="pgno">{i} / {N}</div></div>'
            f'<div class="site">{SITE}</div></div>')


def corner(who, text, title=None):
    t = title or f"{NAME[who]} 한마디"
    return (f'<div class="corner sm"><div class="say"><small>{t}</small><p>{text}</p></div>'
            f'<img src="{IMG(who)}" alt=""></div>')


def row(n, t, s):
    return f'<div class="row"><span class="n">{n}</span><div class="t">{t}<small>{s}</small></div></div>'


def ph(name, cls="", pos="top"):
    return f'<div class="ph {cls}"><img src="assets/screens/{name}.png" style="object-position:{pos}" alt=""></div>'


PAGES = {}
PAGES["01"] = card(1, """
<div class="date">1월 1일 오전 10시 오픈</div>
<h1 style="margin-top:22px">널스웨이가<br><b>문을 열었어요</b></h1>
<p class="lead">보는 강의 말고, 직접 해 보는 실습<br>신규간호사를 위한 가상병원</p>
""", extra=f"""<div class="stage">
<img src="{IMG('cat')}" style="left:60px;height:370px" alt="">
<img src="{IMG('owl')}" style="right:70px;height:320px" alt="">
<div class="say r" style="position:absolute;left:330px;right:300px;bottom:190px;margin:0;padding:18px 24px">
<small>웨이 선생님</small><p>어떤 걸 해 볼 수 있는지<br>넘겨서 보세요!</p></div>
</div>""", stage_top=540)

PAGES["02"] = card(2, """
<h2>널스웨이에서<br><b style="color:var(--mint)">이런 걸 해 볼 수 있어요</b></h2>
<div class="grid">
<div><h3><b>01</b>자가진단</h3><p>가상 근무 한 번으로<br>내 판단 알아보기</p></div>
<div><h3><b>02</b>가상 부서</h3><p>병동 · 응급실 ·<br>수술실 · 중환자실</p></div>
<div><h3><b>03</b>장비 세팅</h3><p>하이플로 · 펌프 ·<br>벤틸레이터 · CRRT</p></div>
<div><h3><b>04</b>케이스 실습</h3><p>진단명으로 찾아<br>근무 흐름대로</p></div>
<div><h3><b>05</b>응급 · 보고</h3><p>코드블루 · 제세동기 ·<br>노티 · 인수인계</p></div>
<div><h3><b>06</b>널스 라운지</h3><p>신규 · 선배 간호사<br>함께 묻고 답하기</p></div>
</div>
""", extra=corner("owl", "처음이라면 <b>자가진단부터</b> 시작해 보세요."))

PAGES["03"] = card(3, f"""
<h2><span class="no">01</span> 무료 자가진단</h2>
<p class="lead s">가상병동 이브닝 근무 한 번으로<br>인계 · 우선순위 · V/S 판단 · SBAR 노티 · 기록까지</p>
<div class="phones">{ph('check')}{ph('home')}</div>
<div class="tags"><span><b>로그인 없이</b> 바로</span><span>약 <b>7분</b></span><span>끝나면 <b>성장 리포트</b></span></div>
""")

PAGES["04"] = card(4, f"""
<h2><span class="no">02</span> 가상 부서 근무</h2>
<p class="lead s">3D 병실을 돌아다니며<br>가상 전산(EMR)으로 근무 하나를 끝까지</p>
<div class="phones">{ph('ward-1')}{ph('icu-1')}</div>
<div class="tags"><span><b>병동</b> 이브닝</span><span><b>응급실</b> 가슴 통증</span><span><b>수술실</b> 체크리스트</span><span><b>중환자실</b> 벤트 알람</span></div>
""")

PAGES["05"] = card(5, f"""
<h2><span class="no">03</span> 의료장비 세팅</h2>
<p class="lead s">처방 확인부터 연결 · 설정 · 알람 대처까지<br>연습 모드에선 선생님이 한 단계씩 알려 줘요</p>
<div class="phones">{ph('vent-1')}{ph('inf-1')}</div>
<div class="tags"><span>Airvo 2</span><span>인퓨전 펌프 3종</span><span>벤틸레이터</span><span>홈벤트</span><span>CRRT</span><span>ECMO</span><span>3-way · A-line</span><span>세트 · 기구</span></div>
""")

PAGES["06"] = card(6, f"""
<h2><span class="no">04</span> 케이스 실습</h2>
<p class="lead s">오늘 본 환자, 진단명으로 찾아서<br>접근법 · 검사 · 약물 · 판단까지</p>
<div class="phones">{ph('labs', 'w')}</div>
<p class="note" style="margin-top:26px">낯선 시술은 시작 전에 <b>짧은 설명</b>으로 먼저 알려 드려요</p>
""")

PAGES["07"] = card(7, f"""
<h2><span class="no">05</span> 응급상황 · 보고<br><span class="no">06</span> 널스 라운지</h2>
<div class="rows tight">
{row(1, "응급상황", "코드블루 · 제세동기 · 루카스 · 기관삽관 보조")}
{row(2, "보고 · 인수인계", "SBAR 의사 노티 · 구두 처방 되읽기 · 인수인계")}
{row(3, "널스 라운지", "신규간호사 라운지 · 선배에게 물어봐 · 공부 인증")}
</div>
<p class="note" style="margin-top:20px">틀려도 괜찮은 곳에서 <b>먼저 연습</b>하고, <b>함께 성장</b>해요</p>
""", extra=corner("cat", "급할 때 손이 먼저 움직이게<br><b>미리 해 봐요.</b>"))

PAGES["08"] = card(8, """
<h2>지금 바로<br>들어와 보세요</h2>
<div class="url">www.nurseway.co.kr</div>
<p class="lead s" style="margin-top:22px">프로필 링크에서도 바로 열려요</p>
<div class="cta" style="margin-top:34px"><span class="l">저장해 두기</span><span class="l">동기에게 공유</span><span>팔로우</span></div>
""", extra=f"""<div class="stage">
<img src="{IMG('cat')}" style="left:60px;height:370px" alt="">
<img src="{IMG('owl')}" style="right:70px;height:320px" alt="">
<div class="say r" style="position:absolute;left:330px;right:300px;bottom:190px;margin:0;padding:18px 24px">
<small>나이 선생님</small><p>무료 자가진단부터<br>같이 시작해요!</p></div>
</div>""", stage_top=520)


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)


main()
