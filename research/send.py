# send.py <קובץ media> "<כיתוב>" ... — שולח תמונה פעם אחת בלבד
import json,os,sys,urllib.request,time
os.chdir(os.path.dirname(os.path.abspath(__file__)));L='sent.json';s=json.load(open(L)) if os.path.exists(L) else []
a=sys.argv[1:]
for p,c in zip(a[::2],a[1::2]):
    if p in s: print('כבר נשלח',p);continue
    b=json.dumps({'chatId':'972583290667@c.us','imagePath':os.path.abspath(p),'caption':c}).encode()
    try:
        r=urllib.request.urlopen(urllib.request.Request('http://localhost:3002/send-image',b,{'Content-Type':'application/json'}),timeout=60);print(r.status,p);s.append(p);json.dump(s,open(L,'w'))
    except Exception as e:print('ERR',p,e,getattr(e,'read',lambda:b'')()[:200])
    time.sleep(2)
