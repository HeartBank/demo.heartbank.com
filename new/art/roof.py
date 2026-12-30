#!/usr/bin/env python3
"""B-Stamp's front door: a city rooftop at dusk where a present as big as a room has been opened, and the person who gave it is inside, with tea for two.
The opened gift is the light: faces, floor, plants and wall answer it. Colors are CSS variables (--s-). No likeness of anyone; the label's code is not a real one."""
import math, random, re, pathlib
from figures import *
HERE=pathlib.Path(__file__).resolve().parent
EM=(HERE.parent.parent/'brand/emblem.path.txt').read_text().strip()
def emblem(x,y,k,c,rot=0,**a): return f'<path transform="translate({n(x)} {n(y)})'+(f' rotate({rot})' if rot else '')+f' scale({k}) translate(-12.72 -11.28)" fill="{c}"{at(a)} d="{EM}"/>'
S=re.search(r'aria-hidden="true">(.*)</svg>',(HERE/'stamp-src.txt').read_text())[1]
def label(x,y,s,rot=0): return G(G(S,-75,-75),x,y,s,'',rot)      # the real stamp's drawing, 150 across
V=lambda k:f'var(--{k})'
def sky(W,H): return R(0,0,W,H,'url(#sky)')
def city(W,y,seed,k,c,lit,hmin,hmax,wmin,wmax):
    "blocks of flats against the last light, some windows on"
    q=random.Random(seed); o='';x=-20
    while x<W+20:
        w=q.randint(wmin,wmax);h=q.randint(hmin,hmax); o+=R(x,y-h,w,h+4,c)
        t=q.random()
        if t<.3: o+=R(x+w*.2,y-h-12,w*.34,12,c)+R(x+w*.24,y-h-16,w*.26,4,c)
        elif t<.55: o+=L(f"M{n(x+w*.6)} {y-h}v-22M{n(x+w*.6-7)} {y-h-17}h14M{n(x+w*.6-5)} {y-h-11}h10",c,2)
        elif t<.7: o+=P(f"M{n(x-3)} {y-h}L{n(x+w/2)} {y-h-20}L{n(x+w+3)} {y-h}Z",c)
        cs=max(1,int(w/15)); gx=w/cs
        if lit:
            for r in range(int((h-10)/17)):
                for i in range(cs):
                    if q.random()<k: o+=R(x+gx*i+gx*.3,y-h+9+r*17,gx*.42,8,V('win'),1,class_='tw d%d'%q.randint(0,9) if q.random()<.2 else 'lw')
        x+=w+q.randint(0,3)
    return o
def pot(x,y,s,kind,k=1):
    if kind=='palm': o=''.join(P(f"M0 -34Q{n(a*.5)} {n(-34-h)} {n(a)} {n(-34-h*.62)}Q{n(a*.42)} {n(-34-h*.62)} 0 -34Z",V('lf1' if i%2 else 'lf2')) for i,(a,h) in enumerate(((-62,44),(60,48),(-44,84),(44,88),(-18,112),(20,106),(-70,14),(68,16))))
    elif kind=='bloom':
        q=random.Random(int(x)); o=''.join(L(f"M0 -32Q{n(a*.4)} {n(-50-h*.4)} {n(a)} {n(-36-h)}",V('lf2'),3) for a,h in ((-46,40),(-22,66),(4,78),(28,62),(48,34)))
        o+=''.join(C(a+q.uniform(-15,15),-36-h+q.uniform(-13,13),q.uniform(5,9),V('lf1' if q.random()<.45 else ('fl' if q.random()<.7 else 'fl2'))) for a,h in ((-46,40),(-22,66),(4,78),(28,62),(48,34)) for _ in range(9))
    else: o=''.join(P(f"M{n(a)} -34C{n(a-9)} {n(-34-h*.5)} {n(a-3+b)} {n(-34-h*.8)} {n(a+b)} {n(-34-h)}C{n(a+7+b)} {n(-34-h*.7)} {n(a+9)} {n(-34-h*.4)} {n(a+6)} -34Z",V(c)) for a,h,b,c in ((-14,70,-10,'lf2'),(-4,96,2,'lf1'),(8,64,12,'lf2'),(2,48,-18,'lf3')))
    return G(E(0,2,34,5,V('shade'),opacity='.3')+f'<g class="lean d{k}">{o}</g>'+P("M-27 -38H27L20 0H-20Z",V('pot'))+R(-30,-42,60,9,V('pot2'),3)+P("M8 -33H26L20 0H9Z",V('shade'),opacity='.18'),x,y,s)
