"""널스웨이 신규간호사 꿀팁 #7 '신규가 자주 혼나는 순간 5' — 새 민트 스타일(style-2027)
(2026-12-23 사용자: 리뉴얼부터 번호를 1번으로 새로 시작. 시리즈 이름 '신규간호사 꿀팁', 폴더는 tip-epNN, 마지막 장에 저장·동기 공유 문구)
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
다음 편은 이 파일과 render.js를 복사해 EP·PRE·PAGES만 바꾸면 돼요. 기준: ../../style-2027/README.md"""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규간호사 꿀팁 #11"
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
<h1>"이거 왜<br><b>지금</b> 말해요?"</h1>
<p class="lead">신규가 자주 혼나는 순간 5<br>미리 알면 피할 수 있어요</p>
""", extra=f"""<div class="stage">
<img src="{IMG('cat')}" style="left:80px;height:420px" alt="">
<img src="{IMG('owl')}" style="right:90px;height:360px" alt="">
<div class="say r" style="position:absolute;left:370px;right:345px;bottom:250px;margin:0;padding:18px 24px">
<small>{PRE_NAME}</small><p>혼나는 순간은<br>다 비슷해요!</p></div>
</div>""", stage_top=540)

PAGES["02"] = card(2, f"""
<h2><span class="no">01</span> 보고 · 질문할 때</h2>
{ex("1", "이상한 걸 늦게 말할 때", "혈압 · 의식 · 소변량이 이상하면 <b>바로</b> 말해요. 다 정리한 뒤가 아니어도 돼요.<br><b>→</b> “선생님, 지금 혈압 85/50이에요. 같이 봐 주실 수 있을까요?”")}
{ex("2", "모르는데 그냥 할 때", "처음 해 보는 처치 · 약은 <b>하기 전에</b> 물어봐요.<br><b>→</b> “이건 처음이라, 확인하고 해도 될까요?”")}
<p class="note" style="margin-top:18px">선배가 바쁘면 <b>“1분만 괜찮으세요?”</b>로 시작해 보세요.</p>
""", extra=corner("물어보는 신규보다 <b>그냥 하는 신규</b>가 더 걱정돼요.", sm=True), stage_top=296)

PAGES["03"] = card(3, f"""
<h2><span class="no">02</span> 기록 · 인계 · 실수</h2>
<div class="rows tight">
{row(3, "기록을 미룰 때", "투약 · 처치는 하고 나서 바로 기록해요")}
{row(4, "인계에서 빠뜨릴 때", "매번 같은 순서로 말하면 덜 빠뜨려요")}
{row(5, "실수를 숨길 때", "바로 보고해야 환자에게 빨리 손쓸 수 있어요")}
</div>
{ex("+", "인계 순서 예시", "진단 · 의식 → V/S → 라인 · 약 → 처방 → <b>남은 일</b>")}
<p class="note" style="margin-top:12px">다섯 가지 모두 <b>환자 안전</b>과 이어져 있어요.</p>
""", extra=corner("실수보다 <b>숨긴 실수</b>가 훨씬 크게 남아요.", sm=True), stage_top=296)

PAGES["04"] = card(4, f"""
<h2><span class="no">03</span> 바꿔 말하면 달라져요</h2>
<div class="two bigq" style="margin-top:22px">
<div><h3>이렇게 말하면</h3><p>"아까부터 좀 이상했는데요…"</p><p style="margin-top:14px">"그냥 했어요."</p><p style="margin-top:14px">"나중에 쓸게요."</p></div>
<div><h3>이렇게 바꿔요</h3><p>"방금 확인했는데 이상해서 바로 보고드려요."</p><p style="margin-top:14px">"확인하고 할게요."</p><p style="margin-top:14px">"지금 바로 기록할게요."</p></div>
</div>
<p class="note" style="margin-top:20px">핵심은 <b>지금 상태 → 내가 한 것 → 부탁</b> 순서예요.</p>
<p class="note" style="margin-top:12px">말하는 <b>순서</b>만 바꿔도 믿음이 쌓여요.</p>
""", extra=corner("첫 마디에 <b>지금 상태</b>를 넣어 보세요.", sm=True), stage_top=296)

PAGES["05"] = card(5, f"""
<h2><span class="no">04</span> 혼났을 때는 이렇게</h2>
<div class="rows tight">
{row(1, "핵심만 듣기", "말투보다 무엇을 바꾸라는 건지")}
{row(2, "바로 메모", "어떤 상황 · 무엇을 · 다음엔 어떻게")}
{row(3, "다음 근무에 한 가지만", "한 번에 다 고치려 하지 않아요")}
{row(4, "감정은 근무 뒤에", "속상한 건 당연해요. 쉬는 시간에 풀어요")}
</div>
<p class="note" style="margin-top:20px">메모는 다음 날 <b>근무 시작 전에 한 번</b> 다시 읽어요.</p>
""", extra=corner("혼난 만큼 <b>한 가지씩</b> 자라고 있는 거예요.", sm=True), stage_top=296)

PAGES["06"] = card(6, f"""
<h2><span class="no">05</span> 한 장 정리</h2>
<div class="chk" style="padding:18px 30px;font-size:28px;margin-top:22px">
<b>1 보고</b> 이상하면 바로<br>
<b>2 질문</b> 처음이면 하기 전에<br>
<b>3 기록</b> 하고 나서 바로<br>
<b>4 인계</b> 매번 같은 순서로<br>
<b>5 실수</b> 숨기지 말고 바로 보고
</div>
<p class="note" style="margin-top:12px;color:var(--ink)">도움이 됐다면 <b style="color:var(--mint)">저장</b>해 두고, <b style="color:var(--mint)">동기들에게도 공유</b>해 주세요!</p>
<div class="cta" style="margin-top:12px"><span class="l">저장해 두기</span><span class="l">동기에게 공유하기</span><span>팔로우</span></div>
<p class="note" style="margin-top:12px;background:none;padding:0;color:var(--ink)"><b style="color:var(--mint)">널스웨이</b>를 팔로우하고 매일매일 올라오는 꿀팁 받아 가세요!<br><span style="color:var(--sub)">다음 꿀팁 → <b style="color:var(--mint)">FFP와 성분채집혈소판, 뭐가 다를까?</b></span></p>
""", extra=corner("오늘도 <b>충분히 잘하고</b> 있어요.", sm=True), stage_top=296)


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)


main()
