# 널스웨이 프리셉터 강의 영상 프로젝트 (원본)

고양이·부엉이 프리셉터가 강의하는 영상 2편(가상병동 체험강의, 케이스 스터디 강의)을 만드는 전체 소스예요.
모두 파이썬 + ffmpeg로 그려요. 화면 1920x1080, 30fps.

## 빠르게 실행
```bash
pip install -r requirements.txt          # ffmpeg 따로 설치
python src/build4.py 0                   # 가상병동 편 → output/ward.mp4
python src/build4.py 1                   # 케이스 편   → output/case.mp4
python src/chartest.py                   # 캐릭터만 크게 나오는 테스트 → output/character-test.mp4
ONLY=5 PROCS=1 python src/build4.py 1    # 5번 줄만 다시 그리기(build/case/s005.mp4)
```
음성(audio/)이 이미 들어 있어서 인터넷 없이 다시 그릴 수 있어요. 대본을 고쳐서 mp3를 지우면 그 줄만 edge-tts로 새로 만들어요(인터넷 필요).

## 폴더
| 위치 | 내용 |
|---|---|
| src/scripts.py | 강의 대본. 줄마다 (선생님, 자막, 읽는 법). 슬라이드 S(), 항목 보이기 R(n) |
| src/walk.py | 대본을 줄 목록(슬라이드 종류, 보이는 항목 수, 말하는 선생님, 자막)으로 풀기 |
| src/render.py | 배경·슬라이드·자막·이름표 그리기(PIL). 캐릭터 자리 CH, 바닥 FOOT |
| src/rig.py | **2D 컷아웃 리그**. rig_manifest.json의 x·y·pivot·parent·z로 부위를 조립하고 관절마다 회전. 입 모양 교체, 눈 깜빡임(눈꺼풀 조각) |
| src/motion.py | **움직임·립싱크(안정화 버전)**. 모음→입 모양 표, 입 모양 최소 3프레임 유지, 부드러운 끄덕임, 제스처 GEST, 호흡·꼬리·깜빡임 |
| src/build4.py | **강의 영상 렌더링**. 음성 만들기(edge-tts, 단어 시간 포함) → 줄마다 영상 조각(s###.mp4) → 이어 붙이기. v4 영상을 만든 코드(움직임 함수 pose_for가 이 파일 안에 있음) |
| src/chartest.py | 캐릭터 안정화 테스트 영상. motion.py를 씀 |
| assets/puppet/ | 받은 부위별 캐릭터 에셋 그대로(cat/, owl/의 parts·face·rig_manifest.json, preview.html, README_ko.md) |
| assets/fonts/ | Pretendard 글꼴(SIL OFL) |
| assets/brand/, assets/preceptor_flat/ | 로고, 배경 지운 한 장짜리 캐릭터(예전 버전용) |
| audio/ward, audio/case, audio/test | 원본 음성 a###.mp3 + 단어 시간 a###.json([시작초, 길이초, 단어]) |
| output/ | 결과 영상(v4 두 편, 캐릭터 테스트) |
| legacy/ | 예전 방식(v1~v3: 그림 한 장을 휘는 방식). 참고용 |

## 립싱크 방식
1. edge-tts가 주는 단어별 시작·길이(WordBoundary)를 audio/*.json에 저장해요.
2. 단어 길이를 글자 수로 나눠 글자마다 시간을 정하고, 한글 모음으로 입 모양을 골라요.
   ㅏ·ㅑ·ㅘ → A_open / ㅣ·ㅔ·ㅐ·ㅟ → E_wide / ㅗ·ㅛ·ㅚ → O_round / ㅜ·ㅠ·ㅝ → U_small / ㅡ·ㅓ·ㅕ·영문 → rest_small
3. 받침 ㅁ·ㅂ·ㅍ은 글자 끝 28%, 첫소리 ㅁ·ㅂ·ㅍ은 글자 앞 18%를 MBP_closed로 닫아요. 소리가 작으면(음량 8% 미만) 닫아요.
4. 입 모양 그림은 머리 레이어 위에 같은 변환으로 얹어서 머리와 함께 움직여요.
   한계: 글자 시간은 단어를 고르게 나눈 추정값이에요. 정확한 음소 정렬(예: MFA, Rhubarb)을 쓰면 더 좋아져요.

## 움직임 조절하는 곳
- 관절 각도는 도 단위, 양수 = 화면에서 시계 방향. 이름은 rig_manifest.json의 layer name.
- 제스처: motion.py `GEST` (build4.py에도 같은 이름의 표). 끄덕임 크기: `talk_pose`의 head/head_dy. 호흡: `breath`. 깜빡임 주기: `blink`.
- 원본 한 장에서 오린 부위라 관절 뒷면이 없어요. 큰 각도(약 25도 이상)는 이음새가 보일 수 있어요.

## 알려진 한계
- 눈 감은 그림이 없어 눈 위 털(부엉이는 털 색)로 덮고 선을 그려 깜빡임을 흉내 내요.
- 입 모양 그림은 AI로 만든 조각이라 얼굴 색과 아주 조금 달라요.
- 목소리: 고양이 ko-KR-SunHiNeural(+25%), 부엉이 ko-KR-InJoonNeural(+22%, -2Hz).