def tank(x,y,s): return G(L("M-26 0V-34M26 0V-34M-26 -4L26 -30M26 -4L-26 -30",V('par2'),5)+R(-36,-98,72,64,V('tank'),9)+R(-36,-98,22,64,V('rim'),9,opacity='.16')+E(0,-98,36,8,V('tank2'))+L("M-36 -78H36M-36 -56H36",V('tank2'),2.4),x,y,s)
def wall(W,y,h=54):
    "the roof's low wall, with its openwork blocks"
    o=R(-10,y-h,W+20,h+4,V('par1'))+R(-10,y-h-7,W+20,10,V('par3'),3)+R(-10,y-h+3,W+20,4,V('shade'),opacity='.16'); 
    for i in range(int(W/58)+1):
        x=i*58+8; o+=R(x,y-h+13,42,h-24,V('par2'),4)+L(f"M{x+21} {y-h+13}v{h-24}M{x} {y-h/2+1}h42",V('par1'),4)+C(x+21,y-h/2+1,9,V('par1'))+C(x+21,y-h/2+1,4.4,V('par2'))
    return o
def floor(W,y,H,cx,k=9):
    "patterned cement tiles, running away to the wall"
    o=R(-10,y,W+20,H-y+6,'url(#floor)'); rows=[y+(H-y)*(i/k)**1.55 for i in range(k+1)]; vp=y-210
    o+=L(''.join(f"M-10 {n(r)}H{W+10}" for r in rows[1:]),V('tl'),1.6)
    xs=range(-40,41); o+=L(''.join(f"M{n(cx+i*46)} {y}L{n(cx+i*46*(H-vp)/(y-vp))} {H+4}" for i in xs if -300<cx+i*46<W+300),V('tl'),1.6)
    for r in range(k):
        y0,y1=rows[r],rows[r+1]; m=(y0+y1)/2; s=(m-vp)/(y-vp)
        for i in xs:
            X=cx+(i+.5)*46*s
            if -40<X<W+40 and (i+r)%2==0: a,b=17*s,(y1-y0)*.36; o+=P(f"M{n(X-a)} {n(m)}Q{n(X)} {n(m)} {n(X)} {n(m-b)}Q{n(X)} {n(m)} {n(X+a)} {n(m)}Q{n(X)} {n(m)} {n(X)} {n(m+b)}Q{n(X)} {n(m)} {n(X-a)} {n(m)}Z",V('tl2'))
    return o
def paper(w,h,seed=4,c='pp2'):
    "the wrapping: rows of rumduol flowers"
    o=''
    for r,yy in enumerate(range(22,int(h)-6,44)):
        for xx in range(22+(r%2)*24,int(w)-6,48): o+=''.join(E(0,-6,3,6,V(c),transform=f'translate({xx} {yy}) rotate({a})') for a in (0,120,240))+C(xx,yy,2.2,V('gold'))
    return o
def skewed(b,x,y,w,h,side,ww,rise): 
    "a door swung toward us: hinge at x, free edge ww away and `rise` lower and higher"
    k=rise/ww; sx=ww/w; m=(sx,(k if side>0 else -k)*sx) 
    return f'<g transform="matrix({n3(sx*side)} {n3(rise/w)} 0 1 {n(x)} {n(y)})">{b}</g>'
n3=lambda v:f"{v:.4f}".rstrip('0').rstrip('.') or '0'
def door(w,h,side,ww,rise,x,y,lab):
    "one half of the front, with half the ribbon on its free edge. Drawn w by h, then swung"
    b=R(0,0,w,h,V('pp1'))+paper(w-34,h)+R(w-30,0,30,h,V('rb1'))+R(w-30,0,7,h,V('rb2'))+R(0,h*.5-15,w,30,V('rb1'))+R(0,h*.5+9,w,6,V('rb2'))+R(0,0,w,h,'url(#doorshade)')
    t=f"M0 0L{ww*side} {rise}V{h+rise}L0 {h}Z"
    o=f'<g transform="translate({x} {y})">'+P(f"M{ww*side} {rise}l{9*side} -2V{h+rise-3}l{-9*side} 3Z",V('card'))+'</g>'
    o+=skewed(b,x,y,w,h,side,ww,rise)
    if lab: o+=f'<g transform="translate({n(x+side*ww*.44)} {n(y+rise*.44+h*.5)}) skewY({n(math.degrees(math.atan2(rise,ww))*side)}) scale({n3(lab*.8)} {n3(lab)})">{G(S,-75,-75)}</g>'
    return o
