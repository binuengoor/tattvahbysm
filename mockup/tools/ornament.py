"""Draws the gold ornament as SVG: fine arch frame, slim zari border, white-on-pastel brocade, mandala, divider. Run: python3 ornament.py"""
from math import *; import os
O=os.path.dirname(os.path.abspath(__file__))+'/../img/'
G='<linearGradient id="z" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{x}" y2="{y}" spreadMethod="reflect"><stop stop-color="#a98344"/><stop offset=".5" stop-color="#d3b577"/><stop offset="1" stop-color="#b08a48"/></linearGradient>'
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
# ---------- slim zari border, repeats sideways: solid band, vine of small flowers, hairline ----------
W=120
L=f'{Z} stroke-width="1.2"'
b=f'<rect width="{W}" height="5" y="41" {F}/><rect width="{W}" height="1.2" y="36" {F}/><rect width="{W}" height="1.2" y="3" {F}/>'
b+=f'<path d="M0 20C15 8 45 8 60 20S105 32 120 20" {L}/>'
small=ring(8,petal(2,10,3.4),0,f'{Z} stroke-width="1"')+f'<circle r="1.9" {F}/>'
for x,y in((0,20),(60,20),(120,20)): b+=at(x,y,f'<circle r="11" fill="#fffaf0" fill-opacity=".0"/>'+small)
for x,y,r in((22,12,55),(36,11,125),(82,28,55),(97,29,125),(29,11,0),(90,30,180)): b+=at(x,y,f'<path d="{petal(0,9,3)}" {F}/>',1,r)
save('border.svg',W,46,b,60,30)
# ---------- white-on-pastel brocade: tone on tone, a different flower for each ground ----------
WH='stroke="#fff" fill="none" stroke-linecap="round"'
def ogee(w,h): return f'M{w/2} 0C{w/2+4} {h*.16} {w} {h*.2} {w} {h/2}C{w} {h*.8} {w/2+4} {h*.84} {w/2} {h}C{w/2-4} {h*.84} 0 {h*.8} 0 {h/2}C0 {h*.2} {w/2-4} {h*.16} {w/2} 0Z'
def ground(n,buti,w=132,h=204):
    c=f'<path d="{ogee(w,h)}" {WH} stroke-width="1.1"/>'+at(w/2,h/2,buti)
    for x,y in((0,0),(w,0),(0,h),(w,h)): c+=at(x,y,buti)
    c+=''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#fff"/>' for x,y in((w/2,0),(w/2,h),(0,h/2),(w,h/2)))
    save(f'ground-{n}.svg',w,h,f'<g opacity=".62">{c}</g>')
w1=f'{WH} stroke-width="1.3"'
lotus=at(0,12,''.join(f'<path d="{petal(2,l,wd)}" transform="rotate({a})" {w1}/>' for a,l,wd in((0,34,11),(-30,31,10),(30,31,10),(-60,26,8),(60,26,8)))+f'<path d="M0 4C2 12-2 18 2 24" {w1}/>')
pookalam=ring(12,petal(9,25,5),0,w1)+ring(12,petal(5,13,3),15,'fill="#fff"')+dots(12,30,1.4,15,'fill="#fff"')
pea=at(0,2,f'<path d="M0 8C-26 10-31-20-12-26C-6-28-2-25 0-22C2-25 6-28 12-26C31-20 26 10 0 8Z" {w1}/><path d="M0 4C-11 4-13-9-5-14C-2-15 0-13 0-12C0-13 2-15 5-14C13-9 11 4 0 4Z" {w1}/><path d="M0 8C2 16-2 21 2 29" {w1}/>'+at(0,17,f'<path d="{petal(0,14,5)}" {w1}/>',1,64)+at(0,21,f'<path d="{petal(0,14,5)}" {w1}/>',1,-64))
mango=at(0,2,f'<path d="{P}" transform="scale(.42)" stroke="#fff" fill="none" stroke-width="3"/><path d="{P}" transform="translate(0 1.4) scale(.27)" stroke="#fff" fill="none" stroke-width="4"/>'+at(0,8,ring(6,petal(1,6,2),0,'fill="#fff"')))
ground('lilac',pea);ground('blush',pookalam);ground('powder',mango);ground('sage',lotus)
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
f+=at(300,52,''.join(f'<path d="{petal(2,l,wd)}" transform="rotate({a})" {Z} stroke-width="1.4"/>' for a,l,wd in((0,40,12),(-32,35,11),(32,35,11),(-64,28,9),(64,28,9)))+f'<path d="{petal(3,22,5)}" {F}/><circle cy="7" r="2.6" {F}/>')
save('arch.svg',AW,AH,f,300,260,'preserveAspectRatio="none"')
# ---------- divider ----------
v=at(120,16,ring(8,petal(2,12,4),0,f'{Z} stroke-width="1.1"')+f'<circle r="2" {F}/>')
for x in(1,-1): v+=f'<g transform="translate(120 16) scale({x} 1)">{at(17,0,leaf(13,3.6),1,90)}<rect x="36" y="-.5" width="66" height="1" {F}/><circle cx="107" r="2" {F}/></g>'
save('divider.svg',240,32,v,90,20)
