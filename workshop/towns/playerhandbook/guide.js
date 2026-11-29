(() => {
'use strict';
const $=id=>document.getElementById(id);
const chapters=[...document.querySelectorAll('.chapter')], nav=[...document.querySelectorAll('#chapters a')];
const box=$('term'), results=$('results'), hits=$('hits'), find=$('find'), contents=$('contents');
let records=[],last='start',limit=24,found=[],highlight,serial=0;
const clean=s=>(s||'').replace(/\s+/g,' ').trim();
const norm=s=>clean(s).toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g,'').replace(/[’']/g,'').replace(/[^a-z0-9-]+/g,' ').trim();
function title(n){return clean(n.querySelector('h1')?.textContent || '');}
function index(){
 if(records.length)return;
 for(const page of chapters){
  let heading=title(page);
  for(const n of page.querySelectorAll('h1,h2,h3,h4,summary,p,li,article.spell,tr,dt,figcaption')){
   if(n.closest('.pager')||n.closest('article.spell')&& !n.matches('article.spell')||n.closest('table')&&n.tagName!=='TR'||n.closest('li')&&n.tagName!=='LI')continue;
   let t=clean(n.textContent),body=t,idNode=n,kind=0;
   if(!t)continue;
   if(n.matches('h1,h2,h3,h4')){heading=t;kind=2;}
   if(n.tagName==='SUMMARY'){idNode=n.parentElement;kind=3;}
   if(n.matches('.spell')){t=n.dataset.entry;kind=4;}
   if(n.tagName==='TR'){if(n.querySelector('th'))continue;t=clean(n.cells[0]?.textContent)||t;if(n.cells[0]?.querySelector('code'))kind=4;}
   if(n.tagName==='DT'){body=t+' '+clean(n.nextElementSibling?.textContent);}
   const ancestry=[];let d=(n.tagName==='SUMMARY'?n.parentElement.parentElement:n.parentElement)?.closest('details');
   while(d){ancestry.unshift(clean(d.querySelector(':scope>summary')?.textContent));d=d.parentElement.closest('details');}
   const context=[title(page),heading,...ancestry].filter((s,i,a)=>s && a.indexOf(s)===i).join(' › ');
   if(!idNode.id)idNode.id='entry-'+(++serial);
   records.push({id:idNode.id,t,body,context,nt:norm(t),nb:norm(body),nc:norm(context),kind});
  }
 }
}
const synonyms={guardian:'officer',guardians:'officers',maids:'officers',money:'gold',moneybag:'gold',food:'stores',heal:'heal',healing:'heal',revive:'revive',restart:'reset',teleport:'travel',summoning:'summon',spawning:'spawn',spells:'spell',ains:'ainz',feild:'field'};
function search(q){
 index();const query=norm(q);let words=query.split(' ').filter(x=>x&&!['how','do','i','can','a','an','the','to','my','and','is','what','does','it','in','get'].includes(x));
 if(!words.length)words=query.split(' ').filter(Boolean);
 const rated=[];
 for(const r of records){
  let score=0;const whole=r.nt+' '+r.nb+' '+r.nc;
  if(!words.length||!words.every(w=>whole.includes(w)||(synonyms[w]&&whole.includes(synonyms[w]))))continue;
  for(const w of words){if(r.nt.includes(w))score+=12;else if(r.nb.includes(w))score+=4;else if(synonyms[w]&&r.nt.includes(synonyms[w]))score+=5;}
  if(query===r.nt)score+=220;else if(r.nt.includes(query))score+=48;else if(r.nb.includes(query))score+=8;
  if(words.every(w=>r.nt.includes(w)||r.nb.includes(w)))score+=9;
  score+=r.kind*2; rated.push([score,r]);
 }
 rated.sort((a,b)=>b[0]-a[0]);return rated.map(z=>z[1]);
}
function renderHits(){
 hits.replaceChildren();
 for(const r of found.slice(0,limit)){
  const a=document.createElement('a');a.className='hit';a.href='#'+r.id;
  const small=document.createElement('small');small.textContent=r.context;
  const strong=document.createElement('strong');strong.textContent=r.t.length>135?r.t.slice(0,132)+'…':r.t;
  a.append(small,strong);
  if(r.body!==r.t){const span=document.createElement('span');span.textContent=r.body.length>175?r.body.slice(0,172)+'…':r.body;a.append(span);}
  hits.append(a);
 }
 $('more').hidden=found.length<=limit;
 $('feedback').textContent=found.length?'Showing '+Math.min(limit,found.length)+' of '+found.length+' matches.':'No matches. Try one word, such as Carne, Albedo, ferry, or reset.';
}
function showSearch(q){
 chapters.forEach(p=>p.hidden=true);nav.forEach(a=>a.removeAttribute('aria-current'));
 results.hidden=false;box.value=q;limit=24;found=search(q);renderHits();window.scrollTo(0,0);
}
function fragment(){try{return decodeURIComponent(location.hash.slice(1));}catch{return 'start';}}
function route(scroll=true){
 let key=fragment()||'start';
 contents.setAttribute('aria-expanded','false');
 if(key.startsWith('find=')){showSearch(key.slice(5));return;}
 if(key.startsWith('entry-'))index();
 let target=$(key)||$('start');
 if(key==='reading'){target=$(last);$('reading').focus();}
 const page=target.closest('.chapter')||$('start');
 last=page.id;results.hidden=true;box.value='';
 for(const p of chapters)p.hidden=p!==page;
 nav.forEach(a=>{if(a.hash==='#'+last)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});
 if(highlight)highlight.classList.remove('matched');
 for(let el=target;el&&el!==page;el=el.parentElement)if(el.tagName==='DETAILS')el.open=true;
 if(target!==page&&target.tagName!=='SPAN'){target.classList.add('matched');highlight=target;}
 if(scroll)requestAnimationFrame(()=>{if(target===page||target.tagName==='SPAN')window.scrollTo(0,0);else target.scrollIntoView({block:'start'});});
}
function submit(){
 const q=box.value.trim();if(!q){location.hash=last;route();return;}
 const key='find='+encodeURIComponent(q);
 if(location.hash==='#'+key)showSearch(q);else location.hash=key;
}
find.addEventListener('submit',e=>{e.preventDefault();submit();});
box.addEventListener('search',()=>{if(!box.value&&!results.hidden){location.hash=last;route();}});
$('more').addEventListener('click',()=>{limit+=24;renderHits();hits.children[limit-24]?.focus();});
contents.addEventListener('click',()=>contents.setAttribute('aria-expanded',contents.getAttribute('aria-expanded')!=='true'?'true':'false'));
window.addEventListener('hashchange',()=>route());
document.documentElement.classList.add('enhanced');
route(Boolean(location.hash));
})();