def bow(s=1):
    o=P("M-6 0C-40 -58 -112 -62 -112 -24C-112 8 -50 12 -6 0Z",V('rb1'))+P("M-14 -4C-44 -34 -92 -44 -96 -22C-96 -6 -50 0 -14 -4Z",V('rb2'))+P("M6 0C40 -58 112 -62 112 -24C112 8 50 12 6 0Z",V('rb1'))+P("M14 -4C44 -34 92 -44 96 -22C96 -6 50 0 14 -4Z",V('rb2'))
    return G(P("M-6 2C-22 24 -48 30 -66 46L-40 50L-34 66C-20 48 -4 30 4 6Z",V('rb1'))+P("M6 2C22 24 48 30 66 46L40 50L34 66C20 48 4 30 -4 6Z",V('rb3'))+o+R(-15,-15,30,29,V('rb3'),10)+R(-11,-15,9,29,V('rb1'),5),0,0,s)
def lid(w,h=48):
    o=R(-w/2,-h,w,h,V('pp3'),5)+f'<g transform="translate({n(-w/2)} {-h-4})">{paper(w,h+10,2,"pp1")}</g>'+R(-w/2,-h,w,6,V('rim'),4,opacity='.35')+R(-22,-h,44,h,V('rb1'))+R(-22,-h,9,h,V('rb2'))+R(-w/2,-7,w,7,V('flame'),3,opacity='.55')
    return o+G(bow(1.02),0,-h)
def note(w=46,h=58,k=0): return R(-w/2,-h/2,w,h,V('paper'),4)+L(f"M{-w/2+9} {-h/2+13}H{w/2-9}M{-w/2+9} {-h/2+23}H{w/2-14}M{-w/2+9} {-h/2+33}H{w/2-9}",V('ink2'),2.6,opacity='.6')+emblem(w/2-12,h/2-11,.62,V('vi'))
def photo(w=58,h=62,k=0):
    o=R(-w/2,-h/2,w,h,V('paper'),4)+R(-w/2+5,-h/2+5,w-10,h-21,V(('ph1','ph2')[k]),2)
    o+=(C(-7,-6,8,SK2)+C(8,-3,6.5,SK)+P("M-20 15C-18 3 4 3 5 15ZM-2 15C0 6 17 6 18 15Z",V('rose'))+P("M-16 -8C-15 -18 1 -18 2 -7C-4 -11 -10 -11 -16 -8Z",INK)+P("M1 -5C2 -13 14 -13 15 -4C10 -8 6 -8 1 -5Z",INK)) if k==0 else (C(12,-13,7,V('gold'))+P(f"M{-w/2+5} 15V2C-14 -8 -6 6 4 -1S18 0 {w/2-5} 4V15Z",V('teal'))+P("M-16 4L-6 4L-8 9H-14Z",V('paper')))
    return o
def voice(s=1): 
    hs=(10,22,36,18,44,28,50,24,38,16,28,12); return G(R(-62,-32,124,64,V('vi'),32)+C(-36,0,18,V('paper'))+P("M-41 -8L-29 0L-41 8Z",V('vi'))+L(''.join(f"M{-10+i*5.2:.1f} {-h*.36:.1f}v{h*.72:.1f}" for i,h in enumerate(hs)),V('paper'),2.6),0,0,s)
def rays(x,y,w,h,spread):
    fan=lambda f,o:P(f"M{n(x-w/2*f)} {y}L{n(x-w/2*f-spread*f*1.2)} {n(y-h)}H{n(x+w/2*f+spread*f*1.2)}L{n(x+w/2*f)} {y}Z",'url(#beam)',opacity=o)
    return '<g class="beam">'+''.join(fan(1-i*.085,'.17') for i in range(9))+'</g>'
