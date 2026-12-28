// מונה כניסות: מזהה אקראי לכל מכשיר, בלי שם ובלי כתובת רשת. הרצה ישירה מדפיסה סיכום: node server/bikurim.js
const fs=require('fs'),path=require('path'),os=require('os');
const F=path.join(process.env.DATA_DIR||path.join(os.homedir(),'yuchsin-data'),'bikurim.json'),GAP=18e5,MAX=20000;
const read=()=>fs.existsSync(F)?JSON.parse(fs.readFileSync(F,'utf8')):{since:new Date().toISOString(),v:{}};
const day=t=>new Date(t).toLocaleDateString('en-CA',{timeZone:'Asia/Jerusalem'});
let D;
// כניסה חדשה נספרת אחרי חצי שעה בלי פעילות. own = מכשיר של המנהל, לא נכלל בסיכום.
function hit(id,own,now=Date.now()){D=D||read();let x=D.v[id];if(!x){if(Object.keys(D.v).length>=MAX)return;x=D.v[id]={last:0,d:{}}}
 if(own)x.own=1;if(now-x.last>GAP){const k=day(now);x.d[k]=(x.d[k]||0)+1}x.last=now;
 fs.writeFileSync(F+'.tmp',JSON.stringify(D),{mode:0o600});fs.renameSync(F+'.tmp',F)}
function stats(now=Date.now()){const {since,v}=D||read(),A=Object.values(v).filter(x=>!x.own),days=[];
 for(let i=29;i>=0;i--)days.push(day(now-i*864e5));
 const sum=ks=>{let c=0,p=0;for(const x of A){const n=ks?ks.reduce((s,k)=>s+(x.d[k]||0),0):Object.values(x.d).reduce((s,n)=>s+n,0);c+=n;if(n)p++}return{c,p}};
 return{since,all:sum(),today:sum(days.slice(-1)),week:sum(days.slice(-7)),month:sum(days),back:A.filter(x=>Object.values(x.d).reduce((s,n)=>s+n,0)>1).length,days:days.map(k=>({k,...sum([k])})),own:Object.values(v).length-A.length}}
module.exports={hit,stats};
if(require.main==module){const s=stats(),l=(t,x)=>console.log(`${t}: ${x.c} כניסות, ${x.p} מבקרים שונים`);console.log('נספר מאז '+new Date(s.since).toLocaleString('he-IL',{timeZone:'Asia/Jerusalem'}));l('סך הכול',s.all);l('היום',s.today);l('7 ימים',s.week);l('30 יום',s.month);console.log(`חזרו יותר מפעם אחת: ${s.back}. מכשירי מנהל שלא נספרו: ${s.own}`)}
