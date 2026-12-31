"""Draws the gold ornament as SVG: fine arch frame, kasavu border, brocade, mandala, divider. Run: python3 ornament.py"""
from math import *; import os
O=os.path.dirname(os.path.abspath(__file__))+'/../img/'
G='<linearGradient id="z" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{x}" y2="{y}" spreadMethod="reflect"><stop stop-color="#a87823"/><stop offset=".5" stop-color="#dfb95f"/><stop offset="1" stop-color="#b4842c"/></linearGradient>'
def save(n,w,h,body,x=260,y=180,extra=''):
    open(O+n,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}" {extra}><defs>{G.format(x=x,y=y)}</defs>{body}</svg>')
def petal(r0,r1,w,tip=.62):  # lotus petal pointing up from centre
    m=r0+(r1-r0)*tip*.7
    return f'M0 {-r0:.1f}C{w:.1f} {-r0-(r1-r0)*.22:.1f} {w:.1f} {-m:.1f} 0 {-r1:.1f}C{-w:.1f} {-m:.1f} {-w:.1f} {-r0-(r1-r0)*.22:.1f} 0 {-r0:.1f}Z'
def ring(n,d,a=0,at=''): return ''.join(f'<path d="{d}" transform="rotate({a+i*360/n:.2f})" {at}/>' for i in range(n))
def dots(n,r,s,a=0,at='fill="url(#z)" stroke="none"'): return ''.join(f'<circle cx="{r*sin(radians(a+i*360/n)):.1f}" cy="{-r*cos(radians(a+i*360/n)):.1f}" r="{s}" {at}/>' for i in range(n))
def at(x,y,b,s=1,r=0,f=1): return f'<g transform="translate({x:.1f} {y:.1f}) rotate({r}) scale({s*f} {s})">{b}</g>'
Z='stroke="url(#z)" fill="none"'
F='fill="url(#z)" stroke="none"'
def flower(r): return ring(8,petal(r*.2,r,r*.34),0,F)+ring(8,petal(r*.3,r*.72,r*.16),22.5,F)+f'<circle r="{r*.2}" fill="#fff"/><circle r="{r*.1}" {F}/>'
# mango / paisley with rows of beads, scallops and a flower in the belly
P='M0 52C-34 52-47 22-38-6C-30-31-4-38 2-60C5-72-4-82-15-78C-10-94 14-93 23-76C35-54 46-24 43 6C40 34 26 52 0 52Z'
def paisley(w=2.2):
    sc=lambda k:f'translate(0 {8*(1-k):.1f}) scale({k})'
    return (f'<path d="{P}" transform="{sc(1.17)}" {Z} stroke-width="6.5" stroke-linecap="round" stroke-dasharray="0 9.4"/><path d="{P}" {Z} stroke-width="{w}"/>'
     f'<path d="{P}" transform="{sc(.88)}" {Z} stroke-width="{w*.6}"/><path d="{P}" transform="{sc(.77)}" {Z} stroke-width="3.6" stroke-linecap="round" stroke-dasharray="0 7"/><path d="{P}" transform="{sc(.64)}" {Z} stroke-width="{w*.8}"/>'
     +at(2,20,flower(17))+at(-1,-10,f'<path d="{petal(0,20,7)}" {F}/>',1,-6)+at(-13,-2,f'<path d="{petal(0,13,5)}" {F}/>',1,-34)+at(13,-4,f'<path d="{petal(0,15,5)}" {F}/>',1,22))
def leaf(l,w): return f'<path d="{petal(0,l,w)}" {F}/>'
def sprig(): # curling vine with leaves
    return (f'<path d="M0 0C18-6 34-22 32-40C30-54 14-55 13-43C12-35 21-33 23-39" {Z} stroke-width="2" stroke-linecap="round"/>'
     +at(14,-6,leaf(19,6),1,100)+at(26,-17,leaf(17,6),1,72)+at(20,-12,leaf(13,5),1,-20)+at(32,-36,leaf(17,6),1,38)+'<circle cx="21" cy="-40" r="3.2" '+F+'/>')
