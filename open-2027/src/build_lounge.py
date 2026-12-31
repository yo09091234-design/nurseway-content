"""널스 라운지 소개 캐러셀 (6장). python3 build_lounge.py → ../lounge/01~06.png
기능은 nurseway main lib/lounge.ts · components/lounge 기준(게시판 3개, 멘토 배지, 질문 글 진단명 → 케이스 실습 연결, 검색 · 최신/인기순, 저장).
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
<h2><span class="no">01</span> 신규간호사 라운지</h2>
<p class="lead s">독립 고민, 근무 이야기, 응원과 공감<br>나만 힘든 게 아니라는 걸 알게 돼요</p>
<div class="post"><span class="ex">예시</span><span class="bd">신규간호사 라운지</span>
<h4>독립 2주 차, 오늘은 조금 덜 헤맸어요</h4>
<p>다들 첫 달은 어떻게 버티셨나요?</p></div>
<div class="post" style="margin-top:12px"><span class="ex">예시</span><span class="bd">신규간호사 라운지</span>
<h4>나이트 끝나고 퇴근길, 다들 뭐 하세요?</h4>
<p>오늘은 그냥 누가 수고했다고 말해 줬으면 좋겠어요.</p></div>
<div class="tags"><span><b>공감</b> · 댓글</span><span>닉네임으로 편하게</span></div>
""", extra=corner("cat", "오늘 근무도 정말<br><b>수고 많았어요.</b>"))

D.card(4, """
<h2><span class="no">02</span> 선배에게 물어봐</h2>
<p class="lead s">물어보기 어려웠던 것, 여기선 편하게<br>멘토 배지를 단 선배 간호사가 함께 답해요</p>
<div class="post"><span class="ex">예시</span><span class="bd">선배에게 물어봐</span>
<h4>심부전 환자 이뇨제 들어간 뒤에<br>I/O는 언제, 뭘 같이 봐야 하나요?</h4>
<p>아직 혼자 볼 때마다 놓치는 게 있는 것 같아요.</p>
<div class="who"><i></i>답변 · 선배 간호사 <em class="mb">멘토</em></div></div>
<div class="link">글에 <b>심부전</b>이 나오면 → <b>심부전 케이스 실습</b>으로 바로 연결</div>
<p class="note" style="margin-top:16px">질문에 진단명이 나오면 <b>관련 케이스 실습</b>을 함께 보여 드려요</p>
""", extra=corner("owl", "모르는 건 부끄러운 게 아니에요.<br><b>묻는 게 실력</b>이에요."))

D.card(5, """
<h2><span class="no">03</span> 공부 인증</h2>
<p class="lead s">오늘 배운 것 한 줄씩<br>쌓이면 내 성장 기록이 돼요</p>
<div class="post"><span class="ex">예시</span><span class="bd">공부 인증</span>
<h4>오늘 벤틸레이터 알람 실습 끝!</h4>
<p>High pressure 알람 나면 먼저 환자부터 보기, 기억했어요.</p></div>
<div class="post" style="margin-top:12px"><span class="ex">예시</span><span class="bd">공부 인증</span>
<h4>3-way 방향 이제 안 헷갈려요</h4>
<p>날개 없는 쪽이 막힌다! 실습 3번 하고 외웠어요.</p></div>
<div class="tags"><span>글 <b>저장</b></span><span><b>검색</b></span><span>최신순 · <b>인기순</b></span></div>
""", extra=corner("cat", "길게 안 써도 돼요.<br><b>오늘 한 줄</b>이면 충분해요."))

D.card(6, """
<h2>첫 글을<br>남겨 주세요</h2>
<div class="url">www.nurseway.co.kr</div>
<p class="lead s" style="margin-top:22px">로그인 → 아래 메뉴 <b style="color:var(--ink)">라운지</b></p>
<div class="cta" style="margin-top:34px"><span class="l">저장해 두기</span><span class="l">동기에게 공유</span><span>팔로우</span></div>
""", extra=duo("owl", "동기에게도<br>같이 오자고 해 주세요!"), stage_top=520)

if __name__ == "__main__":
    D.build("g")
