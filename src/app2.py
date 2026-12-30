# בונה את האתר כאפליקציה אחת: אילן, ארכיון, ציר זמן, מקומות, הסיפור. עיצוב: src/ui/app.css, התנהגות: src/ui/app.js
import re,json,pathlib,hashlib
import site2,pages
from pages import clean,TOPIC,lv,art
from site2 import e,src,FD,DOCS,IX,NM,host
from timeline import T
S=pathlib.Path(__file__).parent;D=S.parent/'dist';U=S/'ui'
SK=re.compile('living|בחיים|תדריך|לפני פרסום|לא נכללה|לא נכלל:')
NIQ=re.compile('[\u0591-\u05c7]')
plain=lambda s:re.sub(r'\s+',' ',NIQ.sub('',re.sub('<[^>]+>',' ',s or ''))).strip()
TAB={'index.html':'#sipur','anashim.html':'#ilan','zman.html':'#zman','arkhion.html':'#arkhion','ktavim.html':'#ktavim','ayarot.html':'#mekomot','mekhkar.html':'#mekhkar'}
def links(t):
    t=t.replace('הסיפור המלא נמצא בין הטקסטים, תחת «למה עזב רבי נח את סמולוביץ».','<a href="#smolovitz">הסיפור המלא</a>.')
    t=re.sub(r'(?:index|anashim|zman|arkhion|ktavim|ayarot|mekhkar)\.html#',"#",t)
    return re.sub(r'(index|anashim|zman|arkhion|ktavim|ayarot|mekhkar)\.html',lambda m:TAB[m[0]],t)
I=lambda p:f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
IC=dict(search='<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',down='<path d="M6 9.5l6 6 6-6"/>',x='<path d="M5 5l14 14M19 5L5 19"/>',plus='<path d="M12 5v14M5 12h14"/>',minus='<path d="M5 12h14"/>',full='<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/>',info='<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.2v.3"/>',out='<path d="M17 7L7 17M7 8v9h9"/>',prev='<path d="M9.5 5l7 7-7 7"/>',next='<path d="M14.5 5l-7 7 7 7"/>',print='<path d="M12 4v11M7 10.5l5 5 5-5M4.500 20h15"/>',layers='<path d="M12 4l9 4.500-9 4.500-9-4.500zM3.500 13l8.500 4.300 8.500-4.300"/>',fan='<path d="M3 17a9 9 0 0118 0h-6a3 3 0 00-6 0zM12 8v6M5.600 10.600l4.200 4.200M18.400 10.600l-4.200 4.200"/>',filter='<path d="M4 7h16M7 12h10M10 17h4"/>')
ic=lambda k:I(IC[k])
def yrs(y):
    y=y or ''
    n=re.findall(r'\b(1[5-9]\d\d|20[0-2]\d)\b',y)
    if re.search('לפי|מחושב|בערך|כנראה|סביב|סביבות| או |~|ייתכן|יש מקור|נזכר|מופיע|פורסם',y): return ''
    if len(n)==2 and ('עד' in y or '-' in y): return f'{n[0]} עד {n[1]}'
    if len(n)==1: return ('נפ׳ ' if re.search('נפ|^עד',y) else 'נולד ' if 'נולד ' in y else 'נולדה ' if 'נולדה' in y else '')+n[0]
    return ''
def short(n):
    n=re.sub(r'\s*\(.*?\)|, .*$| ל?לבית .*$','',n)
    if len(n.split())>2: n=re.sub(r'( הלוי)? מובשוביץ$','',n)
    return n.replace(' הלוי','')
def srcs(us):
    o=[];seen=set()
    for u in us or []:
        for v in re.findall(r'https?://[^\s;]+',u):
            if v not in seen: seen.add(v);o.append([NM.get(host(v),host(v)),v])
    return o
