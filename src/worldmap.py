# מפת הרקע של «המקומות»: Natural Earth (נחלת הכלל). שימוש: python3 src/worldmap.py /tmp/ne src/worldmap.json
import json,sys,math
raw,out=sys.argv[1:3]
def P(lon,lat):
    lat=max(-60,min(80,lat));return (lon+90)*10,(100-math.degrees(math.log(math.tan(math.pi/4+math.radians(lat)/2))))*10
BOX=(-88,-10,62,76);FINE=[(8,43,48,63),(33.8,29,37,34)]
inb=lambda p,b:b[0]<=p[0]<=b[2] and b[1]<=p[1]<=b[3]
def polys(g): return [g['coordinates']] if g['type']=='Polygon' else g['coordinates']
def clip(r,b):
    for ax,v,s in((0,b[0],1),(0,b[2],-1),(1,b[1],1),(1,b[3],-1)):
        o=[]
        for i in range(len(r)):
            p,q=r[i-1],r[i];a,c=(p[ax]-v)*s>=0,(q[ax]-v)*s>=0
            if a!=c:
                t=(v-p[ax])/(q[ax]-p[ax]);o.append((p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1])))
            if c:o.append(q)
        r=o
        if not r:return r
    return r
def path(r,tol,z=''):
    o=[];l=None
    for i,p in enumerate(r):
        x,y=P(*p[:2])
        if l is None or i==len(r)-1 or abs(x-l[0])+abs(y-l[1])>tol:o.append(f'{x:.2f} {y:.2f}');l=(x,y)
    return 'M'+'L'.join(o)+z if len(o)>1 else ''
J=lambda f:json.load(open(f'{raw}/{f}.json'))['features']
def area(f,tol):
    o=''
    for x in J(f):
        for poly in polys(x['geometry']):
            for r in poly:
                c=clip([p[:2] for p in r],BOX)
                if len(c)>3:o+=path(c,tol,'Z')
    return o
land=area('ne_50m_land',.25);lakes=area('ne_50m_lakes',.25)
for x in J('ne_10m_lakes'):
    if not x['geometry']:continue
    for poly in polys(x['geometry']):
        if any(inb(poly[0][0],b) for b in FINE):lakes+=path(poly[0],.02,'Z')
def lines(f,boxes,tol):
    o=''
    for x in J(f):
        g=x['geometry']
        if not g:continue
        for ln in([g['coordinates']] if g['type']=='LineString' else g['coordinates']):
            cur=[]
            for p in ln+[None]:
                if p and any(inb(p,b) for b in boxes):cur.append(p)
                elif cur:
                    if len(cur)>1:o+=path(cur,tol)
                    cur=[]
    return o
d=dict(land=land,lakes=lakes,rivers=lines('ne_10m_rivers_lake_centerlines',FINE,.12),borders=lines('ne_50m_admin_0_boundary_lines_land',[BOX],.15))
json.dump(d,open(out,'w'));print({k:len(v) for k,v in d.items()})
