const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const {P,D,T,L}=DATA,V=document.currentScript.dataset.v,calm=matchMedia('(prefers-reduced-motion:reduce)').matches,mob=()=>innerWidth<=760;
const h=(t,a={},...c)=>{const n=document.createElement(t);for(const k in a){if(k=='on')n.onclick=a[k];else if(k=='html')n.innerHTML=a[k];else if(a[k]!=null)n.setAttribute(k,a[k])}n.append(...c.filter(x=>x!=null&&x!==''));return n};
const icon=(p)=>{const s=h('span',{html:`<svg class="i" viewBox="0 0 24 24" aria-hidden="true">${p}</svg>`});return s.firstChild},X='<path d="M5 5l14 14M19 5L5 19"/>';
const script=f=>new Promise(r=>document.head.append(Object.assign(document.createElement('script'),{src:f+'?'+V,onload:r})));
const go=id=>{if(location.hash=='#'+id)route();else location.hash=id};
const NS='http://www.w3.org/2000/svg',sv=(t,a,p)=>{const n=document.createElementNS(NS,t);for(const k in a)n.setAttribute(k,a[k]);p&&p.append(n);return n};
function initials(n){const w=n.replace(/^(הרב ד״ר|פרופ׳|הרבנית|הרב|רבי|סרן|השופט) /,'').replace(/\(.*?\)/g,'').replace(' הלוי','').split(/[ ,]+/).filter(Boolean);return w.length>1?w[0][0]+'״'+w[w.length-1][0]:w[0].slice(0,2)}
const av=i=>{const p=P[i];return h('span',{class:'av'+(p.q?' q':''),'aria-hidden':'true'},p.im?h('img',{src:`media/${p.im}-t.webp`,alt:'',loading:'lazy'}):initials(p.s))};
const row=(i,note)=>h('button',{class:'fr',on:()=>go(i)},av(i),h('span',{},h('b',{},P[i].n),h('small',{},note||P[i].y)));

/* הזזה וזום, משותף לאילן, למפה ולמסמכים */
function panzoom(el,{min,max,draw,tap}){
 const s={x:0,y:0,k:1},pt=new Map();let mv=0,an,down;
 const o={s,set(x,y,k){Object.assign(s,{x,y,k:Math.max(min(),Math.min(max(),k))});draw(s)},
  fly(x,y,k,ms=650){cancelAnimationFrame(an);k=Math.max(min(),Math.min(max(),k));if(calm||!ms)return o.set(x,y,k);const a={...s},t0=performance.now();const r=el.getBoundingClientRect(),cx=r.width/2,cy=r.height/2,wx=(cx-a.x)/a.k,wy=(cy-a.y)/a.k,zx=(cx-x)/k,zy=(cy-y)/k;
   (function f(t){let q=Math.min(1,Math.max(0,(t-t0)/ms));q=q<.5?4*q*q*q:1-Math.pow(-2*q+2,3)/2;const kk=a.k*Math.pow(k/a.k,q),m=Math.abs(k-a.k)<1e-6?q:(1/kk-1/a.k)/(1/k-1/a.k),ex=wx+(zx-wx)*m,ey=wy+(zy-wy)*m;o.set(cx-ex*kk,cy-ey*kk,kk);if(q<1)an=requestAnimationFrame(f)})(t0)},
  by(f,cx,cy,ms){const r=el.getBoundingClientRect();cx??=r.width/2;cy??=r.height/2;const k=Math.max(min(),Math.min(max(),s.k*f));const q=k/s.k,x=cx-(cx-s.x)*q,y=cy-(cy-s.y)*q;ms?o.fly(x,y,k,ms):o.set(x,y,k)}};
 el.addEventListener('wheel',e=>{e.preventDefault();cancelAnimationFrame(an);const r=el.getBoundingClientRect();o.by(Math.exp(-e.deltaY*(e.ctrlKey?.01:.0016)),e.clientX-r.left,e.clientY-r.top)},{passive:false});
 el.addEventListener('pointerdown',e=>{if(e.button)return;cancelAnimationFrame(an);pt.set(e.pointerId,[e.clientX,e.clientY]);if(pt.size==1){mv=0;down=e.target}else mv=99});
 addEventListener('pointermove',e=>{const a=pt.get(e.pointerId);if(!a)return;const b=[e.clientX,e.clientY];if(pt.size==1){mv+=Math.abs(b[0]-a[0])+Math.abs(b[1]-a[1]);if(mv>5)o.set(s.x+b[0]-a[0],s.y+b[1]-a[1],s.k)}else{const c=[...pt].find(([i])=>i!=e.pointerId)[1],r=el.getBoundingClientRect(),d=q=>Math.hypot(q[0]-c[0],q[1]-c[1]);o.set(s.x+(b[0]-a[0])/2,s.y+(b[1]-a[1])/2,s.k);o.by(d(b)/Math.max(1,d(a)),(b[0]+c[0])/2-r.left,(b[1]+c[1])/2-r.top)}pt.set(e.pointerId,b)});
 const up=e=>{if(!pt.delete(e.pointerId))return;if(e.type=='pointerup'&&mv<=5&&!pt.size&&tap)tap(down,e)};addEventListener('pointerup',up);addEventListener('pointercancel',up);return o}

