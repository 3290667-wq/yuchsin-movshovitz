# מסך «פודקאסט» (#podcast, פרק: #pod-1..4). הסדרה «מקום הימצאו אינו ידוע», הפקה: ~/projects/mine/yuchsin-podcast.
# קובצי השמע ב-dist/podcast (לא בגיט), מועתקים משם בבנייה. ראשי פרקים וזמנים: podcast.json (מ-segs.json + cues.json של כל פרק).
import json,shutil,html
from pathlib import Path
S=Path(__file__).parent;D=S.parent/'dist';SRC=S.parent.parent/'yuchsin-podcast'
e=lambda t:html.escape(t,quote=True)
EP=[
('הראשון ברשימה',1905,'ב־1816 עובר פקיד בנשויז על רשימת התושבים, ולא יודע לומר לאן נעלם אליהו, אבי המשפחה. סביבו ארץ שנחתכה שלוש פעמים, קהילה שהיא ממשלה קטנה, והקיץ שבו פלש נפוליאון.',[('רבי יוסף אליהו','dor-8'),('נשויז','m-nes'),('השורה במפקד','revizia_1816_row_elya_gavriel_crop')]),
('ורסאי על הדנייפר',1894,'פרק רקע, על שקלוב. משם יצאו תלמידי הגאון מווילנה לארץ ישראל, שנים רבות לפני הציונות. ומשם באה גיטל טובה, אשתו של רבי מרדכי שלמה.',[('שקלוב','m-shk'),('רבי מרדכי שלמה','dor-5')]),
('הפנינים',1743,'רבי בנימין מאבד את כספו, ומחרוזת הפנינים נמכרת כדי שהבנים ימשיכו ללמוד. אחד מהם, רבי מרדכי הוכמן, יכתוב את «ציון, ציון». השיר יתפרסם, והשם שלו יישכח.',[('רבי בנימין','dor-7'),('רבי מרדכי הוכמן','p2'),('מילות השיר','t1')]),
('הקו',1943,'ב־1921 עובר גבול חדש באמצע דרך עפר ליד נשויז. רבי נח רצה לעלות לארץ ולא עלה, בנו נשאר במלסטובקה, והנכדים יצאו. הסוף הוא טופס אחד בחיפה, 1937.',[('רבי נח','dor-6'),('הרב ישראל','p44'),('הרב יוסף אליהו','p48'),('מלסטובקה','m-mal')]),
]
F='https://freesound.org/people/';W='https://commons.wikimedia.org/wiki/File:'
CR=[('עגלה וסוס','SoundEnsemble','4.0',F+'SoundEnsemble/sounds/250286'),('רחוב ישן','YleArkisto','4.0',F+'YleArkisto/sounds/271003'),('מגפיים צועדים','klankbeeld','4.0',F+'klankbeeld/sounds/172369'),('שדה קרב רחוק','Kostas17','3.0',F+'Kostas17/sounds/542827'),('סוס דוהר','Jordishaw','3.0',F+'Jordishaw/sounds/490808'),('מכבש דפוס','Work With Sounds / Museum of Municipal Engineering','4.0',W+'WWS_PrintingmachineGrafopress.ogg'),('צפירת קיטור','Work With Sounds / Konrad Gutkowski','4.0',W+'WWS_SteamWhistle.ogg'),('חותמת גומי','Subhashish Panigrahi','3.0',W+'Rubber_seal_dabbed_on_ink_pad.ogg')]
FREE='marcoman89, Sauron974, bajko, jackthemurray, craigsmith, felix.blume, thefilmbakery, exterminat'
I=lambda p,c='i':f'<svg class="{c}" viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
PLAY=I('<path class="pl" d="M8 5.200v13.600L18.800 12z"/><path class="ps" d="M8.500 5.500v13M15.500 5.500v13"/>')
BK=I('<path d="M12 5a7.500 7.500 0 107.500 7.500M12 5l3.500-3M12 5l3.500 3" transform="matrix(-1 0 0 1 24 0)"/>');FW=I('<path d="M12 5a7.500 7.500 0 107.500 7.500M12 5l3.500-3M12 5l3.500 3"/>')
tm=lambda s:f'{int(s)//60}:{int(s)%60:02d}'
def podcast(P,DOCS,idx):
    A=D/'podcast';A.mkdir(exist_ok=True);C=json.loads((S/'podcast.json').read_text());ids={x['id'] for x in DOCS};rows=''
    for n,(t,du,d,lk) in enumerate(EP,1):
        f=A/f'perek-{n}.mp3';s=SRC/f'ep{n}/audio/v2/perek{n}.mp3'
        if s.exists() and (not f.exists() or f.stat().st_size!=s.stat().st_size): shutil.copy(s,f)
        assert f.exists(),f
        for _,u in lk: assert u in P or u in ids or u[:2]=='m-' or u=='t1',u
        ch=''.join(f'<li><button data-at="{a}"><span>{e(c if c!="סוף" else "סיום")}</span><time>{tm(a)}</time></button></li>' for a,c in C[n-1])
        rows+=f'''<li class="ep" id="pod-{n}" data-ep="{n}" data-d="{du}"><div class="eh"><b class="en">{n}</b><button class="et" aria-expanded="false" aria-controls="eb-{n}"><h2>{e(t)}</h2><span class="es">{round(du/60)} דקות</span></button><button class="pb" aria-label="השמעת פרק {n}, {e(t)}">{PLAY}</button></div>
<div class="eb" id="eb-{n}" hidden><p>{e(d)}</p><div class="pc"><input type="range" min="0" max="{du}" value="0" step="1" aria-label="מיקום בפרק {n}"><div class="pt"><time class="a">0:00</time><div><button class="sk" data-s="-15" aria-label="15 שניות אחורה">{BK}<small>15</small></button><button class="sp1" aria-label="מהירות ההשמעה">×1</button><button class="sk" data-s="30" aria-label="30 שניות קדימה">{FW}<small>30</small></button></div><time class="z">{tm(du)}</time></div></div>
<ol class="ch" aria-label="חלקי הפרק">{ch}</ol><p class="el"><span>באתר:</span>{"".join(f'<a href="#{u}">{e(a)}</a>' for a,u in lk)}<a class="dl" href="podcast/perek-{n}.mp3" download="מקום הימצאו אינו ידוע, פרק {n}.mp3">הורדת הפרק</a></p></div></li>'''
        idx('פודקאסט',f'פרק {n}: {t}','מקום הימצאו אינו ידוע',d+' '+' · '.join(c for _,c in C[n-1][1:-1]),f'#pod-{n}')
    cr=''.join(f'<li><a href="{u}" rel="noopener" target="_blank">{e(a)}</a>, <bdi>{e(w)}</bdi>, <a href="https://creativecommons.org/licenses/by/{v}/" rel="noopener" target="_blank">רישיון ייחוס {v}</a></li>' for a,w,v,u in CR)
    return f'''<div class="led"><figure class="row0"><a href="#revizia_1816_row_elya_gavriel_crop"><img src="media/revizia_1816_row_elya_gavriel_crop.webp" width="1500" height="291" alt="צילום השורה של אליהו במפקד נשויז, 1816"></a><figcaption>מפקד נשויז, 1816. בשורה הראשונה אליהו, בן 56 במפקד הקודם. לידו כתב הפקיד: לא ידוע לאן הלך, משנת 1812.</figcaption></figure>
<h1>מקום הימצאו אינו ידוע</h1><p class="ps0">ההיסטוריה של משפחת מובשוביץ, בארבעה פרקים. שעתיים וחמש דקות.</p>
<button class="go">{PLAY}<span>להתחיל מהפרק הראשון</span></button>
<ol class="eps">{rows}</ol>
<div class="pn"><p>הקריינות והקולות נוצרו במחשב, גם בציטוטים. גם המוזיקה נוגנה במחשב, ורובה לפי התווים של «ציון, ציון» שנדפסו בווילנה ב־1887.</p><details><summary>קרדיטים לצלילי הרקע</summary><p>הצלילים נחתכו, עובדו ועורבבו לצורך הפרקים.</p><ul>{cr}</ul><p>צלילים שנמסרו לשימוש חופשי: <bdi>{FREE}</bdi>.</p></details></div></div>'''
MINI=f'<div class="pill" id="mini" hidden><button class="pb" aria-label="השמעה או עצירה">{PLAY}</button><a href="#podcast"><b></b><span></span></a><button class="rb" id="mx" aria-label="סגירת הנגן">{I("<path d='M5 5l14 14M19 5L5 19'/>")}</button></div><audio id="pa" preload="none"></audio>'