def motes(seed,k,x0,x1,y0,y1): 
    q=random.Random(seed); return ''.join(G(f'<g class="rise d{i%10}">'+C(0,0,q.uniform(1.3,3.2),V('spark'))+'</g>',q.uniform(x0,x1),q.uniform(y0,y1)) for i in range(k))
def petal(x,y,s,k,c='fl'): return G(f'<g class="float d{k}">'+P("M0 -9C8 -7 9 4 0 9C-9 4 -8 -7 0 -9Z",V(c))+L("M0 -6V6",V('shade'),1,opacity='.2')+'</g>',x,y,s,'',(k*37)%90)
def tea(): 
    o=G(low(176,40),0,0)+R(-60,-50,120,5,V('mat2'),2)
    pot_=P("M-20 -2C-28 -24 -14 -34 0 -34S28 -24 20 -2Z",V('teal'))+P("M18 -22C30 -26 32 -34 40 -34L36 -28C32 -20 26 -10 19 -10Z",V('teal'))+L("M-14 -32C-12 -50 12 -50 14 -32",V('iron'),3)+C(0,-36,4,V('gold'))+E(0,-20,14,5,V('rim'),opacity='.25')
    cup=lambda:P("M-9 -13H9L6 0H-6Z",V('cream'))+E(0,-13,9,2.6,V('teacol'))
    steam='<g class="steam d2">'+L("M0 -20q-5 -8 0 -15t0 -15",V('steam'),2.6)+'</g>'
    fruit=E(0,-4,24,5,V('cream'))+C(-10,-10,7.5,V('gold'))+C(4,-10,7.5,'#e8763a')+C(-3,-18,7,V('gold'))
    return o+G(pot_,-2,-50)+G(cup()+steam,-62,-50)+G(cup()+steam.replace('d2','d6'),46,-50)+G(fruit,74,-46,.62)
def guest(d=0):
    "the one who scanned it, phone in hand, stepping toward the light; 0,0 is the ground, about 285 high"
    o=E(4,2,56,7,V('shade'),opacity='.3')
    o+=L("M10 -66L22 -12",SK2,14)+P("M14 -3C14 -13 30 -15 46 -7V1H14Z",V('iron'))+L("M-10 -66L-18 -12",SK,14)+P("M-27 -3C-27 -13 -11 -15 5 -7V1H-27Z",V('iron'))
    o+=P("M-40 -128C-44 -96 -44 -62 -42 -36H40C44 -60 38 -98 32 -128Z",V('sar'))+P("M4 -128C12 -96 14 -62 10 -36H40C44 -60 38 -98 32 -128Z",V('sar2'),opacity='.55')+L("M-42 -46H40M-42 -53H40",V('gold'),3)
    o+=G(torso(V('blouse'),V('blouse2')),0,-88)
    o+=G(young('woman'),4,-238,1,'nod d1',2)
    o+=G('<g class="hold">'+L("M50 -128L78 -150",SK,13)+G(R(-13,-24,26,48,V('iron'),6)+R(-10,-20,20,39,V('scr'),2)+emblem(0,-1,.55,V('paper')),88,-164,1,'',12)+C(82,-153,8.5,SK)+'</g>'+L("M-8 -208Q14 -150 50 -128",V('blouse2'),26)+L("M-8 -208Q14 -150 50 -128",V('blouse'),21),0,0)
    return o+C(92,-168,46,'url(#halo)',class_='lit')
def kid():
    "a small brother, pulling her along"
    o=E(0,2,34,5,V('shade'),opacity='.3')+L("M-8 -48L-16 -8",SK2,10)+L("M8 -48L16 -10",SK,10)+P("M-22 -1C-22 -9 -10 -10 0 -5V1H-22ZM10 -3C10 -11 22 -12 32 -7V-1H10Z",V('rose'))
    o+=P("M-22 -78C-26 -60 -24 -46 -22 -40H22C24 -50 22 -66 18 -78Z",V('short'))+G(torso(V('teal'),V('teal2')),-2,-54,.56)+G(young('boy'),2,-138,.72,'nod d4',-4)
    return o
