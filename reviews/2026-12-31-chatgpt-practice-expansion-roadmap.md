# NurseWay 추가 실습 개설 우선순위 및 자가진단 연결 기획안
- 2026-12-31 KST / 작성 목적: Claude 교육·개발팀에 실습 개설 의견 전달.
- 근거: 기존 리뷰 `reviews/2026-12-31-chatgpt-specialty-self-check-review.md`, 현재 재확인한 `nurseway/main/lib/labs.ts` blob 164afa91f25a992263b9d6d0f8eb75f357d3fc38, PR #103 미리보기 생성 문항 `lib/check-items-specialty.ts` blob d5048617b0106e22302e94351af34ad56afddd67. 신규 96문항 중 direct 있음 66 / 없음 30. 실제 단계별 실행 검증은 아직 하지 않았고 카탈로그 및 문항 매핑 기준 판단이다.
- **목표: 모든 오답에 대해 정확히 그 역량을 보완하는 행동을 제시한다.** 새 개설 자체가 성과가 아니다. 전체 부족 문항에 독립 3D 장비를 추가하는 대신 기존 가상환자·EMR·실습 UI를 쓰는 전용 학습 활동부터 구축한다.
- 아래는 기획 제안이며 임상 프로토콜이 아니다. 환자별 처방, 국내 기관 정책, 사용 제품 IFU·허가사항, 임상교육 담당자 승인 필요. 개발/배포/대표 승인 절차 유지. 확인되지 않은 실습은 공개/직접 추천하지 않는다.

## 1. 1차 공통 우선 개설 5종
우선순위는 여러 부서에서의 활용도, 환자안전, 현재 추천 공백, 기존 UI 재활용 가능성에 근거한 제안이다. 사용자 수요·제작 인력 데이터 확인 후 조정.

| 순서 | 실습명(가칭)/ID 후보 | 핵심 활동 | 문항/대상 | 제작 방법 |
|---|---|---|---|---|
| 1 | 흉관 환자 관리 / ctd-care | 환자/배액 시스템 사정, 배액 추세·파동/기포 해석, 연결 분리와 관 빠짐 구분, 이동·흡인 처방 확인, 노티·재평가 | PA4/7, PB2/3/7, SA7, SB5, HA3 등 | 기존 의료기구 세트의 흉관 시각 리소스가 있다면 재사용, 별도의 bedside 실습으로 제작. 의료기구 식별과 분리 |
| 2 | 수혈 안전 / transfusion-care | 처방·환자·혈액제제 검증, 전후 관찰·기록, 이상반응 의심 시 팀 대응/보고, 새 상황 재평가 | 공통 병동·ICU, GB5 기록, 향후 혈액종양·외과 | EMR + 환자·혈액백·checklist, 수혈 이상반응 케이스. 혈액백 모델이 없으면 2D 우선 |
| 3 | 고위험 투약 및 약물 이상반응 / med-safety | 환자/처방/검사값 확인, 약물 투여 전 판단, 처방 약물의 투여속도·단위 확인, 주입 반응/부작용 인지와 보고, 재평가 | CA6/7, CB1/4/7, PB6, SB7, HB5/6/7, 공통 전해질·약물 | 기존 infusion/syringe/EMR 활용; 장비 조작과 임상 안전 판단은 명확히 다른 목표로 분리. 약물별 variant |
| 4 | 경관영양·L-tube·삼킴 안전 / enteral-safety | 관 종류·목적·사용 전 안전 확인, 관 위치 확인 자료 판독, 삼킴/흡인 위험 사정, 처방 확인 및 보고/기록 | GB6, PA8, MA7, GA7 일부 | 가상환자 + 자료 확인형 분기. 삼킴 선별과 관 위치 검증은 별도 step |
| 5 | 환자 급변·쇼크 초기 판단 / deterioration | 상태 변화·추세 읽기, 여러 환자 중 우선순위, 관련 검사와 처방 검토, 긴급 도움/보고, 개입 뒤 재사정 | CB8, GA2/4, GB1, PA1/2, MB1, SA1/3/4, SB1/3, HA3/4, HB4 | existing ward/icu/er/noti의 환자/EMR/보고 UI 재사용. 출혈·감염·심장·수술 후 등의 분기 사례 |

## 2. 2차 진료과별 전용 미니케이스 (3~7분 목표)
기존 case/ward/icu 환경을 재활용하고 실습 하나에 분기 사례(variant)를 여러 개 등록한다. 전체 근무 시뮬레이션을 반복하도록 강제하지 않는다.

