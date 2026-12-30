"""NurseWay 2027 새해 캠페인 릴스 2편 (1080x1920, 약 45~60초)
기획: ../plan.md 1번(사전 홍보), 3번(가상병동 첫 출근). 내레이션 = 기획서 대본, 목소리 edge-tts ko-KR-SunHiNeural.
화면 속 실습 화면은 nurseway main 브랜치의 실제 화면(assets/screens/, 2026-12-30 캡처)이에요. 지어낸 화면 없음.
실행: SSL_CERT_FILE=~/.ccr/ca-bundle.crt python3 reels.py [1|2|2b] → ../deliverables/reel-*/
(node + playwright + ffmpeg + edge-tts, 글꼴은 assets/NotoSansKR-*.ttf)"""
import os, sys, json, asyncio, subprocess, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
DELIV = os.path.join(HERE, "..", "deliverables")
VOICE, RATE = "ko-KR-SunHiNeural", "+8%"
FPS, XF = 30, 0.35

CSS = """
@font-face{font-family:NSK;src:url(assets/NotoSansKR-500.ttf);font-weight:500}
@font-face{font-family:NSK;src:url(assets/NotoSansKR-700.ttf);font-weight:700}
@font-face{font-family:NSK;src:url(assets/NotoSansKR-900.ttf);font-weight:900}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:#E8F8F2;font-family:NSK,sans-serif;color:#223A34;word-break:keep-all;position:relative;overflow:hidden}
.brand{position:absolute;top:120px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:18px}
.brand img{width:68px;height:68px;border-radius:16px}
.brand span{font-size:44px;font-weight:900;color:#40B29A}
.panel{position:absolute;left:60px;right:60px;top:240px;height:1010px;background:#fff;border-radius:70px;overflow:hidden}
.shot{position:absolute;left:50%;transform:translateX(-50%);border-radius:36px;box-shadow:0 0 0 6px #CDEBDF}
.tag{position:absolute;left:36px;top:34px;background:#223A34;color:#fff;font-size:30px;font-weight:700;padding:10px 22px;border-radius:20px;z-index:3}
.cap{position:absolute;left:70px;right:70px;top:1300px;text-align:center;font-size:62px;font-weight:900;line-height:1.36;letter-spacing:-.02em}
.cap b{color:#40B29A}
.sub{position:absolute;left:70px;right:70px;top:1560px;text-align:center;font-size:34px;font-weight:700;color:#5F6E69}
.big{position:absolute;left:40px;right:40px;top:90px;text-align:center;font-size:96px;font-weight:900;line-height:1.22;letter-spacing:-.03em}
.big b{color:#40B29A}
.kick{position:absolute;left:0;right:0;top:80px;text-align:center;font-size:40px;font-weight:900;color:#40B29A}
.chips{position:absolute;left:60px;right:60px;top:110px;display:flex;flex-direction:column;gap:34px}
.chip{background:#E8F8F2;border-radius:40px;padding:46px 50px;font-size:62px;font-weight:900;display:flex;gap:30px;align-items:center}
.chip i{font-style:normal;flex:0 0 96px;height:96px;border-radius:50%;background:#40B29A;color:#fff;display:flex;align-items:center;justify-content:center;font-size:48px}
.chip small{display:block;font-size:34px;font-weight:700;color:#5F6E69;margin-top:6px}
.pre{position:absolute;bottom:0;object-fit:contain}
.say{position:absolute;background:#fff;border:4px solid #40B29A;border-radius:36px;padding:22px 30px;font-size:38px;font-weight:700;line-height:1.4}
.say small{display:block;font-size:28px;font-weight:900;color:#40B29A}
.btn{position:absolute;left:90px;right:90px;background:#40B29A;color:#fff;text-align:center;font-size:52px;font-weight:900;padding:34px 0;border-radius:40px}
.site{position:absolute;bottom:250px;left:0;right:0;text-align:center;font-size:30px;font-weight:700;color:#5F6E69}
"""

def shot(img, top=90, h=880, y=0, tag="실제 화면"):
    # img: assets/screens/*.png (1080x1920). y = 원본에서 잘라 볼 위쪽 위치(px)
    w = round(1080 * 0.82)
    return (f'<div class="tag">{tag}</div><div class="shot" style="top:{top}px;width:{w}px;height:{h}px;overflow:hidden">'
            f'<img src="assets/screens/{img}" style="width:{w}px;margin-top:-{round(y*0.82)}px"></div>')

