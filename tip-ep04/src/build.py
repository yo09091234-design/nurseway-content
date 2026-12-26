"""널스웨이 신규간호사 꿀팁 #4 '하이플로에서 L와 FiO2 뜻' — 새 민트 스타일(style-2027)
(2026-12-23 사용자: 리뉴얼부터 번호를 1번으로 새로 시작. 시리즈 이름 '신규간호사 꿀팁', 폴더는 tip-epNN, 마지막 장에 저장·동기 공유 문구)
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
다음 편은 이 파일과 render.js를 복사해 EP·PRE·PAGES만 바꾸면 돼요. 기준: ../../style-2027/README.md"""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규간호사 꿀팁 #4"
# 프리셉터: 홀수 편 웨이 선생님(고양이), 짝수 편 나이 선생님(부엉이). 그림은 변형 없이 ../../assets/preceptor/
PRE = "owl"
PRE_NAME = {"cat": "웨이 선생님", "owl": "나이 선생님"}[PRE]
IMG = lambda k: os.path.relpath(os.path.join(HERE, "..", "..", "assets", "preceptor", k + ".png"), HERE)
PRE_IMG = IMG(PRE)

STYLE = f"""<link rel="stylesheet" href="{CSS}"><style>
:root{{--bg:#E8F8F2;--mint:#40B29A;--mint2:#7FD3BD;--soft:#E8F8F2;--ink:#223A34;--sub:#5F6E69;--line:#CDEBDF;--warn:#E0674F}}
body{{background:#fff}}
.card{{width:1080px;height:1350px;background:var(--bg);position:relative;overflow:hidden;padding:0;margin:0}}
.panel{{position:absolute;left:60px;right:60px;top:60px;bottom:84px;background:#fff;border-radius:70px;overflow:hidden;padding:64px 70px 0;text-align:center}}
.label{{font-size:40px;font-weight:900;color:var(--mint);letter-spacing:.01em;line-height:1}}
.ep{{font-size:26px;font-weight:700;color:var(--sub);margin-top:14px}}
.pgno{{position:absolute;left:0;right:0;bottom:30px;text-align:center;font-size:36px;font-weight:900;color:var(--mint)}}
.site{{position:absolute;left:0;right:0;bottom:28px;text-align:center;font-size:26px;font-weight:700;color:var(--sub)}}
.body{{text-align:center}}
h1{{font-size:88px;font-weight:900;line-height:1.2;color:var(--ink);letter-spacing:-.02em;margin-top:44px}}
h1 b{{color:var(--mint);font-weight:900}}
h2{{font-size:64px;font-weight:900;line-height:1.22;color:var(--ink);letter-spacing:-.02em;margin-top:30px}}
h2 .no{{color:var(--mint)}}
.lead{{font-size:40px;font-weight:700;color:var(--sub);line-height:1.45;margin-top:26px}}
.kick{{font-size:36px;font-weight:900;color:var(--mint);margin-top:34px}}
.kick + h1{{margin-top:10px}}
.lead.s{{font-size:32px;margin-top:16px}}
.rows{{margin-top:34px;text-align:left;display:flex;flex-direction:column;gap:16px}}
.row{{background:var(--soft);border-radius:30px;padding:22px 32px;display:flex;gap:24px;align-items:center}}
.row .n{{flex:0 0 64px;height:64px;border-radius:50%;background:var(--mint);color:#fff;font-size:34px;font-weight:900;display:flex;align-items:center;justify-content:center}}
.row .t{{font-size:36px;font-weight:900;color:var(--ink);line-height:1.25}}
.row .t small{{display:block;font-size:27px;font-weight:500;color:var(--sub);margin-top:6px;line-height:1.4}}
.ex{{background:#fff;border:3px solid var(--line);border-radius:30px;padding:20px 30px;margin-top:14px;text-align:left}}
.ex .k{{font-size:34px;font-weight:900;color:var(--mint)}}
.ex .k span{{color:var(--ink)}}
.ex p{{font-size:29px;line-height:1.5;color:var(--ink);margin-top:8px}}
.ex p b{{color:var(--mint)}}
.two{{display:flex;gap:18px;margin-top:24px;text-align:left}}
.two > div{{flex:1;background:var(--soft);border-radius:30px;padding:26px 28px}}
.two h3{{font-size:34px;font-weight:900;color:var(--mint)}}
.two .big{{font-size:56px;font-weight:900;color:var(--ink);margin:6px 0 8px}}
.two p{{font-size:26px;line-height:1.45;color:var(--ink)}}
.note{{font-size:27px;font-weight:700;color:var(--sub);margin-top:20px;line-height:1.45;background:var(--soft);border-radius:24px;padding:16px 24px}}
.note.warn{{color:var(--warn);background:#FCEBE6}}
.note b{{color:var(--ink)}}
.rows.tight{{gap:12px;margin-top:26px}}
.rows.tight .row{{padding:16px 28px}}
.rows.tight .n{{flex-basis:56px;height:56px;font-size:30px}}
.rows.tight .t{{font-size:33px}}
.rows.tight .t small{{font-size:25px;margin-top:2px}}
.corner.sm{{height:200px}}
.corner.sm img{{height:200px}}
.corner.sm .say{{margin-bottom:40px;padding:16px 24px}}
.corner.sm .say p{{font-size:26px}}
.chk{{background:var(--soft);border-radius:30px;padding:26px 36px;margin-top:30px;text-align:left;font-size:31px;line-height:1.62;color:var(--ink)}}
.chk b{{color:var(--mint)}}
/* 프리셉터 */
.stage{{position:absolute;left:0;right:0;bottom:96px;height:440px}}
.stage img{{position:absolute;bottom:0;object-fit:contain}}
.corner{{position:absolute;left:70px;right:70px;bottom:96px;height:250px;display:flex;align-items:flex-end;gap:16px}}
.corner img{{height:250px;flex:0 0 auto}}
.say{{position:relative;flex:1;background:#fff;border:3px solid var(--mint);border-radius:32px;padding:20px 28px;text-align:left;margin-bottom:60px}}
.say small{{display:block;font-size:24px;font-weight:900;color:var(--mint);margin-bottom:4px}}
.say p{{font-size:28px;line-height:1.45;color:var(--ink);font-weight:500}}
.say:after{{content:"";position:absolute;right:-17px;bottom:34px;width:28px;height:28px;background:#fff;border-right:3px solid var(--mint);border-top:3px solid var(--mint);transform:rotate(45deg)}}
.say.r:after{{right:auto;left:-17px;border-right:0;border-top:0;border-left:3px solid var(--mint);border-bottom:3px solid var(--mint)}}
.cta{{display:flex;gap:14px;margin-top:22px}}
.cta span{{flex:1;text-align:center;background:var(--mint);color:#fff;font-weight:900;font-size:28px;padding:18px 0;border-radius:24px}}
.cta span.l{{background:#fff;color:var(--mint);border:3px solid var(--mint)}}
.limit{{position:absolute;left:0;right:0;height:0}}
</style>"""


