"""B-Stamp, second look: the page is the present. Wrapping paper edge to edge, one ribbon, and the label swinging open like a small window with the giver inside.
Everything is lit by what is behind the label. Nobody here is a real person; the code on the label is not a real one."""
import math, random, re, pathlib
from figures import P,L,C,E,R,G,n,at
HERE=pathlib.Path(__file__).resolve().parent
EM=(HERE.parent.parent/'brand/emblem.path.txt').read_text().strip()
S=re.search(r'aria-hidden="true">(.*)</svg>',(HERE/'stamp-src.txt').read_text())[1]      # the live label's own drawing, 150 across
def em(x,y,k,c,rot=0,**a): return f'<path transform="translate({n(x)} {n(y)})'+(f' rotate({rot})' if rot else '')+f' scale({k}) translate(-12.72 -11.28)" fill="{c}"{at(a)} d="{EM}"/>'
def svg(o,W,H,cls='',al='xMidYMid slice',**a): return f'<svg class="{cls}" viewBox="0 0 {W} {H}" preserveAspectRatio="{al}" aria-hidden="true" focusable="false"{at(a)}>{o}</svg>'
def lin(i,*st,x1=0,y1=0,x2=0,y2=1,u=''): return f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{u}>'+''.join(f'<stop offset="{o}" stop-color="{c}"'+(f' stop-opacity="{a[0]}"' if a else '')+'/>' for o,c,*a in st)+'</linearGradient>'
def rad(i,*st,cx=.5,cy=.5,r=.5,u=''): return f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}"{u}>'+''.join(f'<stop offset="{o}" stop-color="{c}"'+(f' stop-opacity="{a[0]}"' if a else '')+'/>' for o,c,*a in st)+'</radialGradient>'
US=' gradientUnits="userSpaceOnUse"'
SK,SK2,SK3,HAIR,HAIR2,LINE='#c07c48','#9c5a30','#e2a06a','#26182b','#4a3350','#4a2016'
# ---- the paper and the ribbon -------------------------------------------------------------------
def rum(x,y,s,rot,a,b,c): # rumduol, the Cambodian flower: three broad petals, three small ones inside
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'+''.join(P("M0 -3C-9 -8 -10 -21 0 -27C10 -21 9 -8 0 -3Z",a,transform=f'rotate({r})') for r in (0,120,240))+''.join(P("M0 -2C-5 -5 -5 -12 0 -15C5 -12 5 -5 0 -2Z",b,transform=f'rotate({r})') for r in (60,180,300))+C(0,0,3.6,c)+'</g>'
def sprig(x,y,s,rot,a): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'+L("M0 22Q3 0 0 -20",a,1.8)+''.join(P(f"M0 {yy}Q{sx*10} {yy-12} {sx*16} {yy-10}Q{sx*12} {yy+1} 0 {yy}Z",a) for yy,sx in((14,1),(8,-1),(0,1),(-6,-1)))+P("M0 -18Q-6 -26 0 -34Q6 -26 0 -18Z",a)+'</g>'
def paper(i,cls='paper'):
    t=''
    for x,y,r in ((40,44,8),(120,132,38)): t+=rum(x,y,1,r,'var(--p2)','var(--p3)','var(--pg)')
    for x,y,r in ((120,44,24),(40,132,-24)): t+=sprig(x,y,.92,r,'var(--p2)')
    for x,y in ((80,6),(80,88),(0,88),(160,88),(0,0),(160,0),(0,176),(160,176)): t+=C(x,y,2.4,'var(--p3)')
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><defs><pattern id="{i}" width="160" height="176" patternUnits="userSpaceOnUse" patternTransform="rotate(-8)">{t}</pattern></defs><rect width="100%" height="100%" fill="url(#{i})"/></svg>'
def bow(i='bw'):
    "0,0 is the knot; 560 wide"
    d='<defs>'+lin(i+'a',(0,'#ffe093'),(.5,'#ffc044'),(1,'#e8952a'))+lin(i+'b',(0,'#b8661c'),(1,'#e79a30'))+lin(i+'c',(0,'#f2a93a'),(1,'#ffcf62'))+'</defs>'
    def loop():
        o=P("M-14 -8C-70 -92 -190 -150 -252 -112C-300 -80 -286 14 -232 42C-170 72 -70 40 -14 12Z",f'url(#{i}a)')                    # the outer band
        o+=P("M-40 -8C-96 -66 -176 -104 -218 -80C-250 -60 -242 -4 -206 14C-160 34 -90 22 -40 8Z",f'url(#{i}b)')                     # the hollow of the loop
        o+=P("M-40 8C-90 22 -160 34 -206 14C-232 1 -243 -30 -236 -55C-214 -14 -120 6 -40 -1Z",f'url(#{i}c)')                         # light on its floor
        return o+L("M-34 -30C-88 -88 -170 -124 -226 -108",'#fff0c0',5,opacity='.8')+L("M-24 -16C-52 -46 -88 -72 -120 -86",'#d98a22',3,opacity='.55')+L("M-262 -20C-262 8 -246 26 -226 34",'#fff0c0',4,opacity='.55')
    tail=lambda:P("M-10 6C-34 58 -96 92 -150 172L-104 166L-92 208C-52 150 -14 96 14 14Z",f'url(#{i}a)')+L("M-6 22C-26 74 -70 116 -112 164",'#fff0c0',4,opacity='.6')+P("M-2 14C-16 40 -34 62 -52 84C-24 70 0 44 14 14Z",'#b8661c',opacity='.35')
    k=P("M-34 -30C-14 -42 16 -42 36 -28C44 -8 44 16 34 34C14 44 -16 44 -34 32C-44 12 -44 -12 -34 -30Z",f'url(#{i}a)')+L("M-20 -30C-28 -8 -28 12 -20 32M2 -36C-4 -10 -4 14 2 38",'#c9781f',3,opacity='.6')+L("M18 -32C26 -10 26 10 18 32",'#fff0c0',5,opacity='.7')
    return d+f'<g class="tl">{tail()}</g><g class="tr" transform="scale(-1 1)">{tail()}</g><g class="ll">{loop()}</g><g transform="scale(-1 1)"><g class="lr">{loop()}</g></g>'+k
