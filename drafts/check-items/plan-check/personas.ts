import { ITEMS, itemsOf, setFor, recsFrom, fillTopics, labRefTitle, movedDept, PROFILE_KEY, V2, SETS } from "/home/user/nurseway/lib/check-items";
import { personalPlan, weekPlanFor } from "/home/user/nurseway/lib/weekplan";
import { labTitle } from "/home/user/nurseway/lib/growth";
import { practiceFor } from "/home/user/nurseway/lib/my";
import { writeFileSync } from "fs";
type P = { id: string; who: string; dept: string; sp?: string; years: string; tenure: string; stage: string; wrong: string[] | number[] };
const CAT: Record<string,string> = { priority: "우선순위", vs: "V/S 판단", noti: "노티", record: "기록", safety: "환자 안전" };
// wrong: 문항 번호(1~8, 세트 안 순서)로 적어요
const P: P[] = [
  // 병동
  { id:"W01", who:"병동 신규 2개월(순환기)", dept:"병동", sp:"cardio", years:"1년 미만", tenure:"3개월 미만", stage:"신규 교육 중", wrong:[3,5,6,7] },
  { id:"W02", who:"병동 신규 6개월(호흡기)", dept:"병동", sp:"pulmo", years:"1년 미만", tenure:"3~12개월", stage:"독립 후", wrong:[1,2,8] },
  { id:"W03", who:"병동 신규 6개월(소화기)", dept:"병동", sp:"gi", years:"1년 미만", tenure:"3~12개월", stage:"독립 후", wrong:[4,5] },
  { id:"W04", who:"병동 신규 (1문항만 틀림, 실습 없는 문항)", dept:"병동", sp:"cardio", years:"1년 미만", tenure:"3~12개월", stage:"독립 후", wrong:[6] },
  { id:"W05", who:"병동 신규 (기록만 틀림)", dept:"병동", sp:"pulmo", years:"1년 미만", tenure:"3~12개월", stage:"독립 후", wrong:[5] },
  { id:"W06", who:"병동 신규 (6개 틀림)", dept:"병동", sp:"cardio", years:"1년 미만", tenure:"3개월 미만", stage:"신규 교육 중", wrong:[1,2,3,4,6,7] },
  { id:"W07", who:"병동 신규 (다 맞힘)", dept:"병동", sp:"cardio", years:"1년 미만", tenure:"3~12개월", stage:"독립 후", wrong:[] },
  { id:"W08", who:"병동 2년차 독립 후(순환기)", dept:"병동", sp:"cardio", years:"1~3년", tenure:"1~3년", stage:"독립 후", wrong:[2,3,6] },
  { id:"W09", who:"병동 2년차 독립 후(호흡기)", dept:"병동", sp:"pulmo", years:"1~3년", tenure:"1~3년", stage:"독립 후", wrong:[1,5,8] },
  { id:"W10", who:"병동 4년차 (실습 없는 문항만 틀림)", dept:"병동", sp:"gi", years:"3~5년", tenure:"3년 이상", stage:"독립 후", wrong:[3,6] },
  { id:"W11", who:"병동 4년차 (다 맞힘)", dept:"병동", sp:"cardio", years:"3~5년", tenure:"3년 이상", stage:"독립 후", wrong:[] },
  { id:"W12", who:"병동 4년차 → 병동 옮긴 지 2개월", dept:"병동", sp:"pulmo", years:"3~5년", tenure:"3개월 미만", stage:"신규 교육 중", wrong:[2,8] },
  { id:"W13", who:"병동 1~3년차인데 아직 독립 전", dept:"병동", sp:"cardio", years:"1~3년", tenure:"1~3년", stage:"독립 전", wrong:[4,7] },
  // 중환자실
  { id:"I01", who:"중환자실 신규 2개월", dept:"중환자실", years:"1년 미만", tenure:"3개월 미만", stage:"신규 교육 중", wrong:[2,3,4] },
  { id:"I02", who:"중환자실 신규 2개월 (다른 오답)", dept:"중환자실", years:"1년 미만", tenure:"3개월 미만", stage:"신규 교육 중", wrong:[1,7,8] },
  { id:"I03", who:"중환자실 신규 (실습 없는 문항만)", dept:"중환자실", years:"1년 미만", tenure:"3~12개월", stage:"독립 후", wrong:[7,8] },
  { id:"I04", who:"중환자실 신규 (다 맞힘)", dept:"중환자실", years:"1년 미만", tenure:"3~12개월", stage:"독립 후", wrong:[] },
  { id:"I05", who:"중환자실 3년차", dept:"중환자실", years:"1~3년", tenure:"1~3년", stage:"독립 후", wrong:[1,2,6] },
  { id:"I06", who:"중환자실 5년차 (실습 없는 문항만)", dept:"중환자실", years:"5~10년", tenure:"3년 이상", stage:"독립 후", wrong:[3,4,8] },
  { id:"I07", who:"중환자실 5년차 (다 맞힘)", dept:"중환자실", years:"5~10년", tenure:"3년 이상", stage:"독립 후", wrong:[] },
  { id:"I08", who:"병동 6년 → 중환자실 옮긴 지 2개월", dept:"중환자실", years:"5~10년", tenure:"3개월 미만", stage:"신규 교육 중", wrong:[1,2,4] },
  // 그 밖의 부서
  { id:"E01", who:"응급실 신규 6개월", dept:"응급실", years:"1년 미만", tenure:"3~12개월", stage:"독립 후", wrong:[1,5,8] },
  { id:"E02", who:"응급실 3년차", dept:"응급실", years:"3~5년", tenure:"1~3년", stage:"독립 후", wrong:[2,5,8] },
  { id:"O01", who:"수술실·회복실 신규", dept:"수술실·회복실", years:"1년 미만", tenure:"3~12개월", stage:"신규 교육 중", wrong:[2,5,7] },
  { id:"O02", who:"수술실·회복실 3년차", dept:"수술실·회복실", years:"3~5년", tenure:"3년 이상", stage:"독립 후", wrong:[4,6,7] },
  { id:"X01", who:"외래 5년차", dept:"외래", years:"5~10년", tenure:"3년 이상", stage:"독립 후", wrong:[3,4] },
  { id:"X02", who:"기타 부서 2년차", dept:"기타", years:"1~3년", tenure:"1~3년", stage:"독립 후", wrong:[1,6] },
  // 학생
  { id:"S01", who:"간호대학생", dept:"간호대학생", years:"학생", tenure:"", stage:"학생", wrong:[1,3,5,7] },
  { id:"S02", who:"간호대학생 (다 맞힘)", dept:"간호대학생", years:"학생", tenure:"", stage:"학생", wrong:[] },
];
const rows: any[] = [];
for (const p of P) {
  const set = setFor(p.dept, p.years, { tenure: p.tenure, stage: p.stage });
  const its = itemsOf(set);
  const wrongIds = (p.wrong as number[]).map((n) => its[n - 1].id);
  const a: any = { [PROFILE_KEY]: { first: [set, p.tenure, p.stage, p.dept, p.sp ?? ""], tries: 0 } };
  for (const it of its) a[V2 + it.id] = { tries: wrongIds.includes(it.id) ? 2 : 1, first: [] };
  const { recs, soon, wrong } = recsFrom(a);
  const top = recs.slice(0, 3);
  const no = (id: string) => its.findIndex((i) => i.id === id) + 1;
  const plan = personalPlan(a);
  // 지금 사이트(1판): 부서와 상관없이 71병동 15문항, 가장 약한 영역 하나 + 근무 과로 추천
  const cnt: Record<string, number> = {}; for (const w of wrong) cnt[w.cat] = (cnt[w.cat] ?? 0) + 1;
  const weak = Object.entries(cnt).sort((x, y) => y[1] - x[1])[0]?.[0];
  const v1 = weak ? practiceFor(weak as any, p.sp).slice(0, 3).map((x) => x.title ?? labTitle(x.lab)).join(" / ") : "(다 맞힘: 약한 영역 없음)";
  const v1week = weekPlanFor(p.sp)?.name ?? "(과별 주간 계획 없음)";
  const flags: string[] = [];
  const labs = top.map((r) => r.lab);
  if (["응급실"].includes(p.dept) && !labs.includes("er")) flags.push("응급실인데 가상응급실 추천 없음");
  if (p.dept === "수술실·회복실" && wrong.length && !labs.includes("or")) flags.push("수술실인데 가상수술실 추천 없음");
  if (["응급실","수술실·회복실"].includes(p.dept) && labs.includes("ward")) flags.push("병동 아닌데 가상병동이 추천됨");
  if (["외래","기타"].includes(p.dept) && labs.includes("ward")) flags.push("(남음) 외래·기타는 맞는 가상 부서가 없어 가상병동 추천");
  if (p.sp && top.some((r) => r.lab === "ward-pts" && r.variant !== p.sp)) flags.push("근무 과가 달라도 순환기 환자 파악으로 연결");
  { const CSP:any={"stemi-pci":"cardio","nstemi-cag":"cardio","adhf":"cardio","afib-rvr":"cardio","pna-cap":"pulmo","copd-ae":"pulmo","ugib":"gi"}; const o=top.filter((r)=>r.lab==="cases"&&p.sp&&CSP[r.variant!]!==p.sp); if(o.length) flags.push("(남음, 문항 주제가 그 질환) 다른 과 케이스: "+o.map(r=>r.variant).join(",")); }
  if (wrong.length && top.length === 0) flags.push("틀렸는데 추천 실습 0개");
  else if (wrong.length && top.length < 3) flags.push(`추천 실습 ${top.length}개 + 해설·근거 읽기 ${fillTopics(recs, soon).length}일, 계획 ${plan?.days.length}일`);
  if (!wrong.length) flags.push("(대표님 결정) 다 맞힘: 3일 계획");
  
  
  if (top.every((r) => r.kind === "related") && top.length) flags.push("모두 '같이 보면 좋은' 실습(직접 연습 없음)");
  rows.push({ id: p.id, who: p.who, dept: p.dept + (p.sp ? ` · ${p.sp}` : ""), career: `${p.years} / ${p.tenure || "-"} / ${p.stage}`,
    set: SETS[set].label, moved: movedDept(p.years, { tenure: p.tenure, stage: p.stage }) ? "부서 옮김 안내" : "",
    wrong: wrong.map((w) => `${no(w.id)}번 ${CAT[w.cat]}: ${w.point}`).sort().join("\n") || "(없음)",
    recs: top.map((r) => `${r.kind === "direct" ? "[바로 연습]" : "[같이 보면 좋은]"} ${labRefTitle(r, labTitle)}${r.lab==="ward-pts"&&r.variant?"("+r.variant+")":""} ← ${r.from.map(no).join("·")}번`).join("\n") || "(없음)",
    soon: soon.map((s) => `${s.topic}(${no(s.from)}번)`).join(", "),
    plan: plan ? plan.days.map((d) => `${d.day}일차 ${d.title}`).join("\n") : "(다 맞힘) 결과지: 한 단계 위 실습 / 실제 근무에서 써 보기 / 실습 하나 고르기",
    v1, v1week, flags: flags.join("\n") });
}
writeFileSync("/tmp/verify/personas2.json", JSON.stringify(rows, null, 1));
for (const r of rows) console.log(r.id, r.set, "|", r.recs.replace(/\n/g," ; "), "|", r.flags.replace(/\n/g," ; "));
