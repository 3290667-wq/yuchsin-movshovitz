"""טבלאות מפקדי נשויז מתוך research/sources/*.md. רק הטבלאות: ההערות הפרשניות שבקבצים לא עולות לאתר."""
import re,html,pathlib
R=pathlib.Path(__file__).parent.parent
FILES=[('mishpachot-haezor-2026-12-27.md','משפחות האזור: הצלבה בין חמש רשימות, 1816 עד 1937'),('jewishgen-1816-mordukh-nesvizh-p1.md','1816: בתים 7 עד 33, ובהם קלמן בן בנימין'),('jewishgen-1850-beniamin-nesvizh-p4.md','1850: בתים 411, 412 ו־428'),('jewishgen-hochman-nesvizh-full.md','כל הרישומים של משפחת הוכמן, 1834 עד 1874'),('jewishgen-gabrielov-nesvizh-p4.md','גבריאלוב: רישומים מ־1834 ומ־1867 עד 1879')]
def cell(s):
    s=s.replace('**','').replace("'''",'').replace('NHAB ','')
    s=re.sub(r'\s*(—|–)?\s*(נולד ~1851, לבדוק.*|נולד ~1838; ייתכן[^;,]*?!|מרדוך בן מובשה נ. ~1814!|על שם .*|בן שנקרא .*|פייגה — אשה שנייה.*|אחיות של רבי נח.*|רייזליה, אשתו הראשונה.*|מרדכי בן בנימין = .*|רבי בנימין בן אליהו$|נח בן מרדכי גאוכמן, נ. ~1840.*|קלמן בן בנימין, אחי אליהו!.*)','',s)
    s=re.sub(r'\s*=\s*(רבי נח!|מרדכי|שלמה[^|]*)\s*$','',s);s=re.sub(r'^שלמה בן בנימין — .*$','',s)
    s=re.sub(r'^(שלמה בן בנימין.*|יוכבד\s*|גינדה בת לייזר,.*|משה יענקל בן נח,.*|רבי בנימין בן אליהו.*)$','',s.strip(' —')).replace('—',',')
    return s.replace('!','').replace(' - ',' ').strip(' —;') or ''
def tables():
    o='';n=0
    for f,t in FILES:
        b='';rows=[]
        def flush():
            nonlocal b,rows,n
            if rows:
                h,*q=rows;n+=len(q)
                b+='<div class="tw"><table><thead><tr>'+''.join(f'<th>{html.escape(c)}</th>' for c in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td><bdi>{html.escape(c)}</bdi></td>' for c in r)+'</tr>' for r in q)+'</tbody></table></div>'
            rows=[]
        for l in (R/'research/sources'/f).read_text().split('\n'):
            if l.startswith('|'):
                c=[cell(x) for x in l.strip().strip('|').split('|')]
                if not all(re.fullmatch(r'-*',x) for x in c) or not re.match(r'^\|[-|\s]+$',l): rows.append(c)
            else:
                flush()
                m=re.match(r'^###\s+(.*)',l)
                if m and re.match(r'(בית|18)',m[1]): b+='<h4>'+html.escape(re.sub(r'\s*—.*$|\*+','',m[1]).replace('!','').replace('NHAB ','').strip(' :'))+'</h4>'
        flush();o+=f'<h3>{t}</h3>{b}'
    return o,n