# ---- the woman in the label -----------------------------------------------------------------------
def mom():
    "seen from the front, laughing; 0,0 is the middle of her face"
    b=P("M-132 262C-138 176 -128 128 -88 112C-58 100 -36 98 -30 84H30C36 98 58 100 88 112C128 128 138 176 132 262Z",'#1f7f78')
    b+=P("M-132 262C-138 176 -128 128 -88 112C-96 160 -92 214 -84 262Z",'#155f5b')+P("M88 112C128 128 138 176 132 262H104C108 206 104 152 88 112Z",'#36a598')
    b+=P("M-46 97C-36 136 36 136 46 97L30 88H-30Z",SK)+P("M-30 60V92C-22 114 20 114 30 92V60Z",SK2)+L("M-47 98C-36 139 36 139 47 98",'#ffe0a0',5)+L("M0 128V262",'#155f5b',3)+''.join(C(0,y,4.4,'#ffe0a0') for y in(150,180,210))
    b+=L("M-28 104Q0 126 28 104",'#ffcf62',2.6)+em(0,119,.62,'#ffcf62')
    h=P("M-68 6C-82 -62 -52 -104 2 -104C56 -104 84 -60 68 8C64 30 58 40 50 44H-50C-58 38 -64 28 -68 6Z",HAIR)+C(66,-62,31,HAIR)+L("M48 -78C58 -92 84 -88 90 -68M54 -62C64 -72 78 -68 80 -56",HAIR2,3.4)
    h+=E(-58,6,10,14,SK2)+E(58,6,10,14,SK)+C(-60,24,4.6,'#ffcf62')+C(60,24,4.6,'#ffcf62')
    f=P("M-56 -16C-60 36 -38 74 0 74C38 74 60 36 56 -16C54 -58 32 -82 0 -82C-32 -82 -54 -58 -56 -16Z",SK)
    f+=P("M56 -16C60 36 38 74 0 74C-6 74 -12 73 -17 71C22 64 42 24 40 -30C39 -50 34 -66 28 -76C46 -64 54 -44 56 -16Z",SK3,opacity='.55')
    f+=E(-33,24,14,9.5,'#d9584f',opacity='.34')+E(35,24,14,9.5,'#e8604f',opacity='.36')
    f+=L("M-38 -20Q-26 -29 -13 -22M14 -22Q27 -29 39 -19",'#3a2220',4.6)
    f+=L("M-39 4Q-26 -11 -13 3M14 3Q27 -11 40 4",'#2b1410',5)+L("M-40 4L-46 0M41 4L47 0",'#2b1410',3)
    f+=L("M1 2C-3 14 -8 20 -3 24C0 26 5 26 8 23",SK2,3.4)
    f+=P("M-25 36C-12 41 13 41 26 35C22 58 -18 60 -25 36Z",'#7d2a22')+P("M-22 38C-10 42 12 42 23 37C22 43 20 46 18 47C6 49 -8 49 -18 48C-20 45 -21 42 -22 38Z",'#fff8ec')+L("M-31 33Q-28 38 -25 37M31 32Q29 37 26 36",SK2,3)
    f+=P("M-62 4C-70 -58 -42 -96 2 -96C48 -96 72 -56 62 6C58 -20 48 -40 26 -58C6 -36 -30 -26 -50 -26C-57 -18 -60 -8 -62 4Z",HAIR)+L("M22 -72C2 -48 -28 -40 -50 -38M30 -74C50 -58 58 -36 61 -14",HAIR2,3.4)+L("M8 -84C-14 -80 -36 -68 -46 -50M34 -82C46 -74 54 -64 58 -52",'#b9a8bd',2,opacity='.7')
    fl=G(rum(0,0,.86,14,'#fff3d2','#ffd978','#e8952a'),-60,-34)
    return G(b)+f'<g class="nod">{h}{f}{fl}</g>'
