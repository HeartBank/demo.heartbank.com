#!/usr/bin/env python3
"""The new look of B-Stamp, for one person's yes before anything is built: python3 new/build.py writes new/index.html. Drawings: art/. Words: the live site's own, plus the ones marked NEW."""
import json, pathlib, sys
ROOT=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(ROOT/"art"))
from cards import *; import roof
LIVE=dict(
 t1h=["A gift label that opens.","ស្លាកអំណោយដែលអាចបើកបាន។"], t1p=["Put a B-Stamp™ on a gift. When it’s scanned, it opens to the note you wrote.","បិទ B-Stamp™ លើអំណោយ។ ពេលស្កេន វាបើកទៅសំណេររបស់អ្នក។"], print=["Print them free","បោះពុម្ពឥតគិតថ្លៃ"],
 t1f=["Have one already? Scan it with your phone’s camera.","មានមួយហើយមែនទេ? ស្កេនវាដោយកាមេរ៉ាទូរសព្ទ។"], t2h=["One hour","មួយម៉ោង"], t2p=["If a giver adds time to a B-Stamp™, it’s always one hour together. It’s the same for everyone.","ប្រសិនបើអ្នកឲ្យបន្ថែមពេលវេលាលើ B-Stamp™ វាតែងតែជាមួយម៉ោងជាមួយគ្នា។ ដូចគ្នាសម្រាប់មនុស្សគ្រប់គ្នា។"],
 m1h=["My B-Stamps™","B-Stamp™ របស់ខ្ញុំ"], draft=["","ភាសាខ្មែរព្រាង"], disc1=["HeartBank® is a data bank of gratitude.","HeartBank® ជាឃ្លាំងទិន្នន័យនៃការដឹងគុណ។"], disc_t=["It is not a chartered bank or a financial institution. No money moves on this site.","វាមិនមែនជាធនាគារមានអាជ្ញាប័ណ្ណ ឬស្ថាប័នហិរញ្ញវត្ថុទេ។ គ្មានប្រាក់ផ្លាស់ទីនៅលើគេហទំព័រនេះទេ។"],
 founder=["Thon Ly is the Founder","Thon Ly ជាស្ថាបនិក"], ceo=["Miss Aquarius℠ is the CEO","Miss Aquarius℠ ជាប្រធានប្រតិបត្តិ"], pause=["Pause","ផ្អាក"], play=["Play","ចាក់"], light=["Light","ភ្លឺ"], dark=["Dark","ងងឹត"],
 from_=["From","ពី"], for_=["For","ជូន"], tap=["Tap to open more","ចុចដើម្បីបើកបន្ត"], thankyou=["This gift is a thank-you.","អំណោយនេះជាការអរគុណ។"], thankb=["Thank","អរគុណ"], keep=["Keep this","រក្សាទុក"], next=["Next","បន្ត"], back=["Back","ថយក្រោយ"], share=["Share","ចែករំលែក"],
 g1h=["This B-Stamp™ is blank.","B-Stamp™ នេះនៅទទេ។"], g1p=["Write on it, then put it on your gift. Whoever gets the gift scans it to open what you wrote.","សរសេរលើវា រួចបិទវាលើអំណោយរបស់អ្នក។ អ្នកទទួលអំណោយស្កេនវា ដើម្បីបើកអ្វីដែលអ្នកបានសរសេរ។"], g1b=["Write on it","សរសេរលើវា"], g1f=["No account needed. One stamp is for one gift.","មិនចាំបាច់មានគណនីទេ។ មួយសម្រាប់អំណោយមួយ។"],
 step2=["Step 2 of 4","ជំហានទី ២ នៃ ៤"], w10h=["Give an hour together, too?","ចង់ជូនមួយម៉ោងជាមួយគ្នាដែរទេ?"], w10y=["Yes, add an hour","បាទ/ចាស បន្ថែមមួយម៉ោង"], w10n=["No, leave it off","ទេ មិនបន្ថែមទេ"], w11s=["The stamp will say","ស្លាកនឹងសរសេរថា"],
 hourm=["{n} is also giving you an hour together. It’s yours to spend however you’d like, within a month of opening this.","{n} ក៏ជូនអ្នកមួយម៉ោងជាមួយគ្នាដែរ តាមរបៀបដែលអ្នកចង់ ក្នុងរយៈពេលមួយខែក្រោយពេលបើកអំណោយនេះ។"],
 w13h=["Ready to give?","រួចរាល់សម្រាប់ជូនហើយឬនៅ?"], finish=["Finish","បញ្ចប់"], w13f=["Until you finish, this stamp won’t open. After you finish, you can’t change it.","ដរាបណាអ្នកមិនទាន់បញ្ចប់ ស្លាកនេះនឹងមិនបើកទេ។ ក្រោយបញ្ចប់ អ្នកមិនអាចកែវាបានទេ។"], w14h=["It’s ready to give.","វារួចរាល់សម្រាប់ជូនហើយ។"], w14p=["Put the stamp on your gift.","បិទស្លាកលើអំណោយរបស់អ្នក។"])