/* אילן */
let showQ=true;const fan=$('#fan');{const p=sv('pattern',{id:'hq',width:7,height:7,patternUnits:'userSpaceOnUse',patternTransform:'rotate(45)'},sv('defs',{},fan));sv('rect',{width:7,height:7,fill:'#fdfdf8'},p);sv('rect',{width:1,height:7,fill:'#e4e4d8'},p)}const FG=sv('g',{},fan),node={};let fz,fit={k:1},span,FB,maxd=98;
const TONE={};{const c=['#d3c9b8','#c9bda9','#bfe0b9','#cfe7c4','#a9d3bd','#b8cde2','#dfbfc6','#cdc3de','#e6d3ab','#bcd6da','#d9cfc6'];P[DATA.me[4]].ch.forEach((i,n)=>TONE[i]=c[n%c.length])}
const SH={};
function drawFan(){
 span=208;const A0=(span/2+90)*Math.PI/180,A1=(90-span/2)*Math.PI/180,R=[72,136,204,350,506,680,866,1064,1244,1404,1540];FG.replaceChildren();for(const k in node)delete node[k];
 const kids=i=>P[i].ch.filter(x=>showQ||!P[x].q),wt={},w=(i,d)=>{const c=d>=maxd?[]:kids(i);return wt[i]=Math.max(c.reduce((s,x)=>s+w(x,d+1),0),P[i].q&&d?[0,15,7,4.6,3.2][d]||1.8:d<4?7:d<5?3.6:d<6?2.1:1)};w(DATA.root,0);let mx=0;FB=[0,0,0,0];
 const pol=(r,a)=>[r*Math.cos(a),-r*Math.sin(a)];
 (function rec(i,d,a0,a1,col){const p=P[i],g=sv('g',{class:p.q?'n q':'n','data-i':i},FG);col=TONE[i]||col;node[i]={g,d,a:(a0+a1)/2,r:d?(R[d-1]+R[d])/2:0};mx=Math.max(mx,R[d]);
  if(!d){sv('circle',{r:R[0]-7,fill:'#fffffc'},g);sv('path',{d:`M${-R[0]+7} 0A${R[0]-7} ${R[0]-7} 0 1 1 ${R[0]-7} 0A${R[0]-7} ${R[0]-7} 0 1 1 ${-R[0]+7} 0Z`,fill:'#fffffc'},g);sv('text',{y:-3,style:'font-size:22px'},g).textContent='רבי בנימין';sv('text',{y:18,class:'y',style:'font-size:14px'},g).textContent='אבי יוסף אליהו'}
  else{const r0=R[d-1],r1=R[d],q=[pol(r0,a0),pol(r1,a0),pol(r1,a1),pol(r0,a1)].map(x=>x.map(v=>v.toFixed(1)).join(' ')),big=a0-a1>Math.PI?1:0;
   for(const [r,a] of [[r1,a0],[r1,a1],[r1,(a0+a1)/2]]){const z=pol(r,a);FB=[Math.min(FB[0],z[0]),Math.min(FB[1],z[1]),Math.max(FB[2],z[0]),Math.max(FB[3],z[1])]}
   sv('path',{d:`M${q[0]}L${q[1]}A${r1} ${r1} 0 ${big} 1 ${q[2]}L${q[3]}A${r0} ${r0} 0 ${big} 0 ${q[0]}Z`,fill:col,style:d>6?`fill-opacity:${1-(d-6)*.12}`:''},g);
   const m=(a0+a1)/2,rm=(r0+r1)/2,[x,y]=pol(rm,m),arc=(a0-a1)*rm,dp=r1-r0-16;let rot=-m*180/Math.PI;if(Math.cos(m)<0)rot+=180;const ring=d<3&&!p.q;if(ring)rot=90-m*180/Math.PI;
   const cap=[0,21,23,25,22,20,17,15.500,15][d]||14,ws=p.s.split(' ');let ln=[p.s];const len=l=>Math.max(...l.map(t=>t.length));let f=ring?cap:Math.min(cap,dp/(len(ln)*.47),arc*.72);
   if(!ring&&ws.length>1&&f<cap*.93&&arc>cap*2.1){let b=null;for(let j=1;j<ws.length;j++){const c=[ws.slice(0,j).join(' '),ws.slice(j).join(' ')];if(!b||len(c)<len(b))b=c}const f2=Math.min(cap,dp/(len(b)*.47),arc*.38);if(f2>f){ln=b;f=f2}}
   if(ring&&d===1&&p.s.length>18)ln=[ws.slice(0,-1).join(' '),ws[ws.length-1]];
   const ys=p.ys&&!ring&&arc>f*(ln.length+1)*1.12,n=ln.length+(ys?.8:0),t=sv('g',{transform:`translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${rot.toFixed(1)})`},g);let yy=-(n-1)*f*.54+f*.32;
   ln.forEach(s=>{sv('text',{y:yy.toFixed(1),style:`font-size:${f.toFixed(1)}px`},t).textContent=s;yy+=f*1.08});if(ys)sv('text',{y:(yy-f*.12).toFixed(1),class:'y',style:`font-size:${(f*.72).toFixed(1)}px`},t).textContent=p.ys}
  if(d<maxd){let a=a0;const ks=kids(i),s=ks.reduce((s,x)=>s+wt[x],0);ks.forEach((c,n)=>{const b=a-(a0-a1)*wt[c]/s;rec(c,d+1,a,b,d==2?['#e9e5da','#e4dfd2','#dcd6c7','#e9e5da'][n%4]:d<2?['#f0ede3','#ebe7dc'][d]:col);a=b})}
 })(DATA.root,0,A0,A1,'#e4e0d5');
 if(span>180){FB[1]=-mx;FB[0]=-mx;FB[2]=mx}
}
fz=panzoom(fan,{min:()=>fit.k*.9,max:()=>4,draw:s=>{FG.setAttribute('transform',`translate(${s.x} ${s.y}) scale(${s.k})`);out('ilan',s.k)},tap:t=>{const g=t.closest&&t.closest('.n');if(g)go(g.dataset.i);else if(!pan.hidden)shut()}});
function fitFan(ms){const w=innerWidth,H=innerHeight,m=mob(),pt=m?66:58,pb=m?134:78,k=Math.min((w-(m?12:60))/(FB[2]-FB[0]),(H-pt-pb)/(FB[3]-FB[1]));fit={k,x:w/2-(FB[0]+FB[2])/2*k,y:pt+(H-pt-pb-(FB[3]-FB[1])*k)/2-FB[1]*k};if(w<H*.8){const q=Math.min(.64,(H-pt-pb-60)/1000);fz.fly(w/2+30,H-pb-62,q,ms);return}fz.fly(fit.x,fit.y,k,ms)}
function toNode(i){const n=node[i];if(!n)return;const k=Math.max(fz.s.k,mob()?1.1:1.05),cx=mob()?innerWidth/2:(innerWidth+500)/2,cy=innerHeight/2;fz.fly(cx-n.r*Math.cos(n.a)*k,cy+n.r*Math.sin(n.a)*k,k)}
function path(i){const o=[];while(i){o.unshift(i);i=P[i].p}return o}
function mark(i){$$('.pa,.se',fan).forEach(g=>g.classList.remove('pa','se'));fan.classList.toggle('dim',!!(i&&node[i]));if(i&&node[i]){path(i).forEach(x=>node[x]&&node[x].g.classList.add('pa'));node[i].g.classList.add('se');FG.append(node[i].g)}}
const tip=$('#tip');fan.addEventListener('pointermove',e=>{const g=e.pointerType=='mouse'&&!e.buttons&&e.target.closest('.n');tip.hidden=!g;if(g){tip.textContent=P[g.dataset.i].n;tip.style.left=Math.max(110,Math.min(innerWidth-110,e.clientX))+'px';tip.style.top=e.clientY+'px'}});fan.addEventListener('pointerleave',()=>tip.hidden=true);
const list=$('#list');function drawList(){if(list.firstChild)return;const rec=(i,d)=>{list.append(h('button',{class:P[i].q?'row q':'row',style:'--d:'+Math.min(d,mob()?5:9),on:()=>go(i)},av(i),h('span',{},h('b',{},P[i].n),h('small',{},P[i].y))));P[i].ch.forEach(c=>rec(c,d+1))};DATA.groups.forEach(([t,r])=>{list.append(h('h2',{},t));r.forEach(i=>rec(i,0))});list.append(h('h2',{},'הורי רות לבית אילן'));rec(DATA.ilan,0)}
$('#qt').onclick=e=>{showQ=!showQ;e.currentTarget.setAttribute('aria-pressed',showQ);$('small',e.currentTarget).textContent=showQ?'הסתרה':'הצגה';drawFan();mark(cur);fitFan(400)};
$('#fd').onchange=e=>{maxd=+e.target.value-1;drawFan();fitFan(500)};$('#fv').onchange=e=>{const l=e.target.value=='l';if(l)drawList();list.hidden=!l;fan.toggleAttribute('hidden',l);document.body.classList.toggle('lst',l)};

