const D=JSON.parse(document.getElementById('d').textContent),root=document.documentElement,$=s=>document.querySelector(s);
let L=0,stage=0,hour=true,picks=['coffee','walk'],allow=false,link=false,hop=0,tab='kept',when='scan';
const f=(s,o)=>typeof o==='object'?Object.entries(o).reduce((a,[k,v])=>a.replaceAll(`{${k}}`,v),s):s.replaceAll('{n}',o??''),t=(k,n)=>f(D.W[k][L]||D.W[k][0],n),s=k=>D.S[k][L],c=k=>D.C[k][L],num=n=>L?String(n).replace(/\d/g,d=>'០១២៣៤៥៦៧៨៩'[d]):n;
const names=(a,b)=>`<dl class="who">${a?`<div><dt>${t('from_')}</dt><dd>${a}</dd></div>`:''}${b?`<div><dt>${t('for_')}</dt><dd>${b}</dd></div>`:''}</dl>`;
const card=k=>`<figure class="act">${D.A[k]}<figcaption>${c(k)}</figcaption></figure>`;
function hourBox(n,ps){ // the hour as the stamp says it. Only "You choose", or nothing: today's sentence, word for word
  if(!ps.length||(ps.length===1&&ps[0]==='open')) return `<div class="hr"><p>${t('hourm',n)}</p></div>`;
  return `<div class="hr"><p>${t('hourc',n)}</p><div class="ac n${Math.min(ps.length,3)}">${ps.map(card).join('')}</div><p class="sm">${t(ps.length===1?'one':'many')}</p></div>`;
}
const voice=n=>`<div class="vo"><button class="pl" aria-label="${t('play')}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5l11 7-11 7z" fill="currentColor"/></svg></button><span class="wv" aria-hidden="true">${D.voice}</span><span class="tm">${num('0:42')}</span><span class="vn">${t('voice',n)}</span></div>`;
const photos=()=>`<div class="phs">${D.photos.map((p,i)=>`<figure role="img" aria-label="${t('photo_n',num(i+1))}">${p}</figure>`).join('')}</div>`;
const top_=(x='',k='')=>`<div class="tp ${k}">${D.paper}<span class="mk">${$('.home').innerHTML}</span>${x}</div>`;
const step=n=>`<span class="rb r${n}"></span>`;
const frame=(k,head,body,end='')=>`${top_(head,k)}<div class="sh">${body}${end?`<div class="end">${end}</div>`:''}</div>`;
const gift=(from,to,body,end)=>frame('gt',D.smallwin,names(from,to)+body,end);
const b=(k,cls='',x='',n)=>`<button class="btn ${cls}" ${x}>${t(k,n)}</button>`;
const pick=(on,l,x,box='')=>`<button class="ch ${box} ${on?'on':''}" aria-pressed="${!!on}" ${x}><i>${D.emb}</i><span>${l}</span></button>`;
const note=x=>`<p class="note">${x}</p>`,row=(l,sm,btns)=>`<div class="row"><span class="sw">${D.paper}${D.lab}</span><span class="rt"><b>${l}</b><small>${sm}</small></span>${btns}</div>`,sb=(k,x='')=>`<button class="sbtn" ${x}>${t(k)}</button>`;
const lbl=(k,sm,nm,id='')=>`<span class="lbl ${k}">${D[k.split(" ")[0]]}<span class="ln"><small>${sm}</small><b ${id?`id="${id}"`:''}>${nm}</b></span></span>`,strip=x=>`<div class="pvw" aria-hidden="true">${D.paper}<span class="rib"></span>${x}</div>`; // the label as they will see it, while it is being written
const list=(...k)=>k.map(x=>x==='l_photos'?t(x,num(2)):t(x)).join(' · ');
const chain=[()=>['lina','ta','note3'],()=>['dara',0,'note2'],()=>['mom',0,'note']];
const TABS={
  wrote:()=>row(`${t('for_')} ${s('lina')}`,list('l_note','l_photo'),sb('takeback'))+row(`${t('for_')} ${s('ta')}`,t('m1c'),sb('cont')),
  kept:()=>row(`${t('from_')} ${s('mom')}`,list('l_note','l_voice','l_photos','l_hour'),sb('open'))+row(`${t('from_')} ${s('ta')}`,list('l_voice'),sb('open'))+row(`${t('from_')} ${s('lina')}`,list('l_note','l_photo'),sb('open')),
  waiting:()=>row(`${t('from_')} ${s('mom')}`,t('g3d',{d:s('day2')}),sb('w_off')),
  sheets:()=>`<p class="sm">${t('sh_p')}</p><h3 class="h20">${t('sh_at',{d:s('d1')})}</h3><ol class="slots">${Array.from({length:12},(_,i)=>`<li class="${i<5?'used':''}">${D.emb}<small>${t(i<5?'sh_used':'sh_blank')}</small></li>`).join('')}</ol>`};
