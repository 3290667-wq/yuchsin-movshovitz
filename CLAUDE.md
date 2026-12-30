# אילן יוחסין משפחת מובשוביץ
בנייה: python3 src/build.py. פריסה: sudo cp -r dist/. /opt/yuchsin/ . כתובת: https://movshovitz.achvata.com/ (מ-28.12.2026; הכתובת הישנה ב-mazkira.de מפנה לשם; noindex; נטפרי לא נבדק). מקורות גולמיים: sources/.

מבנה (נבנה מחדש 27.12.2026 לפי הרפרנס של עמיחי, x.com/TylerJBeauchamp/status/2135126507156906114): אפליקציה אחת במסך מלא, index.html.
- מסכים: פודקאסט (ראו למטה), אילן (מניפה/רשימה), ארכיון, ציר הזמן, מקומות, הסיפור (וגם הכתבים והמחקר). חלונית לכל אדם ומקום, תצוגת מסמך כהה.
- src/build.py: הדורות (רשימה G), קורא ל-src/app2.py שבונה את index.html, data.js, search.js, map.js. src/ui/app.css, app.js: עיצוב והתנהגות. src/timeline.py, src/extra.py, src/tree.txt: תוכן. מ-src/pages.py נשארו בשימוש רק פונקציות עזר.
- מקום חדש במפה: רשימת GEO ב-app2.py. רקע המפה: src/worldmap.py.
- קישורים: #p12, #dor-6, #m-mal, #e3, מזהה מסמך, #t1, #r5. הדפים הישנים (anashim.html ועוד) מפנים לכאן.
- src/census.py: טבלאות המפקדים מ-research/sources/*.md. קובצי PDF להורדה: רשימה ב-app2.py.
- אדם, מסמך או כתב חדש ב-research/findings נכנס לאתר לבד; אדם שאינו ב-tree.txt מופיע ב«המחקר».
- research/art: איורי ג'מיני (7 קריאות, אושר 27.12). ריצה נוספת דורשת אישור חדש. איור תמיד מסומן כאיור.
- src/family.py: הדורות של היום (דודים, אחים, בני דודים), לפי עמיחי 27.12. טלפונים פרטיים רק ב-~/.secrets/yuchsin-contacts.json ובאתר גלויים בלי קוד (החלטת עמיחי 27.12.2026) דרך dist/tel.js, שב-gitignore; לעולם לא בגיט ולא ב-data.js. פרטי קשר של מוסדות ועסקים שפורסמו: PUB, גלוי.
- המניפה מתחילה מדור 9 (root=dr['9']); העומקים ב-drawFan מוזזים בהתאם.
- לא נכנסים: פרטי קטינים מעבר לשם, כתובות מגורים, מספרים ממאגרי חיפוש אנשים.
- src/saga.py + src/ui/saga.css: טאב «הסיפור» (#saga, פרקים #sg-1..12, נערך 27.12 עם shutaf-sfarim; מקור לכל תוספת: research/saga-facts.md), «מחרוזת הפנינים». [שם|יעד] = קישור לכרטיס. גופנים: BA Hazoref, BA Fontov. הטאב הישן #sipur נקרא «הדורות». ממצא שמשנה עובדה בסיפור? לעדכן גם שם.
- src/unproven.py: מי שעוד לא הוכח, מוצג באילן בהיר ומקווקו (שדה q = מה חסר). הוכח? להסיר משם ולהעביר ל-tree.txt.
- מפת נשויז היום: research/maps/nesvizh-today (mk.py + items.py בונים, shot.js מצלם). באתר: מסמך nesvizh-map-today, כפתור בטאב «מקומות» ותצוגה בכרטיס נשויז (שדה m במקום). px במסמך = גודל תצוגה מוגדל.
- src/spouses.py: שדה «נישואין» לכל אדם (שם האישה/הבעל, שם נעורים, מקור). גובר על spouse בממצאים. שם שלא נמצא: כותבים מה ידוע, לא מנחשים. תמונת כרטיס של עמיחי ואלישבע: dist/media/amichai-elisheva-t.webp.
- תמונות משוחזרות (naturalization-22, 23, מעמיחי 27.12): תמיד מסומנות «שחזור», והמקור מ־1937 נשאר לצידן.
- שושלות מקבילות וקשרי נישואין: research/findings/parallel-dynasties.json, מוצג בסוף «המחקר» (#n-parallel-dynasties). נושא חדש ב-TOPIC (src/pages.py) מוסיפים בסוף, כדי לא להזיז קישורי #r.
- שיר מושר (28.12.2026): שדה audio בכתב ב-research/findings; נגן בראש הכתב (#t1) ובכרטיס רבי מרדכי הוכמן (#p2), song() ב-app2.py. קובץ לאתר: dist/media/tsiyon-tsiyon.mp3 (128k), מקור מלא: sources/audio. תמיד מסומן «ביצוע ממוחשב».
- פודקאסט (28.12.2026): מסך #podcast, פרק #pod-1..4. src/podcast.py + podcast.json (זמני חלקים), ui/podcast.css, ui/podcast.js (נכנס ל-app.js במקום //PODCAST). השמע ב-dist/podcast, לא בגיט; נלקח בבנייה מ-../yuchsin-podcast/ep*/audio/v2. הוחלף פרק? לעדכן אורך ב-EP ואת podcast.json. קרדיטים CC BY חובה בתחתית המסך.
- טפסים ואישור (28.12.2026): server/server.js (pm2 yuchsin, פורט 3078), מסך האישור server/ishur.html בכתובת /ishur/, מפתח ארוך ב-~/.secrets/yuchsin-admin.key, וקוד קצר שעמיחי בחר (30.12.2026) ב-yuchsin-admin.pin; שינוי קוד = עריכת הקובץ + pm2 restart. הנתונים ב-~/yuchsin-data, מחוץ לגיט. תוספת מאושרת מגיעה מ-api/tosafot לכרטיס האדם בלי בנייה. הטופס: src/ui/kesher.*. למי נשלח מייל: ~/yuchsin-data/mail-sent.tsv, לא לשלוח פעמיים.
- ⛔ מיילים לבני משפחה עצורים (עמיחי, 28.12.2026: «תעצור את המיילים, בוא נראה מה יהיה»). לא לשלוח לאף קרוב, גם לא תזכורת, עד שעמיחי יבקש לחדש.
- מייל או הודעה בשם עמיחי לקרוב רחוק מבן דוד: לפתוח בהזדהות קצרה לפי דרגת הקרבה (זיכרון: feedback-family-mail-kinship-intro).
- מונה כניסות (28.12.2026, 11:24): «כמה כניסות היו» = `node server/bikurim.js`. מזהה אקראי למכשיר ב-localStorage, נתונים ב-~/yuchsin-data/bikurim.json. כניסה = אחרי חצי שעה בלי פעילות; מכשיר שנכנס ל-/ishur/ מסומן own מיד (sheli ב-ishur.html) ולא נספר, גם רטרואקטיבית. לעמיחי: לשונית «כניסות» ב-/ishur/. לפני כן אין נתונים בכתובת החדשה (access_log off); בישנה, 26–28.12: כ־30 כניסות מ־10 דפדפנים, הערכה מיומן השרת, כולל עמיחי.
