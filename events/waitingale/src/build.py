"""널스웨이 이벤트 '웨이팅게일 모두 모여라' 홍보 캐러셀 6장 (01~06.png, 1080x1350)
실행: python3 build.py (node + playwright 필요). 기본 스타일은 ../../../newbie-ep02/src/build.py 를 가져와 써요.
모르는 정보는 PH('...') 주황 칸으로 비워 두었어요. 정해지면 INFO 값만 바꾸고 다시 실행하면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
IG = os.path.join(HERE, "..", "..", "..")
_src = open(os.path.join(IG, "newbie-ep02", "src", "build.py"), encoding="utf-8").read().split("PAGES = {}")[0]
_ns = {"__file__": os.path.join(IG, "newbie-ep02", "src", "build.py")}
exec(_src, _ns)
N, EP = 6, "웨이팅게일 이벤트"
_ns.update(N=N, EP=EP)
hd, ft, item, sec, SITE = _ns["hd"], _ns["ft"], _ns["item"], _ns["sec"], _ns["SITE"]
CSS = os.path.relpath(os.path.join(IG, "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
NURSE_JS = os.path.relpath(os.path.join(IG, "assets", "nurse.js"), HERE)
STYLE = _ns["STYLE"].replace(_ns["CSS"], CSS)


def PH(t):
    return f'<span class="ph">[ {t} ]</span>'


# 정해지면 PH(...) 대신 글자로 바꿔요
INFO = [
    ("대상", "입사를 앞둔 신규 간호사 (웨이팅 중)"),
    ("일시", PH("날짜 · 시간")),
    ("방식", PH("온라인 / 오프라인 · 장소")),
    ("인원", PH("모집 인원")),
    ("참가비", PH("무료 / 금액")),
    ("신청", PH("신청 방법 · 마감일")),
]

STYLE += """<style>
.ph{display:inline-block;background:#FFF1E2;color:#E07A1F;border:3px dashed #F0A050;border-radius:14px;padding:2px 14px;font-weight:800}
.cv h1{font-size:118px}
.cv .kick{font-size:36px}
.badges{display:flex;gap:14px;flex-wrap:wrap;margin-top:30px}
.badges span{background:#fff;color:var(--teal);font-weight:900;font-size:30px;padding:14px 26px;border-radius:40px;box-shadow:0 8px 22px rgba(42,110,170,.12)}
.badges span.on{background:var(--teal);color:#fff}
.hero{position:relative;height:470px;margin-top:10px}
.hero .ch{position:absolute;right:10px;bottom:0;width:300px}
.hero .say{position:absolute;left:0;top:80px;width:560px;background:#fff;border-radius:36px;padding:30px 36px;font-size:36px;font-weight:800;color:var(--navy);line-height:1.42;box-shadow:0 12px 34px rgba(42,110,170,.16)}
.hero .say b{color:var(--teal)}
.hero .say:after{content:"";position:absolute;right:-26px;top:70px;border:18px solid transparent;border-left:30px solid #fff}
.worry{display:flex;flex-direction:column;gap:20px;margin-top:40px}
.w{max-width:800px;background:#fff;border-radius:34px;padding:24px 34px;font-size:34px;font-weight:700;color:var(--navy);box-shadow:0 8px 26px rgba(42,110,170,.10);line-height:1.38;position:relative}
.w:before{content:"";position:absolute;left:-14px;bottom:10px;width:22px;height:22px;border-radius:50%;background:#fff}
.w.r{margin-left:auto}
.w.r:before{left:auto;right:-14px}
.w b{color:var(--teal)}
.nod{margin-top:34px;font-size:34px;font-weight:900;color:var(--teal);text-align:center}
.gap{margin-top:40px;background:#fff;border-radius:34px;overflow:hidden;box-shadow:0 8px 26px rgba(42,110,170,.10)}
.gap .row{display:grid;grid-template-columns:1fr 70px 1fr;align-items:center;padding:26px 34px;border-top:2px solid #EAF3FA}
.gap .row:first-child{border-top:0}
.gap .head{background:#EAF4FC;padding:20px 34px}
.gap .head div{font-size:28px;font-weight:900;color:var(--sub)}
.gap .head div:last-child{color:var(--teal)}
.gap .a{font-size:31px;color:var(--sub);line-height:1.4}
.gap .ar{font-size:36px;color:#9CC8E8;text-align:center;font-weight:900}
.gap .b{font-size:31px;font-weight:800;color:var(--navy);line-height:1.4}
.prog{display:flex;gap:22px;margin-top:36px}
.pc{flex:1;background:#fff;border-radius:32px;padding:30px 30px 28px;box-shadow:0 8px 26px rgba(42,110,170,.10)}
.pc .tag{display:inline-block;background:var(--teal-soft);color:var(--teal);font-weight:900;font-size:24px;padding:6px 16px;border-radius:20px}
.pc h3{font-size:40px;font-weight:900;color:var(--navy);margin:14px 0 8px;line-height:1.2}
.pc h3 b{color:var(--teal)}
.pc p{font-size:27px;line-height:1.5;color:var(--ink);margin:0}
.plus{align-self:center;font-size:56px;font-weight:900;color:var(--teal)}
.emr{margin-top:30px;background:#fff;border-radius:28px;overflow:hidden;box-shadow:0 12px 34px rgba(42,110,170,.16);position:relative}
.emr .bar{background:#1F4E73;color:#fff;font-size:24px;font-weight:800;padding:14px 26px;display:flex;justify-content:space-between}
.emr .bar span:last-child{color:#9FD0F2;font-weight:700}
.emr table{width:100%;border-collapse:collapse;font-size:24px}
.emr th{background:#EEF5FB;color:var(--sub);font-weight:800;text-align:left;padding:12px 20px}
.emr td{padding:14px 20px;border-top:2px solid #EEF3F8;color:var(--navy);font-weight:600}
.emr .t{display:inline-block;font-size:20px;font-weight:800;padding:3px 10px;border-radius:10px;margin-right:6px}
.t.rx{background:#FFE9D6;color:#D9691A}.t.lab{background:#E3F0FF;color:#2A6FC0}.t.v{background:#E6F7EE;color:#2E9A62}
.emr .ch{position:absolute;right:16px;bottom:-12px;width:170px}
.cap{font-size:24px;color:var(--sub);margin-top:14px;text-align:center}
.info{margin-top:34px;background:#fff;border-radius:32px;padding:14px 38px;box-shadow:0 8px 26px rgba(42,110,170,.10)}
.info .r{display:flex;align-items:center;gap:26px;padding:16px 0;border-top:2px solid #EEF3F8}
.info .r:first-child{border-top:0}
.info .k{flex:0 0 120px;font-size:28px;font-weight:900;color:var(--teal)}
.info .v{font-size:31px;font-weight:700;color:var(--navy);line-height:1.4}
.who{margin-top:24px;font-size:29px;font-weight:800;color:var(--navy);line-height:1.5}
.who b{color:var(--teal)}
</style>"""


def ch(mood, cls="ch"):
    return f'<div class="{cls}" data-mood="{mood}"></div>'


PAGES = {}

PAGES["01"] = f"""<div class="card cv">{hd(1)}
<div class="kick">입사 앞둔 예비 간호사님, 주목!</div>
<h1>웨이팅게일<br><b>모두 모여라</b></h1>
<p class="lead">입사 전, 가상병동에서<br>병동의 하루를 미리 경험해 봐요.</p>
<div class="badges"><span class="on">가상병동 체험</span><span>중환자실 간호사 직강 2시간</span></div>
<div class="hero"><div class="say">입사 전에 <b>뭘 해야 할지</b><br>막막하다면,<br>여기 모여요!</div>{ch("happy")}</div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "혹시 이런 고민 있나요?", "Sound familiar?")}
<div class="worry">
<div class="w">입사 전에 <b>뭘 공부해야</b> 할지 모르겠어요</div>
<div class="w r"><b>환자 파악</b>은 대체 어떻게 하는 거예요?</div>
<div class="w">EMR 화면을 제대로 본 적이 없어요</div>
<div class="w r">인계 때 선배 말을 <b>못 알아들을까 봐</b> 무서워요</div>
<div class="w">처방이 나면 <b>뭐부터</b> 해야 하죠?</div>
<div class="w r">국시 공부랑 병원 일은 완전히 다르다던데…</div>
</div>
<div class="nod">하나라도 끄덕였다면, 다음 장으로 👉</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "교과서와 병동 사이", "Mind the gap")}
<div class="gap">
<div class="row head"><div>학교에서는</div><div></div><div>병동에서는</div></div>
<div class="row"><div class="a">질환을 공부해요</div><div class="ar">→</div><div class="b">내 환자 여러 명을<br>한 번에 파악해요</div></div>
<div class="row"><div class="a">간호과정을 써요</div><div class="ar">→</div><div class="b">처방을 보고<br>순서대로 움직여요</div></div>
<div class="row"><div class="a">실습 땐 옆에서 봐요</div><div class="ar">→</div><div class="b">내가 직접 하고<br>바로 기록해요</div></div>
<div class="row"><div class="a">정답이 있는 문제</div><div class="ar">→</div><div class="b">우선순위를<br>내가 정해요</div></div>
</div>
<div class="note">이 간격은 책만으로 채우기 어려워요. <b>직접 해 봐야</b> 감이 와요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "그래서 준비했어요", "The Waitingale program")}
<div class="prog">
<div class="pc"><span class="tag">체험</span><h3>가상병동<br><b>근무 하루</b></h3><p>병원 전산과 비슷한 화면에서 환자를 맡아 출근부터 기록까지 해 봐요.</p></div>
<div class="plus">+</div>
<div class="pc"><span class="tag">강의</span><h3>중환자실 간호사<br><b>직강 2시간</b></h3><p>현직 중환자실 간호사가 신규에게 꼭 필요한 것만 직접 알려드려요.</p></div>
</div>
<div class="emr"><div class="bar"><span>널스웨이 대학병원 EMR · 712호</span><span>이브닝 근무</span></div>
<table><tr><th>병상</th><th>환자</th><th>오늘 확인할 것</th></tr>
<tr><td>712-1</td><td>환자 A</td><td><span class="t rx">추가 처방</span><span class="t v">V/S</span></td></tr>
<tr><td>712-2</td><td>환자 B</td><td><span class="t lab">검사 결과</span><span class="t rx">투약</span></td></tr>
<tr><td>712-3</td><td>환자 C</td><td><span class="t v">혈당</span><span class="t lab">I/O</span></td></tr>
</table>{ch("smile")}</div>
<div class="cap">가상병동 화면을 다시 그린 그림이에요</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "2시간 동안 이걸 가져가요", "What you'll learn")}
{item("🔍","환자 파악하는 법","EMR 보는 순서","무엇을, 어떤 순서로 봐야 내 환자가 한눈에 보이는지 알려드려요.")}
{item("📝","인계 듣고 정리하기","메모 틀","들은 내용을 빠짐없이 내 메모장에 옮기는 틀을 같이 만들어요.")}
{item("📋","처방 받고 움직이기","픽업 → 액팅 → 기록","추가 처방이 나면 무엇부터 하는지 가상병동에서 직접 해 봐요.")}
{item("📚","입사 전 공부 순서","지금 볼 것만","지금 꼭 볼 것과 입사 후에 배워도 되는 것을 나눠 드려요.")}
{ft(5)}</div>"""

rows = "".join(f'<div class="r"><span class="k">{k}</span><span class="v">{v}</span></div>' for k, v in INFO)
PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "이벤트 안내", "How to join")}
<div class="info">{rows}</div>
<p class="who">이런 분께 추천해요<br><b>✓</b> 합격하고 입사만 기다리는 중인 분<br><b>✓</b> 첫 출근 날이 벌써 막막한 분<br><b>✓</b> 실습 때 EMR을 거의 못 본 분</p>
<div class="cta"><span>저장해 두기</span><span class="l">웨이팅 동기 태그하기</span></div>
{ft(6)}</div>"""

FILL = f"""<script src="{NURSE_JS}"></script><script>
document.querySelectorAll('[data-mood]').forEach(e=>{{e.innerHTML=nurse(e.dataset.mood,300);const s=e.querySelector('svg');s.style.width='100%';s.style.height='auto';s.style.display='block'}});
</script>"""


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}{FILL}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)

main()
