"""널스웨이 신규간호사 꿀팁 #16 '수액 이름 읽는 법' — 새 민트 스타일(style-2027)
(2026-12-23 사용자: 리뉴얼부터 번호를 1번으로 새로 시작. 시리즈 이름 '신규간호사 꿀팁', 폴더는 tip-epNN, 마지막 장에 저장·동기 공유 문구)
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
다음 편은 이 파일과 render.js를 복사해 EP·PRE·PAGES만 바꾸면 돼요. 기준: ../../style-2027/README.md"""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규간호사 꿀팁 #16"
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
<h1>5DW · N/S · H/S<br><b>이름만</b> 봐도 알까요?</h1>
<p class="lead">수액 이름 읽는 법,<br>숫자와 글자만 알면 쉬워요</p>
""", extra=f"""<div class="stage">
<img src="{IMG('cat')}" style="left:80px;height:360px" alt="">
<img src="{IMG('owl')}" style="right:90px;height:420px" alt="">
<div class="say" style="position:absolute;left:345px;right:370px;bottom:250px;margin:0;padding:18px 24px">
<small>{PRE_NAME}</small><p>이름에 성분이<br>다 들어 있어요!</p></div>
</div>""", stage_top=540)

PAGES["02"] = card(2, f"""
<h2><span class="no">01</span> 이름 읽는 법</h2>
<div class="two" style="margin-top:22px">
<div><h3>숫자</h3><div class="big" style="font-size:46px;margin:2px 0 4px">%</div><p>농도예요. 5 = 5%</p></div>
<div><h3>D</h3><div class="big" style="font-size:46px;margin:2px 0 4px">포도당</div><p>Dextrose</p></div>
</div>
<div class="two" style="margin-top:14px">
<div><h3>W</h3><div class="big" style="font-size:46px;margin:2px 0 4px">물</div><p>Water</p></div>
<div><h3>S</h3><div class="big" style="font-size:46px;margin:2px 0 4px">식염수</div><p>Saline (NaCl)</p></div>
</div>
{ex("예", "5DW", "<b>5% 포도당</b>을 물에 녹인 수액")}
""", extra=corner("5DS는 <b>5% 포도당 + 생리식염수</b>예요."), stage_top=296)

PAGES["03"] = card(3, f"""
<h2><span class="no">02</span> N/S (생리식염수)</h2>
<p class="lead s">0.9% NaCl · Normal Saline</p>
<div class="rows tight">
{row(1, "등장성", "Na 154 · Cl 154 mEq/L, 혈관 안에 잘 머물러요")}
{row(2, "언제 쓰나", "탈수 · 수액 보충, 약 희석, 라인 플러시")}
{row(3, "수혈 라인엔 N/S만", "다른 수액은 혈액과 같은 라인에 섞지 않아요")}
</div>
<p class="note" style="margin-top:18px">약 희석 · 플러시의 <b>기본 수액</b>이에요.</p>
<p class="note" style="margin-top:12px">많이 들어가면 <b>Cl이 쌓여 산증</b>이 올 수 있어요.</p>
""", extra=corner("근거: AABB 수혈 기준 · 수액 허가 정보", f"{PRE_NAME}의 근거 한 줄"), stage_top=296)

PAGES["04"] = card(4, f"""
<h2><span class="no">03</span> 5DW (5% 포도당)</h2>
<p class="lead s">1 L에 포도당 50 g · 약 170 kcal</p>
<div class="rows tight">
{row(1, "들어가면 물만 남아요", "포도당이 쓰이고 나면 자유수(free water)처럼 작용")}
{row(2, "언제 쓰나", "수분 보충, 약 희석(5DW에 섞으라는 약)")}
{row(3, "주의", "저나트륨혈증 · 뇌부종 환자, 당뇨 환자는 혈당 확인")}
</div>
<p class="note" style="margin-top:18px">칼로리가 적어서 <b>영양 수액은 아니에요.</b></p>
""", extra=corner("“포도당이니까 영양제”는 <b>오해</b>예요."), stage_top=296)

PAGES["05"] = card(5, f"""
<h2><span class="no">04</span> 하트만 · H/S</h2>
<p class="lead s">Hartmann's Solution · 젖산 링거와 비슷</p>
<div class="rows tight">
{row(1, "혈장과 비슷한 균형 수액", "Na 131 · K 5 · Ca 2 · Lactate 29 mmol/L")}
{row(2, "칼슘이 들어 있어요", "수혈 라인과 같이 쓰지 않아요")}
{row(3, "칼륨도 조금", "고칼륨혈증 환자면 처방 확인")}
</div>
{ex("!", "H/S는 병원마다 뜻이 달라요", "<b>하트만</b> 또는 <b>0.45% 식염수</b> → 처방 약어 확인!")}
""", extra=corner("헷갈리면 <b>약어를 풀어서</b> 확인해요."), stage_top=296)

PAGES["06"] = card(6, f"""
<h2><span class="no">05</span> 한 장 정리</h2>
<div class="chk" style="padding:18px 30px;font-size:28px;margin-top:22px">
<b>이름</b> 숫자 = 농도 · D 포도당 · W 물 · S 식염수<br>
<b>N/S</b> 0.9% 등장성 · 수혈 라인은 N/S만<br>
<b>5DW</b> 포도당이 쓰이면 물만 남아요<br>
<b>하트만</b> 균형 수액 · 칼슘 · 칼륨 조금<br>
<b>H/S</b> 하트만? 0.45%? 처방 약어 확인
</div>
<p class="note" style="margin-top:12px;color:var(--ink)">도움이 됐다면 <b style="color:var(--mint)">저장</b>해 두고, <b style="color:var(--mint)">동기들에게도 공유</b>해 주세요!</p>
<div class="cta" style="margin-top:12px"><span class="l">저장해 두기</span><span class="l">동기에게 공유하기</span><span>팔로우</span></div>
<p class="note" style="margin-top:12px;background:none;padding:0;color:var(--ink)"><b style="color:var(--mint)">널스웨이</b>를 팔로우하고 매일매일 올라오는 꿀팁 받아 가세요!<br><span style="color:var(--sub)">다음 꿀팁 → <b style="color:var(--mint)">CRRT에 헤파린을 섞어 주는 이유</b></span></p>
""", extra=corner("수액 선택은 <b>처방과 병원 프로토콜</b>대로!"), stage_top=296)


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)


main()