def two(a, b, h=880, ya=0, yb=0, tag="실제 화면"):
    w = 430
    f = w / 1080
    return (f'<div class="tag">{tag}</div>'
            f'<div class="shot" style="left:50px;transform:none;top:90px;width:{w}px;height:{h}px;overflow:hidden"><img src="assets/screens/{a}" style="width:{w}px;margin-top:-{round(ya*f)}px"></div>'
            f'<div class="shot" style="left:500px;transform:none;top:90px;width:{w}px;height:{h}px;overflow:hidden"><img src="assets/screens/{b}" style="width:{w}px;margin-top:-{round(yb*f)}px"></div>')

DUO = ('<img class="pre" src="assets/cat.png" style="left:70px;height:470px;bottom:40px">'
       '<img class="pre" src="assets/owl.png" style="right:80px;height:410px;bottom:40px">')

def chips(items):
    return '<div class="chips">' + "".join(f'<div class="chip"><i>{n}</i><div>{t}<small>{s}</small></div></div>' for n, t, s in items) + '</div>'

# 장면: (내레이션, 화면 자막 HTML, 패널 안 그림 HTML, 아래 작은 글)
R1 = dict(name="reel-01-prelaunch", title="신규간호사, 무엇부터 공부할까?", scenes=[
    ("신규간호사 입사를 앞두고, 무엇부터 공부해야 할지 모르겠나요?",
     "입사를 앞두고<br><b>무엇부터</b> 공부해야 할지 모르겠나요?",
     '<div class="big">신규간호사<br><b>무엇부터</b><br>공부할까?</div>' + DUO, ""),
    ("환자 파악, 인수인계, 낯선 의료장비까지. 공부할 건 많은데, 어디서 시작해야 할지 막막하죠.",
     "환자 파악, 인수인계, 낯선 장비까지<br>어디서 시작할지 <b>막막하죠</b>",
     chips([("1", "환자 파악", "진단명 · 검사 · 처방"), ("2", "인수인계", "무엇을 어떤 순서로"), ("3", "낯선 의료장비", "펌프 · 하이플로 · 벤트")]), ""),
    ("간호학생, 신규간호사, 부서를 옮긴 간호사에게 필요한 공부는 서로 다를 수 있어요.",
     "필요한 공부는<br><b>사람마다 달라요</b>",
     chips([("A", "간호학생", "실습 · 국시 준비"), ("B", "신규간호사", "입사 전 · 독립 전"), ("C", "부서 이동", "새 부서의 환자 · 장비")]), ""),
    ("널스웨이는 자가진단으로, 지금 잘하고 있는 부분과 더 연습하면 좋은 부분을 확인하고, 학습 방향을 찾아갈 수 있도록 준비했습니다.",
     "자가진단으로 <b>잘하는 부분</b>과<br><b>더 연습할 부분</b>을 확인해요",
     shot("check.png", y=110, h=880), "널스웨이 무료 자가진단 첫 화면"),
    ("그리고 각자의 학습 필요에 맞춰, 가상병동과 장비 실습을 추천받는 흐름을 만들고 있어요.",
     "나에게 맞는 <b>가상병동 · 장비 실습</b><br>추천 흐름을 만들고 있어요",
     shot("chq-1.png", y=150, h=880), "자가진단에서 근무 부서 · 연차를 골라요"),
    ("1월 1일, 널스웨이의 리뉴얼 오픈을 준비하고 있습니다.",
     "<b>1월 1일</b><br>리뉴얼 오픈을 준비하고 있어요",
     '<div class="big" style="top:150px">2027.<b>01.01</b></div><div class="kick" style="top:420px;font-size:52px">널스웨이 리뉴얼 오픈 준비 중</div>'
     '<img class="pre" src="assets/logo.png" style="left:50%;transform:translateX(-50%);width:300px;bottom:150px;border-radius:70px">', ""),
    ("여러분은 어떤 임상 공부가 가장 막막한가요? 댓글로 알려주세요.",
     "어떤 임상 공부가 가장 막막한가요?<br><b>댓글</b>로 알려 주세요",
     '<div class="say" style="left:90px;right:90px;top:110px;text-align:center;font-size:52px"><small style="font-size:34px">웨이 선생님 · 나이 선생님</small>여러분의 댓글로<br>다음 콘텐츠를 만들게요!</div>' + DUO, "www.nurseway.co.kr"),
])

