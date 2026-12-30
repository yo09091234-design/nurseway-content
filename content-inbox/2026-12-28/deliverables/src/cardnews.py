"""NurseWay 2027 새해 캠페인 카드뉴스 '2027 신규간호사 공부 로드맵' (6장, 1080x1350)
기획: content-inbox/2026-12-28/plan.md 2번. 스타일: 신규간호사 꿀팁 시리즈(style-2027)와 같은 민트 카드.
실행: python3 cardnews.py → ../deliverables/cardnews/01~06.png (node + playwright 필요)
글꼴 NotoSansKR-500/700/900.ttf 는 assets/ 에 두세요(용량이 커서 저장소엔 안 올림)."""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "deliverables", "cardnews")
SITE = "www.nurseway.co.kr"
N = 6
EP = "2027 신규간호사 공부 로드맵"
IMG = lambda k: f"assets/{k}.png"
NAME = {"cat": "웨이 선생님", "owl": "나이 선생님"}
STYLE = f"""<style>
@font-face{{font-family:NSK;src:url(assets/NotoSansKR-500.ttf);font-weight:500}}
@font-face{{font-family:NSK;src:url(assets/NotoSansKR-700.ttf);font-weight:700}}
@font-face{{font-family:NSK;src:url(assets/NotoSansKR-900.ttf);font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:NSK,sans-serif;word-break:keep-all}}
.brand{{display:flex;align-items:center;justify-content:center;gap:16px}}
.brand img{{width:58px;height:58px;border-radius:14px}}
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


PAGES = {}
PAGES["01"] = card(1, """
<div class="kick">2027년 신규간호사가 되는 여러분에게</div>
<h1>입사 전<br><b>공부 로드맵</b></h1>
<p class="lead">무엇부터 공부할지 막막하다면<br>이 순서로 하나씩 시작해요</p>
""", extra=f"""<div class="stage">
<img src="{IMG('cat')}" style="left:80px;height:420px" alt="">
<img src="{IMG('owl')}" style="right:90px;height:360px" alt="">
<div class="say r" style="position:absolute;left:370px;right:345px;bottom:250px;margin:0;padding:18px 24px">
<small>웨이 선생님</small><p>한꺼번에 말고<br>하나씩 연결해요!</p></div>
</div>""", stage_top=540)

PAGES["02"] = card(2, f"""
<h2><span class="no">01</span> 환자 정보를<br>읽는 연습부터</h2>
<div class="rows tight">
{row(1, "진단명", "왜 입원했는지 한 줄로 말해 보기")}
{row(2, "검사 결과", "높은 값 · 낮은 값을 찾아 표시하기")}
{row(3, "처방 · 치료", "이 약 · 처치가 무엇을 위한 건지 연결하기")}
</div>
<p class="note" style="margin-top:20px">예) 폐렴 → <b>발열 · 산소 · 항생제</b>가 한 줄로 이어져요</p>
""", extra=corner("cat", "숫자 하나보다 <b>환자 전체 흐름</b>을 먼저 봐요."))

PAGES["03"] = card(3, f"""
<h2><span class="no">02</span> 업무의 목적과<br>흐름 알아보기</h2>
<div class="rows tight">
{row(1, "무엇을 왜 하는지", "V/S · I/O · 투약 확인을 하는 이유 적어 보기")}
{row(2, "근무 흐름 그리기", "인수인계 → 라운딩 → 투약 · 처치 → 기록")}
{row(3, "보고하는 법", "SBAR 순서로 말해 보는 연습")}
</div>
<p class="note" style="margin-top:20px">이유를 알면 <b>“왜요?”</b> 질문에도 답할 수 있어요</p>
""", extra=corner("owl", "순서를 알면 <b>바빠도 덜 놓쳐요.</b>"))

PAGES["04"] = card(4, f"""
<h2><span class="no">03</span> 낯선 장비에<br>익숙해지기</h2>
<div class="rows tight">
{row(1, "목적", "이 장비가 환자에게 무엇을 해 주는지")}
{row(2, "기본 구조", "연결 순서 · 화면 숫자 · 단위 읽기")}
{row(3, "알람", "자주 울리는 알람의 뜻과 먼저 볼 곳")}
</div>
<p class="note" style="margin-top:20px">예) <b>인퓨전 펌프 · 하이플로 · 벤틸레이터</b></p>
""", extra=corner("cat", "버튼보다 <b>왜 연결하는지</b>부터!"))

PAGES["05"] = card(5, f"""
<h2><span class="no">04</span> 가상 상황에서<br>적용해 보기</h2>
<div class="rows tight">
{row(1, "상황 하나 고르기", "발열 · 혈압 저하처럼 자주 만나는 상황")}
{row(2, "먼저 할 일 정하기", "확인할 것 → 보고 → 기록 순서로")}
{row(3, "다시 해 보기", "틀린 부분은 이유를 찾고 한 번 더")}
</div>
<p class="note" style="margin-top:20px">실제 임상 실습을 대신하는 게 아니라<br><b>미리 준비하는 연습</b>이에요</p>
""", extra=corner("owl", "틀려도 괜찮은 곳에서 <b>먼저 연습</b>해요."))

PAGES["06"] = card(6, f"""
<h2>처음부터 완벽할<br>필요는 없어요</h2>
<div class="chk" style="padding:18px 30px;font-size:30px;margin-top:22px">
<b>01</b> 환자 정보 읽기<br><b>02</b> 업무의 목적과 흐름<br><b>03</b> 장비의 목적과 기본 구조<br><b>04</b> 가상 상황에 적용하기
</div>
<p class="note" style="margin-top:14px;color:var(--ink)">나에게 가장 어려운 공부 영역은? <b style="color:var(--mint)">댓글</b>로 알려 주세요!</p>
<div class="cta" style="margin-top:12px"><span class="l">저장해 두기</span><span class="l">동기에게 공유하기</span><span>팔로우</span></div>
<p class="note" style="margin-top:12px;background:none;padding:0;color:var(--ink)"><b style="color:var(--mint)">널스웨이</b>를 팔로우하고 매일 올라오는 꿀팁 받아 가세요!</p>
""", extra=corner("cat", "하나씩 연결하면 <b>분명히 늘어요.</b>", "웨이 선생님 한마디"))


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)


main()
