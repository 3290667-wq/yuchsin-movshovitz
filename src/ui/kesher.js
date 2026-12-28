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
