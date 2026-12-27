# איורי ג'מיני לאתר (אושר ע"י עמיחי 27.12.2026, "תוסיף אלמנטים של עיצוב עם ג'מיני")
import json,base64,os,sys,urllib.request,concurrent.futures as cf
KEY=os.environ['GEMINI_API_KEY']
ST=("Contemporary editorial illustration in the style of a hand-pulled linocut and cut-paper print. Strictly limited palette: very deep teal ink #0d2f3a, river blue #1d6a86, pale ice blue #dbe8e8, soft white, and one copper-orange accent #b9602f used sparingly. Bold flat shapes, crisp edges, elegant negative space, fine print grain. Sophisticated, calm, museum-poster quality. "
"Absolutely no text, no letters, no numbers, no signature, no border, no crosses, no churches, no flags, no women. ")
P={
'hero-wide':('16:9',"A single luminous blue river is poured from a large tilted antique copper washing ewer with one spout, entering at the upper right corner, and winds in broad generous curves diagonally down across the whole scene: first through a snowy 18th-century Belarusian Jewish shtetl of small steep-roofed wooden houses with a few copper-lit windows and bare birch trees on the right, then past dark pine forest, and at the far lower left it reaches a sunny Mediterranean coast with low green-blue Carmel hills, cypress trees and small stone houses. Large calm empty pale sky area in the upper left and centre for a headline."),
'hero-tall':('9:16',"Vertical composition. The top 40 percent is a calm empty deep-teal #0d2f3a flat night sky with nothing in it. In the middle right a large tilted antique copper washing ewer pours a single luminous blue river which winds down in broad curves through a snowy Belarusian shtetl of small steep-roofed wooden houses with copper-lit windows and bare birches, toward the bottom of the picture where stone houses and cypress trees of the Carmel hills stand."),
'nesvizh':('4:3',"An 18th-century Belarusian Jewish market town beside a still lake in early morning: rows of low wooden houses with steep shingled roofs, a tall multi-tiered-roof wooden synagogue at the centre, market stalls, a horse cart, birch trees, reflections in the water."),
'sled':('4:3',"A winter tale: a vast snowfield at night under falling snow. In the foreground a bearded rabbi in a long dark coat and fur hat sits peacefully on a mound of snow, deeply absorbed in a large open book. Far away on the winding track, small, a horse-drawn sledge with a coachman with an empty seat rides off toward dark pine forest. Copper lantern on the distant sledge."),
'ship':('4:3',"1934: an early 20th-century passenger steamship seen from a low angle crossing calm deep-blue sea toward the bay of Haifa, with the long ridge of Mount Carmel and small white houses on its slope at dawn, copper sun low over the horizon, thin line of smoke, a few seagulls."),
'batshlomo':('4:3',"A tiny farming village on the slopes of Mount Carmel in the 1930s: one single street lined with simple low stone houses with tiled roofs, one small stone synagogue building with arched windows, cypress and olive trees, vineyard rows in front, wide sky, warm copper evening light on the roofs."),
}
def go(n):
    if os.path.exists(n+'.png'):return n,'קיים'
    ar,t=P[n]
    b=json.dumps({"contents":[{"parts":[{"text":ST+"Scene: "+t}]}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":ar,"imageSize":"2K"}}}).encode()
    r=urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image:generateContent',b,{'Content-Type':'application/json','x-goog-api-key':KEY})
    try:d=json.load(urllib.request.urlopen(r,timeout=300))
    except urllib.error.HTTPError as e:return n,e.code,e.read()[:300]
    for p in d['candidates'][0].get('content',{}).get('parts',[]):
        if 'inlineData' in p and not p.get('thought'):open(n+'.png','wb').write(base64.b64decode(p['inlineData']['data']));return n,'ok',d['usageMetadata']['totalTokenCount']
    return n,str(d)[:300]
with cf.ThreadPoolExecutor(3) as x:
    for r in x.map(go,sys.argv[1:] or P):print(r)