| 진료과 | 추가 또는 기존 케이스 확장 | 직접 연결 대상 후보 |
|---|---|---|
| 순환기 | PCI 후 출혈/혈종·TR band 관리, AF/심부전 악화, pacemaker 삽입 후 합병증, pacemaker 모니터 판독 | CA1/3/8, CB1/3/6/8; 약물 안전은 CA6/7, CB4 |
| 소화기 | 담낭염/담관염(기록·악화 분기), ERCP 후 합병증 의심, 내시경 후 천공 의심, 진정 후 회복/호흡 악화, 설사/탈수, 내시경 전 약물 확인 | GA2/3/5/7, GB1/2/7/8. GA6 감염관리, GB6 경관영양, GB5 수혈 별도 |
| 호흡기 | 객혈/폐색전 의심 급변, COPD 고탄산혈증·NIV 적합성, HFNC 적용 후 상태 추세·ROX 해석 및 간호기록, 폐렴·약물 이상반응 | PA1/3, PB1/4/5/6/8. CTD 1차 공통 실습, PA6 감염관리, PA8 삼킴 |
| 내과 ICU | 패혈성 쇼크 환자 판단, DKA/전해질·신기능 변화(향후 신규 문항), 뇌졸중 투여 전후 관찰·신경학 악화·삼킴 | MA1/4/7/8, MB1/4/5/7/8. 기존 CRRT에 저체온·citrate·칼륨 variant 보강 |
| 외과 ICU | 수술 후 출혈과 저관류, 문합부 누출 의심, 배액기록과 변화, 복부구획증후군 의심 | SA1/3/4, SB1/3/5. EVD 전문 선택 모듈로 별도 |
| 심혈관 ICU | 심장수술 후 출혈/심장압전 의심, 대동맥질환 환자 관류·혈역학적 추세, 강심제/승압제 처방 확인 및 투약 후 재평가·기록, 항응고/혈소판 변화(HIT 의심) | HA3/5, HB4/5/6/7. IABP/ECMO/pacing 전문 선택 |

공통 추가: 감염예방·격리(가상병실 입실/퇴실 및 손위생/보호구 선택, GA6/PA6); 병동 낙상/안전은 기존 가상병동에 실제 환자 사례와 평가 단계가 없다면 microcase로 추가. 신장내과·내분비·혈액종양 등 아직 미개설 과에 대해서는 자가진단 문항·활동을 함께 설계하여 공개한다.

## 3. 3차 실제 장비 특화 실습/기존 장비 심화
장비 특화는 경험 및 업무 권한에 따라 선택. 핵심 부서 공통 진단을 이 장비로 과도하게 구성하지 않는다.
| 제안 | 종류 | 연결 대상 | 주의 |
|---|---|---|---|
| IABP 환자 관리 | 신규 | HA1/2/7 | 장비 모델 IFU와 알람, 하지 관류·삽입 부위·체위 검토, 임상팀 협력. 독립 조작이 아닌 감독 교육 |
| EVD 환자 관리 | 신규 | SA2/5/6, SB2/6 | 신경외과 ICU 등 해당 장비 경험자 트랙. 배액/측정 모드·기록·이상 상황 구분, 모델 및 기관 승인 |
| 심박조율기 모니터 판독 + 임시 심외막 조율기 | 신규 variant/독립 | CA3, CB6(삽입 후 합병증은 별도 케이스), SA8, SB4, HA6, HB2 | 기존 defib 경피 pacing과 구별, 실제 모니터/심외막 조율기의 종류별 학습 목표·팀 호출 |
| CRRT 환자관리 심화 | 기존 crrt 확장 | MA3, MB3/4/7 | 기계 알람, 치료 중 환자 상태, 전해질·항응고 자료 사정과 보고 구분 |
| ECMO 환자관리 심화 | 기존 ecmo 확장 | HA4/8, HB1/3/8 | 기종/회로 구성, 환자·장비 수치, 실제 시나리오. 침습적인 응급 조작은 기관/전문팀·IFU 기준 |
| 비침습환기(NIV/BiPAP) 및 산소치료 심화 | 기존 vent/airvo 확장 또는 독립 | PA3, PB4/5 | HFNC와 NIV를 구분. 환자상태 악화 판단·추세 기록 및 전문팀 도움, 단순 기계 설정만으로 대체 금지 |
| 심장수술 후 심정지 특수상황 | 기존 codeblue 확장 | SB8 | 일반 심정지와 별도 특수 알고리즘, 전문팀 환경에 한정, 최신 지침과 기관 검수 |