def note(w=126,h=92):
    "the folded note she hands you"
    return R(-w/2+3,-h/2+5,w,h,'#5a2a10',7,opacity='.22')+R(-w/2,-h/2,w,h,'#fffaf0',7)+P(f"M{-w/2+4} {-h/2+2}L0 {h*.1}L{w/2-4} {-h/2+2}Z",'#f0e2cd')+L(f"M{-w/2+5} {-h/2+4}L0 {h*.1}L{w/2-5} {-h/2+4}",'#d9c2a0',2)+em(1,h*.12,1.75,'#7a3bb8')
def hand(): # holds the note from below; thumb in front
    return P("M-24 30C-34 10 -30 -14 -16 -24C-4 -32 26 -30 34 -16C42 0 34 26 20 38Z",SK)
def thumb(): return P("M-30 6C-36 -14 -22 -34 -8 -40C2 -42 6 -32 0 -24C-8 -14 -8 0 -8 12Z",SK3)+L("M-7 -36C-3 -37 0 -33 -2 -29",'#f3c79a',2.4)
def pot():
    o=E(0,4,78,10,'#5a2a10',opacity='.28')+P("M-58 -6C-74 -66 -44 -98 0 -98S74 -66 58 -6C40 4 -40 4 -58 -6Z",'#f4f0ff')+P("M58 -6C74 -66 44 -98 0 -98C36 -84 44 -40 26 1C40 0 52 -2 58 -6Z",'#d8caf0')
    o+=P("M-60 -34C-90 -44 -92 -76 -112 -86L-96 -94C-76 -84 -76 -62 -56 -58Z",'#f4f0ff')+L("M54 -72C104 -92 112 -24 58 -26",'#e6dcf8',11)+E(0,-97,30,7,'#e6dcf8')+C(0,-108,8,'#7a3bb8')
    return o+rum(-6,-46,1.05,20,'#8d52cc','#b78be6','#ffc044')+rum(-34,-22,.5,60,'#8d52cc','#b78be6','#ffc044')+rum(26,-68,.46,-10,'#8d52cc','#b78be6','#ffc044')
def cup(s=1,x=0,y=0,k=1): return G(E(0,3,34,6,'#5a2a10',opacity='.26')+P("M-30 -40H30C30 -14 18 0 0 0S-30 -14 -30 -40Z",'#f4f0ff')+P("M30 -40C30 -14 18 0 0 0C16 -8 18 -26 16 -40Z",'#d8caf0')+E(0,-40,30,7.5,'#fffaf0')+E(0,-39.5,25,5.4,'#c9803a')+L("M-28 -30Q0 -22 28 -30",'#8d52cc',2.6)+f'<g class="steam s{k}">'+L("M-7 -52q-8 -12 0 -23t0 -23M9 -54q-7 -10 0 -19t0 -18",'#fff',4,opacity='.6')+'</g>',x,y,s)
def fruit(): return E(0,2,62,8,'#5a2a10',opacity='.26')+C(-28,-26,21,'#ff9f3a')+C(24,-26,22,'#ffb84d')+C(-2,-46,21,'#f58a2e')+C(-34,-32,5,'#ffd79a',opacity='.8')+C(18,-33,5,'#ffe3b0',opacity='.8')+P("M-2 -64Q6 -82 24 -80Q18 -64 -2 -64Z",'#4f9a5c')+P("M-58 -14H58C52 2 26 4 0 4S-52 2 -58 -14Z",'#2f8f86')+L("M-58 -14H58",'#7fd0c4',4)
def room():
    "what is behind the label; 600 by 600, the heart cuts it"
    d='<defs>'+rad('wl',(0,'#fff6cf'),(.4,'#ffdc8a'),(1,'#f0a052'),cx=400,cy=250,r=430,u=US)+lin('tb',(0,'#c97f45'),(1,'#8f4f2a'))+rad('lm',(0,'#fffbe0',1),(.3,'#ffe9a0',.75),(1,'#ffd36b',0))+'</defs>'
    o=R(0,0,600,600,'url(#wl)')
    o+=''.join(rum(x,y,.62,r,'#f7bd68','#ffe2a0','#e8952a') for x,y,r in ((90,150,10),(90,300,50),(150,60,30),(330,110,14),(400,190,40),(350,270,0),(540,300,22),(520,420,60),(60,420,0)))
    o+=C(436,300,170,'url(#lm)')+L("M436 150V250",'#6b3a1e',3)+'<g transform="translate(436 288) scale(.74)"><g class="sw">'+R(-20,-56,40,10,'#8f4f2a',4)+P("M-30 -46H30C64 -34 64 34 30 46H-30C-64 34 -64 -34 -30 -46Z",'#e2577d')+P("M-12 -46H12C24 -30 24 30 12 46H-12C-24 30 -24 -30 -12 -46Z",'#ff9db4')+L("M-30 -46C-64 -34 -64 34 -30 46M30 -46C64 -34 64 34 30 46",'#b8385f',2,opacity='.6')+R(-20,46,40,10,'#8f4f2a',4)+L("M0 56V78M-5 66V80M5 66V80",'#ffc044',3)+'</g></g>'
    o+=G(mom(),226,214,1.06)
    o+=L("M128 372C112 402 108 440 112 480",'#155f5b',4,opacity='.8')
    o+=P("M0 470C160 452 420 452 600 470V600H0Z",'url(#tb)')+L("M0 470C160 452 420 452 600 470",'#ffd79a',5)+L("M0 505C180 488 420 488 600 505",'#7a4122',2,opacity='.35')
    o+=G(fruit(),488,484,.66)+G(pot(),322,522,.86)+cup(.98,206,522,1)+cup(.9,424,516,4)
    return d+o
