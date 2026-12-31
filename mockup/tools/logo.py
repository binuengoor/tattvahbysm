"""Traces the logo from the original artwork into clean vector shapes, all in one gold.
Run: uv run --with opencv-python-headless --with numpy python logo.py"""
import cv2,numpy as np,os
H=os.path.dirname(os.path.abspath(__file__)); A=H+'/../../archive/images/'; O=H+'/../img/'
K=6
def trace(im,box,thr=70,mina=40):
    x0,y0,x1,y1=box; r=cv2.resize(im[y0:y1,x0:x1],None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC).astype(np.float32)
    b,g,rd=r[...,0],r[...,1],r[...,2]
    gold=cv2.GaussianBlur(np.where(g>rd*.42,rd-b*.3,0),(0,0),K*.45); red=cv2.GaussianBlur(((rd>130)&(g<rd*.35)).astype(np.float32),(0,0),K*.5)
    out=[]
    cs,hi=cv2.findContours((gold>thr).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    for c in cs:
        if cv2.contourArea(c)<mina*K*K/4: continue
        p=c[:,0].astype(np.float32); n=len(p); k=9
        q=np.array([np.convolve(np.r_[p[-k:,i],p[:,i],p[:k,i]],np.ones(5)/5,'same')[k:-k] for i in(0,1)]).T
        q=cv2.approxPolyDP(q[:,None].astype(np.float32),.9,True)[:,0]/K+[x0,y0]
        out.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in q)+'Z')
    dots=[]
    cs,_=cv2.findContours((red>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    for c in cs:
        if cv2.contourArea(c)>30*K*K/4: (x,y),_r=cv2.minEnclosingCircle(c); dots.append((x/K+x0,y/K+y0,(cv2.contourArea(c)/np.pi)**.5/K))
    return ''.join(out),dots
# one gold for every use of the logo
STOPS='<stop stop-color="#a87823"/><stop offset=".3" stop-color="#cc9c3c"/><stop offset=".48" stop-color="#dfb95f"/><stop offset=".68" stop-color="#c08f34"/><stop offset="1" stop-color="#a87823"/>'
def save(name,d,dots,box):
    x0,y0,w,h=box; x1=x0+w
    open(O+name,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {w} {h}" width="{w}" height="{h}"><defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0+w*.35:.0f}">{STOPS}</linearGradient></defs><path fill="url(#g)" fill-rule="evenodd" d="{d}"/>'+''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#c8102e"/>' for x,y,r in dots)+'</svg>'); print(name,len(d),dots)
m=cv2.imread(A+'logo-monogram-night.png'); f=cv2.imread(A+'logo-full-night.png')
d,o=trace(m,(460,440,800,800)); save('mark.svg',d,o,(478,455,296,326))
box=(150,670,1130,920); d,o=trace(f,box,mina=12); save('name.svg',d,o,(166,684,948,216)); save('name-short.svg',d,o,(166,684,948,118))
