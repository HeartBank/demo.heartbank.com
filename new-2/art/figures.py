"""The estate's way of drawing people and small things (from task.333.eco's art/, 2026-12-27): flat, warm, in profile, busy with
their hands. art/room.py uses it. No likeness of anyone."""
import math, random
n=lambda v:(f"{v:.1f}".rstrip('0').rstrip('.') or '0')
def at(k): return ''.join(f' {q.strip("_").replace("_","-")}="{v}"' for q,v in k.items())
def P(d,f='none',**k): return f'<path d="{d}" fill="{f}"{at(k)}/>'
def L(d,c,w,**k): return P(d,'none',stroke=c,stroke_width=w,stroke_linecap='round',stroke_linejoin='round',**k)
def C(x,y,r,f,**k): return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{f}"{at(k)}/>'
def E(x,y,a,b,f,**k): return f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(a)}" ry="{n(b)}" fill="{f}"{at(k)}/>'
def R(x,y,w,h,f,rx=0,**k): return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"'+(f' rx="{rx}"' if rx else '')+f' fill="{f}"{at(k)}/>'
def G(b,x=0,y=0,s=1,cls='',rot=0,flip=False):
    if cls: b=f'<g class="{cls}">{b}</g>'     # a class moves by CSS transform, which would replace the placing one: its own group
    return f'<g transform="translate({n(x)} {n(y)})'+(f' rotate({rot})' if rot else '')+(f' scale({"-" if flip else ""}{s} {s})' if s!=1 or flip else '')+f'">{b}</g>'
W1,W2,W3='var(--w1)','var(--w2)','var(--w3)'      # timber: lit, plain, shaded
VI,VI2,GO,RO,TE,CR='var(--vi)','var(--vi2)','var(--gold)','var(--rose)','var(--teal)','var(--cream)'
SK,SK2='#b87346','#94552f'
def head(kind):
    "profile facing right, neck at 0,0, about 84 high"
    h=(C(-31,-52,14,'#dcd4cc')+L("M-40 -58Q-32 -65 -24 -60",'#fff',2,opacity='.8')+C(-20,-60,3,GO) if kind=='gran' else '')+P("M-12 8L-10 -20H16L15 10C6 16 -6 15 -12 8Z",SK2)
    h+=P("M-24 -44C-26 -72 -8 -84 10 -82C30 -80 36 -66 35 -52C36 -47 41 -42 42 -38C42 -35 37 -35 36 -33C37 -29 36 -27 35 -25C36 -17 30 -11 20 -11C2 -10 -20 -20 -24 -44Z",SK)
    h+=L("M36 -58C35 -52 41 -44 42 -38",'var(--rim)',2.2,opacity='.75')
    if kind=='gran': h+=P("M-26 -34C-36 -68 -12 -93 14 -88C29 -85 35 -75 34 -66C24 -73 12 -71 4 -65C1 -55 -4 -51 -7 -43C-11 -34 -18 -30 -26 -34Z",'#efe9e2')+L("M-20 -60C-14 -74 -2 -81 13 -80M-24 -46C-19 -40 -12 -42 -8 -47",'#fff',2,opacity='.9')
    else: h+=P("M-25 -38C-32 -66 -12 -90 13 -86C27 -83 33 -76 33 -69C22 -75 10 -73 3 -67C0 -58 -3 -53 -7 -46C-11 -39 -18 -34 -25 -38Z",'#cbc4bd')+L("M-18 -62C-12 -74 -2 -79 11 -79",'#fff',2,opacity='.7')
    h+=L("M20 -46Q25.5 -41.5 31 -46",'#2b1410',2.4)+L("M18 -56Q25 -60 31.5 -56.5",'#cfc4ba',2.4)+L("M26 -36C29 -34 31 -33 34 -34",SK2,1.3,opacity='.7')
    if kind=='pa': h+=L("M20 -47a7.5 7 0 1 0 15 0a7.5 7 0 1 0 -15 0M20 -48L-3 -51",'#2b1a18',2)
    h+=L("M35 -27C31 -21.5 26 -21.5 21 -26",'#7a2f1c',2.4)+C(22,-34,5.5,'#e4572e',opacity='.2')
    return h+P("M-7 -48C-13 -50 -14 -36 -6 -34Z",SK)+L("M-8 -45C-11 -44 -10 -39 -7 -38",SK2,1.6)
