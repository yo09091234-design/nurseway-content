"""널스웨이 신규간호사 꿀팁 #7 '검사 전 금식 안내' — 새 민트 스타일(style-2027)
(2026-12-23 사용자: 리뉴얼부터 번호를 1번으로 새로 시작. 시리즈 이름 '신규간호사 꿀팁', 폴더는 tip-epNN, 마지막 장에 저장·동기 공유 문구)
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
다음 편은 이 파일과 render.js를 복사해 EP·PRE·PAGES만 바꾸면 돼요. 기준: ../../style-2027/README.md"""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규간호사 꿀팁 #15"
# 프리셉터: 홀수 편 웨이 선생님(고양이), 짝수 편 나이 선생님(부엉이). 그림은 변형 없이 ../../assets/preceptor/
PRE = "cat"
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
<h1>"자정부터 금식",<br><b>물도</b> 안 될까요?</h1>
<p class="lead">검사 · 수술 전 금식 안내,<br>시간 기준부터 알고 가요</p>
""", extra=f"""<div class="stage">
<img src="{IMG('cat')}" style="left:80px;height:420px" alt="">
<img src="{IMG('owl')}" style="right:90px;height:360px" alt="">
<div class="say r" style="position:absolute;left:370px;right:345px;bottom:250px;margin:0;padding:18px 24px">
<small>{PRE_NAME}</small><p>몇 시부터인지가<br>핵심이에요!</p></div>
</div>""", stage_top=540)

PAGES["02"] = card(2, f"""
<h2><span class="no">01</span> 금식은 왜 할까?</h2>
<div class="rows tight">
{row(1, "흡인 막기", "마취 · 진정 중 위 내용물이 폐로 넘어가지 않게")}
{row(2, "검사 결과 정확하게", "공복 혈당 · 지질 검사처럼 먹으면 바뀌는 검사")}
{row(3, "잘 보이게", "내시경 · 일부 영상 검사에서 시야 확보")}
</div>
<p class="note" style="margin-top:20px">이유를 알면 <b>“왜 굶어야 해요?”</b> 질문에도 바로 답할 수 있어요.</p>
<p class="note" style="margin-top:12px">너무 오래 굶기면 <b>탈수 · 저혈당 · 불편감</b>이 생길 수 있어요.</p>
""", extra=corner("금식도 <b>길면 길수록 좋은 건 아니에요.</b>", sm=True), stage_top=296)

PAGES["03"] = card(3, f"""
<h2><span class="no">02</span> 금식 시간 2 · 6 · 8</h2>
<p class="lead s">마취 · 진정을 받는 성인 기준</p>
<div class="rows tight">
{row("2h", "맑은 물 2시간 전까지", "물 · 이온음료 · 과육 없는 주스 · 블랙커피 (우유 ✕)")}
{row("6h", "가벼운 식사 6시간 전까지", "토스트 · 죽처럼 가벼운 음식")}
{row("8h", "기름진 음식 · 고기 8시간 전까지", "튀김 · 고기는 위에 오래 머물러요")}
</div>
{ex("?", "그럼 “자정부터 금식”은?", "외우기 쉬운 예전 방식이에요. 지침은 <b>음식마다 시간</b>으로 나눠요.")}
""", extra=corner("미국마취과학회(ASA) 수술 전 금식 지침 기준이에요.", f"{PRE_NAME}의 근거 한 줄", sm=True), stage_top=296)

PAGES["04"] = card(4, f"""
<h2><span class="no">03</span> 검사마다 달라요</h2>
{ex("1", "혈액검사", "공복 혈당 · 지질 검사는 보통 <b>8~12시간</b> 공복이에요. 모든 피검사가 금식은 아니에요.")}
{ex("2", "위내시경", "보통 <b>전날 저녁 이후</b> 금식하고, 물도 정해진 시간부터 멈춰요.")}
{ex("3", "조영제 CT · 시술", "병원 · 검사실마다 기준이 달라요. <b>안내문</b>을 꼭 확인해요.")}
<p class="note" style="margin-top:16px">헷갈리면 <b>처방 · 검사실 안내문</b>이 우선이에요.</p>
""", extra=corner("검사실에 <b>전화 한 통</b>이면 정확해요.", sm=True), stage_top=296)

PAGES["05"] = card(5, f"""
<h2><span class="no">04</span> 간호사가 챙길 것</h2>
<div class="rows tight">
{row(1, "시간을 숫자로 안내", "“밥은 밤 12시까지, 물은 새벽 6시까지예요”")}
{row(2, "먹는 약 확인", "어떤 약은 물 조금과 먹고, 어떤 약은 쉬어요")}
{row(3, "당뇨약 · 인슐린", "굶으면 저혈당 위험, 조정 처방 · 혈당 확인")}
{row(4, "검사가 늦어지면", "수액 · 혈당 다시 보고, 금식 풀 시점 확인")}
</div>
<p class="note" style="margin-top:18px">침대 머리맡에 <b>금식 표시</b>를 붙여 두면 보호자도 알아요.</p>
""", extra=corner("검사 끝나면 <b>언제부터 먹어도 되는지</b>도 꼭 확인!", sm=True), stage_top=296)

PAGES["06"] = card(6, f"""
<h2><span class="no">05</span> 한 장 정리</h2>
<div class="chk" style="padding:18px 30px;font-size:28px;margin-top:22px">
<b>왜</b> 흡인 예방 · 정확한 결과 · 시야 확보<br>
<b>2 · 6 · 8</b> 맑은 물 · 가벼운 식사 · 기름진 음식<br>
<b>검사마다</b> 처방 · 검사실 안내문이 우선<br>
<b>약</b> 먹는 약 · 당뇨약 · 인슐린 처방 확인<br>
<b>늦어지면</b> 수액 · 혈당 · 금식 해제 시점
</div>
<p class="note" style="margin-top:12px;color:var(--ink)">도움이 됐다면 <b style="color:var(--mint)">저장</b>해 두고, <b style="color:var(--mint)">동기들에게도 공유</b>해 주세요!</p>
<div class="cta" style="margin-top:12px"><span class="l">저장해 두기</span><span class="l">동기에게 공유하기</span><span>팔로우</span></div>
<p class="note" style="margin-top:12px;background:none;padding:0;color:var(--ink)"><b style="color:var(--mint)">널스웨이</b>를 팔로우하고 매일매일 올라오는 꿀팁 받아 가세요!<br><span style="color:var(--sub)">다음 꿀팁 → <b style="color:var(--mint)">수액 이름 읽는 법 (5DW · N/S · H/S · 하트만)</b></span></p>
""", extra=corner("금식 기준은 <b>처방과 병원 프로토콜</b>대로!", sm=True), stage_top=296)


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)


main()
