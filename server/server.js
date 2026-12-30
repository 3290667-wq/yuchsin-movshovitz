// טפסים של אתר המשפחה: צור קשר, הצעת תוספת, ומסך אישור לעמיחי. בלי תלויות.
// נתונים: ~/yuchsin-data (מחוץ לגיט). דבר לא מתפרסם לפני אישור.
const http=require('http'),fs=require('fs'),path=require('path'),crypto=require('crypto'),os=require('os'),{spawn}=require('child_process');
const PORT=+process.env.PORT||3078,DIR=process.env.DATA_DIR||path.join(os.homedir(),'yuchsin-data'),UP=path.join(DIR,'uploads'),DB=path.join(DIR,'items.json');
const KEY=(process.env.ADMIN_KEY||fs.readFileSync(path.join(os.homedir(),'.secrets/yuchsin-admin.key'),'utf8')).trim(),SITE='https://movshovitz.achvata.com';
fs.mkdirSync(UP,{recursive:true,mode:0o700});
let items=fs.existsSync(DB)?JSON.parse(fs.readFileSync(DB,'utf8')):[];
const save=()=>{fs.writeFileSync(DB+'.tmp',JSON.stringify(items,null,1),{mode:0o600});fs.renameSync(DB+'.tmp',DB)};
// קוד כניסה קצר (30.12.2026). העוגייה נגזרת מהמפתח הארוך ולא ממנו, ואחרי 40 טעויות ביממה מכל הכתובות יחד הוא ננעל; המפתח הארוך ממשיך לעבוד.
const PINF=path.join(os.homedir(),'.secrets/yuchsin-admin.pin'),PIN=process.env.ADMIN_PIN||(fs.existsSync(PINF)?fs.readFileSync(PINF,'utf8').trim():'');
let bad=0;setInterval(()=>{bad=0},864e5).unref();
const sha=s=>crypto.createHash('sha256').update(s).digest(),same=(a,b)=>crypto.timingSafeEqual(sha(String(a)),sha(String(b)));
const SESS=crypto.createHmac('sha256',KEY).update('session-v1').digest('hex');
const admin=r=>same((/(?:^|; )ya=([^;]+)/.exec(r.headers.cookie||'')||[])[1]||'',SESS);
const send=(res,c,b,h={})=>{const j=typeof b=='object'&&!Buffer.isBuffer(b);res.writeHead(c,{'Content-Type':j?'application/json; charset=utf-8':'text/html; charset=utf-8','Cache-Control':'no-store','X-Content-Type-Options':'nosniff',...h});res.end(j?JSON.stringify(b):b)};
const hits=new Map();setInterval(()=>hits.clear(),36e5).unref();
const limited=(r,k,n)=>{const id=k+(r.headers['x-real-ip']||'');const v=(hits.get(id)||0)+1;hits.set(id,v);return v>n};
const body=(r,max)=>new Promise((ok,no)=>{const a=[];let n=0;r.on('data',c=>{n+=c.length;if(n>max){no(new Error('big'));r.destroy()}else a.push(c)});r.on('end',()=>{try{ok(JSON.parse(Buffer.concat(a)))}catch(e){no(e)}});r.on('error',no)});
const S=(v,n)=>String(v??'').replace(/[\u0000-\u0008\u000b-\u001f]/g,'').trim().slice(0,n);
const EXT=b=>b[0]==0xff&&b[1]==0xd8&&b[2]==0xff?'jpg':b.slice(0,8).toString('hex')=='89504e470d0a1a0a'?'png':b.slice(0,4).toString('latin1')=='RIFF'&&b.slice(8,12).toString('latin1')=='WEBP'?'webp':null;
const KIND={kesher:'הודעה',tikun:'תיקון',adam:'אדם חסר',sipur:'סיפור או זיכרון',tmuna:'תמונה או מסמך'};
function notify(it){if(process.env.NO_MAIL)return;
 const t=`${it.kind=='kesher'?'הודעה חדשה':'תוספת חדשה ממתינה לאישורך'} באתר המשפחה.\n\nמאת: ${it.name}\nסוג: ${KIND[it.kind]}${it.about?'\nעל: '+it.about:''}${it.contact?'\nליצירת קשר: '+it.contact:''}\n\n${it.text}\n\n${it.files.length?'צורפו תמונות: '+it.files.length+'\n\n':''}לצפייה ולאישור: ${SITE}/ishur/`;
 const p=spawn(path.join(os.homedir(),'bin/send-mail'),['--to','3290667@gmail.com','--subject',`אתר המשפחה: ${KIND[it.kind]} מאת ${it.name.replace(/\s+/g,' ')}`],{stdio:['pipe','ignore','pipe']});
 p.stderr.on('data',d=>console.error('mail',String(d).slice(0,300)));p.on('error',e=>console.error('mail',e.message));p.on('close',c=>c&&console.error('mail exit',c,it.id));p.stdin.end(t)}
