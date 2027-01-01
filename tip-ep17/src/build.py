"""널스웨이 신규간호사 꿀팁 #17 "CRRT에 헤파린을 섞어 주는 이유" — 새 민트 스타일(style-2027)
(2026-12-23 사용자: 리뉴얼부터 번호를 1번으로 새로 시작. 시리즈 이름 '신규간호사 꿀팁', 폴더는 tip-epNN, 마지막 장에 저장·동기 공유 문구)
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
다음 편은 이 파일과 render.js를 복사해 EP·PRE·PAGES만 바꾸면 돼요. 기준: ../../style-2027/README.md"""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규간호사 꿀팁 #17"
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
<h1>CRRT 필터에<br>왜 <b>헤파린</b>을 섞을까요?</h1>
<p class="lead">기계 안에서 피가 굳지 않게,<br>이유와 간호사가 볼 것까지</p>
""", extra=f"""<div class="stage">
<img src="{IMG('cat')}" style="left:80px;height:420px" alt="">
<img src="{IMG('owl')}" style="right:90px;height:360px" alt="">
<div class="say r" style="position:absolute;left:370px;right:345px;bottom:250px;margin:0;padding:18px 24px">
<small>{PRE_NAME}</small><p>필터 수명이<br>걸린 문제예요!</p></div>
</div>""", stage_top=540)

PAGES["02"] = card(2, f"""
<h2><span class="no">01</span> 필터는 왜 막힐까?</h2>
<p class="lead s">피가 몸 밖으로 나오면 굳으려고 해요</p>
<div class="rows tight">
{row(1, "관 · 필터는 몸에겐 '이물'", "피가 플라스틱 표면에 닿으면 응고가 시작돼요")}
{row(2, "흐름이 멈추면 더 빨리", "알람 · 체위 · 카테터 꺾임으로 펌프가 서면 고여서 굳어요")}
{row(3, "필터 안에서 피가 진해져요", "물을 빼는 곳이라 혈액이 농축돼 엉기기 쉬워요")}
</div>
<p class="note" style="margin-top:18px">막히면 회로 속 피를 버리고 <b>새로 세팅</b>해야 해요.</p>
""", extra=corner("치료가 끊기는 시간만큼 <b>투석량도 줄어요.</b>"), stage_top=296)

PAGES["03"] = card(3, f"""
<h2><span class="no">02</span> 헤파린이 하는 일</h2>
<p class="lead s">Heparin(헤파린, 항응고제)을 회로에 mix해요</p>
<div class="rows tight">
{row(1, "프라이밍 때", "세팅하는 생리식염수에 섞어 회로 안쪽을 적셔요")}
{row(2, "치료 중에는", "필터 앞(pre-filter) 라인으로 계속 주입해요")}
{row(3, "그래서", "필터가 오래 버티고, 치료가 덜 끊겨요")}
</div>
<p class="note warn" style="margin-top:18px">용량 · 속도는 <b>처방과 병원 프로토콜</b>대로!</p>
""", extra=corner("회로만이 아니라 <b>환자 몸에도</b> 들어가요. 그래서 출혈을 봐요."), stage_top=296)

PAGES["04"] = card(4, f"""
<h2><span class="no">03</span> 헤파린만 쓸까?</h2>
<p class="lead s">환자 상태에 따라 항응고 방법이 달라요</p>
<div class="two cmp" style="margin-top:22px">
<div><h3>구연산(citrate)</h3><p>회로 안에서만 작용하는 국소 항응고. KDIGO는 금기가 없으면 우선 권고. <b>칼슘</b> 감시가 필요해요.</p></div>
<div><h3>나파모스타트</h3><p>출혈 위험이 높을 때 병원에 따라 써요.</p></div>
</div>
<div class="two cmp" style="margin-top:14px">
<div><h3>항응고 없이</h3><p>출혈이 심할 때. 필터가 더 빨리 막힐 수 있어요.</p></div>
<div><h3>HIT이면</h3><p>헤파린은 바로 중단, 다른 약으로 바꿔요.</p></div>
</div>
""", extra=corner("근거: KDIGO 급성신손상(AKI) 진료지침 2012", f"{PRE_NAME}의 근거 한 줄", sm=True), stage_top=246)

PAGES["05"] = card(5, f"""
<h2><span class="no">04</span> 간호사가 꼭 볼 것</h2>
<div class="rows tight">
{row(1, "aPTT(또는 ACT)", "처방한 목표 범위인지, 검사 간격도 프로토콜대로")}
{row(2, "출혈 징후", "카테터 부위 · 콧줄 · 소변 · 대변 · 잇몸")}
{row(3, "혈소판 수치", "헤파린 중 크게 떨어지면 HIT 의심 → 바로 보고")}
{row(4, "필터 막힘 신호", "TMP · 필터 앞 압력 상승, 필터에 검은 줄")}
</div>
""", extra=corner("압력 숫자는 <b>추세</b>로 봐요. 조금씩 오르면 막히는 중!"), stage_top=296)

PAGES["06"] = card(6, f"""
<h2><span class="no">05</span> 한 장 정리</h2>
<div class="chk" style="padding:18px 30px;font-size:28px;margin-top:22px">
<b>이유</b> 몸 밖 회로에서 피가 굳지 않게<br>
<b>방법</b> 프라이밍에 mix + 필터 앞으로 주입<br>
<b>다른 방법</b> 구연산 · 나파모스타트 · 무항응고<br>
<b>볼 것</b> aPTT · 출혈 · 혈소판 · 필터 압력<br>
<b>HIT 의심</b> 헤파린 중단하고 바로 보고
</div>
<p class="note" style="margin-top:12px;color:var(--ink)">도움이 됐다면 <b style="color:var(--mint)">저장</b>해 두고, <b style="color:var(--mint)">동기들에게도 공유</b>해 주세요!</p>
<div class="cta" style="margin-top:12px"><span class="l">저장해 두기</span><span class="l">동기에게 공유하기</span><span>팔로우</span></div>
<p class="note" style="margin-top:12px;background:none;padding:0;color:var(--ink)"><b style="color:var(--mint)">널스웨이</b>를 팔로우하고 매일매일 올라오는 꿀팁 받아 가세요!<br><span style="color:var(--sub)">다음 꿀팁 → <b style="color:var(--mint)">신규 메모장 정리법</b></span></p>
""", extra=corner("항응고 방법은 <b>처방과 병원 프로토콜</b>대로!"), stage_top=296)


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)


main()
