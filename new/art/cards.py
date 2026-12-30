"""The twelve things to do together, one small drawing each, in the light of the opened gift. 160 by 116. No faces that are anyone's."""
from roof import *
W,H=160,116
def bg(c,c2,sun=True,fy=88): return R(0,0,W,H,V(c))+(C(80,46,62,'url(#halo)',opacity='.55') if sun else '')+(P(f"M0 {fy}Q80 {fy-9} 160 {fy}V116H0Z",V(c2)) if c2 else '')
def hd(k,x,y,s,flip=False,d=1,tilt=0): return G(young(k) if k not in('gran','pa') else head(k),x,y,s,'nod d%d'%d,tilt,flip)
def bust(k,x,y,s,top,top2,flip=False,d=1): return G(torso(V(top),V(top2))+G(young(k) if k not in('gran','pa') else head(k),4,-150,1,'nod d%d'%d,3),x,y,s,'',0,flip)
def glass(x,y,c,s=1): return G(P("M-13 -38H13L9 0H-9Z",V('paper'),opacity='.75')+P("M-11.6 -28H11.6L8.6 -2H-8.6Z",V(c))+R(-7,-27,8,8,V('paper'),2,opacity='.75',transform='rotate(12 -3 -23)')+R(0,-20,7,7,V('paper'),2,opacity='.55')+L("M3 -30L10 -52",V('rose'),3)+L("M-13 -38H13",V('paper'),2.4),x,y,s)
def bowl(x,y,c,fill,s=1,st=2): return G('<g class="steam d%d">'%st+L("M-5 -24q-4 -6 0 -11M6 -24q-4 -6 0 -11",V('steam'),2.2)+'</g>'+E(0,-15,18,5,V(fill))+P("M-19 -16C-18 -4 -10 0 0 0S18 -4 19 -16Z",V(c))+L("M-19 -16H19",V('rim'),2.4),x,y,s)
def tree(x,y,s,c='lf1',k=2): return G(L("M0 0V-34M0 -18L10 -30",V('w2'),5)+f'<g class="lean d{k}">'+C(0,-48,20,V(c))+C(-13,-38,13,V(c))+C(14,-38,14,V(c))+C(-5,-54,8,V('lf3'),opacity='.6')+'</g>',x,y,s)
def c_open():
    g=R(-36,-40,72,40,V('pp1'),3)+G(paper(66,44,1),-34,-42)+R(-7,-40,14,40,V('rb1'))+R(-7,-40,5,40,V('rb2'))
    return bg('t1','t1b')+rays(80,62,64,60,16)+motes(4,9,50,112,14,58)+G('<g class="bob d2">'+emblem(0,0,1.5,V('vi'))+'</g>',80,34)+E(80,102,46,5,V('shade'),opacity='.25')+G(g,80,101)+G('<g class="lid">'+R(-40,-11,80,12,V('pp3'),3)+R(-8,-11,16,12,V('rb1'))+G(bow(.3),0,-11)+'</g>',46,54,.62,'',-24)
def c_meal():
    return bg('t2','t2b')+bust('gran',30,86,.33,'gtop','gtop2')+bust('boy',130,86,.33,'teal','teal2',True,4)+E(80,86,68,21,V('w3'),opacity='.3')+E(80,82,66,20,V('mat2'))+E(80,82,57,16,V('mat'),opacity='.4')+bowl(46,86,'teal','cream',.95,1)+bowl(114,86,'pp1','cream',.95,5)+G(E(0,0,25,8.5,V('cream'))+E(0,-1,19,5.6,V('t2b'))+P("M-15 -3C-7 -10 6 -10 12 -3L19 -8V3L12 -1C6 4 -7 4 -15 -3Z",'#e8763a')+C(-9,-4,1.2,V('iron')),80,76)+G(E(0,0,15,5,V('cream'))+C(-5,-3,4.6,V('lf1'))+C(3,-4,5,V('lf3'))+C(7,-1,3.6,V('rose')),82,94)