const CH=[
 ['Opening a gift','One tap at a time: who it’s from, who it’s for, then the note in the light.',[
  ['Tap the label','Three taps, in today’s order.',()=>stage<3?`<button class="op" data-do="open">${D.paper}<span class="rib"></span>${D.tapwin}<span class="note big"></span>${D.bow}<span class="tph">${t('tap')}</span></button>`:gift(s('mom'),s('dara'),note(s('note'))+voice(s('mom'))+photos()+(hour?hourBox(s('mom'),picks):'')+`<p class="ty">${t('thankyou')}</p>`,b('keep')+b('thankb','gh')+`<button class="txt" data-do="again">↺ Open it again</button>`)],
  ['The whole gift','The note, the voice, the photos and the hour. The cards are the ones chosen below.',()=>gift(s('mom'),s('dara'),note(s('note'))+voice(s('mom'))+photos()+(hour?hourBox(s('mom'),picks):'')+`<p class="ty">${t('thankyou')}</p>`,b('keep')+b('thankb','gh'))],
  ['A gift waiting for its day','The label stays shut until the day the giver chose.',()=>`<div class="wt">${top_()}<div class="wl">${D.lab}</div><div class="wtx"><h3>${t('g4h',{d:s('day')})}</h3><p>${t('g4p')}</p><div class="end">${b('tellb','go')}<p class="sm">${t('tellf')}</p></div></div></div>`]]],
 ['Writing one','The ribbon grows with each step and ties itself at the end. Tap the activity cards: every other screen follows.',[
  ['A blank stamp','What a scan shows before anyone has written on it.',()=>`<div class="wt">${top_()}<div class="wl">${D.lab}</div><div class="wtx"><h3>${t('g1h')}</h3><p>${t('g1p')}</p><div class="end">${b('g1b','go')}<p class="sm">${t('g1f')}</p></div></div></div>`],
  ['The note','Say it, type it, or add photos.',()=>frame('',step(1),`<p class="st">${t('step',num(1))}</p><h3>${t('w3h')}</h3><button class="mic"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3" fill="currentColor"/><path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg><b>${t('sayit')}</b><small>${t('upto')}</small></button><div class="two"><button class="btn gh">${t('typeit')}</button><button class="btn gh">${t('addpics')}</button></div>`,`<p class="sm">${t('w3f')}</p>`+b('next'))],
  ['The hour, with cards','One card or several.',()=>frame('',step(2),`<p class="st">${t('step',num(2))}</p><h3>${t('w10h')}</h3><div class="stk">${pick(hour,t('w10y'),'data-do="yes"')}${pick(!hour,t('w10n'),'data-do="no"')}</div>${hour?`<h4>${t('pickh')}</h4><p class="sm">${t('pickp')}</p><div class="grid">${D.order.map(k=>`<button class="cd ${picks.includes(k)?'on':''}" data-pick="${k}" aria-pressed="${picks.includes(k)}">${D.A[k]}<span class="nm2">${c(k)}</span>${D.C[k][2]?`<span class="tel">${t('phone')}</span>`:''}<i>${D.emb}</i></button>`).join('')}</div><button class="txt">${t('suggest')}</button><p class="lb">${t('w11s')}</p>${hourBox(s('mom'),picks)}`:''}`,b('next')+b('back','gh'))],
  ['The names','Mom is writing this one, for Dara.',()=>frame('',step(3),`<p class="st">${t('step',num(3))}</p><h3>${t('w9h')}</h3><label class="lb" for="n1">${t('w9for')}</label><input class="fld" id="n1" value="${s('dara')}"><label class="lb" for="n2">${t('w9from')}</label><input class="fld" id="n2" value="${s('mom')}"><p class="sm">${t('w9f')}</p>${hour?`<p class="sm">${t('w9h1')}</p>`:pick(false,t('w9un'),'','bx')}${strip(lbl('blank',t('from_'),s('mom'),'p2')+lbl('lit',t('for_'),s('dara'),'p1'))}`,b('next')+b('back','gh'))],
  ['The day','Now, or a day the giver chooses.',()=>frame('',step(4),`<p class="st">${t('step',num(4))}</p><h3>${t('w12h')}</h3><div class="stk">${pick(when==='scan',t('w12a'),'data-when="scan"')}${pick(when==='day',t('w12b'),'data-when="day"')}</div>${when==='day'?`<p class="fld dy">${s('day')}</p>`:''}${strip(when==='day'?lbl('blank day','',t('g3d',{d:s('day')})):`<span class="lbl op1">${D.smallwin}</span>`)}`,b('next')+b('back','gh'))],
  ['Ready to give','Dara opened Mom’s gift on this phone, so this stamp for Lina can be linked to it. The box starts empty.',()=>frame('',step(5),`<h3>${t('w13h')}</h3><div class="pv">${names(s('dara'),s('lina'))}${note(s('note2'))}</div>${pick(link,`${t('linkb',s('mom'))}<small>${t('linkp',s('mom'))}</small>`,'data-do="link"','bx')}`,`<p class="sm">${t('w13f')}</p>`+b('finish')+b('back','gh'))],
  ['Finished','Mom’s stamp, with its bow tied. Linking stays off until the giver turns it on.',()=>frame('fin',D.lab+D.bow,`<h3>${t('w14h')}</h3><p>${t('w14p')}</p><div class="box ${allow?'on':''}"><b>${t(allow?'leton':'letq')}</b><p class="sm">${t('letp')}</p>${b(allow?'letoff':'letb','gh','data-do="allow"')}</div><p class="lb">${t('w14s')}</p>`,b('w14a')+b('w14b','gh'))]]],
 ['From gift to gift','Grandpa opens Lina’s gift. Lina linked it to the one from Dara, and Dara linked that one to Mom’s. Mom’s was not linked, so nothing more is shown.',[
  ['Follow the ribbon','Tap “The gift before this one”, twice.',()=>{const [a,to,n]=chain[hop]();return gift(s(a),to&&s(to),note(s(n)),(hop<2?`<button class="bf" data-do="hop"><span class="bfr">${D.paper}${D.lab}</span><span><b>${t('beforeb')}</b><small>${t('beforep',s(a))}</small></span></button>`:'')+(hop?b('back','gh','data-do="hopb"'):b('keep')))}],
  ['My B-Stamps™','The gifts a person wrote, kept or is waiting for.',()=>frame('',``,`<h3>${t('m1h')}</h3><div class="tabs">${['wrote','kept','waiting','sheets'].map(k=>`<button data-tab="${k}" aria-pressed="${tab===k}">${t(k)}</button>`).join('')}</div>${TABS[tab]()}`)],
  ['One hour','The public page about the hour.',()=>`<div class="hp">${D.P.hour}<span class="mk">${$('.home').innerHTML}</span></div><div class="sh"><h3>${t('t2h')}</h3><p>${t('t2p')}</p><p>${t('t2m')}</p><div class="strip">${D.order.filter(k=>k!=='open').slice(0,6).map(card).join('')}</div><p class="ty">${t('t2q')}</p><p class="sm">${t('t2o')}</p></div>`]]]];