TOR="M-50 -34C-58 -84 -52 -128 -24 -148C-6 -158 22 -154 34 -134C46 -112 44 -72 40 -40C14 -30 -24 -28 -50 -34Z"
def torso(c,sh): return P(TOR,c)+P("M-50 -34C-58 -84 -52 -128 -24 -148C-34 -118 -34 -70 -18 -31C-30 -30 -42 -31 -50 -34Z",sh,opacity='.5')+L("M30 -139C44 -116 44 -76 40 -44",'var(--rim)',3,opacity='.8')
def krama(): return P("M-30 -150C-12 -138 14 -138 28 -148C35 -141 33 -130 24 -126C4 -117 -20 -124 -33 -138C-36 -143 -34 -148 -30 -150Z",'var(--rose)')+P("M-28 -138C-40 -114 -44 -94 -43 -74L-24 -76C-24 -98 -18 -114 -10 -126Z",'var(--rose)')+L("M-24 -147l-5 13M-15 -143l-4 15M-5 -141l-1 17M5 -141l2 17M15 -143l4 16M24 -147l5 12M-33 -130l17 9M-37 -118l16 7M-40 -106l17 5M-42 -94l18 4M-43 -83l18 2",CR,2.4,opacity='.85')+L("M-34 -139C-18 -127 6 -122 29 -135M-31 -126C-35 -108 -36 -92 -36 -76",CR,2.4,opacity='.85')
def cat(): return P("M-40 0C-46 -20 -24 -32 -2 -30C20 -30 36 -20 36 -6C36 0 30 0 22 0Z",'var(--cat)')+C(-34,-13,13,'var(--cat)')+P("M-45 -20L-46 -32L-36 -25ZM-32 -26L-24 -33L-23 -20Z",'var(--cat)')+L("M-41 -11q3 3 6 0M-32 -11q3 3 6 0",'#3a2418',1.7)+L("M-12 -29q3 8 0 14M2 -30q4 9 1 16M16 -27q4 8 1 15",'var(--cat2)',4)+L("M34 -4C46 -2 44 8 22 3C10 1 0 1 -8 2",'var(--cat)',8,class_='tail')
def palm(x,y,s,t=150):
    o=L(f"M0 0C4 -{t*.4:.0f} -3 -{t*.7:.0f} 0 -{t}",'var(--far2)',7)
    for a in range(-176,0,19):
        r=math.radians(a); o+=L(f"M0 -{t}Q{n(22*math.cos(r))} {n(-t+30*math.sin(r))} {n(39*math.cos(r))} {n(-t+28*math.sin(r)+6)}",'var(--far2)',5)
    return G(o+C(0,-t,12,'var(--far2)'),x,y,s,'lean d%d'%(int(x)%7))
def cloud(x,y,w,k): return G(P(f"M{-w/2} 0C{n(-w*.4)} -10 {n(-w*.24)} -9 {n(-w*.18)} -15C{n(-w*.06)} -28 {n(w*.1)} -24 {n(w*.15)} -12C{n(w*.27)} -15 {n(w*.42)} -8 {w/2} 0Z",'var(--cloud)'),x,y,1,'drift d%d'%k)
INK='#241a2c'
def face(brow='#2b1410'):
    h=P("M-12 8L-10 -20H16L15 10C6 16 -6 15 -12 8Z",SK2)+P("M-24 -44C-26 -72 -8 -84 10 -82C30 -80 36 -66 35 -52C36 -47 41 -42 42 -38C42 -35 37 -35 36 -33C37 -29 36 -27 35 -25C36 -17 30 -11 20 -11C2 -10 -20 -20 -24 -44Z",SK)+L("M36 -58C35 -52 41 -44 42 -38",'var(--rim)',2.2,opacity='.75')
    h+=L("M20 -46Q25.5 -41.5 31 -46",'#2b1410',2.4)+L("M18 -57Q25 -61 31.5 -57.5",brow,2.6)+L("M35 -27C31 -21.5 26 -21.5 21 -26",'#7a2f1c',2.4)+C(22,-34,5.5,'#e4572e',opacity='.2')
    return h
