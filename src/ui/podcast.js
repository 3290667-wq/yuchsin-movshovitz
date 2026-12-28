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
