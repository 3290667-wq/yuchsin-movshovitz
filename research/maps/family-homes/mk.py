import json,math,base64
F=lambda p:base64.b64encode(open('/home/amichai/projects/mine/yuchsin/dist/fonts/'+p,'rb').read()).decode()
wid={'trunk':17,'primary':16,'secondary':15,'tertiary':12,'residential':8,'unclassified':8,'living_street':6,'pedestrian':5}
def mapsvg(fn,la0,la1,lo0,lo1,W,HL,labs,pins,k=1.0,north=False):
    K=math.cos(math.radians((la0+la1)/2));S=W/((lo1-lo0)*K);H=round((la1-la0)*S)
    P=lambda la,lo:((lo-lo0)*K*S,(la1-la)*S)
    pt=lambda g,z='':'M'+'L'.join('%.1f %.1f'%P(p['lat'],p['lon']) for p in g)+z
    A=[];R=[];B=[];HR=[];BS=[]
    ins=lambda la,lo,g:sum((g[i]['lat']>la)!=(g[i-1]['lat']>la) and lo<(g[i-1]['lon']-g[i]['lon'])*(la-g[i]['lat'])/(g[i-1]['lat']-g[i]['lat'])+g[i]['lon'] for i in range(len(g)))%2
    for e in json.load(open(fn))['elements']:
        t=e.get('tags',{});g=e['geometry']
        if not(any(la0-.002<p['lat']<la1+.002 and lo0-.002<p['lon']<lo1+.002 for p in g)): continue
        if 'building' in t:
            hit=any(ins(p[0],p[1],g) for p in pins);(BS if hit else B).append(f'<path class={"bs" if hit else "b"} d="{pt(g,"Z")}"/>')
            if hit: print('בניין',fn,t.get('addr:street'),t.get('addr:housenumber'))
        elif 'leisure' in t: A.append(f'<path class=gr d="{pt(g,"Z")}"/>')
        elif t.get('highway') in wid:
            hl=t.get('name') in HL;(HR if hl else R).append(f'<path class={"h" if hl else "r"} style="stroke-width:{wid[t["highway"]]*k:.0f}px" d="{pt(g)}"/>')
    L=''
    for la,lo,rot,s in labs:
        x,y=P(la,lo);L+=f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot})" class=sl><text>{s}</text></g>'
    N=''
    for la,lo,n,dx,dy in pins:
        x,y=P(la,lo);N+=f'<path class=ld d="M{x:.0f} {y:.0f}L{x+dx:.0f} {y+dy:.0f}"/><circle class=dot cx={x:.0f} cy={y:.0f} r=6 /><g class=pin transform="translate({x+dx:.0f} {y+dy:.0f})"><circle r=36 /><text y=14>{n}</text></g>'
    m=200/111320*S
    N+=f'<path d="M40 {H-34}h{m:.0f}" stroke="#2b2620" stroke-width=6 /><text class=sc x={40+m/2:.0f} y={H-48}>200 מטר</text>'
    if north: N+='<g transform="translate(70 80)"><path d="M0 -44L18 18L0 7L-18 18Z" fill="#2b2620"/><text class=sc y=50>צפון</text></g>'
    return f'<svg width={W} height={H} viewBox="0 0 {W} {H}">{"".join(A+B+R+HR+BS)}{L}{N}</svg>'
T='/tmp/addr2/'
LAB=[]
def auto(names):
    # תווית באמצע הקטע הארוך של הרחוב, בזווית שלו
    for n,(a0,a1,o0,o1) in names.items():
        best=None
        for e in json.load(open(T+'ta.json'))['elements']:
            if e.get('tags',{}).get('name')==n and 'highway' in e['tags']:
                g=[p for p in e['geometry'] if a0<p['lat']<a1 and o0<p['lon']<o1]
                if len(g)>1:
                    l=math.hypot(g[0]['lat']-g[-1]['lat'],g[0]['lon']-g[-1]['lon'])
                    if not best or l>best[0]: best=(l,g)
        if not best: print('אין',n);continue
        a,b=best[1][0],best[1][-1];r=-math.degrees(math.atan2(b['lat']-a['lat'],(b['lon']-a['lon'])*.8477));r=(r+90)%180-90
        LAB.append(((a['lat']+b['lat'])/2,(a['lon']+b['lon'])/2,round(r),n))
w=(32.057,32.0715,34.767,34.7838)
auto({n:w for n in ['אלנבי','שדרות רוטשילד','יהודה הלוי','הרצל','מנחם בגין','ביל"ו','סעדיה גאון','שדרות הר ציון','העלייה','קרליבך','לינקולן','אחד העם']}|{'מטלון':(32.0578,32.0596,34.769,34.7745),"אבן גבירול":w,"צ'לנוב":(32.056,32.058,34.77,34.779)})
ta=mapsvg(T+'ta.json',32.0560,32.0722,34.7655,34.7848,1600,{'ביל"ו','סעדיה גאון','מטלון'},
 LAB,
 [(32.069967,34.780354,'2',-95,-45),(32.068751,34.779863,'3',-95,45),(32.068989,34.78206,'4',90,-10),(32.057719,34.775581,'5',70,-75)],1.35,True)
