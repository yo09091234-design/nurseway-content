"""널스웨이 캐러셀 '인퓨전 펌프로 mcg 맞출 수 있는 거 알았나요?' (Dose 모드) 01~06.png
실행: python3 build.py (node + playwright 필요). 스타일은 ../../newbie-ep02/src/build.py 를 그대로 가져와 써요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
_src = open(os.path.join(HERE, "..", "..", "newbie-ep02", "src", "build.py"), encoding="utf-8").read().split("PAGES = {}")[0]
_ns = {"__file__": os.path.abspath(__file__)}
exec(_src, _ns)
N, EP = 6, "알고 계셨나요?"
_ns.update(N=N, EP=EP)
hd, ft, item, sec, SITE = _ns["hd"], _ns["ft"], _ns["item"], _ns["sec"], _ns["SITE"]
STYLE = _ns["STYLE"] + """<style>
.cv h1.s{font-size:96px}
.rx{background:#fff;border-radius:28px;padding:28px 36px;margin-top:34px;font-size:31px;line-height:1.55;box-shadow:0 8px 26px rgba(42,110,170,.10)}
.rx b{color:var(--teal)}
.calc{display:flex;flex-direction:column;gap:16px;margin-top:24px}
.calc div{background:#fff;border-radius:26px;padding:28px 30px;box-shadow:0 8px 26px rgba(42,110,170,.10);display:flex;align-items:center;gap:22px}
.calc i{font-style:normal;flex:0 0 58px;height:58px;border-radius:50%;background:var(--teal);color:#fff;font-weight:900;font-size:30px;display:flex;align-items:center;justify-content:center}
.calc span{font-size:27px;color:var(--sub);flex:0 0 150px;font-weight:700}
.calc b{font-size:38px;color:var(--navy);font-weight:900}
.calc b em{font-style:normal;color:var(--teal)}
.pair{display:flex;gap:22px;margin-top:34px}
.pair figure{flex:1;margin:0;display:flex;flex-direction:column;justify-content:flex-end}
.pair img{width:100%;border-radius:20px;box-shadow:0 10px 28px rgba(42,110,170,.16);display:block}
.pair figcaption{font-size:26px;font-weight:700;color:var(--sub);margin-top:14px;text-align:center}
.shot.pump img{border-radius:18px}
.item .desc{font-size:30px}
.pair figcaption{font-size:28px}
.check p{font-size:32px;margin-top:10px!important}
.check p small{display:block;font-size:26px;color:var(--sub);margin:2px 0 8px 44px;line-height:1.45}
</style>"""

PAGES = {}
PAGES["01"] = f"""<div class="card cv">{hd(1)}
<div class="kick">저도 몰랐어요 😮</div>
<h1 class="s">인퓨전 펌프로<br><b>mcg</b> 맞출 수 있는 거<br>알았나요?</h1>
<p class="lead">mL/h 계산 없이 µg/kg/min을 그대로 넣는<br><b style="color:var(--teal)">Dose 모드</b>가 있어요.</p>
<div class="shot"><img src="lcd-run.png"></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "보통은 이렇게 계산해요", "The usual way")}
<div class="rx">처방 <b>Norepinephrine 40 mg + 5DW 460 mL</b><br>(총 500 mL) · <b>1 mcg/kg/min</b> · 체중 <b>60 kg</b></div>
<div class="calc">
<div><i>1</i><span>농도</span><b>40 mg ÷ 500 mL = <em>80 mcg/mL</em></b></div>
<div><i>2</i><span>시간당</span><b>1 × 60 kg × 60분 = <em>3,600 mcg/h</em></b></div>
<div><i>3</i><span>속도</span><b>3,600 ÷ 80 = <em>45 mL/h</em></b></div>
</div>
<div class="note warn">용량을 올리고 내릴 때마다 <b>이 계산을 다시</b> 해야 해요. 바쁠 때 실수가 생기기 쉬워요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "Dose 모드면 이렇게", "With Dose mode")}
{item("1","단위 바꾸기","메뉴 2초","메뉴 버튼을 2초 꾹 눌러 단위 화면에서 µg/kg/min을 골라요.")}
{item("2","약 정보 넣기","Amount · Solution · Weight","약 40 mg, 총 부피 500 mL, 체중 60 kg을 넣고 OK.")}
{item("3","용량 넣기","1.00","처방 용량만 넣으면 펌프가 mL/h를 알아서 계산해요.")}
<div class="note">용량을 바꿀 때도 <b>µg/kg/min 숫자만</b> 바꾸면 돼요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "화면은 이렇게 보여요", "On the screen")}
<div class="pair">
<figure><img src="lcd-set.png"><figcaption>약 정보 넣는 화면</figcaption></figure>
<figure><img src="lcd-run.png"><figcaption>주입 중 화면</figcaption></figure>
</div>
<div class="rx">큰 숫자는 <b>용량 1.00 µg/kg/min</b>,<br>옆의 작은 숫자가 펌프가 계산한 <b>45.00 mL/h</b>예요.</div>
<div class="note">용량을 <b>0.5</b>로 내리면? 펌프가 바로 <b>22.5 mL/h</b>로 다시 계산해요.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "꼭 확인할 것", "Double check")}
<div class="check">
<p>✅ Solution에는 <b>섞은 뒤 총 부피</b><small>40 mg + 5DW 460 mL → 500 mL. 460을 넣으면 41.4 mL/h로 계산돼 약이 덜 들어가요.</small></p>
<p>✅ 체중은 <b>처방 기준 체중</b><small>체중이 바뀌면 약 정보부터 다시 넣어요.</small></p>
<p>✅ 단위가 <b>mcg/kg/min</b>인지 <b>mcg/min</b>인지<small>같은 약도 병원마다 처방 단위가 달라요.</small></p>
<p>✅ 시작 전 <b>다른 간호사와 이중 확인</b><small>고위험 약물은 화면의 용량·속도를 함께 읽어요.</small></p>
</div>
<div class="note">펌프 기종마다 메뉴 이름과 순서가 달라요. <b>우리 병동 펌프</b>로 한 번 확인해 보세요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "직접 눌러 보세요", "Try it on NURSEWAY")}
<div class="shot pump"><img src="pump-set.png"></div>
<div class="note">널스웨이 <b>인퓨전 펌프 심화편</b>에서 Dose 모드를 처음부터 끝까지 직접 연습할 수 있어요. 지금 무료 · 프로필 링크 {SITE}</div>
<div class="note" style="background:#fff">선생님 병동은 <b>mcg</b>로 맞추나요, <b>mL/h</b>로 맞추나요? 댓글로 알려 주세요 💬</div>
<div class="cta"><span class="l">🔖 저장하고 근무 때 보기</span><span>➕ 팔로우</span></div>
{ft(6)}</div>"""


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)

main()
