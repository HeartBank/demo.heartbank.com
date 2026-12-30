const D=JSON.parse(document.getElementById('d').textContent),root=document.documentElement;
let L=0,stage=0,hour=true,picks=['walk','coffee'],allow=false,link=false,prev=false;
const f=(s,n)=>s.replaceAll('{n}',n??''),t=(k,n)=>f(D.W[k][L]||D.W[k][0],n),s=k=>D.S[k][L],c=k=>D.C[k][L];
const tag=(a,b)=>`<div class="gt"><span class="hole"></span><small>${a}</small><strong>${b}</strong></div>`;
const names=(a,b)=>`<dl><dt>${t('from_')}</dt><dd>${a}</dd>${b?`<dt>${t('for_')}</dt><dd>${b}</dd>`:''}</dl>`;
function hourBox(n,ps){ // the hour as the stamp says it. Only "You choose", or nothing: today's sentence, word for word
  if(!ps.length||(ps.length===1&&ps[0]==='open')) return `<div class="hr"><p>${t('hourm',n)}</p></div>`;
  return `<div class="hr"><p>${t('hourc',n)}</p><div class="ac ${ps.length===1?'one':''}">${ps.map(k=>`<figure>${D.A[k]}<figcaption>${c(k)}</figcaption></figure>`).join('')}</div><p class="sm">${t(ps.length===1?'one':'many')}</p></div>`;
}
const top_=(x='')=>`<div class="ph-h"><span class="mk">${document.querySelector('.home').innerHTML}</span>${x}</div>`;
const gift=(from,to,note,ps,more,voice)=>`<div class="glow"></div>${top_()}<div class="g">${names(from,to)}<p class="note">${note}</p>${voice?D.voice:''}${ps?hourBox(from,ps):''}<p class="ty">${t('thankyou')}</p>${more}</div>`;
const S=[
 ['Opening a gift','Tap the paper. The wrapping swings open, then the note is read in the light.',()=>stage<3?`<button class="un s${stage}" data-do="open" aria-label="${t('tap')}"><span class="lt"></span><span class="in2">${stage===2?`<span class="note big">${s('note')}</span>${D.voice}`:''}</span><span class="dr l">${D.door}</span><span class="dr rr">${D.door}</span>${stage<2?`${D.bow}${stage===0?tag(t('from_'),s('mom')):tag(t('for_'),s('dara'))}`:''}<span class="tp">${t('tap')}</span></button>`
   :gift(s('mom'),s('dara'),s('note'),hour?picks:null,`<button class="btn gh">${t('thankb')}</button><button class="btn gh">${t('keep')}</button><button class="txt" data-do="again">↺ ${L?'ម្តងទៀត':'Open it again'}</button>`,true)],
 ['Giving an hour, with cards','The giver taps one card or several. The line at the bottom, and the opened gift beside it, change with them.',()=>`${top_()}<div class="g"><p class="st">${t('step2')}</p><h3>${t('w10h')}</h3><button class="ch ${hour?'on':''}" data-do="yes"><i></i>${t('w10y')}</button><button class="ch ${hour?'':'on'}" data-do="no"><i></i>${t('w10n')}</button>
   ${hour?`<h4>${t('pickh')}</h4><p class="sm">${t('pickp')}</p><div class="grid">${D.order.map(k=>`<button class="cd ${picks.includes(k)?'on':''}" data-pick="${k}" aria-pressed="${picks.includes(k)}">${D.A[k]}<span class="nm">${c(k)}</span>${D.C[k][2]?`<span class="tel">${t('phone')}</span>`:''}<i></i></button>`).join('')}</div><button class="txt">${t('suggest')}</button><p class="lab">${t('w11s')}</p>${hourBox(s('mom'),picks)}`:''}<button class="btn">${t('next')}</button></div>`],
 ['A blank stamp','What a scan shows before anyone has written on it.',()=>`${top_()}<div class="g ctr"><div class="big-st">${D.stamp}</div><h3>${t('g1h')}</h3><p>${t('g1p')}</p><div class="end"><button class="btn">${t('g1b')}</button><p class="sm">${t('g1f')}</p></div></div>`],
 ['Linking 1: Mom allows it','After finishing. Off until she turns it on. Without it, nobody is told that a link was possible.',()=>`${top_()}<div class="g"><div class="ready">${D.stamp}</div><h3>${t('w14h')}</h3><p>${t('w14p')}</p><div class="box"><b>${allow?t('leton'):t('letq')}</b><p class="sm">${t('letp')}</p><button class="btn ${allow?'gh':''}" data-do="allow">${t(allow?'letoff':'letb')}</button></div></div>`],
 ['Linking 2: Dara links the next one','Dara opened Mom’s gift on this phone, and is now finishing a stamp for Lina.',()=>`${top_()}<div class="g"><h3>${t('w13h')}</h3><div class="pv">${names(s('dara'),s('lina'))}<p class="note">${s('note2')}</p></div><button class="ch bx ${link?'on':''}" data-do="link"><i></i><span>${t('linkb',s('mom'))}<small>${t('linkp',s('mom'))}</small></span></button><div class="end"><p class="sm">${t('w13f')}</p><button class="btn">${t('finish')}</button></div></div>`],
 ['Linking 3: Lina opens hers','Tap “The gift before this one”. Each gift leads one step back. Nothing is counted.',()=>prev?`<div class="glow"></div>${top_()}<div class="g"><p class="st">${t('beforeb')}</p>${names(s('mom'))}<p class="note">${s('note')}</p><button class="btn gh" data-do="prev">${t('back')}</button></div>`
   :gift(s('dara'),s('lina'),s('note2'),null,(`<button class="bf" data-do="prev"><span class="mini">${D.stamp}</span><span><b>${t('beforeb')}</b><small>${t('beforep',s('dara'))}</small></span></button>`)+`<button class="btn gh">${t('keep')}</button>`)],
];
function draw(){
  root.lang=L?'km':'en';
  document.querySelectorAll('[data-w]').forEach(e=>{e.textContent=D.W[e.dataset.w][L]; e.hidden=!e.textContent});
  document.querySelectorAll('[data-lang]').forEach(b=>b.setAttribute('aria-pressed',(b.dataset.lang==='km')===!!L));
  document.querySelectorAll('[data-th]').forEach(b=>{b.textContent=t(b.dataset.th);b.setAttribute('aria-pressed',b.dataset.th===root.dataset.theme)});
  pause.textContent=t(root.classList.contains('still')?'play':'pause');
  share.setAttribute('aria-label',t('share'));
  three.innerHTML=[['',t('t1f'),D.stamp,'stp'],[t('t2h'),t('t2p'),D.A.coffee,''],[t('m1h'),'',D.A.photos,'']].map(([h,p,a,k])=>`<a class="tc ${k}" href="#screens"><span class="pic">${a}</span><span class="tx">${h?`<b>${h}</b>`:''}${p?`<span>${p}</span>`:''}</span></a>`).join('');
  S.forEach(([h,p,fn],i)=>{let e=phones.children[i]; if(!e){e=document.createElement('section');e.innerHTML=`<div class="cap"><b>${h}</b><span>${p}</span></div><div class="ph"></div>`;phones.append(e)} const ph=e.lastElementChild,y=ph.scrollTop,html=fn(); if(ph._h!==html){ph.innerHTML=ph._h=html;ph.scrollTop=i===0&&stage===3?0:y}});
}
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const x=b.dataset;
  if(x.lang)L=x.lang==='km'?1:0; if(x.th)root.dataset.theme=x.th; if(b.id==='pause')root.classList.toggle('still');
  if(x.pick)picks=picks.includes(x.pick)?picks.filter(k=>k!==x.pick):D.order.filter(k=>k===x.pick||picks.includes(k));
  const d=x.do; if(d==='open'){ if(stage===1){b.classList.replace('s1','s2');b.querySelector('.gt').remove();b.querySelector('.bow').remove();stage=2;setTimeout(()=>{b.querySelector('.in2').innerHTML=`<span class="note big">${s('note')}</span>${D.voice}`;phones.children[0].lastElementChild._h='x'},350);return} stage++ }
  if(d==='again')stage=0; if(d==='yes')hour=true; if(d==='no')hour=false; if(d==='allow')allow=!allow; if(d==='link')link=!link; if(d==='prev')prev=!prev; draw()});
new IntersectionObserver(([e])=>hero.classList.toggle('rest',!e.isIntersecting)).observe(hero);
share.onclick=async()=>{const u=location.origin+location.pathname;try{navigator.share?await navigator.share({url:u}):(await navigator.clipboard.writeText(u),share.classList.add('ok'))}catch{}};
const q=new URLSearchParams(location.search); if(q.get('km'))L=1; if(q.get('dark'))root.dataset.theme='dark'; if(q.get('light'))root.dataset.theme='light'; if(q.get('stage'))stage=+q.get('stage'); if(q.get('one'))picks=['walk']; draw();
