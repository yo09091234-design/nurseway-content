"""오픈 홍보 캐러셀 (2027-01-01 10:00 KST, 9장). python3 build_open.py → ../01~09.png
사용자 구성(2026-12-31): 1 무료 자가진단 2 맞춤형 학습플랜 3 가상부서 근무 4 의료장비 세팅 5 케이스 실습 6 짧은 강의.
짧은 강의 · 나에게 맞춘 일일/주간 플랜은 아직 '오픈 예정'(lib/soon.ts) → 카드에 오픈 예정 표시. 지금 열린 것은 과별 1주일 플랜(lib/weekplan.ts)."""
import os
from common import Deck, corner, duo, row, shot, HERE
D = Deck("2027.01.01 GRAND OPEN", 9, os.path.join(HERE, ".."))

D.card(1, """
<div class="date">1월 1일 오전 10시 오픈</div>
<h1 style="margin-top:22px">널스웨이가<br><b>문을 열었어요</b></h1>
<p class="lead">보는 강의 말고, 직접 해 보는 실습<br>신규간호사를 위한 가상병원</p>
""", extra=duo("cat", "어떤 걸 해 볼 수 있는지<br>넘겨서 보세요!"), stage_top=540)

D.card(2, """
<h2>널스웨이에서<br><b style="color:var(--mint)">이런 걸 해 볼 수 있어요</b></h2>
<div class="grid">
<div><h3><b>01</b>무료 자가진단</h3><p>가상 근무 한 번으로<br>내 판단 알아보기</p></div>
<div><h3><b>02</b>학습 플랜</h3><p>오늘 할 공부를<br>하루 한 칸씩</p></div>
<div><h3><b>03</b>가상 부서 근무</h3><p>병동 · 응급실 ·<br>수술실 · 중환자실</p></div>
<div><h3><b>04</b>의료장비 세팅</h3><p>펌프 · 벤틸레이터 ·<br>CRRT · ECMO</p></div>
<div><h3><b>05</b>케이스 실습</h3><p>진단명으로 찾아<br>근무 흐름대로</p></div>
<div><span class="soon">오픈 예정</span><h3><b>06</b>짧은 강의</h3><p>막힌 곳만<br>짧게 바로 보기</p></div>
</div>
""", extra=corner("owl", "처음이라면 <b>자가진단부터</b> 시작해 보세요."))

D.card(3, f"""
<h2><span class="no">01</span> 무료 자가진단</h2>
<p class="lead s">가상병동 이브닝 근무 한 번으로<br>인계 · 우선순위 · V/S 판단 · SBAR 노티 · 기록까지</p>
{shot('check', 600)}
<div class="tags"><span><b>로그인 없이</b> 바로</span><span>약 <b>7분</b></span><span>끝나면 <b>성장 리포트</b></span></div>
""", stage_top=100)

PLAN = [("1일차", "우리 과 환자 파악하기", "EMR에서 처방 · V/S · 검사 · 인계 읽기", "15분", True),
        ("2일차", "STEMI 케이스", "심전도와 PCI 전후 간호", "12분", True),
        ("3일차", "NSTEMI 케이스", "심근효소와 항응고제", "12분", False),
        ("4일차", "심부전 케이스", "이뇨제 · I/O · 전해질", "15분", False),
        ("5일차", "심방세동 케이스", "심박수 조절과 항응고", "12분", False),
        ("6일차", "환자 급변 보고", "흉통 · 저혈압을 SBAR로", "15분", False),
        ("7일차", "주간 복습", "가장 헷갈렸던 케이스 다시", "10분", False)]
pd = "".join(f'<div class="pd"><span class="d{"" if on else " off"}">{d}</span><div class="t">{t} <small style="display:inline;margin-left:6px">{s}</small></div><span class="m">{m}</span><span class="ck{" on" if on else ""}"></span></div>' for d, t, s, m, on in PLAN)
D.card(4, f"""
<h2><span class="no">02</span> 맞춤형 학습 플랜</h2>
<p class="lead s">근무하는 과에 맞춰 하루 10~20분<br>요일 대신 1일차~7일차, 3교대여도 하루 한 칸씩</p>
<div class="plan"><div class="hd">순환기내과 1주일 플랜<span>예시</span></div>{pd}</div>
<p class="note" style="margin-top:16px">자가진단 결과에 맞춘 <b>나만의 일일 · 주간 플랜</b>은 <b style="color:#B7791F">오픈 예정</b>이에요</p>
""", stage_top=100)

D.card(5, f"""
<h2><span class="no">03</span> 가상 부서 근무</h2>
<p class="lead s">3D 병동을 걸어 다니며<br>가상 전산(EMR)으로 근무 하나를 끝까지</p>
{shot('icu3d', 530, '가상중환자실 · 간호사 스테이션', m=True, pos='center', bot=True)}
<div class="tags"><span><b>병동</b> 이브닝</span><span><b>응급실</b> 가슴 통증</span><span><b>수술실</b> 체크리스트</span><span><b>중환자실</b> 벤트 알람</span></div>
""", stage_top=100)

D.card(6, f"""
<h2><span class="no">04</span> 의료장비 세팅</h2>
<p class="lead s">3D 장비를 직접 눌러 보며 연결 · 설정 · 알람까지<br>연습 모드에선 선생님이 한 단계씩 알려 줘요</p>
<div class="trio">{shot('pump1', 520, '3D 장비 살펴보기', pos='center')}{shot('pumppanel', 520, '버튼 직접 누르기', pos='center')}</div>
<div class="tags"><span>Airvo 2</span><span>펌프 3종</span><span>벤틸레이터</span><span>홈벤트</span><span>CRRT</span><span>ECMO</span><span>A-line</span></div>
""", stage_top=100)

D.card(7, f"""
<h2><span class="no">05</span> 케이스 실습</h2>
<p class="lead s">오늘 본 환자, 진단명으로 찾아서<br>접근법 · 검사 · 약물 · 판단까지 근무 흐름대로</p>
{shot('cases', 590)}
<p class="note" style="margin-top:20px">낯선 시술은 시작 전에 <b>짧은 설명</b>으로 먼저 알려 드려요</p>
""", stage_top=100)

D.card(8, f"""
<h2><span class="no">06</span> 짧은 강의 <span class="soon" style="font-size:28px">오픈 예정</span></h2>
<p class="lead s">실습에서 막힌 부분을 짧은 강의로 바로 이어서<br>웨이 선생님 · 나이 선생님이 설명해요</p>
{shot('lecture', 470, pos='center')}
<div class="tags"><span>벤틸레이터 <b>모드</b></span><span><b>알람</b> 뜻</span><span><b>적용 환자</b></span><span>강의 뒤 <b>확인 문제</b></span></div>
<p class="note" style="margin-top:18px">첫 시리즈는 <b>벤틸레이터</b>부터 준비하고 있어요</p>
""", stage_top=100)

D.card(9, """
<h2>지금 바로<br>들어와 보세요</h2>
<div class="url">www.nurseway.co.kr</div>
<p class="lead s" style="margin-top:22px">프로필 링크에서도 바로 열려요</p>
<div class="cta" style="margin-top:34px"><span class="l">저장해 두기</span><span class="l">동기에게 공유</span><span>팔로우</span></div>
""", extra=duo("owl", "무료 자가진단부터<br>같이 시작해요!"), stage_top=520)

if __name__ == "__main__":
    D.build("")
