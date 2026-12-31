"""실습 소개 캐러셀 (8장). python3 build_labs.py → ../labs/01~08.png
사용자 요청(2026-12-31): 오픈 캐러셀과 같은 형태로, 3-way · 펌프 · 코드블루 · 의사 노티 · 인수인계 실습 소개. 화면은 public/sims 실제 캡처."""
import os
from common import Deck, corner, duo, row, shot, HERE
D = Deck("널스웨이 실습실", 8, os.path.join(HERE, "..", "labs"))

D.card(1, """
<div class="date">신규간호사 실습실</div>
<h1 style="margin-top:22px">병동에서 매일 하는 일,<br><b>먼저 손에 익혀요</b></h1>
<p class="lead">3-way부터 코드블루, 노티, 인수인계까지<br>널스웨이에서 직접 해 보세요</p>
""", extra=duo("owl", "틀려도 괜찮아요.<br>여기선 연습이니까!"), stage_top=540)

D.card(2, f"""
<h2><span class="no">01</span> 3-way 조작</h2>
<p class="lead s">손잡이를 직접 돌려 보며<br>수액과 약이 어디로 흐르는지 눈으로 봐요</p>
{shot('tw', 430, '손잡이를 끌어서 돌려요', m=True, pos='center', bot=True)}
<div class="rows tight">
{row(1, "기본편", "수액백 쪽 · 환자 쪽 막기, 수액이 멈췄을 때")}
{row(2, "심화편 · IV 측주", "약 주고 식염수로 플러시하는 순서")}
</div>
""", stage_top=100)

D.card(3, f"""
<h2><span class="no">02</span> 인퓨전 펌프 3종</h2>
<p class="lead s">수액 세트 장착부터 속도 입력, 알람 대처,<br>근무 끝 I/O 기록 · 제로잉까지</p>
<div class="trio">{shot('pump1', 440, '단일 펌프', pos='center')}{shot('pump2', 440, '듀얼 펌프', pos='center')}{shot('pump3', 440, '실린지 펌프', pos='center')}</div>
<div class="rows tight">
{row(1, "기본 · mL/h", "처방 확인 → 장착 → 속도 · 주입량 입력")}
{row(2, "심화 · Dose 모드", "µg/kg/min으로 노르에피네프린 넣기")}
</div>
""", stage_top=100)

D.card(4, f"""
<h2><span class="no">03</span> 심정지 대응 (코드블루)</h2>
<p class="lead s">모니터 알람을 알아차리는 순간부터<br>코드 호출 · 가슴압박 · 리듬 판단 · 회복 뒤 관리까지</p>
<div class="trio" style="align-items:stretch"><div style="flex:1.35;display:flex">{shot('cb3d', 540, '3D 모니터 알람', pos='center', m=True, bot=True)}</div><div style="flex:1;display:flex">{shot('cbq', 540, '먼저 할 일 고르기', pos='top', bot=True)}</div></div>
<div class="tags"><span><b>VF</b> · <b>PEA</b> · <b>무수축</b> 세 사례</span><span>제세동기</span><span>루카스</span><span>기관삽관 보조</span></div>
""", stage_top=100)

D.card(5, f"""
<h2><span class="no">04</span> 의사 노티 (SBAR)</h2>
<p class="lead s">환자가 나빠졌을 때 이상한 값 찾기,<br>EMR에서 보고할 것 모으기, 누구에게 보고할지까지</p>
<div class="trio"><div style="flex:1.3;display:flex">{shot('notiemr', 520, '가상 EMR 보고 기준', pos='left top', m=True, bot=True)}</div><div style="flex:1;display:flex">{shot('notiq', 520, '누구에게 보고할까', pos='top', bot=True)}</div></div>
<div class="tags"><span><b>S</b>상황 · <b>B</b>배경 · <b>A</b>평가 · <b>R</b>요청</span><span>구두 처방 되읽기</span><span>30분 뒤 재보고</span></div>
""", stage_top=100)

D.card(6, f"""
<h2><span class="no">05</span> 인수인계</h2>
<p class="lead s">가상 EMR에서 꼭 넘길 정보를 골라<br>환자 소개 → 계통별 → 할 일 순서로</p>
<div class="trio"><div style="flex:1.3;display:flex">{shot('hoemr', 560, '가상 EMR 환자 요약', pos='left top', m=True, bot=True)}</div><div style="flex:1;display:flex">{shot('hoq', 560, '꼭 넘길 정보 고르기', pos='top', bot=True)}</div></div>
<div class="tags"><span>꼭 넘길 정보 고르기</span><span><b>침상</b>에서 펌프 · 라인 함께 확인</span></div>
""", stage_top=100)

D.card(7, f"""
<h2>이런 실습도<br><b style="color:var(--mint)">함께 열려 있어요</b></h2>
<div class="grid">
<div><h3>하이플로</h3><p>Airvo 2 회로 연결 ·<br>온도 · 유량 · FiO2</p></div>
<div><h3>벤틸레이터</h3><p>회로 조립 · 모드 4가지 ·<br>알람 대처</p></div>
<div><h3>CRRT · ECMO</h3><p>프라이밍 · 치료 값 ·<br>콘솔 수치 읽기</p></div>
<div><h3>A-line</h3><p>영점 · 변환기 높이 ·<br>ABGA 채혈</p></div>
<div><h3>홈벤틸레이터</h3><p>가정용 회로 ·<br>배터리 전환 알람</p></div>
<div><h3>세트 · 의료기구</h3><p>드레싱 · 봉합 · 도뇨 ·<br>흉관 · C-line</p></div>
</div>
""", extra=corner("cat", "연습 모드로 익히고<br><b>실전 모드</b>로 확인해요."))

D.card(8, """
<h2>오늘 하나만<br>해 봐도 달라요</h2>
<div class="url">www.nurseway.co.kr</div>
<p class="lead s" style="margin-top:22px">로그인하고 실습실에서 골라 보세요</p>
<div class="cta" style="margin-top:34px"><span class="l">저장해 두기</span><span class="l">동기에게 공유</span><span>팔로우</span></div>
""", extra=duo("cat", "어려운 단계는<br>제가 옆에서 알려 줄게요!"), stage_top=520)

if __name__ == "__main__":
    D.build("l")