def c_coffee(): return bg('t3','t3b')+E(80,94,54,7,V('shade'),opacity='.2')+R(20,84,120,8,V('w1'),4)+R(72,92,16,24,V('w2'))+glass(58,84,'coffee',1.18)+glass(102,84,'teacol',1.18)+G(P("M-26 0H26L20 5H-20Z",V('cream'))+''.join(E(x,-3,8,4.6,V('gold'),transform=f'rotate({r} {x} -3)') for x,r in ((-10,-12),(4,8),(13,-6))),80,80,.62)
def c_walk():
    return bg('sk1',None)+C(118,34,13,V('disc2'))+P("M0 76C30 56 54 66 84 58S140 56 160 66V116H0Z",V('lf3'))+P("M0 90C40 76 90 84 160 78V116H0Z",V('lf1'))+P("M58 116C66 98 96 96 88 82C84 76 92 72 100 70C98 76 108 80 108 88C108 100 100 106 104 116Z",V('path'))+tree(24,92,1,'lf2',3)+tree(140,86,.8,'lf2',6)+G(guest_plain('blouse','blouse2','sar','sar2','woman'),70,108,.235)+G(guest_plain('gtop','gtop2','gsar','gsar2','gran'),92,108,.235)
def guest_plain(t1,t2,s1,s2,k):
    o=E(4,2,56,7,V('shade'),opacity='.3')+'<g class="ped2">'+L("M8 -60L26 -10",SK2,14)+P("M18 0C18 -10 34 -12 48 -4V4H18Z",V('iron'))+'</g>'+L("M-10 -60L-22 -10",SK,14)+P("M-32 0C-32 -10 -16 -12 0 -4V4H-32Z",V('iron'))
    o+=P("M-40 -128C-44 -96 -44 -62 -42 -36H40C44 -60 38 -98 32 -128Z",V(s1))+P("M4 -128C12 -96 14 -62 10 -36H40C44 -60 38 -98 32 -128Z",V(s2),opacity='.55')+G(torso(V(t1),V(t2)),0,-88)+G(head(k) if k in('gran','pa') else young(k),4,-238,1,'nod d2',2)
    return o+L("M-6 -210Q4 -170 22 -146",V(t2),26)+L("M-6 -210Q4 -170 22 -146",V(t1),21)+L("M22 -146L36 -122",SK,13)
def c_cook():
    veg=C(-15,-4,6,V('lf1'))+C(-4,-7,6.4,V('rose'))+C(8,-6,6,V('gold'))+C(17,-3,5,V('lf3'))
    return bg('t4','t4b')+R(0,90,W,26,V('w1'))+R(0,90,W,4,V('rim'),opacity='.6')+'<g class="steam d3">'+L("M66 34q-7 -9 0 -16M82 30q-7 -9 0 -16M98 34q-7 -9 0 -16",V('steam'),3.4)+'</g>'+G(veg,82,58,1.5)+P("M46 58H118C116 76 104 84 82 84S48 76 46 58Z",V('iron'))+P("M46 58H118",'none')+L("M46 58H118",V('par1'),3)+L("M118 62L146 54",V('w2'),7)+R(64,84,36,7,V('rose'),3)+L("M60 52L38 22",V('w2'),5)+E(62,55,8,4.6,V('w1'),transform='rotate(40 62 55)')+G(R(-22,-6,44,6,V('mat2'),2)+P("M-14 -6C-12 -14 4 -14 6 -6Z",V('lf1'))+C(13,-10,4.6,V('rose')),24,96)
def c_call():
    def win(x,c,k,flip,t1,t2,i): return f'<clipPath id="cw{i}"><rect x="{x}" y="22" width="52" height="76" rx="10"/></clipPath>'+G(R(-4,-4,60,84,V('iron'),14)+R(0,0,52,76,V(c),10),x,22)+f'<g clip-path="url(#cw{i})">'+bust(k,x+26+(3 if flip else -3),108,.345,t1,t2,flip,i)+'</g>'
    return bg('t5','t5b')+win(14,'ph2','boy',False,'teal','teal2',1)+win(94,'ph1','gran',True,'gtop','gtop2',4)+L(''.join(f"M{72+i*4.1:.1f} {60-h/2}v{h}" for i,h in enumerate((8,18,28,18,8))),V('vi'),2.8)
def c_photos():
    pg=lambda f:G(P("M0 4C16 -4 42 -4 60 2V64C42 58 16 58 0 66Z",V('paper'))+R(9,8,20,18,V('ph1'),1)+R(34,7,19,24,V('ph2'),1)+R(9,32,20,22,V('fl2'),1)+R(34,36,19,16,V('blouse2'),1)+C(19,16,4,SK)+C(43,18,4.6,SK2)+C(43,44,3.6,SK)+P("M10 54C10 44 28 44 28 54Z",V('teal'))+C(19,41,4,SK2),0,0,1,'',0,f)
    return bg('t6','t6b')+E(80,96,70,7,V('shade'),opacity='.22')+P("M16 28H144V96H16Z",V('vi2'))+G(pg(True)+pg(False),80,28)+L("M80 32V94",V('shade'),1.6,opacity='.3')+G('<g class="bob d4">'+photo(40,42,1)+'</g>',128,26,.8,'',14)