/* חלונית */
const pan=$('#pan');let cur=null;const shut=()=>{history.replaceState(null,'','#'+(tab=='sipur'?rd:tab));pan.hidden=true;mark();cur=null;$$('.on',pins).forEach(b=>b.classList.remove('on'))};
function panel(...c){pan.replaceChildren(h('div',{class:'pt'},h('button',{class:'rb','aria-label':'סגירה',on:shut},icon(X))),...c);const was=pan.hidden;pan.hidden=false;pan.scrollTop=0;if(!was){pan.style.animation='none'}else pan.style.animation='';pan.focus({preventScroll:true})}
const thumbs=(ds)=>h('div',{class:'ths'},...ds.map(n=>h('button',{'aria-label':D[n].t,on:()=>view(n,ds)},h('img',{src:`media/${D[n].id}-t.webp`,alt:'',loading:'lazy',width:D[n].w,height:D[n].h}))));
function person(i){const p=P[i],b=h('div'),w=path(i),tb=h('div',{class:'tb'});
 const wed=()=>p.sp?[h('div',{class:'wed'},h('b',{},'נישואין'),h('p',{},p.sp),p.sps?h('small',{},'מקור: '+p.sps.replace('לפי ','')):'')]:[];
 const story=()=>[h('div',{html:p.h}),...(p.docs&&p.docs.length?[h('h3',{},'מהארכיון',h('small',{},p.docs.length==1?'פריט אחד':p.docs.length+' פריטים')),thumbs(p.docs)]:[]),...(p.ev?[h('h3',{},'בציר הזמן'),h('ul',{class:'ev'},...p.ev.map(n=>h('li',{},h('button',{on:()=>go('e'+n)},h('span',{},T[n].y),T[n].h))))]:[])];
 const fam=()=>{const o=[],sib=p.p?P[p.p].ch.filter(x=>x!=i):[],s=(t,l)=>{if(l.length)o.push(h('p',{class:'lb'},t),...l.map(x=>row(x)))};if(p.p)s('הדור הקודם',[p.p]);if(p.sp)o.push(...wed());s('אחים, אחיות ובני זוגם',sib);s('הדור הבא, כולל בני זוג',p.ch);if(i==DATA.me[6])s('הורי רות',[DATA.ilan]);return o.length?o:[h('p',{},'אין כאן עוד בני משפחה רשומים.')]};
 const so=()=>p.src.length?[h('ul',{class:'sl'},...p.src.map(([t,u])=>h('li',{},h('a',{href:u,rel:'noopener',target:'_blank'},t))))]:i[0]=='f'?[h('p',{},'נמסר מהמשפחה, דצמבר 2026.')]:[h('p',{},'המקורות של הדור הזה מפורטים בתוך הסיפור ובדף המחקר.'),h('a',{class:'more',href:'#mekorot'},'לרשימת המקורות')];
 [['הסיפור',story],['משפחה',fam],['מקורות',so]].forEach(([t,f],n)=>tb.append(h('button',{class:n?'':'on',on:e=>{$$('button',tb).forEach(x=>x.classList.toggle('on',x==e.currentTarget));b.replaceChildren(...f())}},t)));b.append(...story());
 const way=h('div',{class:'way'});w.forEach((x,n)=>{if(n)way.append(h('span',{'aria-hidden':'true'},'‹'));way.append(x==i?P[x].s:h('button',{on:()=>go(x)},P[x].s))});
 panel(h('div',{class:'hd'},av(i),h('div',{},h('h2',{},p.n),h('p',{},[p.g,p.y].filter(Boolean).join(', ')))),node[i]?h('div',{class:'ac'},h('button',{class:'dkb',on:()=>{if($('#fv').value=='l'){$('#fv').value='f';$('#fv').onchange({target:$('#fv')})}if(mob())pan.hidden=true;toNode(i)}},icon('<circle cx="12" cy="12" r="7"/><path d="M12 2v5M12 17v5M2 12h5M17 12h5"/>'),'הצגה באילן')):'',w.length>1?way:'',...wed(),p.q?h('div',{class:'qb'},h('i',{class:'sw'}),h('div',{},h('b',{},'עדיין במחקר, לא הוכח'),h('p',{},p.q))):'',contact(i),tb,b,extras(i))}

/* פרטי קשר: גלויים לכולם, בלי קוד (עמיחי, 27.12.2026). הטלפונים הפרטיים ב-tel.js, שלא נכנס לגיט */
const ctRow=([t,tel,mail,url])=>{const n=(tel||'').replace(/\D/g,''),wa=/^05/.test(n);return h('div',{class:'cx'},h('b',{},t),h('span',{},tel?h('a',{href:'tel:'+tel.replace(/[^\d+*]/g,''),dir:'ltr'},tel):'',wa?h('a',{href:'https://wa.me/972'+n.slice(1),rel:'noopener',target:'_blank'},'וואטסאפ'):'',mail?h('a',{href:'mailto:'+mail,dir:'ltr'},mail):'',url?h('a',{href:url,rel:'noopener',target:'_blank'},'לאתר'):''))};
function contact(i){const p=P[i];if(!p.ct&&!p.lk)return '';const box=h('div',{class:'ctb'},h('h3',{},'יצירת קשר'),...(p.ct||[]).map(ctRow));if(p.lk){const show=()=>box.append(...((window.TEL||{})[i]||[]).map(ctRow));window.TEL?show():script('tel.js').then(show)}return box}

