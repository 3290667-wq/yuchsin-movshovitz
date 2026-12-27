# אילן יוחסין משפחת מובשוביץ
בנייה: python3 src/build.py. פריסה: sudo cp -r dist/. /opt/yuchsin/ . כתובת: https://mazkira.de/mishpacha-4476e4729a/ (פרטי, לא נבדק לנטפרי). מקורות גולמיים: sources/.

מבנה (נבנה מחדש 27.12.2026 לפי הרפרנס של עמיחי, x.com/TylerJBeauchamp/status/2135126507156906114): אפליקציה אחת במסך מלא, index.html.
- חמישה מסכים: אילן (מניפה/רשימה), ארכיון, ציר הזמן, מקומות, הסיפור (וגם הכתבים והמחקר). חלונית לכל אדם ומקום, תצוגת מסמך כהה.
- src/build.py: הדורות (רשימה G), קורא ל-src/app2.py שבונה את index.html, data.js, search.js, map.js. src/ui/app.css, app.js: עיצוב והתנהגות. src/timeline.py, src/extra.py, src/tree.txt: תוכן. מ-src/pages.py נשארו בשימוש רק פונקציות עזר.
- מקום חדש במפה: רשימת GEO ב-app2.py. רקע המפה: src/worldmap.py.
- קישורים: #p12, #dor-6, #m-mal, #e3, מזהה מסמך, #t1, #r5. הדפים הישנים (anashim.html ועוד) מפנים לכאן.
- src/census.py: טבלאות המפקדים מ-research/sources/*.md. קובצי PDF להורדה: רשימה ב-app2.py.
- אדם, מסמך או כתב חדש ב-research/findings נכנס לאתר לבד; אדם שאינו ב-tree.txt מופיע ב«המחקר».
- research/art: איורי ג'מיני (7 קריאות, אושר 27.12). ריצה נוספת דורשת אישור חדש. איור תמיד מסומן כאיור.
- לא נכנסים: פרטי קטינים ואנשים פרטיים חיים.
