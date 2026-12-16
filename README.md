# אתר איתוראן: גרסה חדשה (קונספט)

פותחים את `index.html` בדפדפן. צריך חיבור לאינטרנט בשביל הגופן (Heebo), האייקונים (Phosphor Icons), סרטון הרקע, התמונות והמפה.

## עמודים
| קובץ | עמוד |
|---|---|
| `index.html` | דף הבית |
| `service-centers.html` | מרכזי שירות ומכירה |
| `customer-service.html` | שירות לקוחות |
| `remote-check.html` | בדיקות מיגון מרחוק |


## איך פותחים את האתר

לחיצה כפולה על **start-site.bat** פותחת את האתר בדפדפן דרך שרת מקומי קטן (`http://localhost:8080`). לא צריך להתקין כלום, כי השרת רץ ב-PowerShell שמגיע עם Windows. צריך להשאיר את החלון השחור פתוח בזמן הגלישה, וסגירה שלו עוצרת את השרת.

כך הסרטונים מתנגנים בתוך העמוד. אם פותחים את `index.html` ישירות מהתיקייה, יוטיוב לא מאפשר לנגן סרטון מוטמע, ובמקום הסרטון יופיע הסבר איך לפתוח את האתר דרך `start-site.bat`. באתר שעלה לשרת אמיתי הסרטונים עובדים בלי שום פעולה נוספת.

## מבנה התיקייה
| נתיב | מה יש שם |
|---|---|
| `css/site.css` | העיצוב המשותף לכל העמודים: צבעים, גופן, כפתורים, כרטיסים, כותרת ופוטר |
| `css/inner.css` | עמודים פנימיים: פירורי לחם, כותרת עמוד, כרטיס יצירת קשר |
| `css/centers.css` | עיצוב ייחודי לעמוד מרכזי השירות |
| `css/service.css` | עיצוב ייחודי לעמוד שירות לקוחות |
| `css/product.css` | עמודי מוצר ושירות: תפריט צד, כרטיסים, תמונה וסרטון |
| `js/product.js` | הפעלת סרטון יוטיוב בלחיצה (מקומית נפתח ביוטיוב, באתר מנגן במקום) |
| `js/site.js` | התפריט העליון, המגה-תפריט, החיפוש והתפריט במובייל (בכל העמודים) |
| `js/home.js` | סרטון הפתיחה והטקסט המתחלף בדף הבית |
| `js/centers.js` | סינון, חיפוש, מפה ו"מרכזים קרובים" בעמוד מרכזי השירות |
| `data/service-centers.json` | 47 מרכזי השירות כפי שהם מופיעים באתר הנוכחי |
| `data/service-centers.js` | אותם נתונים, בפורמט שהדפדפן טוען גם כשפותחים את הקובץ מהמחשב |
| `assets/` | הלוגו (SVG רגיל ולבן, שורטטו מתמונת הלוגו), תמונת הלוגו המקורית, ומיקומי הנקודות של מפת הלוגו |
| `archive/` | גרסאות קודמות של דף הבית |

## מקורות
- כל התוכן, הקישורים והנתונים נלקחו מ-https://www.ituran.co.il/ituranfront/
- סרטון הרקע: מהשרת של אתר איתוראן הבינלאומי (ituran.com).
- המפה: Leaflet 1.9.4 (ספרייה חינמית, בלי מפתח). שכבת המפה עצמה: OpenStreetMap כברירת מחדל.
  כדי לעבור למפה הנקייה של CARTO (Voyager): מבקשים מפתח חינמי ב-https://carto.com/basemaps/apikey ומדביקים אותו ב-`CARTO_KEY` בראש `js/centers.js`.

## לפני עלייה לאוויר
- מפה: להוסיף מפתח CARTO (חינמי, עד מיליון בקשות אריחים בחודש לשימוש מסחרי), או לעבור לספק מפות בתשלום. השרתים הציבוריים של OpenStreetMap לא מיועדים לאתר עם תנועה גבוהה.
- להחליף את קובצי הלוגו בקובץ הווקטורי הרשמי.
- להעתיק את סרטון הרקע, תמונות הבאנרים והתמונות מיוטיוב לשרת של האתר.
- 8 מרכזי שירות מופיעים באתר בלי קואורדינטות, ולכן לא מסומנים במפה ולא נכנסים למיון לפי מרחק.
- לבדוק שהנתונים של מרכזי השירות עדכניים (הועתקו ב-10.11.2026).

## כל עמודי האתר

כל העמודים נבנים אוטומטית מהתוכן של ituran.co.il/ituranfront, בלי להמציא תוכן:

```
python3 tools/build_pages.py
```

