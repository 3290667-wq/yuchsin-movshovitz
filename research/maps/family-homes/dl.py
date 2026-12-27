import urllib.request,urllib.parse,time
def get(n,bb):
    q=f'[out:json][timeout:90];(way["highway"~"^(trunk|primary|secondary|tertiary|residential|unclassified|living_street|pedestrian)$"]({bb});way["building"]({bb});way["leisure"~"park|garden"]({bb});way["natural"="coastline"]({bb}););out geom tags;'
    for k in range(4):
        try:
            d=urllib.request.urlopen(urllib.request.Request('https://overpass-api.de/api/interpreter',data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'family-history-map/1.0'}),timeout=120).read();break
        except Exception as e: print(e);time.sleep(12)
    open(n,'wb').write(d);print(n,len(d))
get('ta.json','32.0545,34.7600,32.0745,34.7850');get('hf.json','32.8060,34.9895,32.8135,34.9985')
