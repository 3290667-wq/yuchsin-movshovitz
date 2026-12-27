# הדורות של היום: דודים, אחים ובני דודים. לפי עמיחי, 27.12.2026.
# טלפונים ופרטי קשר פרטיים לא נשמרים כאן: ~/.secrets/yuchsin-contacts.json, ובאתר הם מוצפנים (secret.js). פרטי קשר ציבוריים: PUB.
import json,os,pathlib,base64
from site2 import e
SECRET=pathlib.Path.home()/'.secrets/yuchsin-contacts.json'
A='לפי עמיחי'
# מזהה, הורה, שם מלא, שם באילן, סיפור, נישואין
F=[
('f-irit','3','אירית לבית מובשוביץ','אירית','<p>הילדה השנייה של סבא מרדכי שלמה וסבתא רות, אחרי אליסף.</p>',''),
('f-rinat','3','רינת לבית מובשוביץ','רינת','<p>הילדה השלישית של סבא מרדכי שלמה וסבתא רות. ילדיה: פז, עומר והדר.</p>',''),
('f-adir','3','אדיר מובשוביץ','אדיר','<p>הצעיר בילדיהם של סבא מרדכי שלמה וסבתא רות. ילדיו: שלף, התאומים זיו ונוגה, ושחר.</p>',''),
('f-paz','f-rinat','פז','פז','',''),('f-omer','f-rinat','עומר','עומר','',''),('f-hadar','f-rinat','הדר','הדר','',''),
('f-shelef','f-adir','שלף מובשוביץ','שלף','',''),
('f-ziv','f-adir','זיו מובשוביץ','זיו','<p>תאומים עם נוגה.</p>',''),('f-noga','f-adir','נוגה מובשוביץ','נוגה','<p>תאומים עם זיו.</p>',''),
('f-shachar','f-adir','שחר מובשוביץ','שחר','',''),
('f-bracha','2','ברכה לוי לבית מובשוביץ','ברכה','<p>הבכורה בילדיו של אליסף. היא נושאת את שמה של ברכה לבית גריצן, אשתו של הרב יוסף אליהו מבת שלמה.</p>',''),
('f-malka','2','מלכה (מלי) רוזנברג לבית מובשוביץ','מלכה','<p>השלישית בילדיו של אליסף, אחרי עמיחי.</p>','נעם רוזנברג'),
('f-shira','2','שירה לבית מובשוביץ','שירה','<p>הרביעית בילדיו של אליסף. מעצבת פנים. בת המצווה שלה הייתה בתשע״ג, 2012 או 2013.</p>',''),
('f-eliyahu','2','אליהו מובשוביץ','אליהו','<p>הצעיר בילדיו של אליסף. נושא את השם שחוזר במשפחה מאז רבי אליהו הלוי מנשויז.</p>',''),
('f-michal','1','מיכל מובשוביץ','מיכל','<p>בתם של עמיחי ואלישבע.</p>',''),
('f-bentzion','1','בן ציון מובשוביץ','בן ציון','<p>בנם של עמיחי ואלישבע.</p>',''),
('f-yael','1','יעל מובשוביץ','יעל','<p>בתם של עמיחי ואלישבע.</p>',''),
('f-gili','1','גילי־תהילה מובשוביץ','גילי־תהילה','<p>בתם של עמיחי ואלישבע.</p>',''),
('f-yosef','1','יוסף־אליהו מובשוביץ','יוסף־אליהו','<p>בנם של עמיחי ואלישבע.</p>',''),
]
PUB={'dor-2':[['בית התוכנה «אחד ועוד אחד»','072-315-4980','contact@oneplusone.co.il','https://oneplusone.co.il/']],
'dor-1':[['מכון דיוקים','','','https://diukim-il.com/']]}
def add_family(P,add,link,dr,idx):
    m=lambda k:dr.get(k,k)
    for i,par,n,s,h,sp in F:
        add(i,n,h=h or f"<p>{e(P[m(par)]['s'])}: הדור הבא.</p>",src=[],s=s,ys='',g=A)
        if sp: P[i]['sp']=sp
        link(m(par),i);idx('אדם',n,'',P[i]['h'],'#'+i)
    # סדר הלידה: אליסף, אירית, רינת, אדיר; ברכה, עמיחי, מלכה, שירה, אליהו
    P[dr['3']]['ch'].sort(key=lambda x:[dr['2'],'f-irit','f-rinat','f-adir'].index(x))
    P[dr['2']]['ch'].sort(key=lambda x:['f-bracha',dr['1'],'f-malka','f-shira','f-eliyahu'].index(x))
def contacts(P):
    for i,c in PUB.items(): P[i].setdefault('ct',[]).extend(c)
    if not SECRET.exists(): print('אין קובץ אנשי קשר; secret.js לא עודכן');return None
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    from cryptography.hazmat.primitives import hashes
    d=json.loads(SECRET.read_text());code=d['code'];q={k:v for k,v in d['people'].items() if k in P}
    for k in q: P[k]['lk']=1
    salt,iv=os.urandom(16),os.urandom(12)
    key=PBKDF2HMAC(hashes.SHA256(),32,salt,600000).derive(code.encode())
    ct=AESGCM(key).encrypt(iv,json.dumps(q,ensure_ascii=False).encode(),None);b=lambda x:base64.b64encode(x).decode()
    return 'SECRET='+json.dumps(dict(s=b(salt),i=b(iv),c=b(ct)))
