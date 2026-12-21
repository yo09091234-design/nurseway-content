"""널스웨이 신규쌤 노트 #22 '혈당 재고 인슐린 주기 전 확인'
실행: python3 build.py (node + playwright 필요) → ../ 에 01~06.png
스타일은 ../../src/build.py(널스웨이 시작 세트)와 같아요. 다음 편은 이 파일을 복사해 EP와 PAGES만 바꾸면 돼요."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
CSS = os.path.relpath(os.path.join(HERE, "..", "..", "..", "..", "card-news", "joonganma", "template", "series.css"), HERE)
SITE = "www.nurseway.co.kr"
N = 6
EP = "신규쌤 노트 #22"

STYLE = f"""<link rel="stylesheet" href="{CSS}"><style>
:root{{--teal:#2A86C6;--teal-soft:#E0EFFA;--mint:#8CCBF0}}
body{{background:#fff}}
.card{{background:linear-gradient(180deg,#CDE9FA 0%,#E6F4FD 38%,#F6FBFF 100%);padding-top:150px;margin:0}}
.logo{{font-family:'Jua','NSK';font-weight:400;font-size:28px;padding:8px 22px;gap:0}}
.logo b{{color:#8CCBF0;font-weight:400}}
.item,.box{{box-shadow:0 8px 26px rgba(42,110,170,.10)}}
.note{{background:#DCEBF6}}
.sec{{display:flex;gap:26px;align-items:center}}
.sec .no{{flex:0 0 auto;font-size:84px;font-weight:900;color:var(--teal);line-height:1;letter-spacing:-.03em}}
.sec h1{{font-size:62px}}
.en2{{font-size:30px;font-weight:500;color:var(--sub);margin-top:6px}}
.item{{padding:26px 34px;margin-top:20px;gap:28px}}
.item .ic{{flex:0 0 128px;height:112px;font-size:60px}}
.term{{font-size:40px}}
.desc{{font-size:28px}}
.cv{{padding-top:150px}}
.cv .kick{{font-size:34px;font-weight:700;color:var(--teal)}}
.cv h1{{font-family:'Jua','NSK';font-weight:400;font-size:108px;line-height:1.12;margin-top:14px}}
.cv h1 b{{color:var(--teal);font-weight:400}}
.cv .lead{{font-size:34px;color:var(--sub);margin-top:22px;line-height:1.5}}
.shot{{margin-top:44px;border-radius:32px;overflow:hidden;background:#fff;padding:14px;box-shadow:0 12px 34px rgba(42,110,170,.16)}}
.shot img{{display:block;width:100%;border-radius:22px}}
.free{{display:inline-block;margin-top:26px;background:var(--teal);color:#fff;font-weight:900;font-size:30px;padding:12px 26px;border-radius:40px}}
.certwrap{{position:absolute;right:88px;bottom:130px;width:430px;transform:rotate(3deg)}}
.certwrap img{{width:100%;border-radius:26px;box-shadow:0 18px 40px rgba(18,48,71,.22);display:block}}
.foot .src{{font-size:26px}}

.bub{{position:relative;max-width:760px;background:#fff;border-radius:34px;padding:26px 34px;font-size:34px;font-weight:700;color:var(--navy);box-shadow:0 10px 30px rgba(42,110,170,.14);line-height:1.4}}
.bub small{{display:block;font-size:24px;font-weight:700;color:var(--teal);margin-bottom:6px}}
.bub.me{{margin-left:auto;background:var(--teal);color:#fff}}
.bub.me small{{color:#CFE8F8}}
.chat{{display:flex;flex-direction:column;gap:22px;margin-top:56px}}
.chat.tight{{margin-top:34px;gap:18px}}
.chat.tight .bub{{font-size:31px;padding:22px 30px}}
.check{{background:#fff;border-radius:32px;padding:30px 40px;margin-top:30px;box-shadow:0 8px 26px rgba(42,110,170,.10)}}
.check h3{{font-size:30px;font-weight:900;color:var(--teal);margin:14px 0 6px}}
.check h3:first-child{{margin-top:0}}
.check p{{font-size:29px;line-height:1.6;color:var(--ink);margin:0}}
.cta{{display:flex;gap:16px;margin-top:28px}}
.cta span{{flex:1;text-align:center;background:var(--teal);color:#fff;font-weight:900;font-size:28px;padding:18px 0;border-radius:24px}}
.cta span.l{{background:#fff;color:var(--teal);box-shadow:0 8px 26px rgba(42,110,170,.10)}}
.lt{{font-family:"NSK";font-weight:900;font-size:76px;color:var(--teal)}}
.memo{{background:#fff;border-radius:32px;padding:30px 38px;margin-top:30px;box-shadow:0 8px 26px rgba(42,110,170,.10);font-size:32px;line-height:1.5;color:var(--ink)}}
.memo .row{{padding:18px 0;border-bottom:3px dashed #D7E8F5;display:flex;gap:18px}}
.memo .row:last-child{{border-bottom:0}}
.memo .k{{flex:0 0 120px;font-weight:900;color:var(--teal)}}
.memo.ph .k{{flex-basis:170px;white-space:nowrap}}
.memo .red{{color:#E0674F;font-weight:700}}
</style>"""


def hd(i):
    return (f'<div class="hd"><div class="brand"><span class="logo">NURSE<b>WAY</b></span>'
            f'<span class="ep">{EP}</span></div><span class="pg">{i:02d} / {N:02d}</span></div>')


def ft(i):
    dots = "".join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, N + 1))
    return f'<div class="foot"><span>간호사의 길잡이</span><span class="src">{SITE}</span><div class="dots">{dots}</div></div>'


def item(ic, term, sub, desc):
    return (f'<div class="item"><div class="ic">{ic}</div><div class="tx"><div class="term">{term} <small>{sub}</small></div>'
            f'<p class="desc">{desc}</p></div></div>')


def sec(no, ko, en):
    return f'<div class="sec"><span class="no">{no}</span><div><h1>{ko}</h1><div class="en2">{en}</div></div></div>'


def bub(who, text, me=False):
    return f'<div class="bub{" me" if me else ""}"><small>{who}</small>{text}</div>'


PAGES = {}

PAGES["01"] = f"""<div class="card cv">{hd(1)}
<div class="kick">인슐린, 그냥 주면 안 돼요</div>
<h1><b>혈당 재고</b><br>인슐린 주기 전</h1>
<p class="lead">측정 · 확인 · 투여 · 관찰.<br>네 단계만 기억해요.</p>
<div class="chat">
{bub("선배", "혈당 몇이야? 처방 다시 봤어?")}
{bub("나", "아… 아직 못 쟀어요 😥", me=True)}
</div>
<div class="cta" style="margin-top:40px"><span class="l">🩸 측정</span><span class="l">📋 확인</span><span class="l">💉 투여</span></div>
{ft(1)}</div>"""

PAGES["02"] = f"""<div class="card">{hd(2)}
{sec("01", "혈당 제대로 재기", "Check glucose right")}
{item("🧼","손 씻기","손에 묻은 당 주의","음식 · 수액이 묻으면 높게 나와요. 알코올은 말린 뒤에.")}
{item("👆","찌르는 자리","손가락 옆면","수액이 들어가는 팔 쪽 손가락은 피해요.")}
{item("📟","측정기","쓰기 전 확인","정도 관리, 스트립 유효기간을 병원 기준대로 봐요.")}
{item("🕒","측정 시간","처방대로","식전 · 식후 · 취침 전 중 처방된 시간에 재요.")}
<div class="note">값이 이상하면 <b>다시 재서</b> 확인하고 보고해요.</div>
{ft(2)}</div>"""

PAGES["03"] = f"""<div class="card">{hd(3)}
{sec("02", "주기 전에 확인할 것", "Before giving insulin")}
<div class="memo ph">
<div class="row"><span class="k">처방</span><span>인슐린 이름 · 용량 · 시간</span></div>
<div class="row"><span class="k">혈당</span><span>방금 잰 값으로 용량표 확인</span></div>
<div class="row"><span class="k red">식사</span><span>먹을 수 있나요? 금식 · 구토 · 식사 거부?</span></div>
<div class="row"><span class="k">종류</span><span>빠른 작용 · 긴 작용, 이름 비슷한 약 주의</span></div>
<div class="row"><span class="k">단위</span><span>'U' 말고 <b>'단위'</b>로 써요 (0으로 잘못 읽혀요)</span></div>
<div class="row"><span class="k">두 명</span><span>고위험 약, 병원 기준대로 함께 확인</span></div>
</div>
<div class="memo" style="font-size:29px;padding:24px 34px"><b style="color:var(--teal)">이럴 땐 이렇게</b><br>"속이 안 좋아서 못 먹겠어요" 😣<br>→ 인슐린 <span class="red">주기 전에</span> 담당의에게 보고 · 지시대로 · 기록</div>
<div class="note warn" style="margin-top:24px">용량과 보고 기준은 <b>처방과 병원 프로토콜</b>을 따라요.</div>
{ft(3)}</div>"""

PAGES["04"] = f"""<div class="card">{hd(4)}
{sec("03", "투여할 때", "Giving insulin")}
{item("💉","눈금","단위 확인","인슐린 전용 주사기 · 펜 눈금을 소리 내어 확인해요.")}
{item("🔄","부위 돌려 쓰기","같은 자리 X","배 · 허벅지 · 팔, 같은 자리 반복은 피해요.")}
{item("🍽️","식사 시간","처방대로 맞추기","빠른 작용 인슐린은 식사 시간과 맞춰요.")}
{item("✍️","기록","바로 남기기","혈당 · 용량 · 부위 · 시간을 바로 기록해요.")}
<div class="note">인슐린 펜은 <b>환자 한 명 전용</b>, 바늘은 매번 새것.</div>
{ft(4)}</div>"""

PAGES["05"] = f"""<div class="card">{hd(5)}
{sec("04", "저혈당 알아차리기", "Watch for hypoglycemia")}
<div class="memo">
<div class="row"><span class="k red">증상</span><span>식은땀 · 떨림 · 두근거림 · 배고픔</span></div>
<div class="row"><span class="k red"></span><span>어지러움 · 멍함 · 말 어눌 · 의식 저하</span></div>
<div class="row"><span class="k">1</span><span><b>바로 혈당 재기</b></span></div>
<div class="row"><span class="k">2</span><span>병원 저혈당 기준대로 당 보충</span></div>
<div class="row"><span class="k">3</span><span>정해진 시간 뒤 다시 재기 · 보고</span></div>
</div>
<div class="note">자는 환자 · 의식 없는 환자는 <b>증상이 안 보일 수</b> 있어요.</div>
<div class="note warn" style="margin-top:20px">기준 수치와 당 보충 방법은 <b>처방과 병원 프로토콜</b>을 따라요.</div>
{ft(5)}</div>"""

PAGES["06"] = f"""<div class="card">{hd(6)}
{sec("05", "한 장 정리", "Save this for your shift")}
<div class="check">
<h3>혈당 재고 인슐린 주기 전</h3>
<p>✅ 손 씻고, 알코올 마른 뒤 측정<br>✅ 처방 · 방금 잰 혈당 · 용량표<br>✅ 먹을 수 있는지 꼭 확인<br>✅ '단위'로 쓰고, 두 명이 확인<br>✅ 부위 돌려 쓰기 · 펜은 한 명 전용<br>✅ 저혈당 증상 보이면 바로 재기 · 보고</p>
</div>
<div class="note">선생님 병동의 <b>인슐린 실수 예방 팁</b>도 댓글로 알려 주세요 💬</div>
<div class="note" style="margin-top:22px;background:#fff">다음 편 예고 👉 <b>산소 요법 기구별 차이</b></div>
<div class="cta"><span class="l">🔖 저장하고 근무 전에 보기</span><span>➕ 팔로우</span></div>
{ft(6)}</div>"""


def main():
    for name, body in PAGES.items():
        open(os.path.join(HERE, f"_{name}.html"), "w", encoding="utf-8").write(
            f"<!doctype html><html><head><meta charset='utf-8'>{STYLE}</head><body>{body}</body></html>")
    open(os.path.join(HERE, "_profile.html"), "w", encoding="utf-8").write("<!doctype html><html><body></body></html>")
    subprocess.run(["node", os.path.join(HERE, "render.js"), HERE, OUT, *PAGES.keys()], check=True)
    os.remove(os.path.join(OUT, "profile.png"))

main()