hf=mapsvg(T+'hf.json',32.8068,32.8126,34.99075,34.9971,760,{'בן יהודה'},[(32.81045,34.9930,44,'בן יהודה')],[(32.80974,34.99439,'1',70,70)],1.5)
css='''@font-face{font-family:D;src:url(data:font/ttf;base64,%s)}@font-face{font-family:D;font-weight:700;src:url(data:font/ttf;base64,%s)}
*{box-sizing:border-box;margin:0;padding:0}body{width:1600px;background:#f6f0e2;color:#2b2620;font-family:D,serif;direction:rtl}
header{padding:54px 64px 34px}h1{font-size:92px;line-height:1}header p{font-size:38px;line-height:1.35;margin-top:16px;color:#5d5344}
svg{display:block;background:#efe6d2;border-block:3px solid #2b2620}.gr{fill:#dbe0c0}.b{fill:#ddd1b8}.bs{fill:#8e2c19}.r{fill:none;stroke:#fffdf7;stroke-linecap:round;stroke-linejoin:round}.h{fill:none;stroke:#e2a48f;stroke-linecap:round;stroke-linejoin:round}
.sl text,.sc{text-anchor:middle;font:700 30px D;fill:#2b2620;paint-order:stroke;stroke:#f6f0e2;stroke-width:8px;direction:rtl}.sc{font-size:28px}
.pin circle{fill:#b3402a;stroke:#f6f0e2;stroke-width:5}.pin text{text-anchor:middle;font:700 42px D;fill:#fff}.ld{stroke:#2b2620;stroke-width:4}.dot{fill:#2b2620}
.row{display:grid;grid-template-columns:760px 1fr;border-bottom:3px solid #2b2620}.row svg{border:0;border-left:3px solid #2b2620}.row>div{padding:34px 64px 30px 44px}
h2{font-size:50px;line-height:1.1}li{list-style:none;display:grid;grid-template-columns:62px 1fr;gap:18px;margin-top:22px;font-size:34px;line-height:1.28}li b{font-size:38px;display:block}
i{font-style:normal;width:60px;height:60px;border-radius:50%%;display:grid;place-items:center;font:700 36px D;color:#fff;background:#b3402a}
main{padding:40px 64px 44px;display:grid;grid-template-columns:1fr 1fr;gap:10px 64px}main h2{grid-column:1/-1}main li{grid-template-columns:1fr}
.no{grid-column:1/-1;border-top:3px solid #2b2620;padding-top:24px;margin-top:26px;font-size:32px;line-height:1.4}'''%(F('DiukimFrank-Regular.ttf'),F('DiukimFrank-Bold.ttf'))
li=lambda n,a,b:f'<li>{f"<i>{n}</i>" if n else ""}<div><b>{a}</b>{b}</div></li>'
h=f'''<!doctype html><html lang=he dir=rtl><meta charset=utf-8><style>{css}</style><header><h1>הבתים של משפחת מובשוביץ</h1><p>הכתובות שהמשפחה מסרה בבקשות ההתאזרחות, 1937 עד 1940, על מפה של היום.</p></header>{ta}
<div class=row>{hf}<div><h2>הבית של הקו הישיר</h2><ul>{li(1,'חיפה, בן יהודה 5','הרב יוסף אליהו וברכה, 1937')}</ul><h2 style="margin-top:44px">תל אביב</h2><ul>{li(2,'ביל״ו 40','הרב ישראל, ואצלו אחותו דבורה, 1937')}{li(3,'ביל״ו 10','יוכבד אלינסון ובניה, 1937')}{li(4,'סעדיה גאון 35','ירוחם לייב ודינה, 1940')}{li(5,'מטלון 74, אז «מרכז מסחרי 74»','הרב דניאל ואסתר ליבא, 1939')}</ul></div></div>
<main><h2>כתובות שלא סומנו במפה</h2><ul>{li('','הרצליה, אזור ד׳','הרב בנימין, 1940')}{li('','הרצליה, יפו 1/4','ברכה, ברשימת יוצאי אוגוסטוב')}{li('','בת שלמה','הרב יוסף אליהו, דירת הרב בבית הכנסת')}</ul><ul>{li('','כפר חסידים','הרב קרול ורבקה, 1936')}{li('','רמת השרון','הרב צבי יהודה אדלשטיין וילדיו, 1934')}{li('','פרדס כץ','יצחק ודינה אילן, ההורים של סבתא רות')}</ul>
<div class=no>הסימון לפי מספרי הבתים של היום. לא נבדק אם המספרים השתנו, ואם הבניינים עצמם הם מאותן שנים. מקורות: תיקי ההתאזרחות בארכיון המדינה, ספר אוגוסטוב, ויקיפדיה, מכון קורות. מפת הרקע: © תורמי OpenStreetMap.</div></main>'''
open(T+'map.html','w').write(h)