## 4. direct 미등록 30개 전수 연결 제안 (96개 신규 과별 세트 중)
위 기획의 목표는 아래 30개를 정확히 보완할 수 있는 활동 설계이며, 개발·임상 검수와 단계 검증 전에는 direct로 변경하지 않는다. 동일 활동에 여러 문항을 연결할 수 있지만 실제 평가 step은 분리한다.
| 문항 ID | 보완할 실습/variant |
|---|---|
| CA3 | pacing 모니터 판독 |
| CA6 | med-safety/digoxin |
| CA7 | med-safety/nitrate-medication-history |
| CA8 | cardio/pci-radial-complication |
| CB3 | cardio/pci-bleeding-trend |
| CB6 | cardio/pacemaker-postprocedure |
| CB8 | deterioration/cardiogenic-shock |
| GA2 | deterioration/gi-fluid-loss |
| GA3 | gi/post-endoscopy-perforation-suspicion |
| GA5 | gi/cholecystitis-record |
| GA6 | infection-safety/contact-precautions |
| GA7 | gi/post-sedation-recovery |
| GB1 | gi/cholangitis-deterioration |
| GB2 | gi/post-ercp-pancreatitis-suspicion |
| GB6 | enteral-safety/tube-position |
| GB7 | gi/pre-endoscopy-medication-check |
| GB8 | gi/post-sedation-respiratory-deterioration |
| MA7 | enteral-safety/stroke-swallow-screen |
| MA8 | neuro/post-thrombolysis-medication-check |
| MB5 | neuro/post-thrombolysis-bp-record |
| SA2 | evd-care/no-drainage |
| SA5 | evd-care/record |
| SA6 | evd-care/reposition |
| SB2 | evd-care/excess-drainage |
| SB3 | sicu/abdominal-pressure-deterioration |
| SB6 | evd-care/device-displacement-safety |
| PA6 | infection-safety/airborne-precautions |
| PA8 | enteral-safety/aspiration-risk |
| HA2 | iabp-care/limb-perfusion |
| HA7 | iabp-care/position-safety |

추가로 현재 direct로 표시되지만 정확한 활동 step이 확인되지 않은 PA7/PB2/PB3/PB7/SA7/SB5/HA3의 sets, SA8/HA6/HB2/SB8의 defib, HA1의 icu, PB5의 airvo, PB6/HB6의 infusion, MA1/MB8 등의 icu/codeblue 등은 기존 검수대로 차단/related 처리 후 해당 전용 활동 연결.

## 5. 새 문항과 실습을 동시 개발하는 규칙
1. 문항 작성 시 역량ID와 평가할 한 가지 행동을 먼저 정의한다. 한 사례가 여러 역량을 평가하면 활동 step마다 목표 구분.
2. 이미 열린 실습의 정확한 step으로 연결할 수 있는지 확인한다. 직접 연결 없으면 기존 실습 variant 또는 미니케이스를 먼저 고려하고, 기기 UI 조작 자체가 목표일 때만 신규 장비 실습을 만든다.
3. 활동에는 환자 맥락(인계/경과·처방/환자 자료) → 핵심 사정 → 선택 또는 실제 UI 상호작용 → 피드백/결과 변화 → SBAR/기록/재사정 중 해당 목표에 맞는 단계 → 다른 환자에서 재확인 순서를 구성한다. 먼저 정답을 알려주는 것이 아니라 환자가 변하는 상황에서 스스로 판단. 학습 도중 힌트와 해설 제공, 진단용 첫 답은 별도.
4. 검사/수치/약물/대응 단계는 환자 시나리오와 처방으로 일치, 근거 문서와 적용 조건 제시. 구체 조작이 업무 범위 밖이면 적격 의료진에게 도움 요청 및 관찰/보고 목표로 설계.
5. 공개 자격: 임상검수·기기별 프로토콜 확인·URL 및 로그인 복귀·모바일·오답/재시도·데이터 저장 및 재평가 통과. 실제 동작과 적합성 확인 전 direct/완료 판정 금지.

## 6. 완료 기준 및 개발 산출물
- 우선 CTD 실습을 시범 구현하여 자가진단 PA7 오답 → CTD 연결 분리 상황 실습 → 해당 step의 평가 → 유사 상황 재평가까지 끝-to-끝으로 검수. 동일한 배액관 기구 식별 실습과 구별.
- 각 활동의 registry에는 activity_id, competency_id, lab_id, case_variant, step_id, difficulty, eligible_dept, exposure_requirement, estimated_minutes, clinical_review_status, available, reference_and_version을 둔다(이름은 제안). 문항 ID와 activity ID를 연결표에 넣고, 추천 이유/완료 기준을 단일 데이터 소스로 가져온다.
- 자가진단 화면, 결과지, 내 화면, 주간계획에서 정확히 같은 activity가 유지되어야 한다. 특정 단계 수행 평가, 실습 완료, 재평가의 첫 답을 별도 기록. 모든 오답 covered/보완 예정 중 하나로 표시, 직접 실습이 없는 경우 짧은 근거 학습으로 정직하게 안내한다.
- 신규 활동은 기존 가상병원 UI와 디자인 및 프리셉터 캐릭터를 통일. 복잡한 튜토리얼 강제 없이 3~7분 사례부터 시작, full simulation은 사용자가 선택. 권장 시간은 파일럿 검증.
- 매주 관찰할 내부 지표: 진단 오답 역량 대비 검증된 direct activity 보유율, 실제 추천 클릭과 첫 활동 완료, 동일 역량 평행문항 최초 정답, 사용자 관련성 만족도. 모두 비식별 집계, 검증 전 임상 향상/자격으로 마케팅 금지.
- 산출물: 실습별 기획서·근거·상호작용 흐름도·문항-활동-평가 매핑표·검수 테스트. Claude는 먼저 등록된 실습 중 실제 해당 단계가 이미 있는지 확인하여 중복 개발을 회피하고, 대표 승인 후 개발·임상 재검수·공개.
