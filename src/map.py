# בונה מפת SVG של אזור מוהילב-ליטא מנתוני Natural Earth (נחלת הכלל)
import json,sys,math
raw,out=sys.argv[1:3]
L0,L1,B0,B1=21.8,33.6,51.9,55.6
W=1000; k=math.cos(math.radians(53.7)); S=W/((L1-L0)*k); H=(B1-B0)*S
P=lambda lon,lat:((lon-L0)*k*S,(B1-lat)*S)
def segs(coords):
    cur=[];res=[]
    for lon,lat in coords:
        if L0-1<lon<L1+1 and B0-1<lat<B1+1: cur.append(P(lon,lat))
        elif cur: res.append(cur);cur=[]
    if cur: res.append(cur)
    return [s for s in res if len(s)>1]
d=lambda s:'M'+'L'.join('%.1f %.1f'%p for p in s)
rv=[];bd=[]
for f in json.load(open(raw+'/ne_10m_rivers_lake_centerlines.json'))['features']:
    g=f['geometry']
    if not g: continue
    for ln in ([g['coordinates']] if g['type']=='LineString' else g['coordinates']):
        rv+= [d(s) for s in segs(ln)]
for f in json.load(open(raw+'/ne_50m_admin_0_countries.json'))['features']:
    if f['properties']['ADMIN'] not in('Belarus','Lithuania'): continue
    g=f['geometry']
    for poly in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):
        for ring in poly: bd+=[d(s) for s in segs(ring)]
T=[('mal','מלסטובקה',31.40,53.33,1,'end',-16,-12),('smo','סמולוביץ',28.09,54.03,0,'middle',0,-20),('par','פאריץ׳',29.42,52.80,0,'middle',0,38),('kal','קלווריה',23.22,54.41,0,'middle',0,-20),('shk','שקלוב',30.29,54.21,0,'middle',0,-20),('zur','זורביץ',30.55,53.25,0,'end',-14,30),('nes','נשויז',26.68,53.22,1,'middle',0,42),('das','דשקובקה',30.26,53.73,0,'end',-14,8),('nov','נובוזיבקוב',31.93,52.53,0,'middle',0,38),('kos','קשטוקוביץ',32.05,53.35,0,'middle',14,42)]
s=f'<svg class="map" viewBox="0 0 {W} {H:.0f}" role="img" aria-label="מפת עיירות המשפחה בבלארוס ובליטא"><g class="bd">'+''.join(f'<path d="{x}"/>' for x in bd)+'</g><g class="rv">'+''.join(f'<path d="{x}"/>' for x in rv)+'</g>'
for id,n,lon,lat,big,a,dx,dy in T:
    x,y=P(lon,lat); s+=f'<g class="pt{" big" if big else ""}" data-p="{id}"><circle class="hit" cx="{x:.0f}" cy="{y:.0f}" r="42"/><circle class="dot" cx="{x:.0f}" cy="{y:.0f}" r="{13 if big else 8}"/><text x="{x+dx:.0f}" y="{y+dy:.0f}" style="text-anchor:{a}">{n}</text></g>'
open(out,'w').write(s+'</svg>'); print(H,len(s),len(rv),len(bd))
