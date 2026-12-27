#!/usr/bin/env python3
"""בונה את docs/ממצאים.md מתוך research/findings/*.json. הרצה: python3 docs/make_docs.py"""
import json,glob,os,re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
T={'naturalization':'תיקי ההתאזרחות','archives':'ארכיונים ומפקדים','ateret-yisrael':'הספר «עטרת ישראל»','berman-ellinson':'ברמן ואלינסון, הבנות','binyamin-yerucham':'הרב בנימין והרב ירוחם','books-old':'ספרי המשפחה הישנים','daniel-israel':'הרב דניאל והרב ישראל','deep-roots':'הדורות שלפני רבי אליהו','edelstein':'משפחת אדלשטיין','hochman-song':'רבי מרדכי הוכמן והשיר','ilan':'סבתא רות, משפחת אילן ופלדמן','karol':'משפחת קרול','malastovka':'מלסטובקה','nesvizh':'נשויז','noach-sons':'בני רבי נח','towns':'עיירות המשפחה','ye-children':'ילדי הרב יוסף אליהו','yosef-eliyahu':'הרב יוסף אליהו מבת שלמה'}
def s(x):
    if isinstance(x,list): return ' · '.join(map(s,x))
    if isinstance(x,dict): return ' – '.join(s(v) for v in x.values() if v)
    return re.sub(r'\s*\n\s*',' ',str(x)).strip()
def u(x): return re.sub(r'(?<![(<])(https?://[^\s·]+)',r'<\1>',s(x))
o=['# כל הממצאים, לפי נושא','','הקובץ נוצר אוטומטית מ־`research/findings`. לא לערוך ידנית.','','## תוכן','']
D=[(os.path.basename(f)[:-5],json.load(open(f))) for f in sorted(glob.glob('research/findings/*.json'))]
o+=[f'- [{T.get(k,k)}](#{k})' for k,_ in D]
for k,d in D:
    o+=['',f'<a id="{k}"></a>','',f'## {T.get(k,k)}','',s(d.get('summary',''))]
    if d.get('people'):
        o+=['','### אנשים','']
        for p in d['people']:
            e=[('הורה',p.get('parent')),('בן או בת זוג',p.get('spouse')),('שנים',p.get('years')),('ודאות',p.get('level'))]
            o.append(f"- **{s(p['name'])}**"+''.join(f' | {a}: {s(b)}' for a,b in e if b))
            if p.get('bio'): o+=['',f"  {s(p['bio'])}",'']
            if p.get('quote'): o+=[f"  > {s(p['quote'])}",'']
            if p.get('sources'): o+=[f"  מקור: {u(p['sources'])}",'']
    if d.get('docs'):
        o+=['','### תעודות ותמונות','']
        for x in d['docs']:
            f=s(x.get('file',''));p='research/'+f
            o+=[f"**{s(x.get('title',''))}**"+(f" ({s(x['date'])})" if x.get('date') else ''),'',s(x.get('caption','')),'']
            if f and os.path.exists(p): o+=[f'<img src="../{p}" width="360" alt="">','']
            if x.get('source'): o+=[f"מקור: {u(x['source'])}",'']
    if d.get('texts'):
        o+=['','### טקסטים','']
        for x in d['texts']: o+=[f"**{s(x['title'])}**",'']+['> '+l for l in str(x['text']).split('\n')]+['',f"מקור: {u(x.get('source',''))}",'']
    if d.get('places'):
        o+=['','### מקומות','']+[f"- **{s(x['name'])}:** {s(x['text'])} {u(x.get('source',''))}" for x in d['places']]
    for a,b in (('corrections','תיקונים והסתייגויות'),('next','מה עוד לבדוק'),('blocked','מקורות שנחסמו')):
        if d.get(a): o+=['',f'### {b}','']+[f'- {u(x)}' for x in d[a]]
    if d.get('links'): o+=['','### קישורים','']+[f"- [{s(x['title'])}](<{s(x['url'])}>)" for x in d['links']]
open('docs/ממצאים.md','w').write('\n'.join(o)+'\n')
