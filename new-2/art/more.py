"""Small pieces the screens share: the light inside an opened label, two photographs, the falling petals, a leaf shadow."""
from scenes import *
def inside(): # what a real gift's label opens to: light and flowers, never a drawn stand-in for a real giver
    d='<defs>'+rad('nl',(0,'#fffdf0'),(.45,'#ffe9a8'),(1,'#ffb95e'),cx=330,cy=330,r=330,u=US)+'</defs>'
    return d+em(300,300,29.3,'var(--cut)')+em(300,300,28.2,'#ffe7ae')+'<clipPath id="nc"><path transform="translate(300 300) scale(28) translate(-12.72 -11.28)" d="'+EM+'"/></clipPath><g clip-path="url(#nc)">'+R(0,0,600,600,'url(#nl)')+''.join(rum(x,y,s,r,'#ffd27a','#fff0c0','#f0a63a') for x,y,s,r in ((110,150,1.9,10),(250,84,1.5,60),(96,440,2,40),(210,540,1.7,0),(420,540,2.1,24),(540,420,1.8,50),(470,270,1.4,12)))+'</g>'
def blank_label(): # the front the receiver taps: the live label, its middle left clear for the name
    return em(300,300,28,'#fff',0,stroke='#fff',stroke_width=1.5)+em(300,300,28,'#632b94')+em(300,300,24.6,'#fff')
def photo1(): return svg(bg('#9fd8e0','#5fb0c4')+G(person('bun','#1f7f78','#155f5b'),76,92,.66)+G(person('boy','#ffc044','#d98a22','b'),146,112,.5),200,190,'art')
def photo2(): return svg('<defs>'+lin('f2',(0,'#ffcf8a'),(1,'#ff8f6b'))+'</defs>'+R(0,0,200,190,'url(#f2)')+C(140,66,24,'#fff3c4')+P("M0 120C50 96 110 116 200 98V190H0Z",'#2f7a55')+P("M0 146Q100 128 200 142V190H0Z",'#1d5a44')+G(palm(0,0,84,.56,'#1d5a44'),30,132)+G(behind('boy','#e2577d','#b8385f','b'),98,120,.36),200,190,'art')
def flower(): return svg(rum(0,6,1,0,'#ffd27a','#fff0c0','#f0a63a'),60,60,'pt','xMidYMid meet').replace('viewBox="0 0 60 60"','viewBox="-30 -30 60 60"')
leaf=lambda x,y,s,r:f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><g class="lv">'+L("M0 0Q20 120 0 300",'#1d063a',7)+''.join(P(f"M{2+t*.05:.0f} {t}C{sx*60} {t-10} {sx*130} {t+40} {sx*170} {t+100}C{sx*110} {t+80} {sx*40} {t+50} 2 {t+26}Z",'#1d063a') for t in range(20,280,34) for sx in(1,-1))+'</g></g>'
def leaves(): return f'<svg class="leafs" viewBox="0 0 1200 760" preserveAspectRatio="xMaxYMin slice" aria-hidden="true">{leaf(1120,-90,1.25,24)}{leaf(860,-150,1.1,-6)}{leaf(1290,120,1.2,62)}{leaf(300,-190,1,-20)}</svg>'
