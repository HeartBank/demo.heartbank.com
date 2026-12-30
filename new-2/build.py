#!/usr/bin/env python3
"""The second look of B-Stamp, for one person's yes before anything is built: python3 new-2/build.py writes new-2/index.html.
Drawings: art/. Words: the live site's own (thank.heartbank.com src/words.ts) and the sentences accepted on 29 December 2026 (../new/build.py)."""
import ast, json, pathlib, re, sys
ROOT=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT/"art"))
from more import *
old={}                                                              # version one's word lists, read, not copied
for n_ in ast.parse((ROOT.parent/'new/build.py').read_text()).body:
    if isinstance(n_,ast.Assign) and n_.targets[0].id in('LIVE','NEW','CARDS','SAMPLE'): old[n_.targets[0].id]={k.arg:ast.literal_eval(k.value) for k in n_.value.keywords}
live={}                                                             # the live words, straight from the site's own file
for k,v in re.findall(r'^\s+([a-z_0-9A-Z]+): (\[".*"\]),?\s*$',(ROOT.parents[1]/'thank.heartbank.com/src/words.ts').read_text(),re.M):
    try: live[k]=json.loads(v)
    except ValueError: pass
USE='t2h t2p t2m t2q t2o w0b count privacy terms taken m1h step w3h w3f sayit typeit addpics upto yournote yourvoice edit w5h w9h w9for w9from w9un w9f w9h1 w12h w12a w12b w10p w10f g4h g4p tellb tellf w14s w14a w14b link linkf wrote kept waiting sheets settings takeback open m1c cont g3d w_off sh_at sh_p sh_blank sh_used l_note l_voice l_photo l_photos l_hour voice play pause addpics photo_n w13h w12h g13h g13p g13f done again'.split()
W={**old['LIVE'],**{k:live[k] for k in USE},**old['NEW']}
SAMPLE={**old['SAMPLE'],'ta':["Grandpa","តា"],'day':["7 January","ថ្ងៃទី ៧ មករា"],'d1':["21 December","ថ្ងៃទី ២១ ធ្នូ"],'day2':["14 April","ថ្ងៃទី ១៤ មេសា"],'note3':["You taught me to ride a bicycle and never let go too early. This scarf is for your mornings.","តាបានបង្រៀនចៅជិះកង់ ហើយមិនដែលលែងដៃលឿនពេកទេ។ ក្រមានេះសម្រាប់ពេលព្រឹករបស់តា។"]}
PAPER=lambda i:paper(i)
WIN=lambda art,extra='',cls='':f'<div class="win {cls}"><div class="halo"></div><div class="fan"></div><svg viewBox="0 0 600 600">{art}</svg><div class="flap"><svg class="fb" viewBox="0 0 600 600">{back()}</svg><svg class="ff" viewBox="0 0 600 600">@F@</svg></div>{extra}</div>'
BOW=f'<svg class="bow" viewBox="-300 -140 600 360" aria-hidden="true">{bow()}</svg>'
LAB=f'<svg class="lab" viewBox="-20 -20 640 640" aria-hidden="true">{lab()}</svg>'
hero=PAPER('pp')+'<div class="sun"></div>'+leaves()+'<div class="rib"></div>'+WIN(window(room()),f'<svg class="armv" viewBox="0 0 600 600">{arm()}</svg><button class="hit" id="lid"></button>').replace('@F@',lab()).replace('class="win ','id="win" class="win ')+'<div class="fly">'+''.join(f'<i style="left:{x}%;top:{y}%;width:{s}px;animation-delay:-{i*2.3:.1f}s">{flower()}</i>' for i,(x,y,s) in enumerate(((38,10,26),(88,20,38),(93,70,26),(31,52,22),(79,90,30),(74,5,24))))+'</div>'
MARK=f'<span class="wm" aria-hidden="true">Heart<svg viewBox="0 0 24 24"><path fill="currentColor" d="{EM}"/></svg>ank<sup>®</sup></span><span class="sr">HeartBank®</span>'
VOICE=''.join(f'<b style="height:{h*3}px"></b>' for h in (2,4,6,3,7,5,8,4,6,5,3,6,7,4,2,5,8,6,3,5,4,2,4,6,3))
D=dict(W=W,C=old['CARDS'],S=SAMPLE,A={k:card(k) for k in ORDER},P={k:panel(k) for k in('scan','hour','kept','print')},order=ORDER,bow=BOW,lab=LAB,paper=PAPER('pq'),voice=VOICE,photos=[uniq(photo1(),'x1'),uniq(photo2(),'x2')],
 tapwin=WIN(inside(),'<span class="nm a"></span><span class="nm b"></span>').replace('@F@',blank_label()),smallwin=WIN(inside(),'','open').replace('@F@',lab()),blank=f'<svg class="lab" viewBox="-20 -20 640 640" aria-hidden="true">{blank_label()}</svg>',lit=f'<svg class="lab" viewBox="-20 -20 640 640" aria-hidden="true">{inside()}</svg>',emb=f'<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="{EM}"/></svg>')
data=json.dumps(D,ensure_ascii=False).replace('</','<\\/')
page=(ROOT/'page.html').read_text()
for k,v in dict(FONTS=(ROOT/'art/fonts.txt').read_text().strip(),CSS=(ROOT/'style.css').read_text(),MARK=MARK,HERO=hero,BOW=BOW,DATA=data,JS=(ROOT/'page.js').read_text()).items(): page=page.replace('@@'+k+'@@',v)
assert '@@' not in page and '@F@' not in page; (ROOT/'index.html').write_text(page); print(len(page)//1024,'KB')
