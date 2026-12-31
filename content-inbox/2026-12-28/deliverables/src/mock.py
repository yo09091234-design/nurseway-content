"""게시물 미리보기(피드에서 보이는 모습 흉내, 실제 인스타 화면 아님) → ../deliverables/post-preview/"""
import os, subprocess, html
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "..", "deliverables", "post-preview")
CSS = open(os.path.join(H, "reels.py")).read().split('CSS = """')[1].split('"""')[0].split("*{")[0]
P = [("01-reel-prelaunch", "../deliverables/reel-01-prelaunch/cover.png", "../deliverables/reel-01-prelaunch/caption.txt", "릴스 · 23초", 1920, "12/31"),
     ("02-cardnews-roadmap", "../deliverables/cardnews/01.png", "../deliverables/cardnews/caption.txt", "카드뉴스 · 6장", 1350, "1/1~1/2"),
     ("03-reel-virtual-ward", "../deliverables/reel-02-virtual-ward/cover.png", "../deliverables/reel-02-virtual-ward/caption.txt", "릴스 · 26초", 1920, "1/3 (오픈 확인 뒤)")]
pairs = []
for name, img, cap, kind, ih, when in P:
    c = html.escape(open(os.path.join(H, cap)).read().strip()).replace("\n", "<br>")
    w = 1080; h = ih * w // 1080 if ih == 1350 else 1350  # 피드 그리드처럼 릴스도 4:5로 잘라 보여 줌
    page = f"""<!doctype html><meta charset=utf-8><style>{CSS}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;background:#fff;font-family:NSK,sans-serif;color:#222;word-break:keep-all}}
.hd{{display:flex;align-items:center;gap:20px;padding:28px 32px}} .hd img{{width:84px;height:84px;border-radius:50%;border:3px solid #CDEBDF}}
.hd b{{font-size:34px}} .hd span{{margin-left:auto;font-size:28px;color:#40B29A;font-weight:700}}
.ph{{width:1080px;height:{h}px;overflow:hidden;position:relative;background:#E8F8F2}} .ph img{{width:1080px;position:absolute;top:50%;transform:translateY(-50%)}}
.ic{{padding:26px 32px 6px;font-size:30px;color:#5F6E69;font-weight:700}} .cap{{padding:10px 32px 40px;font-size:31px;line-height:1.55}} .cap b{{font-weight:900}}
.note{{background:#E8F8F2;color:#5F6E69;font-size:26px;padding:16px 32px}}</style>
<div class=hd><img src="assets/logo.png"><b>nurseway_official</b><span>{kind} · 게시 {when}</span></div>
<div class=ph><img src="{img}" style="{'top:-70px;transform:none' if ih == 1920 else ''}"></div><div class=ic>♡ 좋아요 · 💬 댓글 · ↗ 공유 · 저장</div>
<div class=cap><b>nurseway_official</b> {c}</div><div class=note>게시 미리보기 (실제 앱 화면과 조금 다를 수 있어요)</div>"""
    f = os.path.join(H, f"_m_{name}.html"); open(f, "w").write(page); pairs += [f, os.path.join(OUT, name + ".png")]
os.makedirs(OUT, exist_ok=True)
subprocess.run(["node", "-e", """
const path=require('path');let {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:800}});
const a=process.argv.slice(1);for(let i=0;i<a.length;i+=2){await p.goto('file://'+path.resolve(a[i]));await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:a[i+1],fullPage:true});}await b.close();})();""", *pairs], check=True)