PORT={'הרב דניאל מובשוביץ':'naturalization-3','ירוחם לייב':'naturalization-4','הרב בנימין מובשוביץ':'naturalization-9','הרב צבי יהודה אדלשטיין':'naturalization-13','הרב מרדכי שמואל קרול':'naturalization-15','בנימין אלינסון':'naturalization-17','אברהם שמואל מובשוביץ':'naturalization-19','הרב יצחק יחיאל יעקבוביץ':'binyamin-yerucham-2','רבי מנחם שלמה':'daniel-israel-1','הרב ירחמיאל גרשון':'edelstein-4','סרן יפתח עין':'ye-children-1','צבי עין':'ye-children-6','השופט מנחם':'ilan-1','הרב ד״ר אלתר':'berman-ellinson-2'}
# מקום: מזהה, שם, רוחב, אורך, תבנית לשם המקום בממצאים, תבנית לאזכור
GEO=[('nes','נשויז',53.22,26.68,'נשויז','נשויז|נסביז'),('mal','מלסטובקה',53.336,31.401,'מלסטובקה|@malastovka','מלסטובקה|מלסטובקא|קרסנופול'),('smo','סמולוביץ',54.03,28.09,'סמולוביץ','סמולוביץ|סמולביץ'),('par','פאריץ׳',52.80,29.42,'פאריץ','פאריץ'),('kal','קלווריה',54.41,23.22,'קלווריה|בית העלמין הישן בקלווריה','קלווריה|קלוואריה'),('shk','שקלוב',54.21,30.29,'שקלוב','שקלוב'),('zur','זורביץ',53.249,30.546,'ז׳ורביץ','ז׳?ורביץ'),('das','דשקובקה',53.736,30.261,'דשקובקה','דשקובקה'),('nov','נובוזיבקוב',52.53,31.93,'נובוזיבקוב','נובוזיבקוב'),('kos','קוסטיוקוביץ',53.35,32.05,'קוסטיוקוביץ','קוסטיוקוביץ|קשטוקוביץ'),('str','סטרוסליה',54.32,30.108,'סטרוסליה','סטרוסליה'),('kni','קניזיץ',53.975,30.151,'קניזיץ','קניזיץ'),('shu','שומיאץ',53.856,32.426,'שומיאץ','שומיאץ'),('kli','קלימוביץ׳',53.61,31.961,'קלימוביץ','קלימוביץ'),('kln','קלינצי',52.759,32.24,'קלינצי','קלינצי'),('lek','לכוביץ׳',53.037,26.266,'לכוביץ|קלצק','לכוביץ׳?(?! ז)'),('pin','פינסק',52.11,26.10,'פינסק','פינסק'),('aug','אוגוסטוב',53.845,23.018,'-','אוגוסטוב'),('lon','לונדון',51.51,-.12,'לונדון','לונדון'),('bos','בוסטון',42.36,-71.06,'-','בוסטון'),
('bat','בת שלמה',32.599,35.003,'בית הרב בבת|בת שלמה','בת שלמה'),('hai','חיפה',32.81,34.99,'-','חיפה'),('kfa','כפר חסידים',32.752,35.094,'כפר חסידים','כפר חסידים'),('her','הרצליה',32.165,34.84,'.*בהרצליה|.*, הרצליה','הרצליה'),('ram','רמת השרון',32.146,34.84,'.*רמת השרון','רמת השרון|ישיבת השרון'),('tel','תל אביב',32.07,34.775,'.*תל אביב','תל אביב'),('ksh','קריית שאול',32.129,34.823,'.*קריית שאול','קריית שאול'),('nac','נחלת יצחק',32.073,34.803,'.*נחלת יצחק','נחלת יצחק'),('bne','בני ברק',32.084,34.834,'פרדס כץ','בני ברק|פרדס כץ'),('jer','ירושלים',31.778,35.235,'.*ירושלים','ירושלים|הר הזיתים|הר המנוחות'),('sht','שתולה',33.085,35.314,'.*שתולה','שתולה|חניון נו״י')]
def build(G,STRIPS,LIFNEI,HASAR):
    SR=[];idx=lambda k,t,s,x,u:SR.append([k,t,s or '',plain(x),u])
    P={}
    def add(i,n,y='',**k): P[i]=dict(id=i,n=n,s=k.pop('s',None) or short(n),y=y,ys=k.pop('ys',None) if 'ys' in k else yrs(y),ch=[],**k);return i
    def link(a,b): P[a]['ch'].append(b);P[b]['p']=a
    # הצאצאים מתוך tree.txt; המספור pN זהה לגרסה הקודמת כדי שקישורים ישנים יעבדו
    SPLIT='מרדכי שלמה, בן הרב ישראל' # פוצל מ-p47 ומקבל p47b, כדי לא להזיז את שאר המספרים
    roots=[];grp=[];c=0;st=[]
    for ln in (S/'tree.txt').read_text().split('\n'):
        if not ln.strip(): continue
        if ln[0]=='#': grp.append(ln[1:].strip());roots.append([]);st=[];continue
        if not grp: grp.append('האחים של רבי נח');roots.append([])
        dep=len(ln)-len(ln.lstrip());k,sl=ln.strip().split('@')
        p=next((p for p in FD[sl]['people'] if p['name'].startswith(k)),None)
        if not p: print('חסר באילן',ln);continue
        c+=k!=SPLIT and not p.get('id');i=add(p.get('id') or (f'p{c}b' if k==SPLIT else f'p{c}'),p['name'],p.get('years') or '',h='<p>'+e(clean(p.get('bio')))+'</p>'+lv(p.get('level')),src=srcs(p.get('sources')),im=PORT.get(k))
        if p.get('spouse') and not p.get('living'): P[i]['sp']=clean(p['spouse'])
        while st and st[-1][0]>=dep: st.pop()
        if st: link(st[-1][1],i)
        else: roots[-1].append(i)
        st.append((dep,i))
    ye=next(i for i in P if P[i]['n'].startswith('הרב יוסף אליהו הלוי'))
    # הדורות
    story='';gens=[]
    for n,(cl,gn,h,y,t,tg,d) in enumerate(G):
        num=gn.replace('דור ','') if gn.startswith('דור') else 'ilan';i='dor-'+num
        kin=f'<details class="p"><summary>{d[0]}{ic("down")}</summary><div class="b"><ul class="kin">'+''.join(f'<li><b>{a}</b> {b}</li>' for a,b in d[1])+'</ul></div></details>' if d else ''
        body=links(t)+(f'<p class="tags">{tg}</p>' if tg else '')+kin
        docs=[x for x in STRIPS.get(h,[]) if x in IX]
        if num=='4': i=ye;P[ye]['h']=body+'<h3>עוד מהמקורות</h3>'+P[ye]['h']
        else: add(i,h,y,h=body,src=[],s={'3':'מרדכי שלמה ורות','2':'אליסף','1':'עמיחי','ilan':'יצחק ודינה אילן'}.get(num),ys={'7':'נולד סביב 1799','6':'נפ׳ 1901','5':'1862 עד 1928','8':'סביב 1755 עד 1826'}.get(num,''))
        P[i].update(g=gn if num!='ilan' else 'משפחת אילן',docs=[IX[x] for x in docs]);gens.append((num,i))
        idx('אדם',h,y,body,'#'+i)
        ps=re.findall(r'<p>.*?</p>',links(t),re.S);fg=lambda x:f'<figure><button class="dz" data-doc="{IX[x]}"><img loading="lazy" src="media/{x}.webp" width="{DOCS[IX[x]]["w"]}" height="{DOCS[IX[x]]["h"]}" alt="{e(DOCS[IX[x]]["t"])}"></button><figcaption>{e(DOCS[IX[x]]["t"])}</figcaption></figure>'
        A={'7':('nesvizh','נשויז, עיר המוצא. איור בהשראת עיירות האזור'),'6':('sled','רבי נח יושב על ערמת השלג ולומד. איור לפי הסיפור המשפחתי')}.get(num)
        ar=''
        if A: s,w,hh=art(A[0],1400,80);ar=f'<figure class="art"><img loading="lazy" src="{s}" width="{w}" height="{hh}" alt=""><figcaption>{A[1]}</figcaption></figure>'
        o=''
        for j,q in enumerate(ps): o+=q+(fg(docs[j]) if j<len(docs) and j<3 else '')+(ar if j==0 else '')
        rest=docs[min(len(ps),3):]
        rs='<div class="strip">'+''.join(f'<button class="dz" data-doc="{IX[x]}"><img loading="lazy" src="media/{x}-t.webp" alt="{e(DOCS[IX[x]]["t"])}"></button>' for x in rest)+'</div>' if rest else ''
        story+=f'<section class="chap" id="s-{num}" data-t="{e(h)}"><p class="ck">{gn if num!="ilan" else "משפחת אילן"}, {y}</p><h2><a href="#{i}">{h}</a></h2>{o}{kin}{rs}<p class="tags">{tg}</p></section>'
    dr=dict(gens)
    for a,b in(('9','8'),('8','7'),('7','6'),('6','5'),('5','4'),('4','3'),('3','2'),('2','1')):
        x,y=dr[a],dr[b]
        if a=='7': [link(x,q) for q in roots[0][:2]];link(x,y);[link(x,q) for q in roots[0][2:]]
        elif a=='6': [link(x,q) for q in roots[1][:2]];link(x,y);[link(x,q) for q in roots[1][2:]]
        elif a=='5': [link(x,q) for q in roots[2]]
        elif a=='4': P[x]['ch'].insert(0,y);P[y]['p']=x
        else: link(x,y)
    P[dr['8']]['s']='רבי יוסף אליהו גבריאלוב';P[dr['7']]['s']='רבי בנימין מנשויז'
    import family;family.add_family(P,add,link,dr,idx)
    import unproven,saga,podcast;unproven.add_unproven(P,add,link,dr,idx);SAGA,SNAV=saga.saga(P,dr,unproven.by,idx);POD=podcast.podcast(P,DOCS,idx)
    ME=[dr[str(k)] for k in range(9,0,-1)]
    # תמונת כרטיס (portrait במסמך) ופרטי קשר ציבוריים (contact באדם) מתוך הממצאים
    byn={}
    for i,p in P.items(): byn.setdefault(p['n'],i)
    for d in FD.values():
        for x in d.get('docs',[]):
            i=byn.get(x.get('portrait'));k=pathlib.Path(x['file']).stem
            if i and k in IX and not P[i].get('im'):
                P[i]['im']=k
                if x.get('face'): # חיתוך לפנים: מרכז ורוחב כחלק מרוחב התמונה
                    from PIL import Image
                    im=Image.open(S.parent/'research'/x['file']).convert('RGB');fx,fy,fs=x['face'];z=min(im.height,fs*im.width);a=max(0,min(im.width-z,fx*im.width-z/2));b=max(0,min(im.height-z,fy*im.height-z/2))
                    im.crop(tuple(map(int,(a,b,a+z,b+z)))).resize((240,240)).save(D/'media'/(k+'-a-t.webp'),quality=84);P[i]['im']=k+'-a'
        for p in d.get('people',[]):
            i=byn.get(p['name'])
            if i and p.get('contact') and not P[i].get('ct'): P[i]['ct']=[p['contact']]
    P[dr['3']]['n']='מרדכי שלמה ורות מובשוביץ'
    # מי מופיע באיזה מסמך: רק שם מלא וחד־משמעי
    pat={}
    for i,p in P.items():
        k=re.sub(r'\(.*?\)|,.*$| לבית .*$','',p['n']);k=re.sub(r'^(הרב ד״ר|פרופ׳|הרבנית|הרב|רבי|סרן|השופט) ','',k).replace(' הלוי','').strip()
        if i.startswith('p') and p['n']!=SPLIT and len(k.split())>1: pat.setdefault(k,[]).append(i)
    pat={k:v[0] for k,v in pat.items() if len(v)==1}
    RX=[(re.compile(r'(?<!\S)(?<!מרדכי )[בלמוה]?'+re.escape(k)+r'(?![א-ת])'),i) for k,i in pat.items() if i!=ye]+[(re.compile(a),dr[b]) for a,b in((r'רבי נח(?! מלכוב| בן)','6'),(r'רבי מרדכי שלמה','5'),(r'הרב יוסף אליהו','4'),(r'רבי בנימין(?! מסטר| הלוי מוב)','7'),(r'רבי אליהו|רבי יוסף אליהו(?=, אביו של רבי בנימין|, רשום בנפרד)','8'))]
    who=lambda t:list(dict.fromkeys(i for r,i in RX if r.search(plain(t))))
    dd=[]
    for n,x in enumerate(DOCS):
        w=who(x['t']+' . '+x['c'])
        for i in w:
            L=P[i].setdefault('docs',[])
            if n not in L: L.append(n)
        dd.append(dict(id=x['id'],t=x['t'],c=x['c'],d=x['d'],k=x['k'],r=x['r'],u=x['u'],l='' if x['l']=='מתועד' else x['l'],w=x['w'],h=x['h'],who=w,rel=[m for m,z in enumerate(DOCS) if z['slug']==x['slug'] and m!=n][:8],g=TOPIC[x['slug']]))
        idx('מסמך',x['t'],x['d'],x['c'],'#'+x['id'])
    for i,p in P.items():
        if i.startswith('p') and i!=ye: idx('אדם',p['n'],p['y'],p['h'],'#'+i)
    # ציר הזמן
    tl=[]
    for n,(y,h,t,d,u,l) in enumerate(T):
        w=who(h+' . '+t);m=re.search(r'#(dor-\d)',u)
        if m and dr[m[1][4:]] not in w: w.insert(0,dr[m[1][4:]])
        w=w[:4];tl.append(dict(y=y,h=h,t=t,d=IX[d],who=w,u=links(u),l=l))
        for i in w: P[i].setdefault('ev',[]).append(n)
        idx('ציר הזמן',h,y,t,f'#e{n}')
    # שיר מושר: שדה audio בכתב, הקובץ ב-dist/media, המקור ב-sources/audio
    song=lambda f:f'<figure class="song"><figcaption><b>«ציון, ציון» מושר</b><span>שנים עשר הבתים, 5:57 דקות. הלחן לפי התווים שנדפסו בווילנה ב־1887. ביצוע ממוחשב משנת 2026 בהגייה אשכנזית, לא הקלטה היסטורית.</span></figcaption><audio controls preload="none" src="media/{f}.mp3" aria-label="«ציון, ציון», השיר המלא"></audio></figure>'
    hk=[i for i,p in P.items() if p['n'].startswith('רבי מרדכי הלוי הוכמן')];assert len(hk)==1,hk
    P[hk[0]]['h']+=song('tsiyon-tsiyon')+'<p><a href="#t1">מילות השיר</a></p>'
    # כתבים
    tx=side='';cur='';tid=0;texts=[]
    for sl in ['hochman-song','ateret-yisrael','books-old','malastovka','archives','nesvizh','karol','daniel-israel']:
        for t in FD[sl].get('texts',[]):
            if t.get('id'): i=t['id']  # מזהה קבוע, לא מזיז את #tN
            else: tid+=1;i='smolovitz' if 'סמולוביץ' in t['title'] else f't{tid}'
            texts.append((i,t))
            if sl!=cur: cur=sl;side+=f'<b>{e(TOPIC[sl])}</b>'
            ru=' dir="ltr" lang="ru"' if len(re.findall('[а-я]',t['text']))>100 else ''
            side+=f'<a href="#{i}">{e(t["title"])}</a>'
            tx+=f'<article class="chap" id="{i}" data-t="{e(t["title"])}"><p class="ck">{e(TOPIC[sl])}</p><h2>{e(t["title"])}</h2>{song(t["audio"]) if t.get("audio") else ""}<div class="poem"{ru}>{e(t["text"])}</div>{src([t.get("source","")])}</article>'
            idx('כתבים',t['title'],TOPIC[sl],t['text'],'#'+i)
    # מחקר
    used={(ln.strip().split('@')[1],ln.strip().split('@')[0]) for ln in (S/'tree.txt').read_text().split('\n') if '@' in ln}
    det=lambda t,b,s='',i='':f'<details class="p"{f" id={i}" if i else ""}><summary><span>{e(t)}{f"<small>{e(s)}</small>" if s else ""}</span>{ic("down")}</summary><div class="b">{b}</div></details>'
    ul=lambda q:'<ul>'+''.join(f'<li>{e(clean(x))}</li>' for x in q if not SK.search(str(x)))+'</ul>'
    tp='';rn=0;nav=''
    for sl,tt in TOPIC.items():
        d=FD[sl];o=''
        for p in d['people']:
            if any(s==sl and p['name'].startswith(k) for s,k in used): continue
            rn+=1;b=clean(p.get('bio'));idx('מחקר',p['name'],tt,b,f'#r{rn}');o+=det(p['name'],f'<p>{e(b)}</p>{lv(p.get("level"))}{src(p.get("sources"))}',p.get('years') or '',f'r{rn}')
        if d.get('corrections'): o+=det('תיקונים והסתייגויות',ul(d['corrections']))
        if d.get('next'): o+=det('רשימת העבודה',ul(d['next']),'חלק מהסעיפים כבר נעשו')
        if d.get('summary'): o+=det('סיכום מתחילת המחקר',f'<p>{e(clean(d["summary"]))}</p>','נכתב לפני שנמצאו חלק מהמקורות')
        if d.get('links'): o+=det('קישורים','<ul>'+''.join(f'<li><a href="{e(l["url"])}" rel="noopener">{e(l.get("title") or host(l["url"]))}</a></li>' for l in d['links'] if l.get('url'))+'</ul>')
        tp+=f'<h3 id="n-{sl}">{e(tt)}</h3>{o}';nav+=f'<a href="#n-{sl}">{e(tt)}</a>'
    from census import tables
    CT,cn=tables();idx('מחקר','טבלאות המפקדים','נשויז, 1816 עד 1879',CT,'#mifkadim')
    (D/'files').mkdir(exist_ok=True)
    for s,g in(('darkei-avot-p1-7','darkei-avot'),('ateret-yisrael-p1-8','ateret-yisrael')): (D/'files'/(g+'.pdf')).write_bytes((S.parent/'sources/raw'/(s+'.pdf')).read_bytes())
    LIF=links(LIFNEI).replace('%%STRIPNES%%','<div class="strip">'+''.join(f'<button class="dz" data-doc="{IX[x]}"><img loading="lazy" src="media/{x}-t.webp" alt="{e(DOCS[IX[x]]["t"])}"></button>' for x in('nesvizh-2','nesvizh-1','nesvizh-3','nesvizh-4'))+'</div>')
    idx('מחקר','לפני רבי יוסף אליהו','נשויז, מפקדים ופנקסים',LIF,'#lifnei')
    HAS='<li><b>ההוכחה הסופית לדור התשיעי.</b> «עטרת ישראל» אומר במפורש שהמשפחה באה מנשויז ושרבי בנימין היה בן רבי אליהו הלוי. במפקדי נשויז רשום בנימין בן אליהו, ושם אביו של אליהו הוא בנימין. מה שעוד יכריע: מצבה או רישום פטירה של רבי אליהו עם שם אביו.</li><li><b>אביגדור.</b> הוא עדיין לא נמצא במפקדי נשויז, אולי כי כיהן כרב בדשקובקה. כדאי לחפש אותו ברישומי דשקובקה.</li>'+links(HASAR)
    nm=(U/'names.html').read_text().replace('בשלושה דורות מתועדים אחים, בני אותו אב, עם שמות משפחה שונים. אח אחד נשאר הוכמן.','אצל בניו של רבי בנימין, ושוב אצל בניו של רבי נח, מתועדים אחים עם שמות משפחה שונים. אח אחד נקרא הוכמן.')
    res=f'''<section class="chap" id="lifnei" data-t="לפני רבי יוסף אליהו"><h2>לפני רבי יוסף אליהו</h2>{LIF}</section><section class="chap" id="mifkadim" data-t="טבלאות המפקדים"><h2>טבלאות המפקדים</h2><p>רישומי נשויז כפי שתועתקו במאגר ג׳ואיש־ג׳ן ונשמרו באתר. השמות באותיות לטיניות, כמו במאגר. שני מספרים עם חץ הם הגיל במפקד הקודם והגיל במפקד הזה.</p>{CT}</section><section class="chap" id="kvatzim" data-t="קבצים להורדה"><h2>קבצים להורדה</h2><ul><li><a href="files/darkei-avot.pdf" download>«דרכי אבות», השער ושישה עמודים</a>, 3.7 מגה</li><li><a href="files/ateret-yisrael.pdf" download>«עטרת ישראל», שמונת העמודים הראשונים</a>, 3.1 מגה</li></ul></section><section class="chap" id="shemot" data-t="מהוכמן למובשוביץ">{links(nm)}</section><section class="chap" id="hasar" data-t="מה עוד חסר"><h2>מה עוד חסר</h2><ul>{HAS}</ul></section><section class="chap" id="kol" data-t="כל הממצאים"><h2>כל הממצאים</h2><p>{rn} ממצאים לפי נושא, עם תיקונים, הסתייגויות וקישורים. אלה רשימות העבודה כפי שנכתבו, ולכן יש בהן חזרות.</p><div class="toc">{nav}</div>{tp}</section><section class="chap" id="mekorot" data-t="מקורות"><h2>מקורות</h2>{links((U/"sources.html").read_text())}</section>'''
    # מקומות
    pl=[];done=set()
    PL=json.loads(re.sub(r'(\w+):\[',r'"\1":[',re.search(r'const PL=(\{.*?\});',(U/'places.js').read_text(),re.S)[1]).replace("'",'"'))
    for g,n,la,lo,rn_,rm in GEO:
        rs=[];M=re.compile(rm);N=re.compile('(?:'+rn_+')')
        for sl,d in FD.items():
            for j,p in enumerate(d.get('places',[])):
                if (sl,j) in done: continue
                if N.match(p['name']) or ('@'+sl in rn_): done.add((sl,j));rs.append([p['name'],clean(p['text']),srcs([p.get('source','')])])
        ps=[i for i,p in P.items() if M.search(plain(p['h']))];ds=[k for k,x in enumerate(DOCS) if M.search(x['t']+' '+x['c'])]
        intro=PL[g][1] if g in PL else ''
        mp={'nes':IX['nesvizh-map-today']}.get(g);ds=[k for k in ds if k!=mp];pl.append(dict(id=g,n=n,la=la,lo=lo,i=intro,r=rs,p=ps,d=ds,**({'m':mp} if mp is not None else {})));idx('מקום',n,'',intro+' '+' '.join(a+' '+b for a,b,_ in rs),'#m-'+g)
    for sl,d in FD.items():
        for j,p in enumerate(d.get('places',[])):
            if (sl,j) in done: continue
            print('מקום בלי נקודה במפה, נכנס למחקר:',sl,p['name'])
            res=res.replace(f'<h3 id="n-{sl}">{e(TOPIC[sl])}</h3>',f'<h3 id="n-{sl}">{e(TOPIC[sl])}</h3>'+det(p['name'],f'<p>{e(p["text"])}</p>{src([p.get("source","")])}'),1)
    import spouses;spouses.add_spouses(P,SR)
    sec=family.contacts(P)
    if sec: (D/'tel.js').write_text(sec)
    data=dict(P=P,D=dd,T=tl,L=pl,root=dr['9'],me=ME,groups=[['השושלת',[dr['9']]]]+[[grp[k],roots[k]] for k in range(3,len(roots))],ilan=dr['ilan'])
    J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
    (D/'data.js').write_text('DATA='+J(data));(D/'search.js').write_text('SRCH='+J(SR));(D/'map.js').write_text('MAP='+(S/'worldmap.json').read_text())
    (D/'app.css').write_text((U/'app.css').read_text()+(U/'saga.css').read_text()+(U/'podcast.css').read_text()+(U/'kesher.css').read_text());(D/'app.js').write_text((U/'app.js').read_text().replace('//PODCAST',(U/'podcast.js').read_text()).replace('//KESHER',(U/'kesher.js').read_text()))
    v=hashlib.md5(b''.join((D/f).read_bytes() for f in('app.css','app.js','data.js','search.js','map.js'))).hexdigest()[:8]
    tabs=[('ilan','אילן'),('saga','הסיפור'),('podcast','פודקאסט'),('arkhion','ארכיון'),('zman','ציר הזמן'),('mekomot','מקומות'),('sipur','הדורות'),('kesher','צור קשר')]
    zoom=f'<div class="pill zm"><button data-z="-1" aria-label="הקטנה">{ic("minus")}</button><output>100%</output><button data-z="1" aria-label="הגדלה">{ic("plus")}</button></div><button class="pill rd fs" aria-label="מסך מלא">{ic("full")}</button>'
    seg=lambda n,o:f'<div class="pill seg" data-seg="{n}" role="group">'+''.join(f'<button data-v="{a}"{" class=on" if k==0 else ""}>{b}</button>' for k,(a,b) in enumerate(o))+'</div>'
    sel=lambda i,icn,lab,o:f'<label class="pill sel">{ic(icn)}<select id="{i}" aria-label="{lab}">'+''.join(f'<option value="{a}">{b}</option>' for a,b in o)+f'</select>{ic("down")}</label>'
    KP={'תעודה':'תעודות','ספר':'ספרים','עיתון':'עיתונים','מצבה':'מצבות','אדם':'אנשים','מקום':'מקומות'}
    h=f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#f8f8f2"><title>אילן משפחת מובשוביץ</title><link rel="icon" href="icon.svg" type="image/svg+xml"><link rel="preload" href="fonts/frank.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="app.css?{v}"></head><body data-tab="ilan">