NEW=dict(
 pickh=["What could you do together?","តើអាចធ្វើអ្វីជាមួយគ្នា?"], pickp=["Choose one or more. They decide the rest.","ជ្រើសរើសមួយ ឬច្រើន។ គេសម្រេចអ្វីៗផ្សេងទៀត។"], phone=["Works by phone","ធ្វើតាមទូរសព្ទបាន"], suggest=["Suggest an activity","ណែនាំសកម្មភាពមួយ"],
 hourc=["{n} is also giving you an hour together.","{n} ក៏ជូនអ្នកមួយម៉ោងជាមួយគ្នាដែរ។"], one=["Where and when is up to you, within a month of opening this.","កន្លែងណា និងពេលណា អ្នកជាអ្នកសម្រេច ក្នុងរយៈពេលមួយខែក្រោយពេលបើកអំណោយនេះ។"], many=["Pick one. Where and when is up to you, within a month of opening this.","ជ្រើសរើសមួយ។ កន្លែងណា និងពេលណា អ្នកជាអ្នកសម្រេច ក្នុងរយៈពេលមួយខែក្រោយពេលបើកអំណោយនេះ។"],
 letb=["Let it be linked","អនុញ្ញាតឲ្យភ្ជាប់"], letp=["If they give a B-Stamp™ of their own, they can link it to this one. Whoever opens theirs can see your name and your note, and nothing else.","បើគេជូន B-Stamp™ របស់គេផ្ទាល់ គេអាចភ្ជាប់វាទៅមួយនេះ។ អ្នកដែលបើករបស់គេអាចឃើញឈ្មោះ និងសំណេររបស់អ្នក ហើយគ្មានអ្វីផ្សេងទៀតទេ។"], letq=["Can this gift be linked?","តើអាចភ្ជាប់អំណោយនេះបានទេ?"], leton=["It can be linked.","អាចភ្ជាប់បាន។"], letoff=["Turn off","បិទ"],
 linkb=["Link it to the gift from {n}","ភ្ជាប់វាទៅអំណោយពី{n}"], linkp=["Whoever opens yours can see {n}’s name and note too.","អ្នកដែលបើករបស់អ្នក អាចឃើញឈ្មោះ និងសំណេររបស់{n}ដែរ។"],
 beforeb=["The gift before this one","អំណោយមុនមួយនេះ"], beforep=["{n} linked this gift to one they were given.","{n} បានភ្ជាប់អំណោយនេះទៅអំណោយមួយដែលគេបានទទួល។"])
CARDS=dict(open=["You choose","អ្នកជ្រើសរើស",1],meal=["Share a meal","ញ៉ាំបាយជាមួយគ្នា",0],coffee=["Coffee or tea","ផឹកកាហ្វេ ឬតែ",1],walk=["Take a walk","ដើរលេងជាមួយគ្នា",0],cook=["Cook together","ធ្វើម្ហូបជាមួយគ្នា",1],call=["A long call","និយាយទូរសព្ទឱ្យបានយូរ",1],photos=["Look through old photos","មើលរូបថតចាស់ៗ",1],game=["Play a game","លេងហ្គេម",1],music=["Sing or play music","ច្រៀង ឬលេងភ្លេង",1],film=["Watch a film","មើលកុន",1],pagoda=["Visit the pagoda","ទៅវត្ត",0],help=["Help someone together","ជួយអ្នកដទៃជាមួយគ្នា",0])
SAMPLE=dict(mom=["Mom","ម៉ាក់"],dara=["Dara","ដារ៉ា"],lina=["Lina","លីណា"],note=["You make me proud, every single day. Eat something before you open the rest!","កូនធ្វើឲ្យម៉ាក់មានមោទនភាពរាល់ថ្ងៃ។ ញ៉ាំអ្វីមួយសិន មុនបើករបស់ផ្សេងទៀត!"],note2=["You carried my boxes up four floors. This cake is the least I can do.","អ្នកបានលើកប្រអប់របស់ខ្ញុំឡើងបួនជាន់។ នំនេះតិចតួចណាស់បើប្រៀបធៀប។"])
D1=f'<svg viewBox="0 0 200 780" preserveAspectRatio="xMaxYMid slice" aria-hidden="true">{R(0,0,200,780,V("pp1"))}{paper(172,780)}{R(172,0,28,780,V("rb1"))}{R(172,0,8,780,V("rb2"))}{R(0,250,200,30,V("rb1"))}{R(0,274,200,6,V("rb2"))}</svg>'.replace('var(--','var(--s-')
BOW=f'<svg class="bow" viewBox="-120 -66 240 136" aria-hidden="true">{bow(1)}</svg>'.replace('var(--','var(--s-')
STAMP=f'<svg viewBox="0 0 150 150" aria-hidden="true">{roof.S}</svg>'
VOICE='<span class="vp"><i></i>'+''.join(f'<b class="h{h}"></b>' for h in (2,4,6,3,7,5,8,4,6,5,3,6,7,4,2,5,8,6,3,5,4,2))+'</span>'
A={k:card(k) for k in ORDER}
MARK=f'<span class="wm" aria-hidden="true">Heart<svg viewBox="0 0 24 24"><path fill="currentColor" d="{EM}"/></svg>ank<sup>®</sup></span><span class="sr">HeartBank®</span>'
def vv(l,c): return vars_({**l,**c})
data=json.dumps(dict(W={**LIVE,**NEW},C=CARDS,S=SAMPLE,A=A,order=ORDER,door=D1,bow=BOW,stamp=STAMP,voice=VOICE),ensure_ascii=False).replace('</','<\\/')
css=(ROOT/'style.css').read_text().replace('/*LIGHT*/',vv(LIGHT,CL)).replace('/*DARK*/',vv(DARK,CD))+CSS
page=(ROOT/'page.html').read_text()
for k,v in dict(FONTS=(ROOT/'art/fonts.txt').read_text().strip(),CSS=css,MARK=MARK,WIDE=wide(),TALL=tall(),DATA=data,JS=(ROOT/'page.js').read_text()).items(): page=page.replace('@@'+k+'@@',v)
assert '@@' not in page; (ROOT/'index.html').write_text(page); print(len(page)//1024,'KB')