# ---------- kasavu border: a woven gold band, two fine lines, and a string of green palakka stones ----------
W=48
gem=lambda s:f'<g transform="scale({s})"><path d="M0-2C7 4 8.5 13 0 19C-8.5 13-7 4 0-2Z" fill="#e0bb63" stroke="#a87823" stroke-width=".8"/><path d="M0 2C4.4 6 5.4 12 0 15.8C-5.4 12-4.4 6 0 2Z" fill="#14563f"/><path d="M-1.6 7C-2.6 9-2.4 11-1.2 12.4" stroke="#7fb79c" stroke-width=".9" fill="none" stroke-linecap="round"/></g>'
b='<defs><linearGradient id="k" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#b8872f"/><stop offset=".45" stop-color="#e6c573"/><stop offset="1" stop-color="#b8872f"/></linearGradient></defs>'
b+=f'<rect width="{W}" height="13" fill="url(#k)"/>'+''.join(f'<rect x="{x}" width=".7" height="13" fill="#8f651f" fill-opacity=".28"/>' for x in range(0,W,3))
b+=f'<rect y="17" width="{W}" height="1.3" fill="#c39338"/><rect y="21" width="{W}" height=".8" fill="#c39338"/>'
b+=at(12,24,gem(.92))+at(36,24,gem(.92))+''.join(f'<circle cx="{x}" cy="26" r="1.9" fill="#cc9c3c"/>' for x in(0,24,48))+''.join(f'<circle cx="{x}" cy="44" r="1.3" fill="#cc9c3c"/>' for x in(12,36))
save('border.svg',W,46,b,60,30)
# ---------- one brocade for the whole site: gold on ivory, lotus and mango ----------
WH='stroke="#c39338" fill="none" stroke-linecap="round"'; w1=f'{WH} stroke-width="1.2"'
w,h=132,204
lotus=at(0,12,''.join(f'<path d="{petal(2,l,wd)}" transform="rotate({a})" {w1}/>' for a,l,wd in((0,34,11),(-30,31,10),(30,31,10),(-60,26,8),(60,26,8)))+f'<path d="M0 4C2 12-2 18 2 24" {w1}/>')
mango=at(0,2,f'<path d="{P}" transform="scale(.42)" {WH} stroke-width="2.9"/><path d="{P}" transform="translate(0 1.4) scale(.27)" {WH} stroke-width="4"/>'+at(0,8,ring(6,petal(1,6,2),0,'fill="#c39338"')))
c=f'<path d="M{w/2} 0C{w/2+4} {h*.16} {w} {h*.2} {w} {h/2}C{w} {h*.8} {w/2+4} {h*.84} {w/2} {h}C{w/2-4} {h*.84} 0 {h*.8} 0 {h/2}C0 {h*.2} {w/2-4} {h*.16} {w/2} 0Z" {WH} stroke-width="1"/>'+at(w/2,h/2,lotus)+''.join(at(x,y,mango) for x,y in((0,0),(w,0),(0,h),(w,h)))
save('brocade.svg',w,h,f'<g opacity=".3">{c}</g>')
# ---------- mandala, hairlines only ----------
h=f'{Z} stroke-width="1.3"'
m=ring(8,petal(10,58,17),0,h)+ring(8,petal(14,42,8),0,h)+ring(8,petal(34,72,14),22.5,h)+f'<circle r="8" {h}/><circle r="82" {h}/>'+dots(40,89,1.6)
m+=ring(16,petal(97,150,17),0,h)+ring(16,petal(101,132,8),0,h)+ring(16,petal(114,164,11),11.25,h)+dots(16,172,2.2,11.25)+f'<circle r="184" {h}/>'+dots(64,192,1.6)+f'<circle r="200" {h}/>'
m+=ring(32,petal(200,250,14),0,h)+ring(32,petal(204,232,6),0,h)+ring(32,petal(216,266,9),5.625,h)+dots(32,274,2,5.625)+f'<circle r="290" {h}/>'
for i in range(24): m+=f'<g transform="rotate({i*15}) translate(0 -334) scale(.44)"><path d="{P}" {Z} stroke-width="3"/><path d="{P}" transform="translate(0 2) scale(.72)" {Z} stroke-width="3.4"/>{at(0,18,ring(6,petal(2,15,5),0,F))}</g>'
m+=f'<circle r="376" {h}/>'+dots(120,384,1.6)+f'<circle r="392" {h}/>'+ring(48,petal(392,432,14),0,h)+dots(48,440,1.8)
save('mandala.svg',900,900,f'<g transform="translate(450 450)">{m}</g>',300,300)
# ---------- arch: one fine line, a row of beads, a hairline, a lotus at the point ----------
AW,AH=600,1036; ix,ty,sp,base=30,92,372,1006
def env(t):
    a=t*pi/2; return ix+(AW/2-ix)*(1-cos(a))**.92, sp-(sp-ty-26)*sin(a)
n=5; pts=[env(i/(n+.55)) for i in range(n+1)]
arc=lambda q:''.join(f'A{hypot(x1-x0,y1-y0)*.56:.1f} {hypot(x1-x0,y1-y0)*.56:.1f} 0 0 1 {x1:.1f} {y1:.1f}' for (x0,y0),(x1,y1) in zip(q,q[1:]))
lx,ly=pts[-1]; R=[(AW-x,y) for x,y in pts][::-1]
d=f'M{ix} {base}V{sp}'+arc(pts)+f'C{lx+22:.1f} {ly-24:.1f} {AW/2-8} {ty+34} {AW/2} {ty}C{AW/2+8} {ty+34} {AW-lx-22:.1f} {ly-24:.1f} {R[0][0]:.1f} {ly:.1f}'+arc(R)+f'V{base}Z'
save('arch-mask.svg',AW,AH,f'<path d="{d}"/>',extra='preserveAspectRatio="none"')
sc=lambda k,j:f'transform="translate(300 549) scale({k} {j}) translate(-300 -549)"'
f=f'<path d="{d}" {Z} stroke-width="3"/><path d="{d}" {sc(1.036,1.021)} {Z} stroke-width="3" stroke-linecap="round" stroke-dasharray="0 9"/><path d="{d}" {sc(1.068,1.04)} {Z} stroke-width="1.2"/>'
f+=at(300,52,''.join(f'<path d="{petal(2,l,wd)}" transform="rotate({a})" {Z} stroke-width="1.4"/>' for a,l,wd in((0,40,12),(-32,35,11),(32,35,11),(-64,28,9),(64,28,9)))+f'<path d="{petal(3,22,5)}" {F}/><circle cy="8" r="3.4" fill="#c8102e"/>')
save('arch.svg',AW,AH,f,300,260,'preserveAspectRatio="none"')
# ---------- divider ----------
v=at(120,16,ring(8,petal(2,12,4),0,f'{Z} stroke-width="1.1"')+'<circle r="2.4" fill="#c8102e"/>')
for x in(1,-1): v+=f'<g transform="translate(120 16) scale({x} 1)">{at(17,0,leaf(13,3.6),1,90)}<rect x="36" y="-.5" width="66" height="1" {F}/><circle cx="107" r="2" {F}/></g>'
save('divider.svg',240,32,v,90,20)
