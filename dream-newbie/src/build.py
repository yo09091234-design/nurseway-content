"""널스웨이 공감형 캐러셀 '잘하는 신규가 되고 싶다구요?' 6장 (01~06.png, 1080x1350)
실행: python3 build.py (node + playwright 필요). 기본 스타일은 ../../newbie-ep02/src/build.py 를 가져와 써요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
IG = os.path.join(HERE, "..", "..")
_src = open(os.path.join(IG, "newbie-ep02", "src", "build.py"), encoding="utf-8").read().split("PAGES = {}")[0]
_ns = {"__file__": os.path.join(IG, "newbie-ep02", "src", "build.py")}
exec(_src, _ns)
N, EP = 6, "신규쌤에게"
_ns.update(N=N, EP=EP)
hd, ft, sec = _ns["hd"], _ns["ft"], _ns["sec"]
CSS = os.path.relpath(os.path.join(IG, "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
NURSE_JS = os.path.relpath(os.path.join(IG, "assets", "nurse.js"), HERE)
STYLE = _ns["STYLE"].replace(_ns["CSS"], CSS)

STYLE += """<style>
.cv .kick{font-size:36px}
.cv h1{font-size:104px}
.hero{position:relative;height:520px;margin-top:20px}
.hero .ch{position:absolute;right:0;bottom:0;width:330px}
.hero .say{position:absolute;left:0;top:70px;width:580px;background:#fff;border-radius:36px;padding:32px 38px;font-size:37px;font-weight:800;color:var(--navy);line-height:1.45;box-shadow:0 12px 34px rgba(42,110,170,.16)}
.hero .say b{color:var(--teal)}
.hero .say:after{content:"";position:absolute;right:-26px;top:80px;border:18px solid transparent;border-left:30px solid #fff}
.ck{margin-top:40px;background:#fff;border-radius:34px;padding:10px 40px;box-shadow:0 8px 26px rgba(42,110,170,.10)}
.ck .r{display:flex;gap:24px;align-items:center;padding:24px 0;border-top:2px solid #EEF3F8;font-size:33px;font-weight:700;color:var(--navy);line-height:1.4}
.ck .r:first-child{border-top:0}
.ck .r i{flex:0 0 46px;height:46px;border-radius:14px;background:var(--teal);color:#fff;font-style:normal;font-size:30px;font-weight:900;display:flex;align-items:center;justify-content:center}
.ck .r b{color:var(--teal)}
.hug{margin-top:34px;text-align:center;font-size:38px;font-weight:900;color:var(--navy);line-height:1.45}
.hug b{color:var(--teal)}
.q{margin-top:44px;font-size:40px;font-weight:800;color:var(--navy);line-height:1.5}
.q b{color:var(--teal)}
.vs{display:flex;gap:22px;margin-top:40px}
.vs .c{flex:1;border-radius:32px;padding:32px 32px;background:#fff;box-shadow:0 8px 26px rgba(42,110,170,.10)}
.vs .c.dim{background:#EEF4F9;box-shadow:none}
.vs .c .t{font-size:27px;font-weight:900;color:var(--sub)}
.vs .c:not(.dim) .t{color:var(--teal)}
.vs .c h3{font-size:40px;font-weight:900;color:var(--navy);margin:12px 0 14px;line-height:1.25}
.vs .c p{font-size:28px;line-height:1.55;color:var(--ink);margin:0}
.shot2{margin-top:30px;border-radius:30px;overflow:hidden;background:#fff;padding:12px;box-shadow:0 12px 34px rgba(42,110,170,.16);position:relative}
.shot2 img{display:block;width:100%;height:380px;object-fit:cover;object-position:50% 40%;border-radius:20px}
.shot2 .now{position:absolute;left:34px;top:32px;background:#FFE45C;color:#5A4500;font-weight:900;font-size:26px;padding:10px 20px;border-radius:14px;box-shadow:0 6px 16px rgba(0,0,0,.12)}
.labs{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.labs span{background:#fff;color:var(--teal);font-weight:800;font-size:27px;padding:12px 22px;border-radius:30px;box-shadow:0 6px 18px rgba(42,110,170,.10)}
.labs span.s{background:transparent;color:var(--sub);box-shadow:none;border:2px dashed #B9D4E8}
.cap{font-size:24px;color:var(--sub);margin-top:14px}
.steps{margin-top:40px;display:flex;flex-direction:column;gap:20px}
.st{display:flex;gap:28px;align-items:center;background:#fff;border-radius:32px;padding:28px 36px;box-shadow:0 8px 26px rgba(42,110,170,.10)}
.st .n{flex:0 0 84px;height:84px;border-radius:50%;background:var(--teal);color:#fff;font-size:40px;font-weight:900;display:flex;align-items:center;justify-content:center}
.st h3{font-size:38px;font-weight:900;color:var(--navy);margin:0 0 6px}
.st p{font-size:28px;color:var(--ink);margin:0;line-height:1.45}
.st.k{background:#FEE500}
.st.k .n{background:#3C1E1E}
.st.k h3,.st.k p{color:#3C1E1E}
.mini{display:flex;justify-content:center;margin-top:18px}
.mini .ch{width:170px}
.end{position:relative;height:440px;margin-top:30px}
.end .ch{position:absolute;left:50%;transform:translateX(-50%);bottom:0;width:300px}
.cta3{display:flex;flex-direction:column;gap:16px;margin-top:10px}
.cta3 span{display:block;text-align:center;font-weight:900;font-size:32px;padding:22px 0;border-radius:26px;background:var(--teal);color:#fff}
.cta3 span.l{background:#fff;color:var(--teal);box-shadow:0 8px 26px rgba(42,110,170,.10)}
.cta3 span.k{background:#FEE500;color:#3C1E1E}
</style>"""


def ch(mood, cls="ch"):
    return f'<div class="{cls}" data-mood="{mood}"></div>'


PAGES = {}

PAGES["01"] = f"""<div class="card cv">{hd(1)}
<div class="kick">신규 간호사님, 잠깐만요!</div>
<h1>잘하는 신규가<br><b>되고 싶다구요?</b></h1>
<p class="lead">그 마음, 저도 너무 잘 알아요.</p>
<div class="hero"><div class="say">널스웨이에서<br><b>그 꿈 이뤄드릴게요!</b></div>{ch("happy")}</div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "혹시 나만 이런가요?", "You're not alone")}
<div class="ck">
<div class="r"><i>✓</i><span>선배한테 <b>또 물어보기</b> 눈치 보여요</span></div>
<div class="r"><i>✓</i><span>처음 보는 장비 앞에서 <b>손이 얼어요</b></span></div>
<div class="r"><i>✓</i><span>알람이 울리면 <b>심장부터</b> 뛰어요</span></div>
<div class="r"><i>✓</i><span>퇴근하고도 "그거 했나?" 계속 생각나요</span></div>
<div class="r"><i>✓</i><span>잘하고 싶은데 <b>연습할 곳</b>이 없어요</span></div>
</div>
<div class="hug">하나라도 끄덕였다면,<br>당신은 <b>이미 잘하고 싶은 신규</b>예요</div>
<div class="mini">{ch("tired")}</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "잘하는 신규의 비밀", "Practice before the bedside")}
<p class="q">잘하는 신규는 처음부터 잘했을까요?<br>아니요, <b>먼저 해 본 신규</b>였어요.</p>
<div class="vs">
<div class="c dim"><div class="t">처음 해 보는 신규</div><h3>환자 앞에서<br>처음 만져요</h3><p>순서가 헷갈리고, 알람이 울리면 머리가 하얘져요.</p></div>
<div class="c"><div class="t">미리 해 본 신규</div><h3>손이 먼저<br>기억해요</h3><p>한 번 해 본 순서라 침착하게, 하나씩 해낼 수 있어요.</p></div>
</div>
<div class="note">실수해도 괜찮은 곳에서 <b>여러 번 먼저</b> 해 보는 것, 그게 차이를 만들어요.</div>
<div class="mini">{ch("happy")}</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "널스웨이에서 먼저 해 봐요", "Clinical simulation")}
<div class="shot2"><img src="scene.png"><span class="now">지금 할 일 · 펌프에 세트를 끼워요</span></div>
<div class="cap">널스웨이 인퓨전 펌프 실습 화면</div>
<div class="labs"><span>Airvo 하이플로</span><span>인퓨전 펌프</span><span>벤틸레이터</span><span>3-way</span><span>A-line</span></div>
<div class="labs"><span class="s">가상병동 EMR · 준비 중</span><span class="s">CRRT · 준비 중</span><span class="s">SBAR 노티 · 준비 중</span></div>
<div class="note">노란 안내 띠만 따라가면 돼요. <b>틀려도 괜찮아요</b>, 다시 하면 되니까요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "이렇게 시작해요", "How to start")}
<div class="steps">
<div class="st"><div class="n">1</div><div><h3>프로필 링크 누르기</h3><p>www.nurseway.co.kr 로 들어가요</p></div></div>
<div class="st"><div class="n">2</div><div><h3>카카오 · 구글로 로그인</h3><p>버튼 한 번이면 끝, 지금은 모두 무료예요</p></div></div>
<div class="st"><div class="n">3</div><div><h3>실습 골라서 시작</h3><p>오늘 근무에서 헷갈렸던 장비부터 해 봐요</p></div></div>
<div class="st k"><div class="n">+</div><div><h3>카카오톡 채널 추가</h3><p>새 실습이 열리면 가장 먼저 알려드려요</p></div></div>
</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card cv">{hd(6)}
<h1 style="font-size:92px">잘하는 신규,<br><b>같이 되어 봐요</b></h1>
<p class="lead">현직 중환자실 간호사가 신규쌤 눈높이로<br>실습과 꿀팁을 계속 만들고 있어요.</p>
<div class="end">{ch("smile")}</div>
<div class="cta3"><span>@nurseway_official 팔로우</span><span class="l">신규 동기 태그하고 저장하기</span></div>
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
