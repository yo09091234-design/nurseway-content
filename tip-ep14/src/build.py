"""널스웨이 신규간호사 꿀팁 #7 '인공호흡기 화면 FiO2 · PEEP · TV · RR' — 새 민트 스타일(style-2027)
(2026-12-23 사용자: 리뉴얼부터 번호를 1번으로 새로 시작. 시리즈 이름 '신규간호사 꿀팁', 폴더는 tip-epNN, 마지막 장에 저장·동기 공유 문구)
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
다음 편은 이 파일과 render.js를 복사해 EP·PRE·PAGES만 바꾸면 돼요. 기준: ../../style-2027/README.md"""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규간호사 꿀팁 #14"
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
.bigq p{{font-size:31px;line-height:1.5}}
.bigq p+p{{margin-top:26px!important}}
.cmp p{{font-size:31px;line-height:1.4}}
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
<h1>벤틸레이터 화면,<br>숫자가 <b>너무 많죠?</b></h1>
<p class="lead">FiO2 · PEEP · TV · RR<br>네 개만 먼저 읽어요</p>
""", extra=f"""<div class="stage">
<img src="{IMG('cat')}" style="left:80px;height:420px" alt="">
<img src="{IMG('owl')}" style="right:90px;height:360px" alt="">
<div class="say" style="position:absolute;left:360px;right:330px;bottom:250px;margin:0;padding:18px 24px">
<small>{PRE_NAME}</small><p>네 개만 알면<br>화면이 보여요!</p></div>
</div>""", stage_top=540)

PAGES["02"] = card(2, f"""
<h2><span class="no">01</span> FiO2 = 산소 농도</h2>
<div class="two" style="margin-top:22px">
<div><h3>21%</h3><div class="big" style="font-size:44px">그냥 공기</div><p>우리가 숨 쉬는 공기의 산소 농도예요.</p></div>
<div><h3>100%</h3><div class="big" style="font-size:44px">순수 산소</div><p>위급할 때 잠깐 올리기도 해요.</p></div>
</div>
{ex("예", "FiO2 40%", "공기(21%)보다 산소가 <b>약 2배</b> 들어가는 거예요.")}
<p class="note" style="margin-top:16px">높은 농도를 오래 쓰면 폐에 부담이라, <b>목표 SpO2에 맞춰 낮춰</b> 가요.</p>
<p class="note" style="margin-top:12px">하이플로의 FiO2(꿀팁 #4)와 <b>같은 뜻</b>이에요.</p>
""", extra=corner("FiO2가 높다 = <b>산소가 많이 필요한</b> 환자예요.", sm=True), stage_top=296)

PAGES["03"] = card(3, f"""
<h2><span class="no">02</span> PEEP = 남겨 두는 압력</h2>
{ex("뜻", "숨을 다 내쉰 뒤에도 남는 압력", "폐포가 <b>쪼그라들지 않게</b> 살짝 받쳐 줘요. 단위는 cmH2O예요.")}
{ex("올리면", "산소화가 좋아질 수 있어요", "닫혀 있던 폐포가 열려 산소가 더 잘 들어가요.")}
{ex("주의", "혈압이 떨어질 수 있어요", "가슴 속 압력이 올라 심장으로 돌아오는 피가 줄 수 있어요.")}
<p class="note" style="margin-top:16px">회로를 열면 <b>PEEP이 빠져요.</b> 그래서 폐쇄식 흡인을 쓰기도 해요.</p>
""", extra=corner("PEEP을 바꾼 뒤엔 <b>혈압 · SpO2</b>를 같이 봐요.", sm=True), stage_top=296)

PAGES["04"] = card(4, f"""
<h2><span class="no">03</span> TV = 한 번에 넣는 양</h2>
<div class="two" style="margin-top:22px">
<div><h3>단위</h3><div class="big" style="font-size:48px">mL</div><p>한 번 숨 쉴 때 들어가는 공기 양이에요.</p></div>
<div><h3>폐 보호 기준</h3><div class="big" style="font-size:48px">6~8 mL/kg</div><p>실제 체중이 아니라 <b>키로 계산한 예상 체중</b>으로!</p></div>
</div>
{ex("예", "키 170 cm 남성", "예상 체중 = 50 + 0.91 × (170 − 152.4) ≈ <b>66 kg</b><br>→ TV 약 <b>400~530 mL</b> (여성은 50 대신 45.5)")}
<p class="note" style="margin-top:16px">설정 TV와 <b>측정 TV</b>가 크게 다르면 새는 곳(커프 · 회로)을 확인해요.</p>
""", extra=corner("미국 ARDS 연구 네트워크의 폐 보호 환기 기준이에요.", f"{PRE_NAME}의 근거 한 줄", sm=True), stage_top=296)

PAGES["05"] = card(5, f"""
<h2><span class="no">04</span> RR = 1분에 몇 번</h2>
<div class="rows tight">
{row(1, "설정 RR", "기계가 최소로 넣어 주는 횟수")}
{row(2, "측정 RR (total)", "환자가 스스로 더 쉬면 설정보다 커져요")}
{row(3, "분당 환기량", "TV × RR = 1분 동안 들어가는 양")}
</div>
{ex("예", "TV 450 mL × RR 14회", "= 약 <b>6.3 L/min</b>")}
<p class="note" style="margin-top:16px">측정 RR이 갑자기 늘면 <b>통증 · 불안 · 숨참</b>을 먼저 살펴요.</p>
""", extra=corner("근무 시작 때 <b>설정값을 처방과</b> 비교해요.", sm=True), stage_top=296)

PAGES["06"] = card(6, f"""
<h2><span class="no">05</span> 한 장 정리</h2>
<div class="chk" style="padding:18px 30px;font-size:28px;margin-top:22px">
<b>FiO2</b> 산소 농도 21~100% · 목표 SpO2에 맞춰<br>
<b>PEEP</b> 남겨 두는 압력 · 올리면 혈압 확인<br>
<b>TV</b> 한 번 양 · 예상 체중 6~8 mL/kg<br>
<b>RR</b> 1분 횟수 · 설정 vs 측정<br>
<b>확인</b> 설정값 = 처방 · 측정값 기록
</div>
<p class="note" style="margin-top:12px;color:var(--ink)">도움이 됐다면 <b style="color:var(--mint)">저장</b>해 두고, <b style="color:var(--mint)">동기들에게도 공유</b>해 주세요!</p>
<div class="cta" style="margin-top:12px"><span class="l">저장해 두기</span><span class="l">동기에게 공유하기</span><span>팔로우</span></div>
<p class="note" style="margin-top:12px;background:none;padding:0;color:var(--ink)"><b style="color:var(--mint)">널스웨이</b>를 팔로우하고 매일매일 올라오는 꿀팁 받아 가세요!<br><span style="color:var(--sub)">다음 꿀팁 → <b style="color:var(--mint)">검사 전 금식 안내</b></span></p>
""", extra=corner("설정 변경은 <b>처방과 병원 프로토콜</b>대로!", sm=True), stage_top=296)


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)


main()