/* ארכיון */
const gal=$('#gal');let gm='g',gc=0;
function drawGal(){const k=$('#gk').value,ds=D.map((_,n)=>n).filter(n=>!k||D[n].k==k);gal.className=gm=='i'?'ix':'';gal.replaceChildren(...ds.map(n=>{const x=D[n];if(gm=='i')return h('button',{class:'r',on:()=>view(n,ds)},h('img',{src:`media/${x.id}-t.webp`,alt:'',loading:'lazy'}),h('b',{},x.t),h('span',{},x.d||''),h('span',{},x.k));
 const r=x.w/x.h,w=r>1.2?100:r>.85?82:66;return h('button',{class:'it','aria-label':x.t,on:()=>view(n,ds)},h('img',{src:`media/${x.id}-t.webp`,alt:'',loading:'lazy',width:x.w,height:x.h,style:`--w:calc(${w}% )`}))}));$$('.it',gal).forEach((b,n)=>{const x=D[ds[n]],r=x.w/x.h;b.style.width=(r>1.2?100:r>.85?84:68)+'%';b.firstChild.style.setProperty('--w','100%')})}
$('#gk').onchange=()=>{drawGal();$('#v-arkhion').scrollTop=0};

/* תצוגת מסמך */
const vw=$('#vw'),vm=$('#vm'),vs=$('.vs');let vl=[],vc=0,vfrom;
const vz=panzoom(vs,{min:()=>1,max:()=>8,draw:s=>{if(s.k<=1.001&&!vs.dataset.sw){s.x=s.y=0}vm.style.transform=`translate(${s.x-(1-s.k)*vs.clientWidth/2}px,${s.y-(1-s.k)*vs.clientHeight/2}px) scale(${s.k})`;$('output',vw).textContent=Math.round(s.k*100)+'%'}});
function view(n,l){vl=l&&l.includes(n)?l:D.map((_,k)=>k);vc=vl.indexOf(n);show();if(!vw.open){vw.classList.toggle('inf',innerWidth>1080);$('#vi').classList.toggle('on',innerWidth>1080);vw.showModal();vw.focus()}}
function show(){const x=D[vl[vc]];vz.set(0,0,1);vm.src=`media/${x.id}.webp`;vm.alt=x.t;$('#vn').textContent=String(vc+1).padStart(3,'0')+' / '+String(vl.length).padStart(3,'0');$('.vc b').textContent=x.t;$('.vc span').textContent=[x.d,x.r].filter(Boolean).join(', ');const o=$('#vo');o.hidden=!x.u;if(x.u)o.href=x.u;
 const leave=f=>()=>{vw.close();f()};$('#vf').replaceChildren(h('small',{},[x.k,x.d].filter(Boolean).join(', ')),h('h2',{},x.t),h('p',{},x.c),x.l?h('p',{},'רמת ודאות: '+x.l):'',...(x.who.length?[h('h3',{},'אנשים קשורים'),...x.who.map(i=>h('button',{class:'fr',on:leave(()=>go(i))},av(i),P[i].n))]:[]),h('h3',{},'מקור וזכויות'),h('p',{},x.r||'לא צוין'),x.u?h('a',{href:x.u,rel:'noopener',target:'_blank'},'לדף המקור'):'',...(x.rel.length?[h('h3',{},'עוד על '+x.g),...x.rel.map(n=>h('button',{class:'fr',on:()=>{if(!vl.includes(n))vl=D.map((_,k)=>k);vc=vl.indexOf(n);show()}},h('img',{class:'t',src:`media/${D[n].id}-t.webp`,alt:''}),D[n].t))]:[]));$('#vf').scrollTop=0}
const step=d=>{vc=(vc+d+vl.length)%vl.length;show()};$('#vp').onclick=()=>step(-1);$('#vq').onclick=()=>step(1);$('#vx').onclick=()=>vw.close();$('#vi').onclick=e=>{e.currentTarget.classList.toggle('on',vw.classList.toggle('inf'));vz.set(0,0,1)};
vw.addEventListener('keydown',e=>{if(e.key=='ArrowLeft')step(1);if(e.key=='ArrowRight')step(-1)});vw.addEventListener('close',()=>{const x=decodeURIComponent(location.hash.slice(1));if(D.some(d=>d.id==x))history.replaceState(null,'','#'+tab)});
let sx=0,sn=0;vs.addEventListener('touchstart',e=>{sx=e.touches[0].clientX;sn=e.touches.length},{passive:true});vs.addEventListener('touchend',e=>{const d=e.changedTouches[0].clientX-sx;if(sn==1&&vz.s.k<1.02&&Math.abs(d)>60)step(d>0?1:-1)});
document.addEventListener('click',e=>{const b=e.target.closest('[data-doc]');if(b)view(+b.dataset.doc,(b.closest('.read,#v-saga')?$$('[data-doc]',b.closest('.read,#v-saga')):[b]).map(x=>+x.dataset.doc))});

/* ציר הזמן */
const tl=$('#tl');let tm='s';
function drawTl(){if(tm=='s')tl.replaceChildren(...T.map((x,n)=>{const d=D[x.d];return h('li',{class:'t',id:'e'+n},h('div',{class:'yy'+(x.y.length>5?' lg':'')},x.y),h('div',{class:'dt'}),h('div',{class:'ph'},h('button',{'aria-label':d.t,on:()=>view(x.d,T.map(t=>t.d))},h('img',{src:`media/${d.id}-t.webp`,width:d.w,height:d.h,alt:d.t,loading:'lazy',style:`--r:${[-1.4,1.1,-.6,1.6][n%4]}deg`}))),h('div',{class:'tx'},h('h2',{},x.h),h('p',{},x.t),x.who.length?h('div',{class:'who'},...x.who.map(i=>h('button',{on:()=>go(i)},av(i),P[i].n))):h('a',{class:'more',href:x.u},x.l)))}));
 else{const y1=s=>{const m=(s||'').match(/1[5-9]\d\d|20[0-2]\d/);return m&&+m[0]},o=[];T.forEach((x,n)=>o.push([y1(x.y),x.h,'','סיפור',()=>{seg('tl','s');go('e'+n)}]));for(const i in P){const y=y1(P[i].y);if(y)o.push([y,P[i].n,P[i].y,'אדם',()=>go(i)])}D.forEach((x,n)=>{const y=y1(x.d);if(y)o.push([y,x.t,x.d,'מסמך',()=>view(n)])});o.sort((a,b)=>a[0]-b[0]);let l=0;tl.replaceChildren(...o.map(([y,t,s,k,f])=>{const r=h('li',{},h('button',{class:'a',on:f},h('b',{},y==l?'':y),h('span',{},t,s?h('small',{},s):''),h('i',{},k)));l=y;return r}))}}