const bik=require('./bikurim');
http.createServer(async(q,r)=>{try{
 const u=new URL(q.url,'http://x'),p=u.pathname;
 if(q.method=='GET'&&p=='/api/tosafot')return send(r,200,items.filter(x=>x.status=='ok').map(x=>({id:x.id,who:x.who,about:x.about,kind:x.kind,text:x.text,name:x.name,files:x.files,at:x.okAt.slice(0,10)})));
 let m=/^\/api\/file\/([a-f0-9]{24}\.(jpg|png|webp))$/.exec(p);
 if(q.method=='GET'&&m){const it=items.find(x=>x.files.includes(m[1]));if(!it||it.status!='ok'&&!admin(q))return send(r,404,{});return send(r,200,fs.readFileSync(path.join(UP,m[1])),{'Content-Type':'image/'+(m[2]=='jpg'?'jpeg':m[2])})}
 if(q.method=='POST'&&q.headers['sec-fetch-site']&&q.headers['sec-fetch-site']!='same-origin')return send(r,403,{e:'הבקשה נחסמה'});
 if(q.method=='POST'&&p=='/api/bikur'){if(limited(q,'b',400)||/bot|crawl|spider|headless|preview/i.test(q.headers['user-agent']||''))return send(r,200,{});const b=await body(q,300);if(/^[a-f0-9]{24}$/.test(b.id||''))bik.hit(b.id,admin(q));return send(r,200,{})}
 if(q.method=='POST'&&p=='/api/shlach'){
  if(limited(q,'s',12))return send(r,429,{e:'נשלחו הרבה הודעות בזמן קצר. אפשר לנסות שוב בעוד שעה.'});
  const b=await body(q,15e6);if(b.atar)return send(r,200,{ok:1});
  const it={id:crypto.randomBytes(8).toString('hex'),at:new Date().toISOString(),status:'new',kind:KIND[b.kind]?b.kind:'kesher',name:S(b.name,80),contact:S(b.contact,120),who:/^[\w-]{1,60}$/.test(b.who||'')?b.who:'',about:S(b.about,120),text:S(b.text,6000),files:[]};
  if(!it.name)return send(r,400,{e:'חסר שם'});
  const F=(Array.isArray(b.files)?b.files:[]).slice(0,4).map(f=>Buffer.from(String(f).replace(/^data:[^,]*,/,''),'base64'));
  if(!it.text&&!F.length)return send(r,400,{e:'חסר תוכן'});
  if(F.some(x=>!EXT(x)))return send(r,400,{e:'אפשר לצרף רק תמונות'});
  if(items.length>5000||items.filter(x=>x.status=='new').length>400)return send(r,503,{e:'התיבה מלאה. אפשר לפנות במייל.'});
  for(const x of F){const n=crypto.randomBytes(12).toString('hex')+'.'+EXT(x);fs.writeFileSync(path.join(UP,n),x,{mode:0o600});it.files.push(n)}
  items.push(it);save();notify(it);return send(r,200,{ok:1})}
 if(p=='/ishur/'&&q.method=='GET')return send(r,200,fs.readFileSync(path.join(__dirname,'ishur.html')),{'Referrer-Policy':'no-referrer','X-Frame-Options':'DENY'});
 if(p=='/api/knisa'&&q.method=='POST'){if(limited(q,'k',20))return send(r,429,{e:'יותר מדי ניסיונות'});const b=await body(q,2000);const k=b.key||'';if(!same(k,KEY)){if(bad>=40)return send(r,429,{e:'הכניסה בקוד ננעלה ליממה בגלל ניסיונות רבים'});if(!PIN||!same(k,PIN)){bad++;return send(r,401,{e:'הקוד שגוי'})}}return send(r,200,{ok:1},{'Set-Cookie':`ya=${SESS}; Path=/; Max-Age=31536000; HttpOnly; Secure; SameSite=Lax`})}
 if(p.startsWith('/api/ishur')){if(!admin(q))return send(r,401,{e:'צריך להיכנס'});
  if(q.method=='GET'&&p=='/api/ishur/bikurim')return send(r,200,bik.stats());
  if(q.method=='GET')return send(r,200,[...items].reverse());
  const b=await body(q,50000),it=items.find(x=>x.id==b.id);if(!it)return send(r,404,{e:'לא נמצא'});
  if(b.do=='ok'){if(it.kind=='kesher')return send(r,400,{e:'הודעה פרטית לא מתפרסמת'});if(b.text!=null)it.text=S(b.text,6000);if(b.name!=null)it.name=S(b.name,80)||it.name;it.status='ok';it.okAt=new Date().toISOString()}
  else if(b.do=='no')it.status='no';else if(b.do=='done')it.status='done';else if(b.do=='new')it.status='new';
  else if(b.do=='del'){it.files.forEach(f=>fs.rmSync(path.join(UP,f),{force:true}));items=items.filter(x=>x!=it)}
  else return send(r,400,{e:'פעולה לא מוכרת'});
  save();return send(r,200,{ok:1})}
 send(r,404,{})}catch(e){if(!r.headersSent)send(r,e.message=='big'?413:400,{e:e.message=='big'?'הקבצים גדולים מדי':'הבקשה לא תקינה'})}
}).listen(PORT,'127.0.0.1',()=>console.log('yuchsin',PORT));