| סוג | כמות | קבצים |
|---|---|---|
| עמודי תוכן (כולל קשרי משקיעים) | 108 | ראו טבלה למטה |
| כתבות וידיעות | 133 | `post-<מספר>.html` |
| קטגוריות | 7 | `category-<שם>.html` |
| תגיות (מקור הכתבה) | 30 | `tag-<מספר>.html` |
| ארכיון כל הכתבות, עם סינון לפי קטגוריה ושנה | 1 | `news.html` |
| עמודים שנבנו ידנית | 4 | `index.html`, `customer-service.html`, `service-centers.html`, `remote-check.html` |

מקורות הנתונים:
- `data/pages-src/scraped.json`: תוכן העמודים (כותרת, פירורי לחם, תפריט צד, טקסט, כרטיסים, טפסים ובאנרים).
- `data/pages-src/posts.json`: הכתבות, הקטגוריות והתגיות (מה-API של וורדפרס באתר המקורי).
- `data/pages-src/page-map.json`: הכתובת המקורית של כל עמוד וקובץ ה-HTML המקומי שלו.

איך מטופלים קישורים:
- כתובות ישנות שמפנות היום למקום אחר מקושרות ליעד הסופי.
- קישורים שבורים באתר המקורי (404) מוצגים כטקסט בלבד.
- קישורים לארכיון לפי תאריך (למשל 2019/11/) פותחים את `news.html` מסונן לחודש הזה.
- האתר באנגלית (en/) ומערכות הכניסה (app/) נשארים קישורים חיצוניים.

טפסים: בודקים שדות חובה ופותחים את הטופס המקורי באתר איתוראן. אין עדיין שרת שמקבל את הנתונים.