/* מפה */
const map=$('#map'),pins=$('#pins');let mz,MR;const mx=lo=>(lo+90)*10,my=la=>(100-Math.log(Math.tan(Math.PI/4+la*Math.PI/360))*180/Math.PI)*10;
const REG={b:[22.2,51.6,33.2,55],i:[33.6,31.4,36.5,33.4],w:[-74,27,38,58]};
async function drawMap(){if(!window.MAP)await script('map.js');if(MR)return;MR=sv('g',{},map);[['la','land'],['bo','borders'],['lk','lakes'],['rv','rivers']].forEach(([c,k])=>sv('path',{class:c,d:MAP[k]},MR));
 L.forEach(l=>{const n=l.p.length+l.d.length;l.c=n;l.b=h('button',{'aria-label':l.n,style:`--s:${n>40?38:n>12?32:n>4?27:22}px`,on:()=>go('m-'+l.id)},h('i',{},n||''),h('span',{},l.n));pins.append(l.b)});L.sort((a,b)=>b.c-a.c);
 mz=panzoom($('#v-mekomot'),{min:()=>Math.max(innerHeight/(my(-10)-my(76)),innerWidth/1500),max:()=>220,draw:s=>{s.x=Math.min(-20*s.k,Math.max(innerWidth-1520*s.k,s.x));s.y=Math.min(-my(76)*s.k,Math.max(innerHeight-my(-10)*s.k,s.y));MR.setAttribute('transform',`translate(${s.x} ${s.y}) scale(${s.k})`);const used=[];L.forEach(l=>{const x=mx(l.lo)*s.k+s.x,y=my(l.la)*s.k+s.y,w=l.n.length*4.2+8,hit=(q)=>used.some(u=>q[0]<u[2]&&q[2]>u[0]&&q[1]<u[3]&&q[3]>u[1]),dot=[x-13,y-13,x+13,y+13],lab=[x-w,y+12,x+w,y+36],hd=hit(dot)&&!l.b.matches('.on');l.b.style.visibility=hd?'hidden':'';if(!hd){const nl=hit(lab);l.b.classList.toggle('nl',nl);used.push(dot);if(!nl)used.push(lab)}l.b.style.transform=`translate(${x}px,${y}px)`});out('mekomot',s.k/28)}});region('b',0)}
function region(r,ms){const [a,b,c,d]=mob()&&r=='b'?[26,52.2,32.9,54.6]:mob()&&r=='w'?[-4,29,40,59]:REG[r],w=innerWidth,H=innerHeight-(mob()?210:150),X0=mx(a),X1=mx(c),Y0=my(d),Y1=my(b),k=Math.max(innerHeight/(my(-10)-my(76)),w/1500,Math.min(w/(X1-X0),H/(Y1-Y0)));mz.fly(w/2-(X0+X1)/2*k,(mob()?115:80)+H/2-(Y0+Y1)/2*k,k,ms)}
function place(id){const l=L.find(x=>x.id==id);$$('.on',pins).forEach(b=>b.classList.remove('on'));if(!l)return;l.b.classList.add('on');const k=Math.max(mz.s.k,30);mz.fly((mob()?innerWidth/2:(innerWidth+500)/2)-mx(l.lo)*k,innerHeight/2-my(l.la)*k,k);
 panel(h('div',{class:'hd'},h('div',{},h('h2',{},l.n),h('p',{},[l.p.length&&(l.p.length==1?'אדם אחד':l.p.length+' אנשים'),l.d.length&&(l.d.length==1?'פריט אחד בארכיון':l.d.length+' פריטים בארכיון')].filter(Boolean).join(', ')))),l.i?h('p',{},l.i):'',l.m!=null?h('button',{class:'pmap','aria-label':'פתיחת המפה בגדול',on:()=>view(l.m,[l.m])},h('img',{src:`media/${D[l.m].id}.webp`,alt:D[l.m].t,loading:'lazy'}),h('span',{},'מפת נשויז היום, ועקבות המשפחה')):'',...(l.d.length?[h('h3',{},'מהארכיון'),thumbs(l.d)]:[]),...l.r.map(([t,x,s],n)=>h('details',{class:'p',...(n==0&&!l.i?{open:''}:{})},h('summary',{},t,icon('<path d="M6 9.5l6 6 6-6"/>')),h('div',{class:'b'},h('p',{},x),...(s.length?[h('span',{class:'s'},'מקור: ',...s.flatMap(([a,u],k)=>[k?', ':'',h('a',{href:u,rel:'noopener',target:'_blank'},a)]))]:[])))),...(l.p.length?[h('h3',{},'מי קשור למקום'),h('p',{class:'lb'},'אנשים שהמקום מוזכר בסיפור שלהם'),...l.p.map(i=>row(i))]:[]))}

/* קריאה */
const vsip=$('#v-sipur'),tick=$('#tick');let rd='sipur';
function read(r){rd=r;$$('.read').forEach(x=>x.hidden=x.dataset.r!=r);const cs=$$(`.read[data-r=${r}] .chap`);tick.replaceChildren(...cs.map(c=>h('a',{href:'#'+c.id},h('span',{},c.dataset.t))));spy()}
function spy(){const cs=$$(`.read[data-r=${rd}] .chap`);let k=0;cs.forEach((c,n)=>{if(c.getBoundingClientRect().top<innerHeight*.4)k=n});$$('a',tick).forEach((a,n)=>a.classList.toggle('on',n==k))}
vsip.addEventListener('scroll',()=>requestAnimationFrame(spy),{passive:true});$('#pr').onclick=()=>{$$('img[loading=lazy]',vsip).forEach(i=>i.loading='eager');Promise.race([Promise.all($$(`.read[data-r=${rd}] img`).map(i=>i.decode().catch(()=>{}))),new Promise(r=>setTimeout(r,6000))]).then(()=>print())};

/* הסיפור: הפנינים בסרגל מתמלאות עם הקריאה */
const vsg=$('#v-saga'),nks=$$('.nk a'),schs=$$('.sch');const thread=()=>{let k=-1;schs.forEach((c,n)=>{if(c.getBoundingClientRect().top<innerHeight*.45)k=n});nks.forEach((a,n)=>{a.classList.toggle('in',n<=k);a.classList.toggle('on',n==k)});document.body.classList.toggle('past',vsg.scrollTop>innerHeight*.9)};vsg.addEventListener('scroll',()=>requestAnimationFrame(thread),{passive:true});