def inside(w,h):
    "a small warm room; 0,0 is its floor's left corner"
    o=R(0,-h,w,h,'url(#room)')+''.join(R(i*34,-h,15,h,V('stripe'),opacity='.32') for i in range(int(w/34)+1))
    o+=P(f"M0 0L26 -42H{w-26}L{w} 0Z",V('rf'))+L(f"M26 -42H{w-26}",V('shade'),2,opacity='.25')+L(''.join(f"M{26+(w-52)*i/7:.0f} -42L{w*i/7:.0f} 0" for i in range(8)),V('rf2'),1.6)
    return o
def grandma(s,x,y):
    "in the gift, with tea, waving: come in"
    return G(sat('gran',V('gtop'),V('gtop2'),V('gsar'),V('gsar2'),5,True,'d3'),x,y,s,'',0,True)+'<g class="wave">'+G(arm(V('gtop'),54,-124,84,-190),x,y,s,'',0,True)+'</g>'
def gift(x,y,w,h,dw,rise,ls,lx=0,ly=-96,lr=-9,inner=None):
    "the present: x is its middle, y the ground"
    a=x-w/2; b=x+w/2; o=''
    o+=E(x,y+4,w*.62,12,V('shade'),opacity='.35')
    o+=R(a-12,y-h-10,w+24,h+10,V('card2'),4)+R(a-12,y-h-10,w+24,h+10,V('pp3'),4)+R(a-5,y-h-3,w+10,h+3,V('card'))
    o+=f'<g transform="translate({a} {y})">'+f'<clipPath id="in"><rect x="0" y="{-h}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#in)">'+inner(w,h)+'</g></g>'
    o+=L(f"M{a} {y}V{y-h}H{b}V{y}",V('rim'),3,opacity='.8')
    return o
def defs(cx,cy,r): return (f'<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="{V("k1")}"/><stop offset=".42" stop-color="{V("k2")}"/><stop offset=".72" stop-color="{V("k3")}"/><stop offset="1" stop-color="{V("k4")}"/></linearGradient>'
 f'<linearGradient id="floor" x2="0" y2="1"><stop stop-color="{V("f1")}"/><stop offset="1" stop-color="{V("f2")}"/></linearGradient><radialGradient id="room" cx=".5" cy=".22" r=".95"><stop stop-color="{V("m1")}"/><stop offset=".55" stop-color="{V("m2")}"/><stop offset="1" stop-color="{V("m3")}"/></radialGradient>'
 f'<linearGradient id="beam" x2="0" y1="1" y2="0"><stop stop-color="{V("flame")}" stop-opacity=".75"/><stop offset=".5" stop-color="{V("flame")}" stop-opacity=".22"/><stop offset="1" stop-color="{V("flame")}" stop-opacity="0"/></linearGradient>'
 f'<linearGradient id="doorshade"><stop stop-color="{V("shade")}" stop-opacity=".34"/><stop offset="1" stop-color="{V("shade")}" stop-opacity="0"/></linearGradient>'
 f'<radialGradient id="pool" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}" gradientTransform="translate(0 {cy*.62:.0f}) scale(1 .38)"><stop stop-color="{V("flame")}" stop-opacity=".85"/><stop offset=".5" stop-color="{V("flame")}" stop-opacity=".3"/><stop offset="1" stop-color="{V("flame")}" stop-opacity="0"/></radialGradient>'
 f'<radialGradient id="halo"><stop stop-color="{V("flame")}" stop-opacity=".6"/><stop offset=".4" stop-color="{V("flame")}" stop-opacity=".2"/><stop offset="1" stop-color="{V("flame")}" stop-opacity="0"/></radialGradient></defs>')
def svg(o,W,H,k,al,pool):
    o=f'<svg class="scene {k}" viewBox="0 0 {W} {H}" preserveAspectRatio="{al} slice" aria-hidden="true" focusable="false">{defs(*pool)}{o}</svg>'
    return re.sub(r'url\(#',f'url(#{k}-',o.replace(' id="',f' id="{k}-')).replace('var(--','var(--s-')
