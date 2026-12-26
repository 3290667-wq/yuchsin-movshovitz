# ממתין לתעודות חדשות ומכין לי גיליון לבדיקה. watch.py <שניות>
import json,glob,os,sys,time
from PIL import Image,ImageDraw
os.chdir(os.path.dirname(os.path.abspath(__file__)));S='seen.json'
seen=json.load(open(S)) if os.path.exists(S) else []
end=time.time()+int(sys.argv[1]);new=[]
def scan():
    r=[]
    for f in sorted(glob.glob('findings/*.json')):
        try:d=json.load(open(f))
        except Exception:continue
        for x in d.get('docs',[]):
            p=x.get('file','').replace('research/','')
            if p and p not in seen and os.path.exists(p) and p not in [a[0] for a in r]: r.append((p,x))
    return r
while time.time()<end:
    new=scan()
    if len(new)>=6: break
    time.sleep(10)
new=new[:12]
if new:
    W=Image.new('RGB',(1600,400*((len(new)+3)//4)),'white');dr=ImageDraw.Draw(W)
    for i,(p,x) in enumerate(new):
        try:
            im=Image.open(p).convert('RGB');im.thumbnail((390,375));W.paste(im,(400*(i%4),400*(i//4)+20))
        except Exception as e:print('BAD',p,e)
        dr.text((400*(i%4)+5,400*(i//4)+3),f'{i} {p}',fill='red')
        print(i,p,'|',x.get('title'),'|',x.get('caption'),'|',x.get('date'),'|',x.get('level'),'|',x.get('source'))
    W.save('/tmp/yuchsin/sheet.png')
    json.dump(seen+[p for p,_ in new],open(S,'w'))
print('findings:',[os.path.basename(f)[:-5] for f in glob.glob('findings/*.json')],'new',len(new))
