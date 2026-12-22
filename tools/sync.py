"""프로젝트 폴더(/mnt/project-files/nurseway/instagram)의 인스타 콘텐츠를 이 저장소로 복사하고 README 목록을 다시 만든다.
실행: python3 tools/sync.py  (그다음 git add -A && git commit && git push)
zip(같은 PNG 묶음)과 src/_*.html(임시 파일)은 올리지 않는다."""
import os, re, shutil, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else "/mnt/project-files/nurseway/instagram"
DST = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
skip = lambda n: n.endswith(".zip") or (n.startswith("_") and n.endswith(".html")) or n == "node_modules"
for root, dirs, files in os.walk(SRC):
    dirs[:] = [d for d in dirs if not skip(d)]
    rel = os.path.relpath(root, SRC)
    os.makedirs(os.path.join(DST, rel), exist_ok=True)
    for f in files:
        if skip(f): continue
        s, d = os.path.join(root, f), os.path.join(DST, rel, f)
        if not os.path.exists(d) or os.path.getsize(d) != os.path.getsize(s) or os.path.getmtime(s) > os.path.getmtime(d):
            shutil.copy2(s, d)

plan = open(os.path.join(DST, "daily-plan.md"), encoding="utf-8").read().splitlines()
def rows(key):
    out = []
    for l in plan:
        m = re.match(r"- \[x\] (#\d+) (.*) → (\S+)", l)
        if m and key in m.group(3): out.append(f"| {m.group(1)} | [{m.group(2)}]({m.group(3)}/) |")
    return out
readme = ["# 널스웨이 인스타 콘텐츠", "",
 "@nurseway_official 에 올리는 캐러셀과 릴스를 모아 둔 곳이에요. 매일 아침 새 캐러셀이 자동으로 추가돼요.", "",
 "- **캐러셀 '신규간호사 꿀팁'(리뉴얼, 2026-12-23~)**: `tip-epNN/` 안의 01~06.png(1080×1350)와 caption.txt. 매일 1편",
 "- **(지난) 캐러셀 '신규쌤 노트'**: `newbie-epNN/`",
 "- **(지난) 릴스 '간호사 현실'**: `reality-reelNN/` 안의 mp4(1080×1920), cover.jpg, caption.txt (2026-12-23 중단)",
 "- **오픈 홍보 · 이벤트**: `*-open/`, `events/`, `dream-newbie/`, `mcg-dose/` 등",
 "- 다음에 만들 주제 순서표: [daily-plan.md](daily-plan.md)", "",
 "## 캐러셀 · 신규간호사 꿀팁 (리뉴얼)", "", "| 편 | 주제 |", "|---|---|", *rows("tip-ep"), "",
 "## (지난) 캐러셀 · 신규쌤 노트", "", "| 편 | 주제 |", "|---|---|", *rows("newbie-ep"), "",
 "## (지난) 릴스 · 간호사 현실", "", "| 편 | 주제 |", "|---|---|", *rows("reality-reel"), "",
 "각 폴더의 `src/`는 다시 만들 때 쓰는 원본이에요(만드는 환경의 공용 템플릿을 함께 써요). 동기화는 `tools/sync.py`.", ""]
open(os.path.join(DST, "README.md"), "w", encoding="utf-8").write("\n".join(readme))
print("synced")