def wide():
    W,H,y=1180,700,520; gx,gy,gw,gh=742,600,376,272; a,b=gx-gw/2,gx+gw/2; top=gy-gh-8
    o=sky(W,H)+G(cloud(0,0,190,2),250,300)+G(cloud(0,0,130,5),1010,150)+G(cloud(0,0,120,7),520,220)
    o+=city(W,y-20,11,.0,V('c1'),False,70,190,40,92)+city(W,y-10,5,.42,V('c2'),True,36,128,46,104)
    o+=tank(1128,y-46,1.0)+wall(W,y)+floor(W,y,H,gx)
    o+=C(gx,gy-150,430,'url(#halo)',class_='glow')
    o+=R(0,y,W,H-y,'url(#pool)')
    o+=pot(410,y+22,.92,'bloom',3)+pot(1140,y+40,1.2,'palm',5)+pot(330,y+14,.7,'tall',2)
    def room(w,h):
        r=inside(w,h)
        r+=L(f"M{w/2} {-h}V{-h+20}",V('iron'),2)+G('<g class="swing d1">'+P("M-30 0C-30 -22 30 -22 30 0C30 22 -30 22 -30 0Z",V('glass'))+L("M-28 -7H28M-30 0H30M-28 7H28",V('ribs'),1.4)+R(-9,-19,18,5,V('gold'),2)+R(-9,15,18,5,V('gold'),2)+'</g>',w/2,-h+40)+C(w/2,-h+42,150,'url(#halo)')
        r+=G(R(-25,-20,50,40,V('w2'),3)+R(-20,-15,40,30,V('ph2'))+P("M-20 15V4C-8 -4 4 8 20 0V15Z",V('teal')),58,-h+72,1,'',-2)+G(R(-19,-24,38,48,V('w2'),3)+R(-14,-19,28,38,V('ph1'))+C(0,-5,8,SK)+P("M-13 19C-12 5 12 5 13 19Z",V('vi'))+P("M-9 -8C-8 -18 8 -18 9 -8C4 -12 -4 -12 -9 -8Z",INK),w-56,-h+70,1,'',2)
        r+=E(w/2,-14,w*.44,13,V('mat'))+E(w/2,-15.5,w*.415,10.5,V('mat2'))
        r+=E(74,-22,40,9,V('vi2'))+E(74,-27,40,9.5,V('vi'))+C(74,-28,2.4,V('gold'))
        r+=grandma(.86,w-86,-16)+G(tea(),168,-8,.86)+G(cat(),92,-32,.62,'',0,False)
        return r
    o+=rays(gx,top+4,gw-10,250,70)
    o+=gift(gx,gy,gw,gh,0,0,1,inner=room)
    o+=door(188,gh+10,-1,112,34,a-8,gy-gh-8,0)+door(230,gh+10,1,168,40,b+8,gy-gh-8,1.16)
    o+=motes(3,22,gx-190,gx+190,70,top)
    o+=G('<g class="bob d3">'+voice(1)+'</g>',gx-196,236,1,'',-8)+G('<g class="bob d6">'+photo(66,72,0)+'</g>',gx+206,214,1,'',11)+G('<g class="bob d1">'+note(52,66)+'</g>',gx+122,292-14,.86,'',-9)
    o+=G('<g class="lid">'+lid(gw+44,46)+'</g>',gx-8,top-58,1,'',-7)
    o+=petal(560,330,1,1)+petal(960,120,.9,4,'fl2')+petal(1010,330,1.1,7)+petal(620,140,.8,8,'fl2')+petal(480,650,1,2)+petal(1000,664,1.1,5,'fl2')
    o+=G(kid(),372,642,1.0)+G(guest(),468,654,1.0)
    return svg(o,W,H,'wide','xMaxYMax',(gx,gy+20,430))
