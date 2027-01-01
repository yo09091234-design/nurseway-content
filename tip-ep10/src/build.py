"""널스웨이 신규간호사 꿀팁 #7 '혈액검사 결과로 수혈제제 고르기' — 새 민트 스타일(style-2027)
(2026-12-23 사용자: 리뉴얼부터 번호를 1번으로 새로 시작. 시리즈 이름 '신규간호사 꿀팁', 폴더는 tip-epNN, 마지막 장에 저장·동기 공유 문구)
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
다음 편은 이 파일과 render.js를 복사해 EP·PRE·PAGES만 바꾸면 돼요. 기준: ../../style-2027/README.md"""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규간호사 꿀팁 #10"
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
.formula{{background:var(--soft);border-radius:36px;padding:34px 30px;margin-top:30px}}
.formula .f{{font-size:50px;font-weight:900;color:var(--ink);line-height:1.35}}
.formula .f b{{color:var(--mint)}}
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
<h1>검사 결과 보면<br><b>어떤 피</b>가 올지<br>보여요</h1>
<p class="lead">혈액검사 결과로 수혈제제 고르기</p>
""", extra=f"""<div class="stage">
<img src="{IMG('cat')}" style="left:80px;height:420px" alt="">
<img src="{IMG('owl')}" style="right:90px;height:360px" alt="">
<div class="say" style="position:absolute;left:360px;right:330px;bottom:250px;margin:0;padding:18px 24px">
<small>{PRE_NAME}</small><p>검사 하나에<br>제제 하나!</p></div>
</div>""", stage_top=540)

PAGES["02"] = card(2, f"""
<h2><span class="no">01</span> 한눈에 짝 맞추기</h2>
<div class="rows tight">
{row(1, "Hb ↓ → 적혈구(RBC)", "산소를 나르는 힘이 부족할 때")}
{row(2, "PLT ↓ → 혈소판", "피가 처음 뭉치는 힘이 부족할 때")}
{row(3, "PT · INR ↑ → 신선동결혈장(FFP)", "응고인자가 부족할 때")}
{row(4, "피브리노겐 ↓ → 동결침전제제", "피브리노겐을 모아 담은 제제")}
</div>
<p class="note" style="margin-top:18px">수혈은 <b>숫자 + 환자 상태(출혈 · 증상 · 시술)</b>를 같이 보고 결정해요.</p>
""", extra=corner("검사 이름을 보면 <b>올 제제가 먼저</b> 떠올라요.", sm=True), stage_top=296)

PAGES["03"] = card(3, f"""
<h2><span class="no">02</span> Hb와 적혈구</h2>
<div class="two" style="margin-top:22px">
<div><h3>보통 기준</h3><div class="big">7 g/dL</div><p>상태가 안정된 입원 성인은 7 미만이면 고려해요.</p></div>
<div><h3>더 높게 보기도</h3><div class="big">7.5~8</div><p>심장 수술 · 정형외과 수술 · 심혈관 질환이 있을 때</p></div>
</div>
{ex("+", "1단위 주면 얼마나 오를까?", "출혈이 없는 성인이면 보통 <b>Hb 약 1 g/dL</b> 올라요. 수혈 뒤 다시 검사해 확인해요.")}
<p class="note" style="margin-top:16px">빠르게 출혈 중이면 <b>숫자를 기다리지 않아요.</b> 활력징후 · 증상을 바로 보고해요.</p>
""", extra=corner("미국혈액은행협회(AABB) 적혈구 수혈 지침 기준이에요.", f"{PRE_NAME}의 근거 한 줄", sm=True), stage_top=296)

PAGES["04"] = card(4, f"""
<h2><span class="no">03</span> PLT와 혈소판</h2>
<div class="rows tight">
{row(1, "10,000 미만", "출혈 없는 예방 수혈 · 누를 수 있는 곳 중심정맥관 삽입 전")}
{row(2, "20,000 미만", "요추천자 · 위험이 낮은 영상의학 시술 전")}
{row(3, "50,000 미만", "수술 · 큰 시술 전, 또는 출혈 중")}
</div>
<p class="note" style="margin-top:18px">결과지에는 <b>10 × 10³/µL</b>처럼 나와요. 10이면 10,000이에요.</p>
<p class="note warn" style="margin-top:12px">2025년 AABB 지침 기준이에요. <b>예전 지침 · 병원마다</b> 숫자가 다를 수 있어요.</p>
""", extra=corner("단위를 헷갈리면 <b>0이 세 개</b> 차이 나요!", sm=True), stage_top=296)

PAGES["05"] = card(5, f"""
<h2><span class="no">04</span> INR · 피브리노겐</h2>
{ex("FFP", "PT · INR이 높을 때", "보통 <b>INR 1.5 이상 + 출혈</b>이 있거나 시술을 앞두고 있을 때 고려해요.")}
{ex("Cryo", "피브리노겐이 낮을 때", "보통 <b>100 mg/dL 미만 + 출혈</b>일 때 동결침전제제를 고려해요.")}
<p class="note" style="margin-top:16px">FFP · 동결침전제제는 <b>녹이는 시간</b>이 필요해요. 불출까지 걸리는 시간도 생각해요.</p>
<p class="note" style="margin-top:12px">와파린 효과를 되돌릴 땐 <b>비타민 K</b>나 다른 응고인자 제제를 쓰기도 해요.</p>
""", extra=corner("INR이 조금 높다고 <b>무조건 FFP는 아니에요.</b>", sm=True), stage_top=296)

PAGES["06"] = card(6, f"""
<h2><span class="no">05</span> 한 장 정리</h2>
<div class="chk" style="padding:18px 30px;font-size:28px;margin-top:22px">
<b>Hb</b> 7 미만 → 적혈구 (심장 · 수술 7.5~8)<br>
<b>PLT</b> 1만 · 2만 · 5만 → 혈소판<br>
<b>INR</b> 1.5 이상 + 출혈 · 시술 → FFP<br>
<b>피브리노겐</b> 100 미만 + 출혈 → 동결침전제제<br>
<b>항상</b> 숫자 + 환자 상태 같이 보기
</div>
<p class="note" style="margin-top:12px;color:var(--ink)">도움이 됐다면 <b style="color:var(--mint)">저장</b>해 두고, <b style="color:var(--mint)">동기들에게도 공유</b>해 주세요!</p>
<div class="cta" style="margin-top:12px"><span class="l">저장해 두기</span><span class="l">동기에게 공유하기</span><span>팔로우</span></div>
<p class="note" style="margin-top:12px;background:none;padding:0;color:var(--ink)"><b style="color:var(--mint)">널스웨이</b>를 팔로우하고 매일매일 올라오는 꿀팁 받아 가세요!<br><span style="color:var(--sub)">다음 꿀팁 → <b style="color:var(--mint)">신규가 자주 혼나는 순간 5</b></span></p>
""", extra=corner("수혈 기준은 <b>처방과 병원 프로토콜</b>대로!", sm=True), stage_top=296)


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)


main()
