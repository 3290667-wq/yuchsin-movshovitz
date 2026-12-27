import json,base64,os,urllib.request
b64=lambda f:base64.b64encode(open(f,'rb').read()).decode()
t="Redraw image 1 with exactly the same composition, palette and linocut style, changing only the copper vessel: replace it with the elegant copper ewer from image 2 (one curved handle, one pouring lip, round foot), tilted and fully visible inside the frame, the water flowing out of its lip into the river. No second spout. The empty sky at upper left must be plain flat very pale ice blue #e4eeee, completely empty. No text."
b=json.dumps({"contents":[{"parts":[{"text":t}]+[{"inlineData":{"mimeType":"image/jpeg","data":b64(f)}} for f in('hero-wide-v1.png','hero-tall.png')]}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":"16:9","imageSize":"2K"}}}).encode()
r=urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image:generateContent',b,{'Content-Type':'application/json','x-goog-api-key':os.environ['GEMINI_API_KEY']})
d=json.load(urllib.request.urlopen(r,timeout=300))
for p in d['candidates'][0]['content']['parts']:
    if 'inlineData' in p and not p.get('thought'):open('hero-wide.png','wb').write(base64.b64decode(p['inlineData']['data']))