def tall():
    W,H,y=390,560,424; gx,gy,gw,gh=196,488,206,180; a,b=gx-gw/2,gx+gw/2; top=gy-gh-6
    o=sky(W,H)+G(cloud(0,0,110,2),70,200)+G(cloud(0,0,90,5),330,120)
    o+=city(W,y-14,11,.0,V('c1'),False,50,120,30,62)+city(W,y-6,5,.42,V('c2'),True,26,80,34,70)+wall(W,y,42)+floor(W,y,H,gx,8)
    o+=C(gx,gy-100,250,'url(#halo)',class_='glow')+R(0,y,W,H-y,'url(#pool)')+pot(366,y+16,.72,'palm',5)+pot(26,y+10,.62,'bloom',3)
    def room(w,h):
        r=inside(w,h)+L(f"M{w/2} {-h}V{-h+12}",V('iron'),2)+G('<g class="swing d1">'+P("M-22 0C-22 -16 22 -16 22 0C22 16 -22 16 -22 0Z",V('glass'))+L("M-21 -5H21M-22 0H22M-21 5H21",V('ribs'),1.2)+'</g>',w/2,-h+26)+C(w/2,-h+28,100,'url(#halo)')
        r+=G(R(-17,-14,34,28,V('w2'),3)+R(-13,-10,26,20,V('ph2')),34,-h+48,1,'',-2)
        r+=E(w/2,-9,w*.45,9,V('mat'))+E(w/2,-10,w*.42,7.5,V('mat2'))+E(38,-15,23,6,V('vi2'))+E(38,-18,23,6,V('vi'))+grandma(.6,w-50,-10)+G(tea(),92,-5,.54)
        return r
    o+=rays(gx,top+4,gw-8,150,40)+gift(gx,gy,gw,gh,0,0,1,inner=room)
    o+=door(188,gh+8,-1,54,22,a-6,gy-gh-6,0)+door(188,gh+8,1,84,26,b+6,gy-gh-6,.66)
    o+=motes(3,14,gx-110,gx+110,120,top)+G('<g class="bob d3">'+voice(.62)+'</g>',gx-122,232,1,'',-8)+G('<g class="bob d6">'+photo(46,50,0)+'</g>',gx+122,214,1,'',11)
    o+=G('<g class="lid">'+lid(gw+34,34).replace('scale(1.02 1.02)','scale(.7 .7)')+'</g>',gx-4,top-36,1,'',-7)
    o+=petal(52,300,.8,1)+petal(340,300,.8,7)+petal(300,540,.8,5,'fl2')
    o+=G(guest(),60,540,.62)
    return svg(o,W,H,'tall','xMidYMax',(gx,gy+16,250))
LIGHT=dict(k1='#c8b3f3',k2='#f2c0d8',k3='#ffd3b0',k4='#ffe9bd',cloud='#fff6ee99',c1='#d9a5bd',c2='#a9779f',win='#ffe9a8',par1='#d99b80',par2='#a96860',par3='#f2bf9c',tank='#7d8fb8',tank2='#5f6e97',f1='#e8b49a',f2='#cf8f86',tl='#b8757055',tl2='#fbe0c466',
 lf1='#4f9a5c',lf2='#2f7a55',lf3='#8cc06a',pot='#c4583f',pot2='#dd7552',fl='#e2577d',fl2='#ffb74d',shade='#3b1250',rim='#fff0c4',
 pp1='#7a3bb8',pp2='#9d63d6',pp3='#632b94',rb1='#ffc24d',rb2='#ffe08c',rb3='#e89a2b',card='#f4d9ae',card2='#c59a62',flame='#ffd36b',spark='#fff3b8',paper='#fffdf6',ink2='#8a6fa8',vi='#7a3bb8',vi2='#54238a',gold='#f6b93b',rose='#d8486a',teal='#2f8f86',teal2='#1e665f',cream='#fff4dd',ph1='#ffd9a8',ph2='#a9d8e6',scr='#7a3bb8',
 m1='#fff0bd',m2='#ffcf85',m3='#ef9a62',stripe='#ffb766',rf='#b8643f',rf2='#8e4630',glass='#fff6d2',ribs='#e0a85a',w1='#c07a46',w2='#94562f',w3='#643822',mat='#c98b45',mat2='#f0cd8a',iron='#33203f',teacol='#c9803a',steam='#ffffffb8',cat='#f0954a',cat2='#c96c2c',
 sar='#2f8f86',sar2='#17574f',blouse='#ffe3ee',blouse2='#e3a3bf',short='#f2b43a',gtop='#fff7ea',gtop2='#e2c9a6',gsar='#7a3bb8',gsar2='#54238a',far2='#7fa06a',lit='.0',glow='.55')
DARK=dict(LIGHT,k1='#1d0d3a',k2='#4a1c63',k3='#a23c68',k4='#f08a5b',cloud='#c784b033',c1='#4a1f57',c2='#250f38',win='#ffcf74',par1='#4b2747',par2='#2c1433',par3='#6e3c58',tank='#3a3358',tank2='#292343',f1='#5a2c4d',f2='#2b1230',tl='#1a082455',tl2='#8a4a6440',
 lf1='#2f6b50',lf2='#1f4d44',lf3='#5a8f58',pot='#8a3a3a',pot2='#a94f46',fl='#d04d78',fl2='#e89a45',shade='#0f0419',rim='#ffd98a',pp1='#6a2fa6',pp2='#8c50c8',pp3='#4b1d78',rb1='#ffb93f',rb2='#ffd97a',rb3='#d98a22',card='#ffdf9e',card2='#8a5c3a',flame='#ffbf4f',lit='1',glow='1',sar='#2c857c',blouse='#f7cfe0',blouse2='#b06f92',cream='#fff0d2')
