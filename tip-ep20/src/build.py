"""널스웨이 신규간호사 꿀팁 #20 "간경화 환자에게 티아민을 주는 이유" — 새 민트 스타일(style-2027)
(2026-12-23 사용자: 리뉴얼부터 번호를 1번으로 새로 시작. 시리즈 이름 '신규간호사 꿀팁', 폴더는 tip-epNN, 마지막 장에 저장·동기 공유 문구)
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
다음 편은 이 파일과 render.js를 복사해 EP·PRE·PAGES만 바꾸면 돼요. 기준: ../../style-2027/README.md"""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규간호사 꿀팁 #20"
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
.row .n .sym{{font-size:36px;line-height:1}}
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
<h1>간경화 환자에게<br>왜 <b>티아민</b>을 줄까요?</h1>
<p class="lead">비타민 B1 하나로<br>뇌를 지키는 이유</p>
""", extra=f"""<div class="stage">
<img src="{IMG('cat')}" style="left:80px;height:360px" alt="">
<img src="{IMG('owl')}" style="right:90px;height:420px" alt="">
<div class="say" style="position:absolute;left:345px;right:370px;bottom:250px;margin:0;padding:18px 24px">
<small>{PRE_NAME}</small><p>포도당보다<br>먼저예요!</p></div>
</div>""", stage_top=540)

PAGES["02"] = card(2, f"""
<h2><span class="no">01</span> 왜 모자랄까?</h2>
<p class="lead s">Thiamine(티아민) = 비타민 B1</p>
<div class="rows tight">
{row(1, "잘 못 먹어요", "식욕 저하 · 복수로 배가 불러 영양 섭취가 줄어요")}
{row(2, "간에 못 쌓아 둬요", "간이 나빠지면 비타민을 저장하는 힘도 떨어져요")}
{row(3, "술이 흡수를 막아요", "알코올성 간질환이면 장에서 흡수도 잘 안 돼요")}
</div>
<p class="note" style="margin-top:18px">몸에 쌓아 두는 양이 적어서 <b>금방 바닥나요.</b></p>
""", extra=corner("음주 · 영양 불량이 있으면 <b>더 위험</b>해요."), stage_top=296)

PAGES["03"] = card(3, f"""
<h2><span class="no">02</span> 모자라면 생기는 일</h2>
<p class="lead s">베르니케 뇌병증(Wernicke encephalopathy)</p>
<div class="rows tight">
{row(1, "의식 · 정신 변화", "혼돈 · 졸림 · 기억력 저하")}
{row(2, "비틀거림", "걸음이 불안정해요(운동실조)")}
{row(3, "눈 증상", "눈떨림 · 눈 움직임 이상")}
</div>
<p class="note warn" style="margin-top:18px">세 가지가 <b>다 나오는 경우는 적어요.</b> 하나만 있어도 의심!</p>
""", extra=corner("늦게 치료하면 <b>기억 장애</b>가 남을 수 있어요."), stage_top=296)

PAGES["04"] = card(4, f"""
<h2><span class="no">03</span> 포도당보다 먼저!</h2>
<p class="lead s">순서가 중요한 이유</p>
<div class="formula" style="margin-top:24px"><div class="f">티아민 <b>→</b> 포도당 수액</div></div>
<div class="rows tight">
{row(1, "포도당을 쓰려면 B1이 필요해요", "모자란 채로 포도당이 들어가면 B1이 더 빨리 바닥나요")}
{row(2, "그래서 증상이 갑자기 나빠질 수 있어요", "위험 환자는 티아민 먼저, 포도당은 그다음")}
</div>
<p class="note warn" style="margin-top:16px">단, <b>저혈당</b>이면 포도당을 미루지 않아요. 티아민도 바로 같이!</p>
""", extra=corner("근거: EFNS(현 EAN) 베르니케 뇌병증 지침", f"{PRE_NAME}의 근거 한 줄", sm=True), stage_top=246)

PAGES["05"] = card(5, f"""
<h2><span class="no">04</span> 간호사가 볼 것</h2>
<div class="rows tight">
{row(1, "수액 순서", "5DW 같은 포도당 수액 전에 티아민 처방 확인")}
{row(2, "의식 변화 구분", "간성뇌증만 생각하지 말고 베르니케도 함께")}
{row(3, "걸음 · 눈", "비틀거림 · 눈떨림이 새로 보이면 보고")}
{row(4, "영양 상태", "먹는 양 · 음주력 · 체중 변화 기록")}
</div>
""", extra=corner("의식이 달라지면 <b>바로 보고</b>해요!"), stage_top=296)

PAGES["06"] = card(6, f"""
<h2><span class="no">05</span> 한 장 정리</h2>
<div class="chk" style="padding:18px 30px;font-size:28px;margin-top:22px">
<b>티아민</b> 비타민 B1, 간경화 · 음주면 쉽게 부족<br>
<b>모자라면</b> 베르니케 뇌병증 (혼돈 · 비틀거림 · 눈)<br>
<b>순서</b> 티아민 먼저 → 포도당 수액<br>
<b>구분</b> 간성뇌증 말고 베르니케도 생각<br>
<b>용량</b> 처방과 병원 프로토콜대로
</div>
<p class="note" style="margin-top:12px;color:var(--ink)">도움이 됐다면 <b style="color:var(--mint)">저장</b>해 두고, <b style="color:var(--mint)">동기들에게도 공유</b>해 주세요!</p>
<div class="cta" style="margin-top:12px"><span class="l">저장해 두기</span><span class="l">동기에게 공유하기</span><span>팔로우</span></div>
<p class="note" style="margin-top:12px;background:none;padding:0;color:var(--ink)"><b style="color:var(--mint)">널스웨이</b>를 팔로우하고 매일매일 올라오는 꿀팁 받아 가세요!<br><span style="color:var(--sub)">다음 꿀팁 → <b style="color:var(--mint)">락툴로오스 경구 vs 관장, 뭐가 다를까?</b></span></p>
""", extra=corner("약은 <b>처방과 병원 프로토콜</b>대로!"), stage_top=296)


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)


main()