R2_SCENES = [
    ("실제 병원에 출근하기 전에, 가상병동에 먼저 출근해 볼 수 있다면 어떨까요?",
     "실제 병원에 출근하기 전<br><b>가상병동</b>에 먼저 출근해 본다면?",
     shot("home.png", y=840, h=880, tag="실제 화면 · 3D 병실"), ""),
    ("널스웨이는 간호학생과 신규간호사를 위한 임상 시뮬레이션 교육 플랫폼입니다.",
     "간호학생 · 신규간호사를 위한<br><b>임상 시뮬레이션</b> 교육 플랫폼",
     shot("home.png", y=0, h=880, tag="실제 화면 · 홈"), "www.nurseway.co.kr"),
    ("가상 환자의 정보를 확인하고,",
     "<b>가상 환자</b>의 정보를 확인하고",
     shot("ward-1.png", y=0, h=880, tag="실제 화면 · 가상병동 EMR"), "모든 환자는 교육용 가상 환자예요"),
    ("인수인계와 병동 업무를 연습하며, 한 단계씩 실습을 진행해요.",
     "<b>인수인계</b>와 병동 업무를<br>한 단계씩 연습해요",
     shot("icu-1.png", y=0, h=880, tag="실제 화면 · 오늘 근무 흐름"), ""),
    ("낯선 의료장비도 가상 환경에서 직접 연습하고, 이해하지 못한 부분은 다시 도전할 수 있어요.",
     "낯선 <b>의료장비</b>도 직접 연습하고<br>모르면 <b>다시 도전</b>해요",
     two("vent-1.png", "inf-1.png", ya=250, yb=250, tag="실제 화면 · 벤틸레이터 · 인퓨전 펌프"), ""),
    ("처음부터 모든 실습을 할 필요는 없어요. 자가진단으로 더 연습하면 좋은 부분을 확인하고, 추천 실습부터 시작해 보세요.",
     "<b>자가진단</b>으로 연습할 부분을 찾고<br>추천 실습부터 시작해요",
     shot("check.png", y=110, h=880, tag="실제 화면 · 무료 자가진단"), ""),
    ("실제 임상 실습을 대체하는 것이 아니라, 임상을 준비하는 또 하나의 방법.",
     "실제 임상 실습을 대신하는 게 아니라<br>임상을 <b>준비하는</b> 또 하나의 방법",
     '<div class="say" style="left:90px;right:90px;top:110px;text-align:center;font-size:50px"><small style="font-size:34px">웨이 선생님 · 나이 선생님</small>틀려도 괜찮은 곳에서<br>먼저 연습해요</div>' + DUO, ""),
]
END_OPEN = ("프로필 링크에서 무료 자가진단을 시작해 보세요.",
            "프로필 링크에서<br><b>무료 자가진단</b>을 시작해 보세요",
            '<img class="pre" src="assets/logo.png" style="left:50%;transform:translateX(-50%);width:300px;top:120px;bottom:auto;border-radius:70px">'
            '<div class="kick" style="top:470px;font-size:56px;color:#223A34">NURSE WAY</div><div class="btn" style="top:600px">무료 자가진단 시작하기</div>'
            '<div class="kick" style="top:800px;font-size:34px;color:#5F6E69">프로필 링크 · www.nurseway.co.kr</div>', "")
END_SOON = ("널스웨이는 지금 오픈을 준비하고 있어요. 가장 먼저 해 보고 싶은 실습을 댓글로 알려 주세요.",
            "지금 <b>오픈 준비 중</b>이에요<br>해 보고 싶은 실습을 <b>댓글</b>로!",
            '<img class="pre" src="assets/logo.png" style="left:50%;transform:translateX(-50%);width:300px;top:120px;bottom:auto;border-radius:70px">'
            '<div class="kick" style="top:470px;font-size:56px;color:#223A34">NURSE WAY</div><div class="btn" style="top:600px">오픈 준비 중</div>'
            '<div class="kick" style="top:800px;font-size:34px;color:#5F6E69">댓글로 먼저 알려 주세요</div>', "")
R2 = dict(name="reel-02-virtual-ward", title="가상병동으로 첫 출근합니다", scenes=R2_SCENES + [END_OPEN])
R2B = dict(name="reel-02-virtual-ward", out="reel-preopen", title="가상병동으로 첫 출근합니다", scenes=R2_SCENES + [END_SOON])

COVER = {
 "reel-01-prelaunch": '<div class="big" style="top:110px">신규간호사<br><b>무엇부터</b><br>공부할까?</div>' + DUO,
 "reel-02-virtual-ward": '<div class="big" style="top:110px">가상병동으로<br><b>첫 출근</b><br>합니다</div>' + DUO,
}

