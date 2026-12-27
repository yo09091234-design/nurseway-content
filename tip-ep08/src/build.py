"""널스웨이 신규간호사 꿀팁 #7 '저혈당 15-15 규칙' — 새 민트 스타일(style-2027)
(2026-12-23 사용자: 리뉴얼부터 번호를 1번으로 새로 시작. 시리즈 이름 '신규간호사 꿀팁', 폴더는 tip-epNN, 마지막 장에 저장·동기 공유 문구)
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
다음 편은 이 파일과 render.js를 복사해 EP·PRE·PAGES만 바꾸면 돼요. 기준: ../../style-2027/README.md"""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규간호사 꿀팁 #8"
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
<h1>혈당 <b>62</b>,<br>지금 뭐부터<br>해야 할까요?</h1>
<p class="lead">저혈당이면 바로 쓰는 <b style="color:var(--mint)">15-15 규칙</b></p>
""", extra=f"""<div class="stage">
<img src="{IMG('cat')}" style="left:80px;height:420px" alt="">
<img src="{IMG('owl')}" style="right:90px;height:360px" alt="">
<div class="say" style="position:absolute;left:360px;right:330px;bottom:250px;margin:0;padding:18px 24px">
<small>{PRE_NAME}</small><p>숫자 두 개만<br>기억해요!</p></div>
</div>""", stage_top=540)

PAGES["02"] = card(2, f"""
<h2><span class="no">01</span> 몇부터 저혈당일까?</h2>
<div class="rows">
{row(1, "70 mg/dL 미만", "1단계 · 바로 당을 먹여요")}
{row(2, "54 mg/dL 미만", "2단계 · 증상이 없어도 꼭 치료해요")}
{row(3, "의식 · 행동 변화", "3단계 · 숫자와 상관없이 다른 사람 도움이 필요해요")}
</div>
<p class="note" style="margin-top:22px">이런 증상도 신호예요: <b>식은땀 · 떨림 · 두근거림 · 배고픔 · 멍함</b></p>
""", extra=corner("증상이 있으면 <b>바로 혈당부터</b> 재요.", sm=True), stage_top=296)

PAGES["03"] = card(3, f"""
<h2><span class="no">02</span> 15-15 규칙</h2>
<div class="two" style="margin-top:22px">
<div><h3>먼저</h3><div class="big">15 g</div><p>빨리 흡수되는 당을 먹여요. (미국당뇨병학회는 15~20 g)</p></div>
<div><h3>그리고</h3><div class="big">15 분</div><p>15분 뒤 혈당을 다시 재요.</p></div>
</div>
{ex("→", "아직 70 미만이면", "<b>15 g 한 번 더</b> 주고 15분 뒤 다시 재요.")}
{ex("→", "70 이상으로 오르면", "식사나 간식으로 <b>다시 떨어지지 않게</b> 해요.")}
""", extra=corner("미국당뇨병학회(ADA) 진료지침에 나온 방법이에요.", f"{PRE_NAME}의 근거 한 줄", sm=True), stage_top=296)

PAGES["04"] = card(4, f"""
<h2><span class="no">03</span> 15 g은 얼마만큼?</h2>
{ex("1", "포도당 정제 4알", "1알 4 g짜리 기준이에요.")}
{ex("2", "주스 · 일반 탄산음료 반 컵", "약 120 mL. <b>제로 · 다이어트 음료는 안 돼요.</b>")}
{ex("3", "설탕 · 꿀 1큰술", "물에 타서 마셔도 돼요.")}
<p class="note warn" style="margin-top:18px">초콜릿 · 우유처럼 <b>지방이 많은 건 느려요.</b> 아카보스를 드시는 분은 설탕 대신 <b>포도당</b>으로!</p>
""", extra=corner("병동 저혈당 세트 위치를 <b>미리 알아 두면</b> 좋아요.", sm=True), stage_top=296)

PAGES["05"] = card(5, f"""
<h2><span class="no">04</span> 삼키지 못한다면?</h2>
<div class="rows tight">
{row(1, "입으로 주지 않아요", "의식 저하 · 금식 · 삼킴 곤란이면 흡인 위험")}
{row(2, "바로 노티", "처방 · 프로토콜대로 IV 포도당이나 글루카곤")}
{row(3, "15분 뒤 다시 재기", "오를 때까지 반복해서 확인해요")}
{row(4, "원인 찾고 기록", "인슐린 시간 · 식사량 · 금식 · 당뇨약 확인")}
</div>
<p class="note" style="margin-top:22px">금식인데 <b>인슐린이 그대로</b> 들어가거나, <b>포도당 수액이 끊기진</b> 않았는지도 꼭 봐요.</p>
""", extra=corner("오른 뒤에도 <b>다시 떨어질 수 있어요.</b> 한 번 더 재요.", sm=True), stage_top=296)

PAGES["06"] = card(6, f"""
<h2><span class="no">05</span> 한 장 정리</h2>
<div class="chk" style="padding:18px 30px;font-size:28px;margin-top:22px">
<b>기준</b> 70 미만 · 54 미만 · 의식 변화<br>
<b>15 g</b> 정제 4알 · 주스 반 컵 · 설탕 1큰술<br>
<b>15 분</b> 다시 재고, 70 미만이면 반복<br>
<b>오르면</b> 식사 · 간식으로 유지<br>
<b>못 삼키면</b> 노티 → IV 포도당 · 글루카곤
</div>
<p class="note" style="margin-top:12px;color:var(--ink)">도움이 됐다면 <b style="color:var(--mint)">저장</b>해 두고, <b style="color:var(--mint)">동기들에게도 공유</b>해 주세요!</p>
<div class="cta" style="margin-top:12px"><span class="l">저장해 두기</span><span class="l">동기에게 공유하기</span><span>팔로우</span></div>
<p class="note" style="margin-top:12px;background:none;padding:0;color:var(--ink)"><b style="color:var(--mint)">널스웨이</b>를 팔로우하고 매일매일 올라오는 꿀팁 받아 가세요!<br><span style="color:var(--sub)">다음 꿀팁 → <b style="color:var(--mint)">인퓨전 펌프로 mcg/kg/min 맞추는 법</b></span></p>
""", extra=corner("치료 기준은 <b>처방과 병원 프로토콜</b>대로!", sm=True), stage_top=296)


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)


main()