def c_game():
    o=bg('t7','t7b')+P("M40 46H120L148 98H12Z",V('w3'))+P("M40 42H120L148 94H12Z",V('w1'))
    f=lambda u,v:(40+80*u+(v*(2*u-1)*28),42+52*v)
    for i in range(6):
        for j in range(4):
            if (i+j)%2==0: a=[f(i/6,j/4),f((i+1)/6,j/4),f((i+1)/6,(j+1)/4),f(i/6,(j+1)/4)]; o+=P('M'+'L'.join(f"{n(x)} {n(y)}" for x,y in a)+'Z',V('mat2'))
    pc=lambda x,y,s,c,t:G(E(0,0,11,4,V('shade'),opacity='.3')+P("M-10 -1C-9 -8 -5 -10 -4 -20H4C5 -10 9 -8 10 -1Z",V(c))+(C(0,-24,6.4,V(c)) if t==0 else P("M-7 -20H7L4 -32L0 -26L-4 -32Z",V(c)) if t==1 else P("M-7 -19C-8 -30 0 -36 8 -29L3 -24L6 -19Z",V(c)))+L("M-3 -17v10",'#fff',1.6,opacity='.4'),x,y,s)
    for u,v,c,t in ((.25,.16,'iron',1),(.58,.16,'iron',0),(.75,.42,'iron',2),(.42,.62,'cream',0),(.25,.88,'cream',2),(.58,.88,'cream',1)): x,y=f(u,v); o+=pc(x,y,.8+v*.35,c,t)
    return o
def c_music():
    g=E(0,20,27,24,V('w1'))+E(0,-12,20,18,V('w1'))+E(0,20,27,24,'none',stroke=V('w3'),stroke_width=2)+C(0,8,8.6,V('w3'))+R(-12,26,24,5,V('w3'),2)+R(-4,-74,8,66,V('w3'),2)+R(-8,-90,16,18,V('w2'),3)+L("M-2 -86V28M2 -86V28",V('cream'),1.1)
    note=lambda x,y,s,c,d:G('<g class="bob d%d">'%d+L("M5 0V-24L22 -29V-5",V(c),3.4)+E(0,1,6,4.6,V(c))+E(17,-4,6,4.6,V(c))+'</g>',x,y,s)
    return bg('t8','t8b')+E(64,104,40,5,V('shade'),opacity='.22')+G(g,66,62,.98,'',24)+note(112,48,1,'vi',2)+note(130,82,.8,'rose',5)+note(22,46,.7,'teal',8)
def c_film():
    hd2=lambda x,s,c,h:G(P("M-32 40C-32 8 -20 0 0 0S32 8 32 40Z",V(c))+C(0,-14,17,V(h))+C(-15,-18,6 if s>1 else 0.01,V(h)),x,96,s)
    return R(0,0,W,H,V('n1'))+R(20,12,120,66,V('disc2'),6)+R(24,16,112,58,'url(#sky)',4)+C(102,40,11,V('disc2'))+P("M24 60C46 44 60 56 82 50S118 48 136 56V74H24Z",V('vi'))+P("M24 68C56 58 90 68 136 62V74H24Z",V('vi2'))+P("M20 78L4 116H156L140 78Z",V('flame'),opacity='.16')+hd2(56,.9,'rose','iron')+hd2(104,.96,'teal','iron')+G(P("M-13 -20H13L9 8H-9Z",V('cream'))+L("M-6 -19L-4 7M6 -19L4 7",V('rose'),4)+''.join(C(x,y,5,V('gold')) for x,y in ((-9,-23),(0,-27),(9,-23),(3,-21))),80,104)