| קובץ | כתובת מקורית |
|---|---|
| `about-business-ethics.html` | about/code-practice/wanted-copy-copy/ |
| `about-code-practice-2.html` | about/code-practice-2/ |
| `about-code-practice.html` | about/code-practice/ |
| `about-contact-page.html` | about/עמוד-יצירת-קשר/ |
| `about-contact-us.html` | about/contact-us/ |
| `about-credit-card-terms.html` | about/תנאי-שימוש-לאישור-חיוב-בכרטיס-אשראי/ |
| `about-environmental-policy.html` | about/wanted-copy-copy-copy/ |
| `about-erm.html` | about/erm/ |
| `about-field-action.html` | about/action-2/ |
| `about-in-the-press.html` | about/in-the-press/ |
| `about-invest.html` | about/invest/ |
| `about-mapa.html` | about/mapa/ |
| `about-privacy-policy.html` | about/privacy-policy/ |
| `about-stock-info.html` | about/סיכול-גניבת-כלי-צמה-2/ |
| `about-subsidiaries.html` | about/subsidiaries/ |
| `about-thank-you.html` | about/thank-you/ |
| `about-wanted.html` | about/wanted/ |
| `about-whatsapp-privacy-policy.html` | about/whatsapp-privacy-policy/ |
| `about-world.html` | about/about-2/ |
| `about.html` | about/ |
| `accessibility.html` | הצהרת-נגישות/ |
| `claims.html` | תביעות-והסדרי-פשרה/ |
| `comfort-app-videos.html` | comfort-services-2/סרטוני-הדרכה-אפליקצית-איתוראן/ |
| `comfort-big.html` | comfort-services-2/איתוראן-big-2/ |
| `comfort-ituran-app-comfort.html` | comfort-services-2/ituran-app-comfort/ |
| `comfort-ituran-app-instruction-clips.html` | comfort-services-2/ituran-app-instruction-clips/ |
| `comfort-ituran-flash-comfort.html` | comfort-services-2/ituran-flash-comfort/ |
| `comfort-mapa-website.html` | comfort-services-2/mapa-website/ |
| `comfort-new-app.html` | comfort-services-2/ituran-app-comfort-2/ |
| `comfort-services.html` | comfort-services-2/ |
| `comfort-sos.html` | comfort-services-2/איתוראן-sos/ |
| `community-acharai.html` | about/community/איתוראן-תומכת-בעמותת-אחרי-נוער-מוביל/ |
| `community-adopt-a-soldier.html` | about/community/פרויקט-אמץ-לוחם-אימוץ-גדוד-869/ |
| `community-insurance-agents.html` | about/community/insurance-agents-association/ |
| `community-kiryat-shmona.html` | about/community/עירוני-איתוראן-קרית-שמונה/ |
| `community-lev-ohev.html` | about/community/איתוראן-למען-לב-אוהב/ |
| `community-more.html` | community-more/ |
| `community-motav-yachdav-program.html` | about/community/מוטב-יחדיו/ |
| `community-motav-yachdav.html` | about/community/תוכנית-מוטב-יחדיו/ |
| `community-projects.html` | about/community/community-projects/ |
| `community-team.html` | about/community/community-projects/team-in-community/ |
| `community-youth-football.html` | about/community/מחלקת-הנוער-ובית-הספר-לכדורגל/ |
| `community.html` | about/community/ |
| `fleet-app.html` | fleet-management/איתוראן-fleet-app/ |
| `fleet-attendance-clock.html` | איתורא-online/clock/ |
| `fleet-contact-us-fleet-managment.html` | fleet-management/contact-us-fleet-managment/ |
| `fleet-diagnostics.html` | fleet-management/diagnostics/ |
| `fleet-exceptional.html` | fleet-management/exceptional/ |
| `fleet-flash-pdf.html` | איתורא-online/איתוראן-flash/ |
| `fleet-flash.html` | fleet-management/איתוראן-flash/ |
| `fleet-gps.html` | fleet-management/gps/ |
| `fleet-hazardous-materials.html` | איתורא-online/dangerous/ |
| `fleet-icare-system.html` | fleet-management/icare-system/ |
| `fleet-ituran-online.html` | fleet-management/ituran-online/ |
| `fleet-lane.html` | fleet-management/lane/ |
| `fleet-log.html` | fleet-management/log/ |
| `fleet-management-systems.html` | fleet-management/management-systems/ |
| `fleet-management.html` | fleet-management/ |
| `fleet-online-contact.html` | איתורא-online/contact-us-fleet-managment/ |
| `fleet-online-forms.html` | איתורא-online/טפסים-להורדה-2/ |
| `fleet-our-clients.html` | fleet-management/our-clients/ |
| `fleet-plugin.html` | איתורא-online/plugin/ |
| `fleet-safety-mobileye.html` | איתורא-online/safety-mobileye/ |
| `fleet-safty-system.html` | fleet-management/safty-system/ |
| `fleet-striking.html` | fleet-management/striking/ |
| `fleet-temperture.html` | fleet-management/temperture/ |
| `fleet-tire-pressure.html` | איתורא-online/air/ |
| `fleet-vehicle-log.html` | איתורא-online/managing/ |
| `gps-gps-3-5-b-t.html` | gps-navigation/gps-3-5-b-t/ |
| `gps-gps-350.html` | gps-navigation/gps-350/ |
| `gps-gps-4-3i.html` | gps-navigation/gps-4-3i/ |
| `gps-gps-4-3l.html` | gps-navigation/gps-4-3l/ |
| `gps-gps-430.html` | gps-navigation/gps-430/ |
| `gps-gps-5-0i.html` | gps-navigation/gps-5-0i/ |
| `gps-gps-5-0xl.html` | gps-navigation/gps-5-0xl/ |
| `gps-gps-for-multimedia.html` | gps-navigation/gps-for-multimedia/ |
| `gps-maps-abroad.html` | gps-navigation/מפות-חול/ |
| `gps-navigation-abroad.html` | gps-navigation/תוכנות-ניווט-בחול/ |
| `gps-navigation.html` | gps-navigation/ |
| `gps-permanent-gps.html` | gps-navigation/permanent-gps/ |
| `insurance-agent-deals.html` | מבצעים-לסוכן-הביטוח/ |
| `invest-audio.html` | about/invest/ארכיון-אודיו/ |
| `invest-contact.html` | about/invest/צור-קשר-קשרי-משקיעים/ |
| `invest-faq.html` | about/invest/שאלות-נפוצות/ |
| `invest-financial-reports.html` | about/invest/financial-reports/ |
| `invest-management.html` | about/invest/קשרי-משקיעים-הנהלה/ |
| `invest-presentations.html` | about/invest/מצגות-קשרי-משקיעים/ |
| `invest-press-releases.html` | about/invest/הודעות-לעיתונות/ |
| `invest-proxy.html` | about/invest/באי-כוח/ |
| `invest-requirements.html` | about/invest/קשרי-משקיעים/ |
| `invest-sec.html` | about/invest/דיווחי-sec-2/ |
| `ituran-online.html` | איתורא-online/ |
| `safety-car-theft.html` | safety-systems/איתור-וסיכול-גניבת-רכב/ |
| `safety-engineering-equipment.html` | safety-systems/engineering-equipment/ |
| `safety-equipment-and-goods.html` | safety-systems/equipment-and-goods/ |
| `safety-ituran-hidden-emergency-button.html` | safety-systems/ituran-hidden-emergency-button/ |
| `safety-ituran-safety.html` | safety-systems/מערכת-איתוראן-safety/ |
| `safety-moto.html` | safety-systems/איתוראן-scooter/ |
| `safety-personal-protection.html` | safety-systems/personal-protection/ |
| `safety-sos.html` | safety-systems/איתוראן-sos/ |
| `safety-systems.html` | safety-systems/ |
| `service-big-call-center.html` | customer-service/big-call-center/ |
| `service-customers-call-center.html` | customer-service/customers-call-center/ |
| `service-customers-service-forms.html` | customer-service/customers-service-forms/ |
| `service-general-terms.html` | customer-service/הסכם-תנאים-כלליים/ |
| `service-hearing-impaired.html` | customer-service/מדיניות-מתן-שירות-ללקויי-שמיעה/ |
| `service-operational-call-center.html` | customer-service/operational-call-center/ |
| `sitemap.html` | safety-systems/sitemap/ |