function draw(){
  root.lang=L?'km':'en';
  document.querySelectorAll('[data-w]').forEach(e=>{e.textContent=D.W[e.dataset.w][L]; e.hidden=!e.textContent});
  document.querySelectorAll('[data-lang]').forEach(b=>b.setAttribute('aria-pressed',(b.dataset.lang==='km')===!!L));
  document.querySelectorAll('[data-th]').forEach(b=>{b.textContent=t(b.dataset.th);b.setAttribute('aria-pressed',b.dataset.th===root.dataset.theme)});
  $('#pause').textContent=t(root.classList.contains('still')?'play':'pause'); $('#share').setAttribute('aria-label',t('share')); $('#lid').setAttribute('aria-label',t('tap'));
  $('#who').innerHTML=t('founder').replace('Thon Ly','<a href="https://thonly.org">Thon Ly</a>')+' · '+t('ceo').replace('Miss Aquarius℠','<a href="https://missaquarius.com">Miss Aquarius</a><small>℠</small>');
  const pans=[['scan','',t('t1f')],['hour',t('t2h'),t('t2p')],['print',t('w0b'),''],['kept',t('m1h'),'']].map(([k,h,p])=>`<a class="pan ${k}" href="#screens">${D.P[k]}<span>${h?`<b>${h}</b>`:''}${p?`<em class="${h?'':'big'}">${p}</em>`:''}</span></a>`).join('');
  if($('#pans')._h!==pans){$('#pans').innerHTML=$('#pans')._h=pans;document.querySelectorAll('.pan').forEach(e=>seen.observe(e))}
  const box=$('#screens'); if(!box.children.length)box.innerHTML=CH.map(([h,p,S],i)=>`<section class="chp"><h2>${h}</h2><p>${p}</p><div class="phones">${S.map(([a,b])=>`<section><div class="ph"></div><div class="cap"><b>${a}</b><span>${b}</span></div></section>`).join('')}</div></section>`).join('');
  const phs=box.querySelectorAll('.ph'); CH.flatMap(x=>x[2]).forEach(([,,fn],i)=>{const ph=phs[i],y=ph.scrollTop,html=fn(); if(ph._h!==html){ph.innerHTML=ph._h=html;ph.scrollTop=i===0||i===10?0:y}});
  const op=$('.op'); if(op){op.className='op s'+stage; op.setAttribute('aria-label',t('tap')); op.querySelector('.win').classList.toggle('open',stage>0);
    op.querySelector('.nm.a').innerHTML=`<small>${t('from_')}</small>${s('mom')}`; op.querySelector('.nm.b').innerHTML=`<small>${t('for_')}</small>${s('dara')}`; op.querySelector('.note').textContent=stage>1?s('note'):''}
}
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const x=b.dataset,d=x.do;
  if(x.lang)L=x.lang==='km'?1:0; if(x.th)root.dataset.theme=x.th; if(b.id==='pause')root.classList.toggle('still'); if(b.id==='lid')$('#win').classList.toggle('open'); if(x.tab)tab=x.tab; if(x.when)when=x.when;
  if(x.pick)picks=picks.includes(x.pick)?picks.filter(k=>k!==x.pick):D.order.filter(k=>k===x.pick||picks.includes(k));
  if(d==='open')stage++; if(d==='again')stage=0; if(d==='yes')hour=true; if(d==='no')hour=false; if(d==='allow')allow=!allow; if(d==='link')link=!link; if(d==='hop')hop++; if(d==='hopb')hop--; draw()});
document.addEventListener('input',e=>{const o=$({n1:'#p1',n2:'#p2'}[e.target.id]);if(o)o.textContent=e.target.value});
new IntersectionObserver(([e])=>$('#hero').classList.toggle('rest',!e.isIntersecting)).observe($('#hero'));
const seen=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('rest',!e.isIntersecting))); // only what is on the screen moves
$('#share').onclick=async()=>{const u=location.origin+location.pathname;try{navigator.share?await navigator.share({url:u}):await navigator.clipboard.writeText(u)}catch{}};
const q=new URLSearchParams(location.search); if(q.get('km'))L=1; if(q.get('dark'))root.dataset.theme='dark'; if(q.get('light'))root.dataset.theme='light'; if(q.get('stage'))stage=+q.get('stage'); if(q.get('one'))picks=['walk']; if(q.get('only'))root.classList.add('only'+q.get('only'));
draw(); document.querySelectorAll('.pan,.ph').forEach(e=>{e.classList.add('rest');seen.observe(e)}); setTimeout(()=>$('#win').classList.add('open'),q.get('stage')?0:700); // the label opens once, by itself; a tap shuts it
