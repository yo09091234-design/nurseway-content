"""입 모양 그림(2x3)을 잘라 캐릭터 원본 좌표에 맞춘 RGBA 조각 6개로 만들어요."""
import numpy as np, cv2
from PIL import Image, ImageFilter
SHEET={'cat':'/mnt/project-files/nurseway/brand/preceptor/mouth/cat-mouth-sheet.png','owl':'/mnt/project-files/nurseway/brand/preceptor/mouth/owl-mouth-sheet.png'}
def mask(a,w):
    r,g,b=a[...,0],a[...,1],a[...,2]
    if w=='cat': return (r>200)&(g<185)&(g>110)&(b<175)&(r-g>45)
    return (r>190)&(g>130)&(g<205)&(b<160)&(r-b>70)
def bigcomp(m, ymax=None):
    if ymax: m=m.copy(); m[ymax:]=0
    n,l,st,c=cv2.connectedComponentsWithStats(m.astype(np.uint8)); i=1+np.argmax(st[1:,4]); return st[i][:4]
CHAR={'cat':None,'owl':None}
def char_anchor(w):
    a=np.array(Image.open(f'/mnt/project-files/nurseway/instagram/assets/preceptor/{w}.png').convert('RGB')).astype(int)
    if w=='cat':
        x0,y0=250,180; x,y,ww,hh=bigcomp(mask(a[y0:255,x0:400],w)); return x+x0+ww/2, y+y0, ww
    x0,y0=150,100; x,y,ww,hh=bigcomp(mask(a[y0:300,x0:350],w)); return x+x0+ww/2, y+y0, ww
def pieces(w, adj=(0,0,1.0)):
    sh=np.array(Image.open(SHEET[w]).convert('RGB'))
    cx,cy,cw=char_anchor(w)
    out=[]
    for row in range(2):
        for col in range(3):
            t=sh[row*512:(row+1)*512, col*512:(col+1)*512]
            ti=t.astype(int)
            if w=='cat': x,y,ww,hh=bigcomp(mask(ti,w), ymax=260)
            else:
                x,y,ww,hh=bigcomp(mask(ti,w))
                # 위 부리 폭: 부리 맨 위에서 아래로 60px 지점까지의 최대 폭
                m=mask(ti,w); ww=max(int(m[y+i].sum()) for i in range(0,70))
            tcx=x+ww/2 if w=='cat' else (lambda m: (np.nonzero(m[y+40])[0].min()+np.nonzero(m[y+40])[0].max())/2)(mask(ti,w))
            s=cw/ww*adj[2]
            # 알파: 흰 바탕과의 차이 + 타원 페더
            white=np.clip((765-ti.sum(-1))/40.0,0,1)
            hh_,ww_=t.shape[:2]; yy,xx=np.mgrid[0:hh_,0:ww_]
            if w=='cat': ecx,ecy,ea,eb=tcx, y+85, 170, 105
            else: ecx,ecy,ea,eb=tcx, y+95, 140, 130
            e=((xx-ecx)/ea)**2+((yy-ecy)/eb)**2
            feather=np.clip((1-e)/0.45,0,1)
            al=(white*feather*255).astype(np.uint8)
            rgba=np.dstack([t,al])
            im=Image.fromarray(rgba,'RGBA')
            nw,nh=int(512*s),int(512*s)
            im=im.resize((nw,nh),Image.LANCZOS)
            ox=cx+adj[0]-tcx*s; oy=cy+adj[1]-y*s
            out.append((im,int(round(ox)),int(round(oy))))
    return out
def apply(base, piece):
    im,ox,oy=piece; b=base.copy(); b.alpha_composite(im,(ox,oy)) if ox>=0 and oy>=0 else None; return b
if __name__=='__main__':
    for w in ('cat','owl'):
        base=Image.open(f'/mnt/project-files/nurseway/instagram/assets/preceptor/{w}.png').convert('RGBA')
        ps=pieces(w)
        cx,cy,cw=char_anchor(w)
        tiles=[base.crop((int(cx-90),int(cy-60),int(cx+90),int(cy+100)))]
        for p in ps:
            c=apply(base,p).crop((int(cx-90),int(cy-60),int(cx+90),int(cy+100))); tiles.append(c)
        sheet=Image.new('RGBA',(180*7,160),'white')
        for i,t in enumerate(tiles): sheet.alpha_composite(t,(i*180,0))
        sheet.convert('RGB').resize((180*7*2,320)).save(f'check_{w}.jpg',quality=90)

def clean_base(w):
    """원래 입(고양이)·부리(부엉이)를 지운 바탕 그림."""
    im=Image.open(f'/mnt/project-files/nurseway/instagram/assets/preceptor/{w}.png').convert('RGBA')
    a=np.array(im); rgb=np.ascontiguousarray(a[...,:3]); ai=rgb.astype(int)
    r,g,b=ai[...,0],ai[...,1],ai[...,2]
    m=np.zeros(rgb.shape[:2],np.uint8)
    if w=='cat':
        cx,cy,cw=char_anchor(w)
        y0,y1,x0,x1=int(cy+28),int(cy+82),int(cx-38),int(cx+40)
        sub=((r-g>22)|(ai.sum(-1)<420))[y0:y1,x0:x1]
        m[y0:y1,x0:x1]=sub
        m=cv2.dilate(m,np.ones((7,7),np.uint8))
    else:
        mm=mask(ai,w); mm[:100]=0; mm[300:]=0
        n,l,st,c=cv2.connectedComponentsWithStats(mm.astype(np.uint8)); i=1+np.argmax(st[1:,4])
        m=(l==i).astype(np.uint8)
        # 부리 속 붉은 입 줄까지
        x,y,ww,hh=st[i][:4]; box=np.zeros_like(m); box[y:y+hh+6,x:x+ww]=1
        m=np.maximum(m, (box & ((r-b>60)|(ai.sum(-1)<450))).astype(np.uint8))
        m=cv2.dilate(m,np.ones((9,9),np.uint8))
    out=cv2.inpaint(rgb,m*255,9,cv2.INPAINT_TELEA)
    a[...,:3]=out
    return Image.fromarray(a,'RGBA')