def top():
    return f'<div class="label">NURSE WAY</div><div class="ep">{EP}</div>'


def bottom(i, stage_top):
    return (f'<div class="limit" style="bottom:{stage_top}px"></div>'
            f'<div class="pgno">{i} / {N}</div>')


def card(i, inner, extra="", stage_top=350):
    return (f'<div class="card"><div class="panel">{top()}<div class="body">{inner}</div>{extra}'
            f'{bottom(i, stage_top)}</div><div class="site">{SITE}</div></div>')


def corner(text, title=None, sm=False):
    t = title or f"{PRE_NAME} 한마디"
    return (f'<div class="corner{" sm" if sm else ""}"><div class="say"><small>{t}</small><p>{text}</p></div>'
            f'<img src="{PRE_IMG}" alt=""></div>')


def row(n, t, s):
    return f'<div class="row"><span class="n">{n}</span><div class="t">{t}<small>{s}</small></div></div>'


def ex(no, k, text):
    return f'<div class="ex"><div class="k">{no} <span>{k}</span></div><p>{text}</p></div>'


PAGES = {}

PAGES["01"] = card(1, """
<div class="kick">신규간호사라면 꼭 알아야 할</div>
<h1>하이플로 처방<br><b>50L · 40%</b>,<br>무슨 뜻일까요?</h1>
<p class="lead">L와 FiO₂, 헷갈리지 않게 정리!</p>
""", extra=f"""<div class="stage">
<img src="{IMG('cat')}" style="left:80px;height:360px" alt="">
<img src="{IMG('owl')}" style="right:80px;height:420px" alt="">
<div class="say" style="position:absolute;left:250px;right:385px;bottom:240px;margin:0;padding:18px 24px">
<small>{PRE_NAME}</small><p>숫자 두 개,<br>하는 일이 달라요!</p></div>
</div>""", stage_top=540)

PAGES["02"] = card(2, f"""
<h2><span class="no">01</span> 하이플로는 어떤 장비?</h2>
<div class="rows">
{row(1, "따뜻하고 촉촉한 산소", "가열 · 가습해서 코로 많이 흘려 넣어요")}
{row(2, "L = 유량", "1분에 얼마나 많이 흘려 보낼지")}
{row(3, "FiO₂ = 산소 농도", "그 기체 중 산소가 몇 %인지")}
{row(4, "둘을 따로 맞춰요", "일반 비강 캐뉼라와 가장 다른 점!")}
</div>
""", extra=corner("50L · 40%는 <b>1분에 50L</b>를 흘려 주고, 그중 <b>산소가 40%</b>라는 뜻이에요.", sm=True), stage_top=296)

