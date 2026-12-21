import sys, os, subprocess, asyncio, json
sys.path.insert(0,'/tmp/lec')
from scripts import LECTURES; from walk import walk; import render, edge_tts
VOICE={"cat":("ko-KR-SunHiNeural","+4%","+0Hz"),"owl":("ko-KR-InJoonNeural","+0%","-2Hz")}
li=int(sys.argv[1]); lec=LECTURES[li]; ls=walk(lec)
out=f'/tmp/lec/out/{lec["id"]}'; os.makedirs(out,exist_ok=True)
async def tts(i,who,say):
    f=f'{out}/a{i:03d}.mp3'
    if os.path.exists(f): return
    v,r,p=VOICE[who]
    for k in range(4):
        try:
            await edge_tts.Communicate(say,v,rate=r,pitch=p,proxy=os.environ.get("HTTPS_PROXY")).save(f)
            if os.path.getsize(f)>0: return
        except Exception as e: print('retry',i,e); await asyncio.sleep(2)
async def main():
    sem=asyncio.Semaphore(4)
    async def one(i,l):
        async with sem: await tts(i,l[3],l[5])
    await asyncio.gather(*[one(i,l) for i,l in enumerate(ls)])
asyncio.run(main())
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
segs=[]; prevslide=None; t=0; chapters=[]
for i,(k,kw,rv,who,txt,say,chap) in enumerate(ls):
    a=f'{out}/a{i:03d}.mp3'; d=dur(a)
    newslide = id(kw)!=prevslide; prevslide=id(kw)
    lead = 0.5 if newslide else 0.12
    total = lead+d+0.45
    if k=="chapter": chapters.append((round(t,1),kw['title']))
    im,si,sp=render.frame(lec,k,kw,rv,who,txt,chap,(i+1)/len(ls))
    im.save(f'{out}/b{i:03d}.png'); si.save(f'{out}/c{i:03d}.png')
    seg=f'{out}/s{i:03d}.mp4'
    bob=f"{sp[1]}-if(between(t,{lead},{lead+d}),abs(sin((t-{lead})*6.5))*9,0)"
    subprocess.run(['ffmpeg','-y','-v','error','-loop','1','-framerate','30','-i',f'{out}/b{i:03d}.png','-loop','1','-framerate','30','-i',f'{out}/c{i:03d}.png',
      '-itsoffset',str(lead),'-i',a,'-filter_complex',f"[0][1]overlay=x={sp[0]}:y='{bob}':eval=frame,format=yuv420p[v];[2]apad,aresample=48000[a]",
      '-map','[v]','-map','[a]','-t',f'{total:.3f}','-r','30','-c:v','libx264','-preset','veryfast','-crf','22','-tune','stillimage','-c:a','aac','-b:a','128k','-ac','1',seg],check=True)
    segs.append(seg); t+=total
open(f'{out}/list.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
final=f'/tmp/lec/{lec["id"]}.mp4'
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'{out}/list.txt','-c','copy','-movflags','+faststart',final],check=True)
json.dump({"total":t,"chapters":chapters},open(f'{out}/meta.json','w'),ensure_ascii=False)
print(final, round(t,1), chapters)
