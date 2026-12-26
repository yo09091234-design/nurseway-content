# 널스웨이 프리셉터 강의 영상 프로젝트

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
| src/motion.py | **공통 움직임·립싱크**. 단어 시간, 관절 이징/시간 지연, 4종 제스처, 듣기, 깜빡임 |
| src/build4.py | **강의 영상 렌더링**. 음성 만들기(edge-tts, 단어 시간 포함) → 줄마다 영상 조각(s###.mp4) → 이어 붙이기. motion.py 공통 엔진으로 강의 영상과 테스트 동작을 일치시켜요 |
| src/chartest.py | 캐릭터 안정화 테스트 영상. motion.py를 씀 |
| assets/puppet/ | 받은 부위별 캐릭터 에셋 그대로(cat/, owl/의 parts·face·rig_manifest.json, preview.html, README_ko.md) |
| assets/fonts/ | Pretendard 글꼴(SIL OFL) |
| assets/brand/, assets/preceptor_flat/ | 로고, 배경 지운 한 장짜리 캐릭터(예전 버전용) |
| audio/ward, audio/case, audio/test | 원본 음성 a###.mp3 + 단어 시간 a###.json([시작초, 길이초, 단어]) |
| output/ | 결과 영상(v4 두 편, 캐릭터 테스트) |
| legacy/ | 예전 방식(v1~v3: 그림 한 장을 휘는 방식). 참고용 |

## 애니메이션 동작 개선
- `chartest.py`와 실제 강의 `build4.py`가 같은 `motion.py`의 동작을 사용합니다.
- 리그는 manifest의 부위 좌표·pivot·parent·z를 그대로 사용합니다. 루트의 작은 평행이동/회전과 각 부위의 강체 회전만 허용하고, 몸통 신축과 머리 위치 분리를 없앴습니다. 정적인 출력 크기 변환만 유지합니다.
- 강사 교대 시 크기·그리기 순서가 바뀌지 않으며, 슬라이드 전환 시 점프하지 않습니다. 발 위치 기준은 기존 그대로예요. 강의 길이는 30fps 프레임 경계에 맞춥니다.
- 네 가지 제스처: 슬라이드 방향 가리키기, 양팔로 소개/설명하기, 강조 박자, 생각하는 듯한 고개와 손동작. 실제 손가락 교체나 손바닥 회전은 없는 에셋이므로 각도를 작게 제한해 유사한 자세만 표현합니다.
- 듣는 캐릭터는 입을 닫고 가끔 상대 쪽으로 고개를 기울이거나 끄덕입니다. 고개 회전은 2D 기울임이며 눈동자의 독립적 이동이나 3D 시선 회전은 아닙니다.
- 관절 동작은 순수 시간 함수입니다. 어깨→전완→손, 몸통→머리/꼬리 순서로 약간의 지연과 부드러운 이징을 넣어 따로 렌더한 줄도 같은 시간에서 같은 기본 자세를 재현합니다.

## 립싱크 방식
1. 원본 `audio/{ward,case,test}/a*.json`에 저장된 단어별 시작·길이(WordBoundary)를 사용합니다. MP3의 RMS는 정확한 프레임 경계로 읽습니다.
2. 단어 안의 한글 글자에 모음 입 모양을 배정합니다. ㅁ·ㅂ·ㅍ 시작/끝은 충분한 글자 길이가 있을 때만 짧게 닫습니다.
3. 단어 사이 실제 공백은 닫고, 음량 히스테리시스(열림 0.12, 닫힘 0.065 및 2프레임 확인)를 사용해 짧은 소리 딥으로 입이 덜 튀게 합니다.
4. 발화 구간 내 모음 목표 최소 5프레임, 닫는 발음 목표 최소 2프레임을 유지합니다. 극히 짧은 발화나 실제 무음은 예외입니다. 짧은 입 모양을 이웃 상태와 합치고, 발화 중 전환에서 기존 PNG의 premultiplied RGBA를 2프레임에 걸쳐 보간합니다. 실제 휴지는 즉시 닫습니다. 단어 앞 약 35ms 예측/끝 약 25ms 허용을 적용합니다.
5. 단어 시간이 없거나 손상된 경우 작은/큰 입의 보수적 음량 기반 대안으로 동작합니다.
6. `Rig.render(pose, mouth, blink)` 호출은 동일합니다. `mouth_track`의 반환값은 기존 문자열처럼 비교/사용할 수 있습니다(전환 정보가 있는 str 하위 타입). `mouth=None`은 대기용 닫힌 입으로 렌더합니다. 원본 PNG는 수정하지 않습니다.
   한계: 글자 및 음소 경계는 단어 기반 **추정**으로, 정확한 한국어 음소 강제 정렬이 아닙니다. 기존 입 PNG의 색/형태 차이도 일부 남습니다.

## 움직임 튜닝
모든 각도는 도, 양수는 화면에서 시계 방향. 아래 값은 `src/motion.py`의 상단 설정에서 조정합니다.

| 설정 | 기본값 / 역할 |
|---|---|
| `MOTION.attack / release` | 0.48s / 0.32s; 제스처 시작·정착 |
| `MOTION.shoulder_delay / forearm_delay / hand_delay` | 0.065 / 0.13 / 0.19s; 팔이 순서대로 따라옴 |
| `MOTION.head_delay / tail_delay` | 0.09 / 0.22s; 머리·꼬리의 지연 |
| `MOTION.spring_overshoot` | 0.045; 부드러운 후속 움직임의 강도 (실시간 물리 시뮬레이션 아님) |
| `MOTION.head_nod_deg / listener_turn_deg / listener_nod_deg` | 2.0 / 2.6 / 1.35° |
| `MOTION.tail_deg / beat_deg` | 3.6 / 2.0° |
| `GEST / GESTURE_NAMES` | 4종 동작 관절별 목표 각도 |
| `LIMITS` | 머리 최대 6.5°, 팔/전완 7~9°, 손 5°, 꼬리 6°; 부모 회전까지 합쳐진 각도도 작게 유지 |
| `LIP` | 5프레임 모음 목표 유지, 2프레임 닫힘, 무음 임계값과 전환 시간 |
| `BLINK` | 2.7~6.8초 불규칙 간격, 0.18~0.25초 지속, 16% 확률로 연속 깜빡임 |

`build4.py`의 `gesture_for_line()`은 슬라이드 종류·강의 문구에 따라 제스처를 선택합니다. `frame_character_poses()`에서 듣기/말하기 전환을 이징 처리합니다. 눈 깜빡임은 캐릭터별 시드의 결정적 시간표로 구현해 병렬 렌더에서도 일정합니다.

## 오프라인 검증
```bash
python -m unittest discover -s tests -v
python src/chartest.py
# 기존 음성 파일이 모두 있을 때, 원하는 줄만 렌더
ONLY=0,1 PROCS=1 python src/build4.py 0
```
동작 제한, 시작/끝 자세, 4종 제스처, 말 없는 구간, 실제 테스트 음성 단어 타임스탬프, 불규칙/연속 깜빡임, 부모 피벗 고정 및 강체 변환을 단위 테스트합니다.

## 알려진 한계
- 원본 한 장에서 오린 부위라 관절 뒤쪽이 없습니다. 큰 각도에서 이음새가 보이므로 각도를 작게 유지하세요.
- 기존 눈 감은 전용 PNG가 없어 원래 방식의 눈꺼풀 조각을 여러 단계로 부드럽게 전환합니다. 기존 입 모양 패치와 눈꺼풀의 외곽 경계는 일부 보일 수 있어요.
- 목소리 및 대본은 변경하지 않았습니다. 고양이 ko-KR-SunHiNeural(+25%), 부엉이 ko-KR-InJoonNeural(+22%, -2Hz).