CSS='''.scene{display:block;width:100%;height:100%}.lw,.tw{opacity:.95}.lit{opacity:var(--s-lit)}.glow{opacity:var(--s-glow)}
@media (prefers-reduced-motion:no-preference){.scene :is(.nod,.swing,.lean,.wave,.lid,.bob,.float,.rise,.steam,.hold,.beam,.glow,.tw,.tail,.drift){transform-box:fill-box}
.nod{transform-origin:40% 100%;animation:nod 5.6s ease-in-out infinite}.swing{transform-origin:50% 0;animation:swing 6s ease-in-out infinite}.lean{transform-origin:50% 100%;animation:lean 8s ease-in-out infinite}
.wave{transform-origin:85% 95%;animation:wave 2.6s ease-in-out infinite}.lid{transform-origin:50% 100%;animation:lid 7s ease-in-out infinite}.bob{animation:bob 6.5s ease-in-out infinite}.float{animation:float 11s ease-in-out infinite}
.rise{animation:rise 7s linear infinite}.steam{animation:steam 4.6s ease-in-out infinite}.hold{animation:bob2 4.4s ease-in-out infinite}.beam{animation:beam 6s ease-in-out infinite}.tw{animation:tw 9s ease-in-out infinite}.drift{animation:drift 60s ease-in-out infinite}.tail{transform-origin:0 60%;animation:swing 5s ease-in-out infinite}
.d0{animation-delay:-.4s}.d1{animation-delay:-1.3s}.d2{animation-delay:-2.2s}.d3{animation-delay:-3.1s}.d4{animation-delay:-4s}.d5{animation-delay:-4.9s}.d6{animation-delay:-5.8s}.d7{animation-delay:-6.7s}.d8{animation-delay:-7.6s}.d9{animation-delay:-8.5s}
.still .scene *{animation-play-state:paused}}
@keyframes nod{0%,100%{transform:rotate(-1.4deg)}50%{transform:rotate(2deg)}}@keyframes swing{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}@keyframes lean{0%,100%{transform:rotate(-1deg)}50%{transform:rotate(1.4deg)}}
@keyframes wave{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(8deg)}}@keyframes lid{0%,100%{transform:none}50%{transform:translateY(-12px) rotate(2deg)}}@keyframes bob{0%,100%{transform:none}50%{transform:translateY(-11px) rotate(3deg)}}@keyframes bob2{0%,100%{transform:none}50%{transform:translateY(-3px)}}
@keyframes float{0%,100%{transform:none}50%{transform:translate(18px,16px) rotate(50deg)}}@keyframes rise{0%{transform:translateY(40px);opacity:0}20%{opacity:1}100%{transform:translateY(-90px);opacity:0}}@keyframes steam{0%,100%{transform:none;opacity:.35}50%{transform:translateY(-6px);opacity:.95}}
@keyframes beam{0%,100%{opacity:.8}50%{opacity:1}}@keyframes tw{0%,40%,100%{opacity:.95}50%,80%{opacity:.25}}@keyframes drift{50%{transform:translateX(34px)}}'''
def vars_(d): return ''.join(f'--s-{k}:{v};' for k,v in d.items())
if __name__=='__main__':
    w,t=wide(),tall(); (HERE/'wide.svg.html').write_text(w); (HERE/'tall.svg.html').write_text(t); print(len(w)//1024,len(t)//1024,'KB')
    for m,d in (('light',LIGHT),('dark',DARK)):
        base=f'<!doctype html><meta charset=utf-8><style>:root{{{vars_(d)}}}body{{margin:0}}{CSS}</style>'
        (HERE/f'w-{m}.html').write_text(base+f'<div style="width:1180px;height:700px">{w}</div>'); (HERE/f't-{m}.html').write_text(base+f'<div style="width:390px;height:560px">{t}</div>')
