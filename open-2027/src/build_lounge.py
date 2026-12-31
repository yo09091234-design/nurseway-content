"""널스 라운지 소개 캐러셀 (6장). python3 build_lounge.py → ../lounge/01~06.png
기능은 nurseway main lib/lounge.ts · components/lounge 기준(게시판 3개, 멘토 배지, 질문 글 진단명 → 케이스 실습 연결, 검색 · 최신/인기순, 저장, 라운지 약속 · 신고).
글 카드는 실제 회원 글이 아니라 '예시' 표시를 단 보기용."""
import os
from common import Deck, corner, duo, row, shot, HERE
D = Deck("NURSE LOUNGE", 6, os.path.join(HERE, "..", "lounge"))

D.card(1, """
<div class="date">널스 라운지 오픈</div>
<h1 style="margin-top:22px">혼자가 아니에요<br><b>우리 함께 성장해요</b></h1>
<p class="lead">신규간호사와 선배 간호사가<br>묻고, 답하고, 응원하는 곳</p>
""", extra=duo("cat", "오늘 근무 이야기,<br>여기서 나눠요!"), stage_top=540)

D.card(2, f"""
<h2>게시판은 <b style="color:var(--mint)">세 가지</b></h2>
{shot('lounge2', 380, pos='top')}
<div class="rows tight">
{row(1, "신규간호사 라운지", "독립 고민, 근무 이야기, 응원과 공감")}
{row(2, "선배에게 물어봐", "궁금한 임상 업무와 적응 방법 질문")}
{row(3, "공부 인증", "오늘 배운 것과 성장 기록 나누기")}
</div>
""", stage_top=100)

D.card(3, """
<h2><span class="no">01</span> 선배에게 물어봐</h2>
<p class="lead s">물어보기 어려웠던 것, 여기선 편하게<br>멘토 배지를 단 선배 간호사가 함께 답해요</p>
<div class="post"><span class="ex">예시</span><span class="bd">선배에게 물어봐</span>
<h4>심부전 환자 이뇨제 들어간 뒤에<br>I/O는 언제, 뭘 같이 봐야 하나요?</h4>
<p>아직 혼자 볼 때마다 놓치는 게 있는 것 같아요.</p>
<div class="who"><i></i>답변 · 선배 간호사 <em class="mb">멘토</em></div></div>
<div class="link">글에 <b>심부전</b>이 나오면 → <b>심부전 케이스 실습</b>으로 바로 연결</div>
<p class="note" style="margin-top:16px">질문에 진단명이 나오면 <b>관련 케이스 실습</b>을 함께 보여 드려요</p>
""", extra=corner("owl", "모르는 건 부끄러운 게 아니에요.<br><b>묻는 게 실력</b>이에요."))

D.card(4, """
<h2><span class="no">02</span> 공부 인증 · 라운지</h2>
<p class="lead s">오늘 배운 것 한 줄, 근무 끝난 마음 한 줄<br>쌓이면 내 성장 기록이 돼요</p>
<div class="post"><span class="ex">예시</span><span class="bd">공부 인증</span>
<h4>오늘 벤틸레이터 알람 실습 끝!</h4>
<p>High pressure 알람 나면 먼저 환자부터 보기, 기억했어요.</p></div>
<div class="post" style="margin-top:12px"><span class="ex">예시</span><span class="bd">신규간호사 라운지</span>
<h4>독립 2주 차, 오늘은 조금 덜 헤맸어요</h4>
<p>다들 첫 달은 어떻게 버티셨나요?</p></div>
<div class="tags"><span>공감 · 댓글</span><span>글 <b>저장</b></span><span><b>검색</b></span><span>최신순 · <b>인기순</b></span></div>
""", extra=corner("cat", "길게 안 써도 돼요.<br><b>오늘 한 줄</b>이면 충분해요."))

D.card(5, f"""
<h2><span class="no">03</span> 라운지 약속</h2>
<p class="lead s">모두가 안심하고 쓸 수 있게 지켜요</p>
<div class="rows tight">
{row(1, "환자 정보는 쓰지 않아요", "이름 · 등록번호 · 사진 등 알아볼 수 있는 정보")}
{row(2, "병원 내부 자료는 올리지 않아요", "프로토콜 원문 · 전산 화면 캡처")}
{row(3, "사람을 지목하지 않아요", "실명 · 병원 이름으로 비난하지 않기")}
{row(4, "틀린 정보는 신고해요", "확인 뒤 바로잡거나 숨겨요 · 개인정보 같은 말은 올리기 전에 한 번 더 알려 드려요")}
</div>
""", extra=corner("cat", "실제 간호는 <b>기관 지침과 처방</b>이<br>먼저예요."))

D.card(6, """
<h2>첫 글을<br>남겨 주세요</h2>
<div class="url">www.nurseway.co.kr</div>
<p class="lead s" style="margin-top:22px">로그인 → 아래 메뉴 <b style="color:var(--ink)">라운지</b></p>
<div class="cta" style="margin-top:34px"><span class="l">저장해 두기</span><span class="l">동기에게 공유</span><span>팔로우</span></div>
""", extra=duo("owl", "동기에게도<br>같이 오자고 해 주세요!"), stage_top=520)

if __name__ == "__main__":
    D.build("g")
