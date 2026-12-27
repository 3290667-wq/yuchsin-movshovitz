import json,math,base64,html
LA0,LA1,LO0,LO1=53.2140,53.2250,26.6672,26.6872
K=math.cos(math.radians(53.22));S=1600/((LO1-LO0)*K);W=1600;H=round((LA1-LA0)*S)
def P(la,lo): return (lo-LO0)*K*S,(LA1-la)*S
d=json.load(open('osm.json'))['elements']
def pth(g,z=''): return 'M'+'L'.join('%.1f %.1f'%P(p['lat'],p['lon']) for p in g)+z
A=[];R=[];B=[];FAM=[];NM={}
wid={'primary':20,'secondary':20,'tertiary':18,'residential':14,'unclassified':14,'living_street':12,'service':6,'pedestrian':9}
KEEP={275688103:0}
site={275688104:'s',275688503:'s',128273254:'s',128273247:'s',128273504:'s'}
for a in EXTRA_SITE if 'EXTRA_SITE' in globals() else []: site[a]='s'
water=''
for e in d:
  t=e.get('tags',{});rel=e['type']=='relation'
  gs=[e['geometry']] if 'geometry' in e and not rel else [m['geometry'] for m in e.get('members',[]) if m.get('geometry')]
  if not gs or e['type']=='node': continue
  if t.get('natural')=='water':
    if rel:
      # תפירת קטעי החוף לטבעות
      seg=[[(p['lat'],p['lon']) for p in g] for g in gs];out=[]
      while seg:
        r=seg.pop(0)
        while r[0]!=r[-1]:
          for i,s in enumerate(seg):
            if s[0]==r[-1]: r+=s[1:];seg.pop(i);break
            if s[-1]==r[-1]: r+=s[::-1][1:];seg.pop(i);break
          else: break
        out.append('M'+'L'.join('%.1f %.1f'%P(*p) for p in r)+'Z')
      A.append(f'<path class=w fill-rule=evenodd d="{"".join(out)}"/>')
    else: A.append(f'<path class=w d="{pth(gs[0],"Z")}"/>')
  elif t.get('waterway'): A+= [f'<path class=wl d="{pth(g)}"/>' for g in gs]
  elif t.get('landuse')=='cemetery' and t.get('religion')=='jewish': A.append(f'<path class=cem d="{pth(gs[0],"Z")}"/>')
  elif t.get('leisure') in('park','garden') or t.get('landuse') in('forest','grass'): A.insert(0,''.join(f'<path class=gr d="{pth(g,"Z")}"/>' for g in gs if g[0]==g[-1]))
  if 'building' in t: B+= [f'<path class="{"bs" if e["id"] in site else "b"}" d="{pth(g,"Z")}"/>' for g in gs]
  h=t.get('highway')
  if h in wid:
    n=t.get('name:ru','');c=''
    la=max(p['lat'] for p in gs[0])
    if n=='улица Шимко': c='f1'
    if n=='улица 1 Мая': c='f1'
    if n=='Ленинская улица' and sum(p['lon'] for p in gs[0])/len(gs[0])<26.6767: c='f2'
    R.append(f'<path class=r style="stroke-width:{wid[h]}px" d="{pth(gs[0])}"/>')
    if c:
      g=[p for p in gs[0] if c!='f1' or n!='улица 1 Мая' or p['lon']>26.6715]
      if len(g)>1: FAM.append(f'<path class={c} d="{pth(g)}"/>')
def lab(la,lo,rot,big,sm,cls=''):
  x,y=P(la,lo);return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot})" class="sl {cls}"><text>{big}</text>'+(f'<text y=21 class=sm>{sm}</text>' if sm else '')+'</g>'
def pin(la,lo,n,c,dx=0,dy=0):
  x,y=P(la,lo);l=f'<path d="M{x:.0f} {y:.0f}L{x+dx:.0f} {y+dy:.0f}" class=ld /><circle cx={x:.0f} cy={y:.0f} r=5 class=dot />' if dx or dy else ''
  return l+f'<g transform="translate({x+dx:.0f} {y+dy:.0f})" class="pin {c}"><circle r=25 /><text y=10>{n}</text></g>'
