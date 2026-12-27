document.documentElement.classList.add('js');
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const el=(t,x,c)=>{const n=document.createElement(t);if(x!=null)n.textContent=x;if(c)n.className=c;return n};
// קישורים ישנים מהגרסה הקודמת של האתר
const OLD={'#anafim':'anashim.html','#arch':'arkhion.html','#shir':'ktavim.html','#lifnei':'mekhkar.html#lifnei','#ayarot':'ayarot.html','#hasar':'mekhkar.html#hasar'};
if($('.home')&&OLD[location.hash])location.replace(OLD[location.hash]);
// תפריט
const mo=$('#mo'),mn=$('#mn');mo.onclick=()=>{mn.hidden=!mn.hidden;mo.setAttribute('aria-expanded',!mn.hidden);mo.textContent=mn.hidden?'תפריט':'סגירה'};
// חיפוש בכל האתר
const sd=$('#sd'),sq=$('#sq'),sr=$('#sr');let ld;
const norm=s=>s.replace(/[\u0591-\u05c7]/g,'').replace(/[׳״'"`]/g,'').replace(/־/g,' ');
function load(){return ld||(ld=new Promise(r=>{const s=el('script');s.src='search.js?'+(document.querySelector('script[src^="app.js"]').src.split('?')[1]||'');s.onload=()=>{SRCH.forEach(x=>{x[5]=norm(x[1]);x[6]=norm(x[1]+' '+x[2]+' '+x[3])});r()};document.head.append(s)}))}
function idle(){const p=el('p','אפשר לחפש בשמות, בסיפורים, במסמכים, בעיירות ובממצאי המחקר.'),g=el('div',null,'sg');['רבי נח','אדלשטיין','ברכה','מלסטובקה','נשויז','קרול','בוסטון','הרב קוק'].forEach(w=>{const b=el('button',w);b.onclick=()=>{sq.value=w;find()};g.append(b)});sr.replaceChildren(p,g)}
async function find(){const v=norm(sq.value.trim());if(v.length<2)return idle();await load();const ws=v.split(/\s+/);
 const hits=SRCH.map(x=>{if(!ws.every(w=>x[6].includes(w)))return null;let s=ws.every(w=>x[5].includes(w))?10:0;if(x[5].startsWith(v))s+=6;if(x[5].includes(v))s+=3;s+={'שושלת':3,'אדם':2.5,'כתבים':1.5,'ארכיון':1,'מקום':1}[x[0]]||0;return[s,x]}).filter(Boolean).sort((a,b)=>b[0]-a[0]);
 const o=[el('p',hits.length?(hits.length==1?'תוצאה אחת':hits.length+' תוצאות')+(hits.length>60?', מוצגות 60 הראשונות':''):'לא נמצא. כדאי לנסות מילה אחת, או כתיב אחר.')];
 hits.slice(0,60).forEach(([,x])=>{const a=el('a',null,'hitr');a.href=x[4];a.append(el('small',x[0]+(x[2]?' | '+x[2]:'')),el('b',x[1]));const w=sq.value.trim().split(/\s+/)[0],i=x[3].indexOf(w);if(i>=0){const s=el('span',(i>50?'…':'')+x[3].slice(Math.max(0,i-50),i));s.append(el('mark',w),x[3].slice(i+w.length,i+w.length+90)+'…');a.append(s)}a.onclick=()=>sd.close();o.push(a)});sr.replaceChildren(...o);sr.scrollTop=0}
function openS(){idle();sd.showModal();sq.focus();sq.select();load();if(sq.value)find()}
$('#so').onclick=openS;$$('[data-search]').forEach(b=>b.onclick=openS);$('#sx').onclick=()=>sd.close();sq.oninput=find;sd.onclick=e=>{if(e.target==sd)sd.close()};
addEventListener('keydown',e=>{if(e.key=='/'&&!/INPUT/.test(document.activeElement.tagName)){e.preventDefault();openS()}});
// תצוגת תעודה
const lb=$('#lb'),im=lb.querySelector('img'),box=lb.querySelector('.im'),cap=lb.querySelector('.cap');let list=[],cur=0;
function show(k){cur=(k+list.length)%list.length;const x=DOCS[list[cur]];box.classList.remove('z');im.src='media/'+x.id+'.webp';im.alt=x.t;cap.replaceChildren(el('b',x.t),el('div',x.c));[x.d&&'תאריך: '+x.d,x.r&&'זכויות: '+x.r,x.l&&x.l!='מתועד'&&'רמת ודאות: '+x.l].filter(Boolean).forEach(t=>cap.append(el('small',t)));if(x.u){const a=el('a','למקור');a.href=x.u;a.rel='noopener';cap.append(a)}
 const bt=el('div',null,'bt');[...(list.length>1?[['הקודם',()=>show(cur-1)]]:[]),['סגירה',()=>lb.close()],...(list.length>1?[['הבא',()=>show(cur+1)]]:[])].forEach(([t,f])=>{const b=el('button',t);b.onclick=f;bt.append(b)});cap.append(bt)}
im.onclick=()=>box.classList.toggle('z');let tx=0;box.addEventListener('touchstart',e=>tx=e.touches[0].clientX,{passive:true});box.addEventListener('touchend',e=>{if(box.classList.contains('z')||list.length<2)return;const d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>60)show(cur+(d>0?1:-1))});
document.addEventListener('click',e=>{const t=e.target.closest('.th');if(!t)return;const g=t.closest('.gen,.gal,.tl,section')||t.parentNode;list=[...g.querySelectorAll('.th:not([hidden])')].map(b=>+b.dataset.i);show(list.indexOf(+t.dataset.i));if(!lb.open)lb.showModal()});
lb.addEventListener('keydown',e=>{if(e.key=='ArrowLeft')show(cur+1);if(e.key=='ArrowRight')show(cur-1)});
$$('.fl button').forEach(b=>b.onclick=()=>{$$('.fl button').forEach(c=>c.classList.toggle('on',c==b));$$('.gal .th').forEach(t=>t.hidden=!!b.dataset.f&&t.dataset.k!=b.dataset.f)});
// פתיחה לפי כתובת
function go(){const h=decodeURIComponent(location.hash.slice(1));if(!h)return;if($('.gal')){const i=DOCS.findIndex(x=>x.id==h);if(i>=0){list=$$('.gal .th').map(b=>+b.dataset.i);show(list.indexOf(i));if(!lb.open)lb.showModal();return}}const t=document.getElementById(h);if(!t)return;let d=t;while(d){if(d.tagName=='DETAILS'){d.open=true;d.hidden=false}d=d.parentElement}$$('.hit.p').forEach(x=>x.classList.remove('hit'));if(t.matches('.p'))t.classList.add('hit');setTimeout(()=>t.scrollIntoView({block:'start'}),60)}
addEventListener('hashchange',go);addEventListener('load',go);
// סינון אנשים
const q=$('#q');if(q){const ps=$$('#br .p'),own=new Map(ps.map(d=>[d,norm(d.querySelector('summary').textContent+' '+d.querySelector('.b').textContent)])),qn=$('#qn'),all=qn.textContent;
 q.oninput=()=>{const v=norm(q.value.trim());let n=0;ps.forEach(d=>{d.hidden=!!v;d.open=false;d.classList.remove('hit')});if(v)ps.forEach(d=>{if(own.get(d).includes(v)){n++;d.hidden=false;d.classList.add('hit');let p=d.parentElement.closest('.p');while(p){p.hidden=false;p.open=true;p=p.parentElement.closest('.p')}}});$$('#br>h2').forEach(h=>h.hidden=!!v);qn.textContent=v?(n==1?'תוצאה אחת':n+' תוצאות'):all};
 $('#oa').onclick=()=>ps.forEach(d=>d.open=true);$('#ca').onclick=()=>ps.forEach(d=>d.open=false)}
// מפה
const pi=$('#pi');if(pi){const pick=k=>{$$('.pt').forEach(g=>g.classList.toggle('on',g.dataset.p===k));pi.replaceChildren(el('b',PL[k][0]),PL[k][1])};$$('.pt').forEach(g=>{g.setAttribute('tabindex',0);g.setAttribute('role','button');g.setAttribute('aria-label',PL[g.dataset.p][0]);g.onclick=()=>pick(g.dataset.p);g.onkeydown=e=>{if(e.key=='Enter'||e.key==' '){e.preventDefault();g.onclick()}}});pick('mal');$('#sc').scrollLeft=9999}
// עץ המניפה
const fi=$('#fi');if(fi){const gs=$$('.fan .f'),pick=(g,mv)=>{gs.forEach(x=>x.classList.toggle('sel',x==g));const r=FAN[g.dataset.i],d=el('div');d.append(el('b',r[0]));if(r[1])d.append(el('small',r[1]));if(r[3].length)d.append(el('small','הדרך אליו: '+r[3].join(' ← ')));if(r[3].length)d.lastChild.textContent='הדרך מרבי בנימין: '+r[3].slice(1).concat(r[0]).join(' ← ');const a=el('a','לסיפור המלא','btn');a.href=r[2];fi.replaceChildren(d,a)};
 gs.forEach(g=>{g.setAttribute('tabindex',0);g.setAttribute('role','button');g.setAttribute('aria-label',FAN[g.dataset.i][0]);g.onclick=()=>pick(g);g.onkeydown=e=>{if(e.key=='Enter'||e.key==' '){e.preventDefault();pick(g)}}});
 pick(gs.find(g=>FAN[g.dataset.i][0].startsWith('הרב יוסף אליהו')));const c=$('.fscroll');c.scrollLeft=-(c.scrollWidth-c.clientWidth)/2}
// הנהר: מתקדם יחד עם הגלילה
const R=$('#river');if(R){const W=$('#water');let P,top0=0,ys=[],nodes=[];
 function draw(){const b=R.getBoundingClientRect(),w=b.width,h=b.height,m=w<700,lane=m?76:innerWidth<1101?110:150,x0=w-lane/2,am=m?10:34,g=$$('.gen').map(e=>{const r=e.getBoundingClientRect();return{e,y:r.top-b.top,h:r.height,n:e.dataset.n}}),main=g.filter(o=>o.n);
  W.setAttribute('viewBox',`0 0 ${w} ${h}`);let px=x0,py=-Math.max(60,b.top-$('.lin').getBoundingClientRect().top),d=`M${px} ${py}`;
  main.forEach((o,i)=>{const x=x0+(i%2?am:-am)*.8,y=o.y+(m?24:34)+(o.e.matches('.last')?24:0),c=(y-py)/2;d+=`C${px} ${py+c} ${x} ${y-c} ${x} ${y}`;o.x=x;o.cy=y;px=x;py=y});
  const wd=m?16:30,r=m?19:28,q=g.find(o=>!o.n),u=main.find(o=>o.e.matches('.union'));let s='';
  const my=u.cy-(m?64:96),qx=x0+(m?-26:-46);
  s+=`<path d="M${w-lane+(m?6:20)} ${q.y+44}H${qx+12}Q${qx} ${q.y+44} ${qx} ${q.y+60}V${my-20}Q${qx} ${my} ${qx+14} ${my+12}L${u.x} ${u.cy}" fill="none" stroke="#c98a63" stroke-width="${m?6:10}" stroke-linecap="round" stroke-linejoin="round"/>`;
  s+=`<path d="${d}" fill="none" stroke="#c3dde4" stroke-width="${wd}" stroke-linecap="round"/><path id="pr" d="${d}" fill="none" stroke="#1a6a86" stroke-width="${wd}" stroke-linecap="round"/><path class="flow" id="fl" d="${d}" fill="none" stroke="#8fcbdc" stroke-width="${m?2:3}" stroke-dasharray="26 62" stroke-linecap="round"/>`;
  main.forEach((o,i)=>{const may=o.e.matches('.maybe');s+=`<g class="nd"><circle cx="${o.x}" cy="${o.cy}" r="${r}" fill="#0d3340" stroke="#eef5f6" stroke-width="${m?4:6}"/>${may?`<circle cx="${o.x}" cy="${o.cy}" r="${r+ (m?4:6)}" fill="none" stroke="#a9501f" stroke-width="3" stroke-dasharray="6 7"/>`:''}<text x="${o.x}" y="${o.cy+(m?6:8)}">${o.n}</text></g>`});
  W.innerHTML=s;P=$('#pr');const L=P.getTotalLength();ys=[];for(let i=0;i<=240;i++)ys.push([P.getPointAtLength(L*i/240).y,L*i/240]);P.style.strokeDasharray=L+' '+L;P.dataset.l=L;tick()}
 function tick(){if(!P)return;const L=+P.dataset.l,y=calm?1e9:innerHeight*.62-R.getBoundingClientRect().top;let k=L;for(let i=0;i<ys.length;i++)if(ys[i][0]>y){k=ys[i][1];break}P.style.strokeDashoffset=L-k;
  let on=null;$$('.gen').forEach(e=>{if(e.getBoundingClientRect().top<innerHeight*.45)on=e.id});$$('.ix a').forEach(a=>a.classList.toggle('on',a.hash=='#'+on))}
 let f;addEventListener('scroll',()=>{if(!f)f=requestAnimationFrame(()=>{f=0;tick()})},{passive:true});addEventListener('load',draw);new ResizeObserver(draw).observe(R);document.fonts.ready.then(draw)}
// כניסה עדינה
if(!calm&&'IntersectionObserver'in window){const t=$$('.lh>*,.gen>.art,.gen>h2,.gen>p,.gen>.kin,.gen>.ths>*,.doors>h2,.door,.col>h2,.col article,.col section>h2,.top .tx>*,.names li,#pi,.fh>*,.tl li>*');const io=new IntersectionObserver(es=>{let k=0;es.forEach(e=>{if(e.isIntersecting){e.target.style.transitionDelay=Math.min(k++*70,350)+'ms';e.target.classList.add('in');io.unobserve(e.target);setTimeout(()=>{e.target.classList.remove('rv0','in');e.target.style.transitionDelay=''},1300)}})},{rootMargin:'0px 0px -6% 0px'});t.forEach(e=>{e.classList.add('rv0');io.observe(e)})}