/* סרגלים */
const Z={arkhion:1,zman:1};function out(t,k){const o=$(`.tools [data-for=${t}] output`);if(o)o.textContent=Math.round(k*100)+'%'}
$$('.zm button').forEach(b=>b.onclick=()=>{const u=+b.dataset.z>0;if(b.closest('#vw'))return vz.by(u?1.5:1/1.5,null,null,250);if(tab=='ilan')fz.by(u?1.4:1/1.4,null,null,250);else if(tab=='mekomot')mz.by(u?1.6:1/1.6,null,null,250);else if(tab=='arkhion'){const c=+getComputedStyle(gal).getPropertyValue('--c');gc=Math.max(2,Math.min(10,c+(u?-1:1)));gal.style.setProperty('--c',gc);out(tab,6/gc)}else{Z.zman=Math.max(.7,Math.min(1.6,Z.zman+(u?.1:-.1)));tl.style.zoom=Z.zman;out(tab,Z.zman)}});
$$('.fs').forEach(b=>b.onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen&&document.documentElement.requestFullscreen());
function seg(n,v){const s=$(`[data-seg=${n}]`);$$('button',s).forEach(b=>b.classList.toggle('on',b.dataset.v==v));if(n=='gal'){gm=v;drawGal()}if(n=='tl'){tm=v;drawTl()}if(n=='map')region(v);if(n=='read')read(v)}
$$('[data-seg] button').forEach(b=>b.onclick=()=>{const n=b.parentNode.dataset.seg,v=b.dataset.v;if(n=='read')return go(v);seg(n,v);if(n!='map')$('#v-'+tab).scrollTop=0});

/* ניווט */
let tab=null;const TABS=['ilan','saga','podcast','arkhion','zman','mekomot','sipur','kesher'];
async function open(t){if(t!=tab){tab=t;document.body.dataset.tab=t;TABS.forEach(x=>$('#v-'+x).hidden=x!=t);$$('.tabs a').forEach(a=>{const o=a.hash=='#'+t;a.classList.toggle('on',o);o?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current')});$$('[data-for]').forEach(d=>d.hidden=d.dataset.for!=t);tip.hidden=true;
 if(t=='ilan'){if(!FG.firstChild){drawFan();fitFan(0)}}if(t=='arkhion'&&!gal.firstChild)drawGal();if(t=='zman'&&!tl.firstChild)drawTl();if(t=='sipur'&&!tick.firstChild)read('sipur');if(t=='arkhion')out(t,6/+getComputedStyle(gal).getPropertyValue('--c'))}
 if(t=='kesher')drawKesher();if(t=='mekomot')await drawMap()}
async function route(){let x=decodeURIComponent(location.hash.slice(1))||'ilan';if(x=='q-dudi')x='f-david';if(vw.open)vw.close();if(sd.open)sd.close();
 if(P[x]||x=='dor-4'){const i=P[x]?x:DATA.me[5];if(!tab)await open('ilan');person(i);mark(i);if(tab=='ilan'&&node[i])toNode(i);cur=i;return}
 pan.hidden=true;mark();$$('.on',pins).forEach(b=>b.classList.remove('on'));cur=null;
 if(x=='ktavim'||x=='mekhkar'||x=='sipur'){await open('sipur');seg('read',x);vsip.scrollTop=0;return}
 if(TABS.includes(x)){await open(x);return}
 if(/^pod-[1-4]$/.test(x)){await open('podcast');shw(+x[4],true);document.getElementById(x).scrollIntoView();return}
 if(/^sg-\d+$/.test(x)){await open('saga');document.getElementById(x).scrollIntoView();return}
 if(x.startsWith('m-')){await open('mekomot');place(x.slice(2));return}
 if(/^e\d+$/.test(x)){await open('zman');if(tm!='s')seg('tl','s');const t=document.getElementById(x);t&&t.scrollIntoView({block:'center'});return}
 const d=D.findIndex(q=>q.id==x);if(d>=0){if(!tab)await open('arkhion');view(d);return}
 const t=document.getElementById(x);if(t&&t.closest('.read')){await open('sipur');seg('read',t.closest('.read').dataset.r);$$('.p.hit').forEach(q=>q.classList.remove('hit'));for(let q=t;q;q=q.parentElement)if(q.tagName=='DETAILS')q.open=true;if(t.matches('.p'))t.classList.add('hit');requestAnimationFrame(()=>t.scrollIntoView({block:t.matches('.p')?'center':'start'}));return}
 await open(tab||'ilan')}

/* חיפוש */
const sd=$('#sd'),sq=$('#sq'),sr=$('#sr'),norm=s=>s.replace(/[\u0591-\u05c7]/g,'').replace(/[׳״'"`]/g,'').replace(/־/g,' ');let ld;
const load=()=>ld||(ld=script('search.js').then(()=>SRCH.forEach(x=>{x[5]=norm(x[1]);x[6]=norm(x[1]+' '+x[2]+' '+x[3])})));
function idle(){sr.replaceChildren(h('p',{},'חיפוש בשמות, בסיפורים, במסמכים, במקומות ובמחקר'),h('div',{class:'sg'},...['רבי נח','אדלשטיין','ברכה','מלסטובקה','נשויז','קרול','בוסטון','הרב קוק'].map(w=>h('button',{on:()=>{sq.value=w;find()}},w))))}
async function find(){const v=norm(sq.value.trim());if(v.length<2)return idle();await load();if(norm(sq.value.trim())!=v)return;const ws=v.split(/\s+/),hs=SRCH.map(x=>{if(!ws.every(w=>x[6].includes(w)))return null;let s=ws.every(w=>x[5].includes(w))?10:0;if(x[5].startsWith(v))s+=6;if(x[5].includes(v))s+=3;s+={'אדם':3,'מקום':2,'כתבים':1.5,'מסמך':1}[x[0]]||0;return[s,x]}).filter(Boolean).sort((a,b)=>b[0]-a[0]);
 sr.replaceChildren(h('p',{},hs.length?(hs.length==1?'תוצאה אחת':hs.length+' תוצאות')+(hs.length>60?', מוצגות 60 הראשונות':''):'לא נמצא. כדאי לנסות מילה אחת, או כתיב אחר.'),...hs.slice(0,60).map(([,x])=>{const w=sq.value.trim().split(/\s+/)[0],i=x[3].indexOf(w);return h('a',{class:'ht',href:x[4],on:e=>{e.preventDefault();sd.close();go(x[4].slice(1))}},h('small',{},x[0]+(x[2]?', '+x[2]:'')),h('b',{},x[1]),i>=0?h('span',{},(i>50?'…':'')+x[3].slice(Math.max(0,i-50),i),h('mark',{},w),x[3].slice(i+w.length,i+w.length+90)+'…'):'')}));sr.scrollTop=0}
$('#so').onclick=()=>{sd.showModal();sq.focus();sq.select();load();sq.value?find():idle()};$('#sx').onclick=()=>sd.close();sq.oninput=find;sd.onclick=e=>{if(e.target==sd)sd.close()};
addEventListener('keydown',e=>{if(e.key=='/'&&!/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)&&!vw.open){e.preventDefault();$('#so').click()}if(e.key=='Escape'&&!pan.hidden&&!vw.open&&!sd.open)shut()});
addEventListener('hashchange',route);let rw=innerWidth;addEventListener('resize',()=>{if(innerWidth==rw)return;rw=innerWidth;if(FG.firstChild){drawFan();mark(cur);if(tab=='ilan')fitFan(0)}});
// מונה כניסות: מספר אקראי שנשמר במכשיר, בלי שם. פירוט במדיניות הפרטיות
function bikur(){if(navigator.webdriver||document.hidden)return;try{let i=localStorage.bikur;if(!/^[a-f0-9]{24}$/.test(i||''))i=localStorage.bikur=[...crypto.getRandomValues(new Uint8Array(12))].map(x=>x.toString(16).padStart(2,'0')).join('');fetch('api/bikur',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id:i}),keepalive:true}).catch(()=>{})}catch(e){}}
bikur();document.addEventListener('visibilitychange',bikur);
/* פודקאסט: נגן אחד לארבעת הפרקים, ממשיך גם כשעוברים מסך, וזוכר איפה עצרו */
const pa=$('#pa'),mini=$('#mini'),eps=$$('.ep'),KEY='yuchsin-pod';let PM={};try{PM=JSON.parse(localStorage[KEY]||'{}')}catch{}PM.at=PM.at||{};
const mt=s=>(s=Math.max(0,Math.floor(s)),Math.floor(s/60)+':'+String(s%60).padStart(2,'0')),keep=()=>{try{localStorage[KEY]=JSON.stringify(PM)}catch{}};
let en=0,want=null,drag=false,saved=0;const ep=n=>eps[n-1],pos=n=>PM.at[n]||0;
function shw(n,o){eps.forEach((x,k)=>{const y=k==n-1&&o;$('.eb',x).hidden=!y;$('.et',x).setAttribute('aria-expanded',y)})}
function pdraw(n){const x=ep(n),t=n==en&&want==null&&pa.readyState?pa.currentTime:pos(n),d=+x.dataset.d,r=$('input',x);if(!(drag&&n==en)){r.value=t;r.style.setProperty('--p',t/d*100+'%');$('.a',x).textContent=mt(t)}r.setAttribute('aria-valuetext',mt(t)+' מתוך '+mt(d));
 let c=null;$$('.ch button',x).forEach(b=>{if(+b.dataset.at<=t+.3)c=b;b.classList.remove('on')});if(c&&n==en)c.classList.add('on');
 $('.es',x).textContent=PM.at[n]===0?'הושמע':t>20?'נשארו '+Math.max(1,Math.round((d-t)/60))+' דק׳':Math.round(d/60)+' דקות';
 if(n==en){$('b',mini).textContent='פרק '+n+': '+$('h2',x).textContent;$('span',mini).textContent=(c?$('span',c).textContent+', ':'')+mt(t)}}
