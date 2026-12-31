"""Prepares the original pictures: lifts the printed title/logo off the plain wall and adds wall above the head.
The people and garments are never touched. Run: uv run --with opencv-python-headless --with numpy python pictures.py"""
import cv2,numpy as np,os
H=os.path.dirname(os.path.abspath(__file__)); A=H+'/../../archive/images/'; O=H+'/../img/'
rng=np.random.default_rng(3)
def lift(im,box,thr,grow):
    x0,y0,x1,y1=box; roi=im[y0:y1,x0:x1]; med=cv2.medianBlur(roi,61)
    d=np.abs(roi.astype(int)-med).max(2); m=((d>thr)*255).astype(np.uint8)
    m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7))),np.ones((grow,grow)))
    f=np.zeros(im.shape[:2],np.uint8); f[y0:y1,x0:x1]=m
    out=cv2.inpaint(im,f,7,cv2.INPAINT_TELEA).astype(np.float32)
    grain=(im.astype(np.float32)-cv2.GaussianBlur(im,(0,0),2)); g=np.roll(grain,(0,0),(0,1))
    sd=np.std(grain[y0:y1,x0:x1][m==0]); n=cv2.GaussianBlur(rng.normal(0,1,im.shape[:2]).astype(np.float32),(0,0),.8); n*=min(sd,3)/n.std()
    a=(cv2.GaussianBlur(f,(0,0),1.5)/255.)[...,None]; return np.clip(out+n[...,None]*a,0,255).astype(np.uint8)
def headroom(im,h):
    top=im[:10].mean(0,keepdims=True).astype(np.float32); row=cv2.GaussianBlur(top,(0,0),sigmaX=30,sigmaY=.1,borderType=cv2.BORDER_REPLICATE)
    t=np.linspace(0,1,h)[:,None,None]; ext=row*t+cv2.GaussianBlur(top,(0,0),sigmaX=160,sigmaY=.1,borderType=cv2.BORDER_REPLICATE)*(1-t)
    lo=cv2.resize(rng.normal(0,1.6,(h//14+2,im.shape[1]//14+2)).astype(np.float32),(im.shape[1],h),interpolation=cv2.INTER_CUBIC)
    ext=ext+lo[...,None]+rng.normal(0,1.2,(h,im.shape[1],1)); full=np.vstack([ext,im.astype(np.float32)])
    k=40; b=cv2.GaussianBlur(full,(0,0),6); w=np.exp(-((np.arange(full.shape[0])-h)/14.)**2)[:,None,None]; w[h+22:]=0
    return np.clip(full*(1-w)+b*w,0,255).astype(np.uint8)
for n,src,boxes in [('pea','product-butterfly-pea-bloom-set.jpg',[((36,70,378,205),9,9),((36,205,253,345),9,9),((915,1432,1000,1524),12,9)]),
  ('kurta','product-onam-festive-mens-kurta.jpg',[((66,150,322,362),9,9),((890,1396,985,1495),9,9)]),
  ('gown','product-denim-kasavu-panel-gown.png',[((40,44,290,372),8,9),((850,1362,1000,1520),8,11)])]:
    im=cv2.imread(A+src)
    for b,t,g in boxes: im=lift(im,b,t,g)
    im=headroom(im,230); cv2.imwrite(O+n+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,90]); print(n,im.shape)
# his ivory and gold artwork, with the centre logo smoothed away so words can sit there
im=cv2.imread(A+'hero-logo-ivory-botanical.png').astype(np.float32); m=np.ones(im.shape[:2],np.float32)
for x0,y0,x1,y1 in [(775,270,940,450),(495,460,1245,655)]: m[y0:y1,x0:x1]=0
s=38; fill=cv2.GaussianBlur(im*m[...,None],(0,0),s)/np.maximum(cv2.GaussianBlur(m,(0,0),s),1e-3)[...,None]
fill+=cv2.GaussianBlur(rng.normal(0,1,m.shape).astype(np.float32),(0,0),1)[...,None]*3
a=cv2.GaussianBlur(cv2.dilate(1-m,np.ones((9,9))),(0,0),7)[...,None]; cv2.imwrite(O+'ivory-art.webp',np.clip(im*(1-a)+fill*a,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,88])