def page(panel, cap="", sub=""):
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"
            f"<div class='brand'><img src='assets/logo.png'><span>NURSE WAY</span></div>"
            f"<div class='panel'>{panel}</div>"
            + (f"<div class='cap'>{cap}</div>" if cap else "")
            + (f"<div class='sub'>{sub}</div>" if sub else "")
            + "</body></html>")

def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())

async def tts(text, f):
    import edge_tts
    if not os.path.exists(f):
        await edge_tts.Communicate(text, VOICE, rate=RATE, proxy=os.environ.get("HTTPS_PROXY")).save(f)

def ts(t):
    ms = round(t * 1000); return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"

def build(R):
    out = os.path.join(DELIV, R["name"]); os.makedirs(out, exist_ok=True)
    tag = R.get("out", "reel")
    tmp = os.path.join(HERE, "_tmp", R["name"]); os.makedirs(tmp, exist_ok=True)
    pairs, audio = [], []
    for i, (say, cap, panel, sub) in enumerate(R["scenes"]):
        h = os.path.join(HERE, f"_r_{i}.html"); open(h, "w").write(page(panel, cap, sub))
        pairs += [h, os.path.join(tmp, f"s{i}.png")]
        a = os.path.join(tmp, f"a{abs(hash(say))%10**8}.mp3"); asyncio.run(tts(say, a)); audio.append(a)
    h = os.path.join(HERE, "_cover.html"); open(h, "w").write(page(COVER[R["name"]], "", "")); pairs += [h, os.path.join(out, "cover.png")]
    subprocess.run(["node", os.path.join(HERE, "shot.js"), "1080", "1920", *pairs], check=True)
    # 장면 길이 = 내레이션 + 앞 0.3초 + 뒤 0.7초 (첫 장면은 앞 0.1초로 바로 시작)
    lens = [dur(a) for a in audio]
    D = [l + (0.1 if i == 0 else 0.3) + 0.7 + (XF if i < len(lens) - 1 else 0.6) for i, l in enumerate(lens)]
    starts, t = [], 0.0
    for d in D: starts.append(t); t += d - XF
    total = starts[-1] + D[-1]
    cmd = ["ffmpeg", "-y", "-v", "error"]
    for i, d in enumerate(D): cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{d:.3f}", "-i", os.path.join(tmp, f"s{i}.png")]
    for a in audio: cmd += ["-i", a]
    fc = []
    for i, d in enumerate(D):
        fr = int(d * FPS) + 2
        fc.append(f"[{i}:v]scale=2160:3840,zoompan=z='1+0.035*in/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS},setsar=1,format=yuv420p[v{i}]")
    prev, off = "v0", 0.0
    for i in range(1, len(D)):
        off += D[i - 1] - XF
        fc.append(f"[{prev}][v{i}]xfade=transition=fade:duration={XF}:offset={off:.3f}[x{i}]"); prev = f"x{i}"
    n = len(D)
    for i in range(n):
        dl = int((starts[i] + (0.1 if i == 0 else 0.3)) * 1000)
        fc.append(f"[{n+i}:a]adelay={dl}|{dl},aformat=channel_layouts=stereo[a{i}]")
    fc.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,apad,atrim=0:{total:.3f}[aout]")
    mp4 = os.path.join(out, f"{tag}.mp4")
    cmd += ["-filter_complex", ";".join(fc), "-map", f"[{prev}]", "-map", "[aout]", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-r", str(FPS), "-movflags", "+faststart", "-t", f"{total:.3f}", mp4]
    subprocess.run(cmd, check=True)
    # 자막(SRT): 내레이션 시간 그대로
    srt = []
    for i, (say, cap, _, _) in enumerate(R["scenes"]):
        a0 = starts[i] + (0.1 if i == 0 else 0.3)
        srt.append(f"{i+1}\n{ts(a0)} --> {ts(a0 + lens[i] + 0.3)}\n{cap.replace('<br>', chr(10)).replace('<b>', '').replace('</b>', '')}\n")
    open(os.path.join(out, f"{'subtitles' if tag == 'reel' else tag + '-subtitles'}.srt"), "w").write("\n".join(srt))
    print(R["name"], tag, f"{total:.1f}초", [round(x, 1) for x in lens])

if __name__ == "__main__":
    which = sys.argv[1:] or ["1", "2", "2b"]
    for w in which:
        build({"1": R1, "2": R2, "2b": R2B}[w])