function pbtn(){const on=!pa.paused;eps.forEach((x,k)=>{const b=$('.pb',x),o=on&&k==en-1;b.classList.toggle('playing',o);b.setAttribute('aria-label',(o?'עצירת פרק ':'השמעת פרק ')+(k+1)+', '+$('h2',x).textContent)});$('.pb',mini).classList.toggle('playing',on);const g=$('.go'),l=PM.last;g.classList.toggle('playing',on);$('span',g).textContent=on?'עצירה':l?'להמשיך בפרק '+l+(pos(l)>20?', מ־'+mt(pos(l)):''):'להתחיל מהפרק הראשון'}
function pplay(n,at){if(n!=en){en=n;pa.src='podcast/perek-'+n+'.mp3';want=at!=null?at:pos(n);pa.playbackRate=pa.defaultPlaybackRate=PM.rate||1}else if(at!=null){if(pa.readyState)pa.currentTime=at;else want=at}
 PM.last=n;PM.at[n]=want!=null?want:pa.currentTime;keep();mini.hidden=false;if(want!=null&&pa.readyState){pa.currentTime=want;want=null}const p=pa.play();p&&p.catch(()=>{});
 if('mediaSession'in navigator)navigator.mediaSession.metadata=new MediaMetadata({title:'פרק '+n+': '+$('h2',ep(n)).textContent,artist:'משפחת מובשוביץ',album:'מקום הימצאו אינו ידוע'});eps.forEach((_,k)=>pdraw(k+1))}
const ptog=n=>n==en&&!pa.paused?pa.pause():pplay(n),pskip=s=>{if(en)pplay(en,Math.max(0,Math.min(+ep(en).dataset.d-1,(want!=null?want:pa.currentTime)+s)))};
pa.addEventListener('loadedmetadata',()=>{if(want!=null){pa.currentTime=want;want=null}});
pa.addEventListener('timeupdate',()=>{if(want!=null||!en||pa.ended)return;PM.at[en]=pa.currentTime;if(Math.abs(pa.currentTime-saved)>4){saved=pa.currentTime;keep()}pdraw(en)});
['play','pause'].forEach(v=>pa.addEventListener(v,()=>{keep();pbtn()}));
pa.addEventListener('ended',()=>{const n=en;PM.at[n]=0;PM.last=n<4?n+1:1;keep();if(n<4){if(tab=='podcast')shw(n+1,true);pplay(n+1,pos(n+1))}else{pdraw(n);pbtn()}});
pa.addEventListener('error',()=>{if(en){$('.es',ep(en)).textContent='הפרק לא נטען. כדאי לנסות שוב.';$('span',mini).textContent='הפרק לא נטען';en=0;pbtn()}});
eps.forEach((x,k)=>{const n=k+1,r=$('input',x);$('.et',x).onclick=()=>shw(n,$('.eb',x).hidden);$('.pb',x).onclick=()=>{if(!(n==en&&!pa.paused))shw(n,true);ptog(n)};
 r.oninput=()=>{drag=n==en;r.style.setProperty('--p',r.value/r.max*100+'%');$('.a',x).textContent=mt(r.value)};r.onchange=()=>{drag=false;if(n==en){if(pa.readyState)pa.currentTime=+r.value;else want=+r.value}PM.at[n]=+r.value;keep();pdraw(n);pbtn()};
 $$('.ch button',x).forEach(b=>b.onclick=()=>pplay(n,+b.dataset.at));$$('.sk',x).forEach(b=>b.onclick=()=>{if(n==en)pskip(+b.dataset.s);else pplay(n,Math.max(0,pos(n)+ +b.dataset.s))});
 $('.sp1',x).onclick=()=>{const R=[1,1.25,1.5,.8];PM.rate=R[(R.indexOf(PM.rate||1)+1)%4];pa.playbackRate=pa.defaultPlaybackRate=PM.rate;keep();$$('.sp1').forEach(b=>b.textContent='×'+PM.rate)};pdraw(n)});