PAGES["03"] = card(3, f"""
<h2><span class="no">02</span> L(유량)는 무슨 일을 할까?</h2>
{ex("1", "들이쉬는 양을 채워요", "숨찬 환자는 빨리 크게 들이쉬어요. 그보다 많이 흘려 주면 <b>바깥 공기가 덜 섞여</b> 맞춘 농도 그대로 들어가요.")}
{ex("2", "날숨 기체를 씻어 내요", "코 · 목에 남은 이산화탄소를 밀어내 <b>숨쉬기가 편해져요</b>.")}
{ex("3", "살짝 압력이 생겨요", "입을 다물면 약한 양압(PEEP 비슷한 효과)이 생겨요.")}
""", extra=corner("성인은 보통 <b>30~60 L/min</b> 범위에서 처방해요. 숫자는 꼭 <b>처방대로</b>!", f"{PRE_NAME}의 근거 한 줄", sm=True), stage_top=296)

PAGES["04"] = card(4, f"""
<h2><span class="no">03</span> FiO₂(산소 농도)는?</h2>
<div class="rows tight">
{row("%", "21% ~ 100%", "21%는 그냥 공기, 100%는 산소만")}
{row("↑", "산소화를 결정해요", "SpO₂를 맞추는 숫자예요")}
{row("!", "높을수록 산소가 많이 필요한 상태", "FiO₂가 계속 오르면 꼭 보고해요")}
</div>
<div class="two" style="margin-top:18px">
<div><h3>일반 비강 캐뉼라</h3><p>L만 맞춰요. L를 올리면 농도도 <b>같이</b> 바뀌고, 숨 쉬는 양에 따라 들쑥날쑥해요.</p></div>
<div><h3>하이플로</h3><p>L와 FiO₂를 <b>따로</b> 맞춰요. 처방한 농도가 비교적 <b>그대로</b> 들어가요.</p></div>
</div>
""", extra=corner("그래서 하이플로 처방은 <b>숫자가 꼭 두 개</b>예요.", sm=True), stage_top=296)

PAGES["05"] = card(5, f"""
<h2><span class="no">04</span> 간호사는 이렇게 봐요</h2>
{ex("1", "환자 상태", "SpO₂ · 호흡수 · 숨찬 모습 · 보조근 사용")}
{ex("2", "설정 확인", "처방한 L · FiO₂ · 온도가 화면과 같은지")}
{ex("3", "캐뉼라 · 가습 · 피부", "콧구멍을 꽉 막지 않는 크기, 물 챔버 물 · 관 속 물 고임, 코 · 귀 뒤 눌림")}
<p class="note warn" style="margin-top:14px">설정을 바꾸거나 줄이는 순서는 <b>처방과 병원 프로토콜</b>을 따라요.</p>
""", extra=corner("숫자보다 <b>환자 숨소리</b>를 먼저 봐요.", sm=True), stage_top=296)

PAGES["06"] = card(6, f"""
<h2><span class="no">05</span> 한 장 정리</h2>
<div class="chk" style="padding:18px 30px;font-size:28px;margin-top:22px">
<b>L</b> 1분에 흘려 주는 양 → 숨쉬기 편하게<br>
<b>FiO₂</b> 산소 농도 21~100% → SpO₂ 맞추기<br>
<b>하이플로</b> 둘을 따로 맞춰요<br>
<b>50L · 40%</b> 1분에 50L, 그중 산소 40%<br>
<b>할 일</b> 환자 → 설정 → 캐뉼라 · 가습 · 피부
</div>
<p class="note" style="margin-top:12px;color:var(--ink)">도움이 됐다면 <b style="color:var(--mint)">저장</b>해 두고, <b style="color:var(--mint)">동기들에게도 공유</b>해 주세요!</p>
<div class="cta" style="margin-top:12px"><span class="l">저장해 두기</span><span class="l">동기에게 공유하기</span><span>팔로우</span></div>
<p class="note" style="margin-top:12px;background:none;padding:0;color:var(--ink)"><b style="color:var(--mint)">널스웨이</b>를 팔로우하고 매일매일 올라오는 꿀팁 받아 가세요!<br><span style="color:var(--sub)">다음 꿀팁 → <b style="color:var(--mint)">수혈 시작하고 15분, 곁에 있어야 하는 이유</b></span></p>
""", extra=corner("헷갈리면 <b>숫자 두 개</b>만 기억해요!", sm=True), stage_top=296)


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)


main()