def arm():
    "her other arm, out through the label, handing you the note. Drawn over the paper, in the window's own 600 by 600"
    o=P("M286 316C336 318 380 352 424 362L522 318L552 366L452 428C420 446 366 430 322 398C300 382 280 350 286 316Z",'#155f5b')+P("M290 317C336 318 380 352 424 362L522 318L545 354L446 410C412 424 362 404 326 376C304 358 288 340 290 317Z",'#2a938a')+L("M306 326C346 334 382 364 426 372L508 336",'#5cc4b5',7,opacity='.7')+L("M412 366C420 376 424 388 422 402M398 360C402 368 404 376 402 386",'#155f5b',4,opacity='.65')+P("M517 311L529 305L561 362L548 371Z",'#ffe0a0')
    o+=P("M526 330L572 304L594 338L548 362Z",SK)+P("M526 330L572 304L578 314L532 340Z",SK3,opacity='.9')+L("M548 316C558 326 564 338 565 350",'#ffc044',5)
    n_=G(P("M-24 34C-38 14 -34 -14 -16 -26C0 -34 30 -26 34 -8C38 12 20 34 4 42Z",SK),588,318,1.0)+G(note(),632,270,1.06,'',-10)+G(P("M-26 8C-32 -12 -18 -32 -4 -38C6 -40 10 -30 4 -22C-4 -12 -4 2 -4 14Z",SK3)+L("M-3 -34C1 -35 4 -31 2 -27",'#f6d0a6',2.4),596,316,1.0)
    return f'<g class="give">{o}<g class="nt">{n_}</g></g>'
def lab(k=28,x=300,y=300,rim=True): s=k/6.526; return (em(x,y,k,'#fff',0,stroke='#fff',stroke_width=1.5) if rim else '')+f'<g transform="translate({n(x-75*s)} {n(y-75*s)}) scale({s:.4f})">{S}</g>'
def window(inner,idp='w'):
    "the hole the label leaves, with the paper's cut edge"
    o=f'<defs><clipPath id="{idp}c"><path transform="translate(300 300) scale(28) translate(-12.72 -11.28)" d="{EM}"/></clipPath></defs>'
    o+=em(300,300,29.3,'var(--cut)')+em(300,300,28.4,'#ffe7ae')+f'<g clip-path="url(#{idp}c)">{inner}'+f'<path transform="translate(300 300) scale(28) translate(-12.72 -11.28)" fill="none" stroke="#7a3410" stroke-opacity=".32" stroke-width="1" d="{EM}"/>'+'</g>'
    return o
def back():
    "the label's own back, with the code showing faintly through"
    d='<defs>'+lin('bk',(0,'#fff6e2'),(.55,'#f6dcc0'),(1,'#e6b58c'),x2=1,y2=0)+'</defs>'
    return d+em(300,300,28,'#d9b49a',0,stroke='#d9b49a',stroke_width=1.5)+em(300,300,28,'url(#bk)',0,stroke='url(#bk)',stroke_width=1.1)+f'<g opacity=".16">{lab(rim=False)}</g>'