exec(open('items.py').read())
F=lambda p:base64.b64encode(open('/home/amichai/projects/mine/yuchsin/dist/fonts/'+p,'rb').read()).decode()
css='''@font-face{font-family:D;src:url(data:font/ttf;base64,%s)}@font-face{font-family:D;font-weight:700;src:url(data:font/ttf;base64,%s)}
*{box-sizing:border-box;margin:0}body{width:1600px;background:#f6f0e2;color:#2b2620;font-family:D,serif;direction:rtl}
header{padding:54px 64px 34px}h1{font-size:92px;line-height:1}header p{font-size:35px;line-height:1.35;margin-top:16px;color:#5d5344}
svg{display:block;background:#efe6d2;border-block:3px solid #2b2620}
.w{fill:#b9d0d3}.wl{fill:none;stroke:#b9d0d3;stroke-width:5}.gr{fill:#dbe0c0}.cem{fill:#c9d2a6;stroke:#5f6b35;stroke-width:3;stroke-dasharray:9 6}
.b{fill:#d3c6ab}.bs{fill:#1f4e5f}.r{fill:none;stroke:#fffdf7;stroke-linecap:round;stroke-linejoin:round}
.f1{fill:none;stroke:#b3402a;stroke-width:13;stroke-linecap:round}.f2{fill:none;stroke:#b3402a;stroke-width:12;stroke-dasharray:3 21;stroke-linecap:round}
.zone{fill:#b3402a22;stroke:#b3402a;stroke-width:5;stroke-dasharray:14 9}
.sl text{text-anchor:middle;font:700 27px D;fill:#2b2620;paint-order:stroke;stroke:#f6f0e2;stroke-width:7px;direction:rtl}.sl .sm{font-size:21px;font-weight:400;fill:#5d5344}.sl.fam text{fill:#8e2c19}
.sl.wt text{fill:#3b6870;stroke:#b9d0d3;stroke-width:3px}
.pin circle{stroke:#f6f0e2;stroke-width:4}.pin text{text-anchor:middle;font:700 30px D;fill:#fff}.fa circle{fill:#b3402a}.si circle{fill:#1f4e5f}.lo circle{fill:#fff;stroke:#6b6255;stroke-dasharray:6 4}.lo text{fill:#6b6255}.ld{stroke:#2b2620;stroke-width:2.5}.dot{fill:#2b2620;stroke:none}
main{padding:44px 64px 40px;display:grid;grid-template-columns:1fr 1fr;gap:20px 64px}h2{font-size:44px;line-height:1.1}h2 small{display:block;font-size:28px;font-weight:400;color:#5d5344;margin-top:8px;line-height:1.3}
li{list-style:none;display:grid;grid-template-columns:54px 1fr;gap:16px;margin-top:22px;font-size:30px;line-height:1.3}li b{font-size:33px;display:block}
i{font-style:normal;width:52px;height:52px;border-radius:50%%;display:grid;place-items:center;font:700 30px D;color:#fff}.fa i{background:#b3402a}.si i{background:#1f4e5f}.lo i{border:3px dashed #6b6255;color:#6b6255}
.no{grid-column:1/-1;border-top:3px solid #2b2620;padding-top:24px;font-size:31px;line-height:1.4}.src{font-size:24px;color:#5d5344;margin-top:14px;line-height:1.35}'''%(F('DiukimFrank-Regular.ttf'),F('DiukimFrank-Bold.ttf'))
li=lambda k,L:''.join(f'<li class={k}><i>{n}</i><div><b>{a}</b>{b}</div></li>' for n,a,b in L)
x,y=60,H-60;m=200/111320*S
sc=f'<path d="M60 {y}h{m:.0f}" stroke="#2b2620" stroke-width=6 /><text x={60+m/2:.0f} y={y-14} style="font:26px D;text-anchor:middle;direction:rtl">200 מטר</text><g transform="translate(90 100)"><path d="M0 -50L20 20L0 8L-20 20Z" fill="#2b2620"/><text y=54 style="font:700 28px D;text-anchor:middle">צפון</text></g>'
open('map.html','w').write(f'<!doctype html><html lang=he dir=rtl><meta charset=utf-8><style>{css}</style><header><h1>{T}</h1><p>{SUB}</p></header><svg width={W} height={H} viewBox="0 0 {W} {H}">{"".join(A)}{"".join(R)}{"".join(FAM)}{ZONE}{"".join(B)}{"".join(LAB)}{"".join(PIN)}{sc}</svg><main><section><h2>{H1}</h2><ul style="padding:0">{li("fa",L1)}</ul></section><section><h2>{H2}</h2><ul style="padding:0">{li("si",L2)}{li("lo",L3)}</ul></section><div class=no>{NOTE}<div class=src>{SRC}</div></div></main>')
