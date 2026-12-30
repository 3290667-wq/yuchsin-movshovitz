# בונה את ששת הדפים של האתר מתוך הנתונים. עיצוב: src/ui/app.css, התנהגות: src/ui/app.js
import re,json,pathlib,hashlib
from PIL import Image
import site2,math
from timeline import T
from site2 import e,src,LV,FD,DOCS,IX,th
S=pathlib.Path(__file__).parent;R=S.parent;D=R/'dist';U=S/'ui'
CH='<svg class="ch-i" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 5l6 6 6-6"/></svg>'
AR='<svg class="ar-i" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12H5M11 5l-7 7 7 7"/></svg>'
MG='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg>'
NAV=[('index.html','השושלת'),('anashim.html','האנשים'),('zman.html','ציר הזמן'),('arkhion.html','הארכיון'),('ktavim.html','הכתבים'),('ayarot.html','העיירות'),('mekhkar.html','המחקר')]
TOPIC={'nesvizh':'נשויז והמפקדים','deep-roots':'לפני רבי אליהו ומסורת לכוביץ׳','ateret-yisrael':'«עטרת ישראל» ו«דרכי אבות»','books-old':'«נועם אחים» ו«פועל צדק»','hochman-song':'רבי מרדכי הוכמן והשיר','noach-sons':'בני רבי נח','malastovka':'מלסטובקה','archives':'ארכיונים ותיקים','towns':'עיירות הרבנות','naturalization':'תיקי ההתאזרחות','yosef-eliyahu':'הרב יוסף אליהו וברכה','ye-children':'ילדי הרב יוסף אליהו','daniel-israel':'הרב דניאל והרב ישראל','binyamin-yerucham':'הרב בנימין וירוחם לייב','edelstein':'משפחת אדלשטיין','karol':'משפחת קרול','berman-ellinson':'ברמן, אלינסון, הילביץ ודבורה','ilan':'משפחת אילן, משפחתה של רות מובשוביץ','parallel-dynasties':'שושלות מקבילות וקשרי נישואין','area-families':'מיפוי משפחות האזור','sevev-28-12':'השלמות מ־28 בדצמבר','sevev2-28-12':'משפחות האפט וברמן','sevev3-28-12':'משפחות החתנים והכלות','mishpacha-30-12':'תוספות מבני המשפחה'}
SRCH=[]
def idx(k,t,s,x,u): SRCH.append([k,t,s or '',re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',x or '')).strip(),u])
def clean(b):
    b=' '.join(b) if isinstance(b,list) else str(b or '')
    b=re.sub(r'\s*צילומי[^.]*research/media[^.]*\.png[^.]*\.png\)?\.?','',b)
    b=re.sub(r'(עדכון מכריע מ)?דוח הסוכן( על [^:]{3,40}? קובע)?:?\s*','',b)
    return b.replace('עמיחי הוריד מאוצר החכמה את «נועם אחים» המלא','«נועם אחים» הורד מאוצר החכמה').strip()
def lv(l):
    if not l or l=='מתועד': return ''
    return LV.get(l) or f'<span class="tag est">{e(l)}</span>'
def art(n,w,q=80,crop=None):
    o=D/'art'/f'{n}-{w}.webp';o.parent.mkdir(exist_ok=True)
    im=Image.open(R/'research/art'/(n+'.png')).convert('RGB')
    if crop: im=im.crop(tuple(int(c*(im.width if i%2==0 else im.height)) for i,c in enumerate(crop)))
    h=round(im.height*w/im.width)
    if not o.exists(): im.resize((w,h),Image.LANCZOS).save(o,quality=q)
    return f'art/{o.name}',w,h
def shell(f,title,body,cls=''):
    v=hashlib.md5(b''.join((U/x).read_bytes() for x in('app.css','app.js'))+json.dumps(SRCH).encode()).hexdigest()[:8]
    nav=''.join(f'<a href="{u}"{" aria-current=page" if u==f else ""}>{n}</a>' for u,n in NAV)
    big=''.join(f'<a href="{u}">{n}</a>' for u,n in NAV)
    (D/f).write_text(f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#0d3340"><title>{title}</title><link rel="icon" href="icon.svg" type="image/svg+xml"><link rel="preload" href="fonts/DiukimFrank-Bold.ttf" as="font" type="font/ttf" crossorigin><link rel="stylesheet" href="app.css?{v}"></head><body class="{cls}">
<a class="skip" href="#main">דילוג לתוכן</a>
<header class="bar"><div class="in"><a class="wm" href="index.html">מובשוביץ</a><nav aria-label="ראשי">{nav}</nav><button class="sb" id="so">{MG}<span>חיפוש</span></button><button class="mb" id="mo" aria-expanded="false" aria-controls="mn">תפריט</button></div><div id="mn" hidden>{nav}</div></header>
<main id="main">{body}</main>
<footer><div class="in"><p class="fw">משפחת מובשוביץ</p><nav aria-label="תחתון">{big}</nav><p>נבנה בדצמבר 2026. האיורים נוצרו במחשב ואינם תיעוד. מקור וזכויות של כל תמונה כתובים לצידה בארכיון. נתוני המפה: נחלת הכלל.</p></div></footer>
<dialog id="sd" aria-label="חיפוש"><div class="sh"><input id="sq" type="search" placeholder="שם, עיר, ספר או שנה" aria-label="חיפוש בכל האתר" autocomplete="off"><button id="sx">סגירה</button></div><div id="sr" aria-live="polite"></div></dialog>
<dialog id="lb" aria-label="תעודה"><div class="im"><img alt=""></div><div class="cap"></div></dialog>
<script src="docs.js?{v}" defer></script><script src="app.js?{v}" defer></script></body></html>''')
def top(h,p,img=None,pos='50% 50%'):
    i=f'<img src="{img[0]}" width="{img[1]}" height="{img[2]}" alt="" style="object-position:{pos}">' if img else ''
    return f'<section class="top"><div class="tx"><h1>{h}</h1><p>{p}</p></div>{i}</section>'
def strip(ids):
    q=[th(DOCS[IX[i]]) for i in ids if i in IX]
    if not q: return ''
    if len(q)<=5: return '<div class="ths">'+''.join(q)+'</div>'
    return '<div class="ths">'+''.join(q[:4])+f'</div><details class="more"><summary>{CH}עוד {len(q)-4} תמונות ומסמכים</summary><div class="ths">'+''.join(q[4:])+'</div></details>'
fix=lambda t:t.replace('href="#lifnei"','href="mekhkar.html#lifnei"').replace('הסיפור המלא נמצא בין הטקסטים, תחת «למה עזב רבי נח את סמולוביץ».','<a href="ktavim.html#smolovitz">הסיפור המלא</a>.')
def lineage(G,STRIPS):
    ARTS={'רבי בנימין הלוי':('nesvizh',None,'נשויז, עיר המוצא. איור בהשראת עיירות האזור'),'רבי נח הלוי מובשוביץ':('sled',None,'העגלון גילה שהנוסע נעלם, ורבי נח ישב על ערמת שלג ולמד. איור לפי הסיפור המשפחתי'),'הרב יוסף אליהו מובשוביץ':('ship',(.03,.035,.97,.965),'ההגעה לארץ, 30 ביולי 1934. איור')}
    o='';ix=''
    for i,(c,n,h,y,t,tg,d) in enumerate(G):
        num=n.replace('דור ','') if n.startswith('דור') else ''
        gid='dor-'+(num or 'ilan')
        ix+=f'<a href="#{gid}"><b>{num or "·"}</b>{e(h.split(",")[0].replace(" הלוי","") if num else "משפחת אילן")}</a>'
        ps=re.findall(r'<p>.*?</p>',fix(t),re.S);k=1 if len(ps)>2 else len(ps)
        x=''.join(ps[:k])+(f'<details class="more"><summary>{CH}להמשך הסיפור</summary>{"".join(ps[k:])}</details>' if ps[k:] else '')
        fig=''
        if h in ARTS:
            a,cr,cp=ARTS[h];s,w,hh=art(a,1400,80,cr);fig=f'<figure class="art"><img src="{s}" width="{w}" height="{hh}" alt="{e(cp)}" loading="lazy"><figcaption>{cp}</figcaption></figure>'
        kin=f'<details class="kin"><summary>{CH}{d[0]}</summary><ul>'+''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in d[1])+'</ul></details>' if d else ''
        o+=f'<li class="gen {c}" id="{gid}" data-n="{num}">{fig}<h2>{h}</h2><p class="yrs">{(n+". ") if num else ""}{y}</p>{x}<div class="tags">{tg}</div>{kin}{strip(STRIPS.get(h,[]))}</li>\n'
        idx('שושלת',h,(n+', ' if num else '')+y,t+' '+(' '.join(a+' '+b for a,b in d[1]) if d else ''),f'index.html#{gid}')
    return o,ix
def people():
    N=[0];side=[];hd='האחים של רבי נח'
    root=[];st=[(-1,root)]
    for ln in (S/'tree.txt').read_text().split('\n'):
        if not ln.strip(): continue
        if ln[0]=='#': root.append(('H',ln[1:].strip()));st=[(-1,root)];continue
        dep=len(ln)-len(ln.lstrip());k,sl=ln.strip().split('@')
        p=next((p for p in FD[sl]['people'] if p['name'].startswith(k)),None)
        if not p: print('חסר באילן',ln);continue
        ch=[]
        while st[-1][0]>=dep: st.pop()
        st[-1][1].append(('P',p,ch));st.append((dep,ch));N[0]+=1
    c=[0]
    cnt=lambda ch:sum(1+cnt(x[2]) for x in ch)
    def r(it,path):
        if it[0]=='H':
            path[0]=it[1];side.append(f'<b>{e(it[1])}</b>');return f'<h2>{e(it[1])}</h2>'
        _,p,ch=it;c[0]+=1;i=f'p{c[0]}';n=p['name']
        idx('אדם',n,(p.get('years') or '')+(' | ' if p.get('years') else '')+' ← '.join(path),clean(p.get('bio')),f'anashim.html#{i}')
        if len(path)==1: side.append(f'<a href="#{i}">{e(n)}</a>')
        sub=''.join(r(x,path+[n]) for x in ch);m=cnt(ch)
        return f'<details class="p" id="{i}"><summary>{CH}<span><b>{e(n)}</b><small>{e(p.get("years"))}</small></span>'+(f'<i>{m} במשפחה</i>' if m else '')+f'</summary><div class="b"><p>{e(clean(p.get("bio")))}</p>{lv(p.get("level"))}{src(p.get("sources"))}</div>{f"<div class=ch>{sub}</div>" if sub else ""}</details>'
    pth=[hd];side.append(f'<b>{hd}</b>')
    h=f'<h2>{hd}</h2>'+''.join(r(x,pth) for x in root)
    return h,''.join(side),N[0],root
def fan(tree):
    # עץ בצורת מניפה: כל טבעת דור, כל ענף צבע. מקור: אותו עץ של דף האנשים
    PAL=['#8fb8c4','#b9a48e','#9db6d0','#c9906b','#8fae9b','#a9a3c4','#d0b06a','#7fa7a0','#c59aa0','#94a9b8','#b5b98a']
    def nd(n,y='',u='',ch=None,c=None): return dict(n=n,y=y,u=u,ch=ch or [],c=c)
    R0,R1,R2=[[],[],[]];grp=[R0,R1,R2];g=0;c=[0]
    def cv(it):
        c[0]+=1;p=it[1];k=nd(p['name'],p.get('years') or '',f'anashim.html#p{c[0]}');k['ch']=[cv(x) for x in it[2]];return k
    for it in tree:
        if it[0]=='H': g+=1
        elif g<3: grp[g].append(cv(it))  # הצד של סבתא רות לא יוצא מרבי בנימין
    me=nd('סבא וסבתא','מרדכי שלמה ורות','index.html#dor-3',[nd('אליסף','','index.html#dor-2',[nd('עמיחי','','index.html#dor-1',c='me')],'me')],'me')
    for k in R2:
        if k['n'].startswith('הרב יוסף אליהו'): k['ch'].insert(0,me);k['c']='me'
    for i,k in enumerate(R2):
        if not k['c']: k['c']=PAL[i%len(PAL)]
    ms=nd('רבי מרדכי שלמה הלוי מובשוביץ','1862 עד 1928','index.html#dor-5',R2,'me');R1.insert(2,ms)
    noach=nd('רבי נח הלוי מובשוביץ','נפטר ב־1901','index.html#dor-6',R1,'me');R0.insert(2,noach)
    root=nd('רבי בנימין הלוי','נולד סביב 1799','index.html#dor-7',R0,'me')
    def wt(k,d=0): k['w']=max(sum(wt(x,d+1) for x in k['ch']),9 if d<2 else 4.2 if d<3 else 2.2 if d<4 else 1);return k['w']
    wt(root);RR=[0,92,178,268,400,560,705,790,860];X,Y=940,945;o=[];rows=[]
    P=lambda r,a:(X+r*math.cos(a),Y-r*math.sin(a))
    def sh(n):
        n=re.sub(r'\s*\(.*?\)|, .*$| ל?לבית .*$| לבית .*$','',n);n=re.sub(r'( הלוי)? מובשוביץ$','',n) if len(n.split())>2 else n
        return n.replace(' הלוי','')
    def dr(k,d,a0,a1,col,path):
        col=k['c'] or ({1:'#b3c4c9',2:'#a3bec6'}.get(d,'#9fd0de') if col=='me' else col);i=len(rows);rows.append([k['n'],k['y'],k['u'],path])
        r0,r1=RR[d],RR[d+1];cl='f'+(' me' if col=='me' else '');fill='' if col=='me' else f' style="fill:{col}"'
        if d==0: o.append(f'<g class="{cl}" data-i="{i}"><path d="M{X-r1} {Y}A{r1} {r1} 0 0 1 {X+r1} {Y}Z"/><text x="{X}" y="{Y-44}" style="font-size:23px">רבי בנימין</text><text x="{X}" y="{Y-18}" style="font-size:19px">מנשויז</text></g>')
        else:
            (x0,y0),(x1,y1),(x2,y2),(x3,y3)=P(r0,a0),P(r1,a0),P(r1,a1),P(r0,a1)
            m=(a0+a1)/2;rm=(r0+r1)/2;t=sh(k['n']);arc=(a1-a0)*rm;tx='';dp=r1-r0-12
            w=lambda s,f:len(s)*f*.52
            if d<=2 and arc>70:
                f=min(24,arc/(len(t)*.56) if d<3 else 20);x,y=P(rm,m);ws=t.split(' ');L=[t]
                if w(t,20)>arc*.86 and len(ws)>1:
                    h=max(1,len(ws)//2);L=[' '.join(ws[:h]),' '.join(ws[h:])];f=min(23,arc*.86/(max(map(len,L))*.52))
                else: f=min(24,arc*.86/(len(t)*.52))
                rot=90-math.degrees(m)
                tx=''.join(f'<tspan x="{x:.1f}" dy="{0 if j==0 else 1.05}em">{e(q)}</tspan>' for j,q in enumerate(L))
                tx=f'<text x="{x:.1f}" y="{y+(4 if len(L)==1 else -6):.1f}" transform="rotate({rot:.1f} {x:.1f} {y:.1f})" style="font-size:{f:.0f}px">{tx}</text>'
            elif arc>11:
                f=min(21,arc*.8,dp/(len(t)*.5))
                if f<11:
                    ws=t.split(' ');t=' '.join(ws[:2]);f=min(arc*.8,14,dp/(len(t)*.5))
                x,y=P(rm,m);rot=-math.degrees(m)
                if m>math.pi/2: rot+=180
                tx=f'<text x="{x:.1f}" y="{y:.1f}" dy=".34em" transform="rotate({rot:.1f} {x:.1f} {y:.1f})" style="font-size:{f:.1f}px">{e(t)}</text>'
            o.append(f'<g class="{cl}" data-i="{i}"><path{fill} d="M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}A{r1} {r1} 0 0 0 {x2:.1f} {y2:.1f}L{x3:.1f} {y3:.1f}A{r0} {r0} 0 0 1 {x0:.1f} {y0:.1f}Z"/>{tx}</g>')
        if k['ch']:
            s=sum(x['w'] for x in k['ch']);a=a0
            for x in k['ch']:
                b=a+(a1-a0)*x['w']/s;dr(x,d+1,a,b,col,path+[sh(k['n'])]);a=b
    dr(root,0,0,math.pi,'me',[])
    dep=max(len(r[3]) for r in rows);top_=Y-RR[dep+1]-6
    return f'<svg class="fan" viewBox="{X-RR[dep+1]-6} {top_} {2*RR[dep+1]+12} {RR[dep+1]+12}" role="group" aria-label="עץ המשפחה בצורת מניפה">'+''.join(o)+'</svg>',rows
def build(G,STRIPS,LIFNEI,HASAR):
    for f in('app.css','app.js'): (D/f).write_text((U/f).read_text())
    (D/'icon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0d3340"/><path d="M40 6c-4 14-22 14-20 27s22 10 20 25" fill="none" stroke="#7fc0d4" stroke-width="9"/><circle cx="21" cy="33" r="6" fill="#d17a45"/></svg>')
    texts=[];pl=[];tid=0
    for sl in ['hochman-song','ateret-yisrael','books-old','malastovka','archives','nesvizh','karol','daniel-israel']:
        for t in FD[sl].get('texts',[]):
            tid+=1;i='smolovitz' if 'סמולוביץ' in t['title'] else f't{tid}'
            texts.append((i,sl,t));idx('כתבים',t['title'],TOPIC[sl],t['text'],f'ktavim.html#{i}')
    lin,ix=lineage(G,STRIPS);ppl,side,n,tree=people();fs,fr=fan(tree)
    for x in DOCS: idx('ארכיון',x['t'],x['d'],x['c'],f'arkhion.html#{x["id"]}')
    # עיירות
    OLD=['malastovka','nesvizh','towns','archives','noach-sons','books-old','ateret-yisrael','hochman-song','deep-roots','edelstein'];mer={}
    for sl in OLD+[s for s in FD if s not in OLD]:
        for p in FD[sl].get('places',[]):
            nm=p['name'];w=re.split(r'[ ,(:]',nm)[0].replace('קלצק','קלצק')
            key='מלסטובקה' if sl=='malastovka' else w if sl in OLD and w not in('בית','בתי') else nm
            mer.setdefault(('old' if sl in OLD else 'new',key),[]).append(p)
    def plc(g):
        o=''
        for (a,k),v in mer.items():
            if a!=g: continue
            i=f'm{len(pl)}';pl.append(k);nm=v[0]['name'] if len(v)==1 else k
            b=''.join((f'<h4>{e(p["name"])}</h4>' if len(v)>1 else '')+f'<p>{e(p["text"])}</p>{src([p.get("source","")])}' for p in v)
            idx('מקום',nm,'',b,f'ayarot.html#{i}')
            o+=f'<details class="p" id="{i}"><summary>{CH}<span><b>{e(nm)}</b></span></summary><div class="b">{b}</div></details>'
        return o
    old,new=plc('old'),plc('new')
    # מחקר
    used={(ln.strip().split('@')[1],ln.strip().split('@')[0]) for ln in (S/'tree.txt').read_text().split('\n') if '@' in ln}
    tp='';tside='';rn=0;nf=0
    SK=re.compile('living|בחיים|תדריך|לפני פרסום|לא נכללה|לא נכלל:')
    for sl,tt in TOPIC.items():
        d=FD[sl];o=''
        for p in d['people']:
            if any(s==sl and p['name'].startswith(k) for s,k in used): continue
            rn+=1;nf+=1;b=clean(p.get('bio'));idx('מחקר',p['name'],tt,b,f'mekhkar.html#r{rn}')
            o+=f'<details class="p" id="r{rn}"><summary>{CH}<span><b>{e(p["name"])}</b><small>{e(p.get("years"))}</small></span></summary><div class="b"><p>{e(b)}</p>{lv(p.get("level"))}{src(p.get("sources"))}</div></details>'
        L=lambda q:'<ul>'+''.join(f'<li>{e(clean(x))}</li>' for x in q if not SK.search(str(x)))+'</ul>'
        if d.get('corrections'): o+=f'<details class="p"><summary>{CH}<span><b>תיקונים והסתייגויות</b></span></summary><div class="b">{L(d["corrections"])}</div></details>'
        if d.get('next'): o+=f'<details class="p"><summary>{CH}<span><b>רשימת העבודה</b><small>חלק מהסעיפים כבר נעשו</small></span></summary><div class="b">{L(d["next"])}</div></details>'
        if d.get('summary'): o+=f'<details class="p"><summary>{CH}<span><b>סיכום מתחילת המחקר</b><small>נכתב לפני שנמצאו חלק מהמקורות</small></span></summary><div class="b"><p>{e(clean(d["summary"]))}</p></div></details>'
        if d.get('links'): o+=f'<details class="p"><summary>{CH}<span><b>קישורים</b></span></summary><div class="b"><ul class="src">'+''.join(f'<li><a href="{e(l["url"])}" rel="noopener">{e(l.get("title") or site2.host(l["url"]))}</a></li>' for l in d['links'] if l.get('url'))+'</ul></div></details>'
        tp+=f'<h3 id="n-{sl}">{e(tt)}</h3>{o}';tside+=f'<a href="#n-{sl}">{e(tt)}</a>'
    LIF=LIFNEI.replace('%%STRIPNES%%',strip(['nesvizh-2','nesvizh-1','nesvizh-3','nesvizh-4'])).replace('<h3>השמות','<h3>השמות')
    idx('מחקר','לפני רבי אליהו','נשויז, מפקדים ופנקסים',LIF,'mekhkar.html#lifnei')
    (D/'docs.js').write_text('DOCS='+json.dumps(DOCS,ensure_ascii=False))
    # --- דף הבית
    im=lambda i:f'media/{i}.webp'
    a=art('hero-wide',2400,80);b=art('hero-tall',1080,80,(0,.22,1,1))
    door=lambda u,h,p,i,c='',pos='50% 20%':f'<a class="door {c}" href="{u}"><img src="{i}" alt="" loading="lazy" style="object-position:{pos}"><span class="dt"><b>{h}{AR}</b><span>{p}</span></span></a>'
    bat=art('batshlomo',1200,78)
    home=f'''<section class="hero"><picture><source media="(max-width:759px)" srcset="{b[0]}" width="{b[1]}" height="{b[2]}"><img src="{a[0]}" width="{a[1]}" height="{a[2]}" alt="איור: נהר נמזג מכד נחושת, עובר בעיירה מושלגת ברוסיה הלבנה ומגיע לחופי הארץ" fetchpriority="high"></picture><div class="tx"><h1>משפחת מובשוביץ</h1><p>תשעה דורות של לויים, מנשויז שברוסיה הלבנה ועד היום. הלוי יוצק מים על ידי הכהן, ולכן המשפחה זורמת כאן מכד אחד.</p><div class="act"><a class="btn" href="#shoshelet">לרדת עם הנהר{AR}</a><button class="btn alt" data-search>{MG}למצוא אדם</button></div></div></section>
<section id="shoshelet" class="lin"><div class="lh"><h2>השושלת, בן אחר בן</h2><p>כל תחנה בנהר היא דור. קו מלא הוא קשר שיש לו מקור או עדות משפחתית, וקו מקווקו הוא מה שעוד לא ידוע. הדור התשיעי קרוב לוודאי, ועוד אין לו הוכחה סופית.</p></div>
<div id="river"><svg id="water" aria-hidden="true"></svg><nav class="ix" aria-label="דורות">{ix}</nav><ol>{lin}</ol></div></section>
<section class="doors"><h2>מכאן ממשיכים</h2><div class="dg">
{door('anashim.html','האנשים',f'עץ של {n} בני משפחה, מהאחים של רבי נח ועד היום. לכל אחד סיפור, שנים ומקור.',im('edelstein-3') if 'edelstein-3' in IX else im('karol-1'),'big')}
{door('zman.html','ציר הזמן',f'{len(T)} תחנות, מ־1794 ועד היום, עם המסמך או התמונה של כל אחת.',im('naturalization-14'),'w3','50% 25%')}
{door('arkhion.html','הארכיון',f'{len(DOCS)} תעודות, תמונות, מצבות ושערי ספרים.',im('karol-9'),'w3','50% 12%')}
{door('ktavim.html','הכתבים','השיר «ציון, ציון» במלואו, סיפורים, מכתבים ונוסחי מצבות.',im('hochman-song-7'),'','50% 0')}
{door('ayarot.html','העיירות','מפה של מקומות הרבנות, והסיפור של כל עיירה.',im('malastovka-1'),'','50% 50%')}
{door('mekhkar.html','המחקר','מה נמצא במפקדים ובפנקסים, מה לא מסתדר, ומה עוד חסר.',im('nesvizh-2'),'','50% 30%')}
</div></section>'''
    shell('index.html','משפחת מובשוביץ, תשעה דורות',home,'home')
    shell('anashim.html','האנשים, משפחת מובשוביץ',top('האנשים',f'{n} בני משפחה. נגיעה בשם פותחת את הסיפור ואת הילדים. מבין החיים מופיעים מי שפורסם בתפקיד ציבורי, וחסיה, שעליה סיפר עמיחי.',art('sled',1400,80),'50% 40%')+f'''<section class="fansec"><div class="fh"><h2>הצאצאים במבט אחד</h2><p>רבי בנימין מנשויז במרכז, וכל טבעת היא דור. בני הזוג מופיעים בטבעת של הילדים. הקו הכחול מוביל אליך. נגיעה בשם מראה מי זה, ואפשר לעבור לסיפור.</p></div><div class="fw2"><div class="fscroll">{fs}</div></div><div id="fi" aria-live="polite"></div><script>FAN={json.dumps(fr,ensure_ascii=False)}</script></section>'''+f'<div class="two" id="reshima"><nav class="side" aria-label="ענפים">{side}</nav><div class="col"><div class="tools"><label for="q">סינון לפי שם, עיר או ישיבה</label><input id="q" type="search" autocomplete="off"><div class="tr"><span id="qn" aria-live="polite">{n} אנשים</span><button id="oa">לפתוח הכול</button><button id="ca">לסגור הכול</button></div></div><div id="br">{ppl}</div></div></div>')
    tl=''
    for i,(y,h,t,d,u,l) in enumerate(T):
        x=DOCS[IX[d]];idx('ציר הזמן',h,y,t,f'zman.html#e{i}')
        tl+=f'<li id="e{i}"><p class="ty">{y}</p><div class="ti">{th(x)}</div><div class="tt"><h2>{h}</h2><p>{t}</p><a href="{u}">{l}</a></div></li>'
    shell('zman.html','ציר הזמן, משפחת מובשוביץ',top('ציר הזמן',f'{len(T)} תחנות, מפנקס קהילת נשויז ב־1794 ועד היום.',art('ship',1400,80,(.03,.035,.97,.965)),'50% 60%')+f'<ol class="tl">{tl}</ol>')
    ks=[k for k in site2.OR if any(x['k']==k for x in DOCS)];PL={'תעודה':'תעודות','ספר':'ספרים','עיתון':'עיתונים','מצבה':'מצבות','אדם':'אנשים','מקום':'מקומות'}
    fl='<div class="fl" role="group" aria-label="סינון"><button class="on" data-f="">הכול, '+str(len(DOCS))+'</button>'+''.join(f'<button data-f="{k}">{PL[k]}, {sum(x["k"]==k for x in DOCS)}</button>' for k in ks)+'</div>'
    shell('arkhion.html','הארכיון, משפחת מובשוביץ',top('הארכיון','נגיעה בתמונה פותחת אותה בגדול, עם הסבר, מקור וזכויות.',art('nesvizh',1400,80),'50% 45%')+f'<div class="wide"><h2 class="vh">כל הפריטים</h2>{fl}<div class="gal">'+''.join(map(th,DOCS))+'</div></div>')
    cur='';ts='';tx=''
    for i,sl,t in texts:
        if sl!=cur: cur=sl;ts+=f'<b>{e(TOPIC[sl])}</b>';tx+=f'<h2>{e(TOPIC[sl])}</h2>'+('<p class="lead">רבי מרדכי הוכמן, אחיו של רבי נח, שמע נער יהודי שר שיר של שילר בגרמנית. הוא אמר לו: למה לך לנגן בשפה נכריה, אחבר לך שיר בלשון הקודש שתוכל לשיר באותו ניגון. השיר התפשט במזרח אירופה בעילום שם.</p>' if sl=='hochman-song' else '')
        ts+=f'<a href="#{i}">{e(t["title"].split(":")[0] if len(t["title"])>44 else t["title"])}</a>'
        ru=' dir="ltr" lang="ru"' if len(re.findall('[а-я]',t['text']))>100 else ''
        tx+=f'<article id="{i}"><h3>{e(t["title"])}</h3><div class="poem"{ru}>{e(t["text"])}</div>{src([t.get("source","")])}</article>'
    shell('ktavim.html','הכתבים, משפחת מובשוביץ',top('הכתבים','השיר שאנשי ביל״ו שרו, הסיפורים מספרי המשפחה, תיאורי העיירה ונוסחי המצבות.',art('hero-wide',1400,80,(.3,.3,1,1)),'50% 50%')+f'<div class="two"><nav class="side" aria-label="כתבים">{ts}</nav><div class="col txts">{tx}</div></div>')
    shell('ayarot.html','העיירות, משפחת מובשוביץ',top('העיירות','מנשויז ומלסטובקה ועד הרצליה, תל אביב ובת שלמה.',bat,'50% 60%')+f'<div class="wide"><h2>איפה כיהנו הרבנים</h2><p class="lead">נגיעה בעיירה מראה מי ישב בה. הגבולות הם של היום.</p><div class="mp"><div class="scroll" id="sc">{(S/"map.svg").read_text()}</div><div id="pi" aria-live="polite"></div></div><div class="cols"><div><h2>במזרח אירופה</h2>{old}</div><div><h2>בארץ ובמקומות נוספים</h2>{new}</div></div></div><script>{(U/"places.js").read_text()}</script>')
    HAS='<li><b>ההוכחה הסופית לדור התשיעי.</b> «עטרת ישראל» אומר במפורש שהמשפחה באה מנשויז ושרבי בנימין היה בן רבי אליהו הלוי. במפקדי נשויז רשום בנימין בן אליהו, ושם אביו של אליהו הוא בנימין. מה שעוד יכריע: מצבה או רישום פטירה של רבי אליהו עם שם אביו.</li><li><b>אביגדור.</b> הוא עדיין לא נמצא במפקדי נשויז, אולי כי כיהן כרב בדשקובקה. כדאי לחפש אותו ברישומי דשקובקה.</li>'+HASAR
    nm=(U/'names.html').read_text().replace('בשלושה דורות מתועדים אחים, בני אותו אב, עם שמות משפחה שונים. אח אחד נשאר הוכמן.','אצל בניו של רבי בנימין, ושוב אצל בניו של רבי נח, מתועדים אחים עם שמות משפחה שונים. אח אחד נקרא הוכמן.')
    shell('mekhkar.html','המחקר, משפחת מובשוביץ',top('המחקר',f'כל מה שנמצא, גם מה שעוד לא הוכח: מפקדים, פנקסים, ספרים ותיקי ארכיון.',(im('nesvizh-2'),1200,800),'50% 30%')+f'<div class="two"><nav class="side" aria-label="נושאים"><b>עיקרי הדברים</b><a href="#lifnei">לפני רבי אליהו</a><a href="#shemot">מהוכמן למובשוביץ</a><a href="#hasar">מה עוד חסר</a><b>כל הממצאים</b>{tside}<b>מקורות</b><a href="#mekorot">רשימת המקורות</a></nav><div class="col res"><section id="lifnei"><h2>לפני רבי אליהו</h2>{LIF}</section><section id="shemot">{nm}</section><section id="hasar"><h2>מה עוד חסר</h2><ul class="q">{HAS}</ul></section><section><h2>כל הממצאים</h2><p class="lead">{nf} ממצאים לפי נושא, עם תיקונים, הסתייגויות וקישורים. אלה רשימות העבודה כפי שנכתבו, ולכן יש בהן חזרות.</p>{tp}</section><section id="mekorot"><h2>מקורות</h2>{(U/"sources.html").read_text()}</section></div></div>')
    (D/'search.js').write_text('SRCH='+json.dumps(SRCH,ensure_ascii=False))
    print('נבנו 7 דפים,',n,'אנשים,',len(DOCS),'פריטים,',len(texts),'כתבים,',len(pl),'מקומות,',nf,'ממצאים,',len(SRCH),'בחיפוש')