EAR=P("M-7 -48C-13 -50 -14 -36 -6 -34Z",SK)+L("M-8 -45C-11 -44 -10 -39 -7 -38",SK2,1.6)
def young(kind):
    if kind=='woman': return C(-32,-40,15,INK)+C(-24,-50,4,'var(--rose)')+face()+P("M-26 -30C-38 -66 -14 -95 14 -90C31 -87 38 -74 35 -63C24 -72 12 -70 5 -64C2 -54 -3 -50 -7 -42C-11 -32 -18 -26 -26 -30Z",INK)+L("M-20 -58C-14 -74 -2 -81 13 -80",'#6b5a86',2,opacity='.8')+EAR+C(-8,-32,2.6,GO)
    if kind=='girl': return P("M-20 -62C-52 -66 -58 -34 -48 -14C-42 -28 -38 -38 -22 -44Z",INK)+C(-24,-56,5,'var(--gold)')+face()+P("M-26 -36C-34 -68 -12 -93 14 -88C32 -85 38 -70 35 -56C27 -66 14 -66 4 -62C1 -54 -3 -50 -7 -44C-11 -36 -18 -32 -26 -36Z",INK)+L("M-18 -60C-12 -74 -2 -79 12 -79",'#6b5a86',2,opacity='.8')+EAR
    return face()+P("M-25 -40C-34 -70 -12 -94 12 -90C32 -90 40 -76 36 -64C26 -74 12 -71 4 -65C1 -56 -3 -52 -7 -46C-11 -40 -19 -36 -25 -40Z",INK)+L("M-16 -66C-8 -80 4 -84 18 -82",'#6b5a86',2,opacity='.8')+EAR
def who(k): return head(k) if k in ('gran','pa') else young(k)
def legs(c,c2): return P("M-62 0C-74 -26 -48 -52 -14 -54C22 -56 74 -44 90 -20C96 -9 90 0 78 0Z",c)+P("M-20 0C14 -8 44 -24 90 -20C96 -9 90 0 78 0Z",c2)+L("M-46 -20C-26 -34 0 -40 26 -38M-34 -6C-10 -18 12 -24 40 -26",'#fff',1.6,opacity='.16')+P("M66 -8C80 -14 98 -10 102 -3C102 0 98 0 92 0H64Z",SK)
def sat(k,top,top2,sar='var(--sar)',sar2='var(--sar2)',tilt=8,scarf=False,d='d3'):
    "cross-legged on the floor, facing right; 0,0 is the floor under them"
    return legs(sar,sar2)+torso(top,top2)+(krama() if scarf else '')+G(who(k),4,-150,1,'nod '+d,tilt)
def onbench(k,top,top2,sar=VI,sar2=VI2,tilt=4,scarf=False,d='d1'):
    "on a bench 60 high, facing right"
    o=L("M-10 -74H46",sar,38)+L("M48 -70V-16",sar,27)+L("M52 -48V-16",sar2,18,opacity='.5')+P("M36 0C36 -11 50 -13 60 -10C70 -7 74 -4 74 0Z",SK2)
    return o+G(torso(top,top2),-14,-46)+(G(krama(),-14,-46) if scarf else '')+G(who(k),-8,-196,1,'nod '+d,tilt)
def arm(c,ex,ey,hx,hy,cls='',w=27):
    "shoulder at -10,-122: a sleeve to the elbow, then a forearm and a hand"
    o=L(f"M{n(ex)} {n(ey)}L{n(hx)} {n(hy)}",SK,13)+C(hx+2,hy,8.5,SK)
    return L(f"M-10 -122Q{n((ex-10)/2-6)} {n((ey-122)/2+8)} {n(ex)} {n(ey)}",c,w)+(f'<g class="{cls}">{o}</g>' if cls else o)
def low(w=190,h=46):
    "a low table; 0,0 is the floor under its middle"
    return E(0,2,w*.52,7,'var(--shade)',opacity='.22')+L(f"M{-w/2+16} {-h+8}L{-w/2+8} 0M{w/2-16} {-h+8}L{w/2-8} 0",W3,9)+R(-w/2,-h,w,10,W1,4)+R(-w/2,-h,w,3,'var(--rim)',2,opacity='.6')
def basket(s=1): return G(P("M-36 -34H36L27 0H-27Z",'var(--mat)')+L("M-33 -24H33M-30 -13H30",'var(--mat2)',3)+L("M-20 -34L-15 0M0 -34V0M20 -34L15 0",'var(--mat2)',2)+R(-39,-39,78,8,W1,4),0,0,s)
def radio(s=1): return G(R(-34,-40,68,40,'var(--teal)',7)+R(-34,-40,68,6,'#fff',4,opacity='.2')+C(-13,-18,12,'var(--iron)')+C(-13,-18,8,'var(--teal2)')+R(6,-30,20,8,CR,2)+C(11,-12,4,GO)+C(23,-12,4,GO)+L("M20 -40L38 -66",'var(--iron)',2.6)+C(38,-66,2.6,GO)+L("M-22 -40C-22 -52 12 -52 12 -40",'var(--iron)',3.4),0,0,s)
def phone(w=26,h=46,scr='#8fd0ea',inner=''): return R(-w/2,-h,w,h,'var(--iron)',5)+R(-w/2+2.5,-h+4,w-5,h-9,scr,2)+inner
