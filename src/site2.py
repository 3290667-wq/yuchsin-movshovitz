import json,glob,html,pathlib,re
from PIL import Image
S=pathlib.Path(__file__).parent;R=S.parent;F=R/'research';D=R/'dist'
e=lambda s:html.escape(str(s or ''),quote=True)
SK={'blocked'}
FD={}
for f in sorted((F/'findings').glob('*.json')):
    try:
        q=json.loads(f.read_text())
        if q.get('site') is not False: FD[f.stem]=q # site:false = חומר גולמי שכבר שולב בקבצים אחרים
    except Exception as x: print('קובץ לא תקין',f,x)
EXC=set(json.loads((F/'exclude.json').read_text())) if (F/'exclude.json').exists() else set()
def host(u): return re.sub(r'^https?://(www\.)?','',u).split('/')[0]
NM={'journaliststudio.google.com':'ארכיון המדינה, תיקי ההתאזרחות','gw.geneanet.org':'ספר משפחת אילן, ג׳ניאנט','loebtree.com':'אילן משפחות פלדמן','he.wikipedia.org':'ויקיפדיה','commons.wikimedia.org':'ויקישיתוף','toladot.blogspot.com':'תולדות ושורשים','isheiisrael.wordpress.com':'אישי ישראל','tsviain.wordpress.com':'אתר משפחת עין','onegshabbat.blogspot.com':'עונג שבת','amhasefer.wordpress.com':'עם הספר','geni.com':'אתר ג׳ני','kikar.co.il':'כיכר השבת','kfar-hasidim.org.il':'אתר כפר חסידים','shtetle.com':'אתר העיירות','machonkorot.co.il':'מכון קורות','evel.co.il':'רשימת הנפטרים','shimur.org':'שימור אתרים','ynet.co.il':'וואינט','kehilalinks.jewishgen.org':'קהילות, ג׳ואיש־ג׳ן','jewishgen.org':'ג׳ואיש־ג׳ן','en.wikipedia.org':'ויקיפדיה באנגלית','ru.wikipedia.org':'ויקיפדיה ברוסית'}
def src(us):
    o=[];seen=set()
    for u in us or []:
        for v in re.findall(r'https?://[^\s;]+',u):
            n=NM.get(host(v),host(v)); 
            if n in seen: continue
            seen.add(n);o.append(f'<a href="{e(v)}" rel="noopener">{e(n)}</a>')
    return '<span class="s">מקור: '+', '.join(o)+'</span>' if o else ''
LV={'מתועד':'','תקציר':'<span class="tag est">נקרא רק בתקציר חיפוש</span>','אפשרי':'<span class="tag est">אפשרי, לא הוכח</span>','מסורת':'<span class="tag est">לפי מסירה בלבד</span>'}
# --- תעודות
DOCS=[];(D/'media').mkdir(exist_ok=True)
for sl,d in FD.items():
    for x in d.get('docs',[]):
        p=F/x['file'].replace('research/','')
        if not p.exists() or p.name in EXC: continue
        o=D/'media'/(p.stem+'.webp');t=D/'media'/(p.stem+'-t.webp')
        if not o.exists():
            im=Image.open(p).convert('RGB');a=im.copy();a.thumbnail(tuple(x.get('px',(1500,1900))));a.save(o,quality=84);im.thumbnail((420,520));im.save(t,quality=78)
        w,h=Image.open(t).size
        DOCS.append(dict(id=p.stem,slug=sl,t=x.get('title',''),c=x.get('caption',''),d=x.get('date',''),k=x.get('kind','מקום'),r=x.get('rights',''),u=(re.findall(r'https?://\S+',x.get('source','')) or [''])[0],l=x.get('level',''),w=w,h=h))
OR=['תעודה','ספר','עיתון','מצבה','אדם','מקום'];DOCS.sort(key=lambda x:OR.index(x['k']) if x['k'] in OR else 9)
IX={x['id']:i for i,x in enumerate(DOCS)}
def th(x): return f'<button class="th" data-i="{IX[x["id"]]}" data-k="{e(x["k"])}"><img loading="lazy" src="media/{x["id"]}-t.webp" width="{x["w"]}" height="{x["h"]}" alt="{e(x["t"])}"><span>{e(x["t"])}</span></button>'
def strip(ids):
    q=[th(DOCS[IX[i]]) for i in ids if i in IX]
    return '<div class="strip">'+''.join(q)+'</div>' if q else ''
def archive():
    ks=[k for k in OR if any(x['k']==k for x in DOCS)];PL={'תעודה':'תעודות','ספר':'ספרים','עיתון':'עיתונים','מצבה':'מצבות','אדם':'אנשים','מקום':'מקומות'}
    return '<div class="fl"><button class="on" data-f="">הכול, '+str(len(DOCS))+'</button>'+''.join(f'<button data-f="{k}">{PL[k]}, {sum(x["k"]==k for x in DOCS)}</button>' for k in ks)+'</div><div class="gal">'+''.join(map(th,DOCS))+'</div>'
def docsjson(): return json.dumps(DOCS,ensure_ascii=False).replace('</','<\\/')
# --- ענפים
A='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 5l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def branches():
    root=[];st=[(-1,root)];n=0;miss=[]
    for ln in (S/'tree.txt').read_text().split('\n'):
        if not ln.strip(): continue
        if ln[0]=='#': root.append(('H',ln[1:].strip()));st=[(-1,root)];continue
        dep=len(ln)-len(ln.lstrip());k,sl=ln.strip().split('@')
        p=next((p for p in FD.get(sl,{}).get('people',[]) if p['name'].startswith(k)),None)
        if not p: miss.append(ln);continue
        n+=1;ch=[]
        while st[-1][0]>=dep: st.pop()
        st[-1][1].append(('P',p,ch));st.append((dep,ch))
    if miss: print('חסרים באילן:',miss)
    def r(it):
        if it[0]=='H': return f'<h3>{e(it[1])}</h3>'
        _,p,ch=it
        b=f'<div class="b"><p>{e(p.get("bio"))}</p>'+LV.get(p.get('level'),'')+src(p.get('sources'))+'</div>'
        cnt=sum(1 for _ in ch)
        y=f'<small>{e(p["years"])}</small>' if p.get('years') else ''
        return f'<details class="p"><summary>{A}<span><b>{e(p["name"])}</b>{y}</span></summary>{b}'+(''.join(map(r,ch)) and '<div class="ch">'+''.join(map(r,ch))+'</div>')+'</details>'
    return ''.join(map(r,root)),n
def texts(sl):
    return ''.join(f'<details class="p"><summary>{A}<span><b>{e(t["title"])}</b></span></summary><div class="b poem">{e(t["text"])}</div></details>' for t in FD.get(sl,{}).get('texts',[]))
def places(sls):
    o=''
    for sl in sls:
        for p in FD.get(sl,{}).get('places',[]): o+=f'<details class="p"><summary>{A}<span><b>{e(p["name"])}</b></span></summary><div class="b"><p>{e(p["text"])}</p>{src([p.get("source","")])}</div></details>'
    return o