<main>
<section class="v" id="v-ilan" aria-label="אילן"><svg id="fan" role="img" aria-label="עץ המשפחה בצורת מניפה. אפשר לעבור לתצוגת רשימה"></svg><div id="list" class="sc" hidden></div></section>
<section class="v sc" id="v-arkhion" aria-label="ארכיון" hidden><div id="gal"></div></section>
<section class="v sc" id="v-zman" aria-label="ציר הזמן" hidden><ol id="tl"></ol></section>
<section class="v" id="v-mekomot" aria-label="מקומות" hidden><svg id="map" aria-hidden="true"></svg><div id="pins"></div><p class="cr">מפה: Natural Earth</p></section>
<section class="v sc" id="v-sipur" aria-label="הדורות" hidden><div class="read" data-r="sipur"><h1>משפחת מובשוביץ</h1><p class="sub">תשעה דורות של לויים, מנשויז שברוסיה הלבנה ועד היום</p>{story}<p class="end">נבנה בדצמבר 2026. האיורים נוצרו במחשב ואינם תיעוד. מקור וזכויות של כל תמונה כתובים לצידה בארכיון.</p></div><div class="read" data-r="ktavim" hidden><h1>הכתבים</h1><p class="sub">השיר «ציון, ציון», סיפורים מספרי המשפחה, תיאורי העיירה ונוסחי מצבות</p><nav class="toc">{side}</nav>{tx}</div><div class="read" data-r="mekhkar" hidden><h1>המחקר</h1><p class="sub">כל מה שנמצא, גם מה שעוד לא הוכח</p>{res}</div></section>
<section class="v sc" id="v-saga" aria-label="סיפור המשפחה" hidden>{SAGA}</section>
<section class="v sc" id="v-podcast" aria-label="פודקאסט" hidden>{POD}</section>
<section class="v sc" id="v-kesher" aria-label="צור קשר ותוספות" hidden>{(U/"kesher.html").read_text()}</section>
</main><nav id="tick" aria-label="פרקים"></nav><div class="fade"></div>
<header><a class="wm" href="#ilan">משפחת מובשוביץ</a>
<div class="mid" data-for="ilan"><button class="pill lgd" id="qt" aria-pressed="true"><i class="sw"></i><span>בהיר: עדיין במחקר</span><small>הסתרה</small></button></div><div class="mid" data-for="saga">{SNAV}</div><div class="mid" data-for="arkhion">{seg("gal",[("g","גלריה"),("i","אינדקס")])}</div><div class="mid" data-for="zman">{seg("tl",[("s","סיפורים"),("a","כל התאריכים")])}</div><div class="mid" data-for="mekomot">{seg("map",[("b","רוסיה הלבנה"),("i","ארץ ישראל"),("w","הכול")])}</div><div class="mid" data-for="sipur">{seg("read",[("sipur","הדורות"),("ktavim","הכתבים"),("mekhkar","המחקר")])}</div>
<a class="pill kh" href="#kesher" aria-label="צור קשר ותוספות">{I('<path d="M4 6h16v12H4zM4 7l8 6 8-6"/>')}</a><button class="pill" id="so">{ic("search")}<span>חיפוש</span><kbd>/</kbd></button></header>
<nav class="pill tabs" aria-label="ראשי">{"".join(f'<a href="#{a}">{b}</a>' for a,b in tabs)}</nav>
<div class="tools"><div data-for="ilan">{sel("fd","layers","כמה דורות להציג",[(99,"כל הדורות"),(5,"5 דורות"),(6,"6 דורות"),(7,"7 דורות")])}{sel("fv","fan","צורת האילן",[("f","מניפה"),("l","רשימה")])}{zoom}</div><div data-for="arkhion">{sel("gk","filter","סוג הפריטים",[("",f"הכול, {len(DOCS)}")]+[(k,f"{KP[k]}, {sum(x['k']==k for x in DOCS)}") for k in site2.OR if any(x["k"]==k for x in DOCS)])}{zoom}</div><div data-for="zman">{zoom}</div><div data-for="mekomot"><button class="pill" data-doc="{IX['nesvizh-map-today']}">{ic("layers")}<span>מפת נשויז היום</span></button>{zoom}</div><div data-for="sipur"><button class="pill" id="pr">{ic("print")}<span>הורדה</span></button></div></div>
{podcast.MINI}
<div id="tip" hidden></div>
<aside id="pan" aria-label="פרטים" tabindex="-1" hidden></aside>
<dialog id="vw" tabindex="-1" aria-label="תצוגת מסמך"><div class="vt"><span id="vn"></span><span class="sp"></span><a class="rb" id="vo" rel="noopener" target="_blank" aria-label="פתיחת המקור">{ic("out")}</a><button class="rb" id="vi" aria-label="פרטים">{ic("info")}</button><button class="rb" id="vx" aria-label="סגירה">{ic("x")}</button></div><div class="vs"><img id="vm" alt="" draggable="false"></div><button class="rb nv pv" id="vp" aria-label="הקודם">{ic("prev")}</button><button class="rb nv nx" id="vq" aria-label="הבא">{ic("next")}</button><div class="vc"><b></b><span></span></div><div class="pill zm dk"><button data-z="-1" aria-label="הקטנה">{ic("minus")}</button><output>100%</output><button data-z="1" aria-label="הגדלה">{ic("plus")}</button></div><div id="vf"></div></dialog>
<dialog id="sd" aria-label="חיפוש"><div class="sh">{ic("search")}<input id="sq" type="search" placeholder="שם, עיר, ספר או שנה" aria-label="חיפוש בכל האתר" autocomplete="off"><button id="sx" class="rb" aria-label="סגירה">{ic("x")}</button></div><div id="sr" aria-live="polite"></div></dialog>
<script src="data.js?{v}" defer></script><script src="app.js?{v}" data-v="{v}" defer></script></body></html>'''
    (D/'index.html').write_text(h)
    for f,t in TAB.items():
        if f!='index.html': (D/f).write_text(f'<!doctype html><html lang="he" dir="rtl"><meta charset="utf-8"><meta name="robots" content="noindex"><title>משפחת מובשוביץ</title><script>location.replace("index.html"+(location.hash||"{t}"))</script><a href="index.html{t}">משפחת מובשוביץ</a></html>')
    (D/'icon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#f8f8f2"/><path d="M6 46a26 26 0 0110-20.500L26 38a10 10 0 00-4 8z" fill="#cdc2b0"/><path d="M17.500 24.500A26 26 0 0131 20v16a10 10 0 00-4 1z" fill="#b5dcb0"/><path d="M33 20a26 26 0 0113.500 4.500L37 37a10 10 0 00-4-1z" fill="#b3c9de"/><path d="M48 25.500A26 26 0 0158 46H42a10 10 0 00-4-8z" fill="#dfbcc2"/></svg>')
    (D/'pratiyut.html').write_text((U/'pratiyut.html').read_text())
    (D/'docs.js').unlink(missing_ok=True)
    print('נבנה:',len(P),'אנשים,',len(DOCS),'פריטים,',len(texts),'כתבים,',len(pl),'מקומות,',rn,'ממצאים,',len(SR),'בחיפוש; מסמכים עם אנשים:',sum(bool(x['who']) for x in dd))