def c_pagoda():
    def gable(w,y,h):      # a steep roof seen from the front, its edges curling up at the feet and a horn at the top
        o=P(f"M0 {y-h}C{w*.16:.0f} {y-h*.5:.0f} {w*.5:.0f} {y-h*.12:.0f} {w} {y}L{w+7} {y-9}L{w-1} {y+6}H{-w+1}L{-w-7} {y-9}L{-w} {y}C{-w*.5:.0f} {y-h*.12:.0f} {-w*.16:.0f} {y-h*.5:.0f} 0 {y-h}Z",V('gold'))
        return o+P(f"M0 {y-h*.72:.0f}C{w*.12:.0f} {y-h*.4:.0f} {w*.34:.0f} {y-h*.12:.0f} {w*.62:.0f} {y}H{-w*.62:.0f}C{-w*.34:.0f} {y-h*.12:.0f} {-w*.12:.0f} {y-h*.4:.0f} 0 {y-h*.72:.0f}Z",V('rose'))+L(f"M0 {y-h}q-1 -9 5 -15",V('gold'),3.4)
    p=R(-44,-26,88,26,V('par3'))+R(-30,-34,60,34,V('paper'))+''.join(R(x-2.6,-32,5.2,32,V('rb1')) for x in(-41,-28,-14,14,28,41))+P("M-8 0V-20L0 -30L8 -20V0Z",V('vi'))+gable(56,-26,34)+gable(40,-36,44)+gable(25,-52,46)+C(0,-66,4,V('rb2'))+R(-52,0,104,5,V('par3'))+R(-58,5,116,5,V('par1'))+R(-12,0,24,10,V('par2'))
    lot=lambda x,y,s,d:G('<g class="lean d%d">'%d+P("M0 0C-12 -3 -15 -11 -14 -15C-8 -14 -4 -9 0 0ZM0 0C12 -3 15 -11 14 -15C8 -14 4 -9 0 0Z",V('fl'))+P("M0 0C-8 -7 -6 -17 0 -22C6 -17 8 -7 0 0Z",V('blouse'))+'</g>'+E(0,2,17,3.6,V('lf1')),x,y,s)
    return bg('sk1',None)+C(34,30,11,V('disc2'))+P("M0 84Q80 72 160 84V116H0Z",V('lf3'))+tree(16,90,.8,'lf2',1)+tree(146,90,.86,'lf2',5)+G(p,80,86,.7)+P("M0 97Q80 90 160 97V116H0Z",V('water'))+lot(36,108,.8,1)+lot(80,111,.95,4)+lot(124,107,.8,7)
def c_help():
    b=P("M-38 -24H38L30 14H-30Z",V('mat'))+L("M-36 -13H36M-33 -1H33",V('mat2'),3)+C(-20,-30,10,V('lf1'))+C(-3,-33,11,V('gold'))+C(15,-30,10,V('rose'))+C(28,-28,7,V('lf3'))+R(-42,-27,84,7,V('w1'),3)
    return bg('t9','t9b')+E(80,108,66,5,V('shade'),opacity='.2')+bust('woman',34,112,.46,'blouse','blouse2')+bust('boy',128,112,.46,'teal','teal2',True,5)+G(b,81,86,.8)+L("M32 66Q36 82 54 80",V('blouse'),10)+C(54,80,4.6,SK)+L("M130 66Q126 82 108 80",V('teal'),10)+C(108,80,4.6,SK)
ORDER=('open','meal','coffee','walk','cook','call','photos','game','music','film','pagoda','help')
def card(k):
    b=f'<svg class="scene cardart" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">{defs(80,60,60)}{globals()["c_"+k]()}</svg>'
    ids=[i for i in re.findall(r' id="([^"]+)"',b)]
    for i in ids:
        if f'url(#{i})' not in b: b=re.sub(r'<(linearGradient|radialGradient) id="%s".*?</\1>'%i,'',b)
        else: b=b.replace(f' id="{i}"',f' id="{k}-{i}"').replace(f'url(#{i})',f'url(#{k}-{i})')
    return b.replace('var(--','var(--s-')
CL=dict(t1='#efe0ff',t1b='#dcc3f7',t2='#ffe2b8',t2b='#f7c98d',t3='#d9efe6',t3b='#b6dccd',t4='#ffd9c7',t4b='#f7bfa6',t5='#e2dcff',t5b='#ccc1f7',t6='#ffe9c4',t6b='#f5d198',t7='#d6ebf5',t7b='#b3d6e8',t8='#ffdbe6',t8b='#f7bfd0',t9='#e4f0cf',t9b='#c8dfa3',sk1='#ffe0c2',n1='#3a1a5c',disc2='#fff8e2',path='#f7dcae',coffee='#8a5230',water='#a9d8e6')
CD=dict(t1='#3c2160',t1b='#53307f',t2='#5b3524',t2b='#7d4c2c',t3='#1f4a49',t3b='#2c625c',t4='#5a2a33',t4b='#7a3b3c',t5='#322a66',t5b='#453a86',t6='#573d22',t6b='#76552e',t7='#1f3f5c',t7b='#2d5677',t8='#56243f',t8b='#743556',t9='#35492c',t9b='#4a633a',sk1='#5a2c5e',n1='#1a0a2e',disc2='#fff0cf',path='#b98a62',coffee='#8a5230',water='#3f6f92')