$$('.sp1').forEach(b=>b.textContent='×'+(PM.rate||1));$('.go').onclick=()=>{if(!pa.paused)return pa.pause();const n=en||PM.last||1;shw(n,true);pplay(n)};
$('.pb',mini).onclick=()=>en&&ptog(en);$('#mx').onclick=()=>{pa.pause();mini.hidden=true};$('a',mini).onclick=()=>en&&shw(en,true);
if('mediaSession'in navigator)for(const[a,f]of[['play',()=>en&&pplay(en)],['pause',()=>pa.pause()],['seekbackward',()=>pskip(-15)],['seekforward',()=>pskip(30)],['previoustrack',()=>en>1&&pplay(en-1)],['nexttrack',()=>en&&en<4&&pplay(en+1)]])try{navigator.mediaSession.setActionHandler(a,f)}catch{}
pbtn();

/* צור קשר ותוספות מהמשפחה. שום תוספת לא מתפרסמת לפני אישור של עמיחי (server/) */
const kf=$('#kf'),KW=$('#kw');let TS=[];
const tosafot=fetch('api/tosafot').then(r=>r.ok?r.json():[]).then(x=>TS=x).catch(()=>[]);
const tcard=(x,t)=>h('div',{class:'kt'},t&&x.about?h('b',{},x.about):'',x.text?h('p',{},x.text):'',...x.files.map(f=>h('a',{href:'api/file/'+f,target:'_blank',rel:'noopener'},h('img',{src:'api/file/'+f,alt:'תמונה ששלח בן משפחה',loading:'lazy'}))),h('small',{},'נוסף על ידי '+x.name));
function extras(i){const b=h('div');tosafot.then(()=>{const l=TS.filter(x=>x.who==i);if(l.length)b.append(h('h3',{},'תוספות מהמשפחה'),...l.map(x=>tcard(x)))});b.append(h('button',{class:'pa2',on:()=>{pre=i;go('kesher')}},'יש לי תיקון או תוספת'));return b}
let pre='';
function drawKesher(){if(KW.options.length<2){KW.append(...Object.keys(P).map(i=>[P[i].n,i]).sort((a,b)=>a[0].localeCompare(b[0],'he')).map(([n,i])=>h('option',{value:i},n)));tosafot.then(()=>{const l=TS.filter(x=>!P[x.who]);if(l.length)$('#kl').append(h('h2',{},'תוספות מהמשפחה'),...l.map(x=>tcard(x,1)))})}
 if(pre){kf.kind.value='tikun';KW.value=pre;pre=''}ks()}
function ks(){const k=kf.kind.value,m=k=='kesher';$('#kwl').hidden=m;$('#kfl').hidden=m;$('#ktl').textContent={kesher:'ההודעה',tikun:'מה לתקן?',adam:'מי חסר, ואיך הוא קשור למשפחה?',sipur:'הסיפור או הזיכרון',tmuna:'מה רואים בתמונה?'}[k];$('#kno').textContent=m?'ההודעה מגיעה לעמיחי בלבד ולא מתפרסמת.':'עמיחי קורא כל תוספת לפני שהיא עולה לאתר. אם היא תאושר, השם שלך יופיע לידה. פרטי הקשר לא יוצגו.';$('.kb',kf).textContent=m?'שליחת ההודעה':'שליחה לאישור'}
const kfn=()=>{const n=kf.files.files.length;$('#kfn').textContent=n?(n==1?'נבחרה תמונה אחת':'נבחרו '+n+' תמונות'):'בחירת תמונות'};
kf.onchange=e=>{if(e.target.name=='kind')ks();if(e.target.id=='kfi')kfn()};
/* הקטנה בדפדפן: מסירה גם את המיקום ששמור בתמונה */
const shrink=async f=>{const b=await createImageBitmap(f,{imageOrientation:'from-image'}),k=Math.min(1,2200/Math.max(b.width,b.height)),c=h('canvas',{width:Math.round(b.width*k),height:Math.round(b.height*k)});const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);g.drawImage(b,0,0,c.width,c.height);return c.toDataURL('image/jpeg',.86)};
kf.onsubmit=async e=>{e.preventDefault();const er=$('.ke',kf),bt=$('.kb',kf),k=kf.kind.value,m=k=='kesher',fs=m?[]:[...kf.files.files];er.textContent='';
 if(!kf.elements.name.value.trim()){er.textContent='צריך לכתוב שם.';kf.elements.name.focus();return}
 if(!kf.text.value.trim()&&!fs.length){er.textContent='צריך לכתוב משהו, או לצרף תמונה.';kf.text.focus();return}
 if(fs.length>4){er.textContent='אפשר לצרף עד ארבע תמונות בכל פעם.';return}
 bt.disabled=true;const was=bt.textContent;bt.textContent='שולח';
 try{let im;try{im=await Promise.all(fs.map(shrink))}catch{throw Error('לא הצלחתי לפתוח את אחת התמונות. אפשר לשמור אותה בפורמט אחר ולנסות שוב.')}
  const r=await fetch('api/shlach',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({kind:k,name:kf.elements.name.value,contact:kf.contact.value,who:m?'':KW.value,about:!m&&KW.value?P[KW.value].n:'',text:kf.text.value,files:im,atar:kf.atar.value})}).catch(()=>{throw Error('אין חיבור. הטקסט נשאר כאן, ואפשר לנסות שוב.')});
  const j=await r.json().catch(()=>({}));if(!r.ok)throw Error(j.e||'השליחה לא הצליחה. אפשר לנסות שוב.');
  kf.text.value='';kf.files.value='';kfn();kf.hidden=true;const ok=$('#kok');ok.hidden=false;$('p',ok).textContent=m?'ההודעה נשלחה לעמיחי.':'התוספת נשלחה, ותעלה לאתר אחרי אישור.';ok.focus();$('#v-kesher').scrollTop=0}
 catch(x){er.textContent=x.message}bt.disabled=false;bt.textContent=was};
$('#kag').onclick=()=>{$('#kok').hidden=true;kf.hidden=false};

route();
// נגן אחד בכל רגע, ונעצר כשסוגרים את הכרטיס או עוברים מסך
document.addEventListener('play',e=>{const a=e.target;document.querySelectorAll('audio').forEach(x=>x!==a&&x.pause());if(a.id=='pa')return;const t=setInterval(()=>{if(a.paused)clearInterval(t);else if(!a.isConnected||!a.getClientRects().length)a.pause()},400)},true);
