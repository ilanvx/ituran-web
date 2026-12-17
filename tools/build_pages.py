"""Build the inner pages of the new Ituran site from data/pages-src/scraped.json.

Each page keeps the original content (text, images, lists, tables, videos, forms, cards, article lists)
and is rendered in the new design: shared header/footer, breadcrumbs, page header, side menu.
Run from the site folder:  python3 tools/build_pages.py
"""
import json, re, html, os, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://www.ituran.co.il/ituranfront/'
data = json.load(open(os.path.join(ROOT, 'data/pages-src/scraped.json'), encoding='utf-8'))

# ---------- original path -> local file ----------
NAMES = {
    '': 'index.html',
    'customer-service/': 'customer-service.html',
    'customer-service/מרכזי-שירות-ותמיכה/': 'service-centers.html',
    'comfort-services-2/בדיקות-מיגון-מרחוק/': 'remote-check.html',
    'about/תנאי-שימוש-לאישור-חיוב-בכרטיס-אשראי/': 'about-credit-card-terms.html',
    'about/עמוד-יצירת-קשר/': 'about-contact-page.html',
    'customer-service/הסכם-תנאים-כלליים/': 'service-general-terms.html',
    'customer-service/מדיניות-מתן-שירות-ללקויי-שמיעה/': 'service-hearing-impaired.html',
    'fleet-management/איתוראן-fleet-app/': 'fleet-app.html',
    'fleet-management/איתוראן-flash/': 'fleet-flash.html',
    'safety-systems/איתור-וסיכול-גניבת-רכב/': 'safety-car-theft.html',
    'safety-systems/איתוראן-scooter/': 'safety-moto.html',
    'safety-systems/מערכת-איתוראן-safety/': 'safety-ituran-safety.html',
    'safety-systems/איתוראן-sos/': 'safety-sos.html',
    'safety-systems/sitemap/': 'sitemap.html',
    'comfort-services-2/סרטוני-הדרכה-אפליקצית-איתוראן/': 'comfort-app-videos.html',
    'comfort-services-2/איתוראן-big-2/': 'comfort-big.html',
    'comfort-services-2/איתוראן-sos/': 'comfort-sos.html',
    'comfort-services-2/': 'comfort-services.html',
    'תביעות-והסדרי-פשרה/': 'claims.html',
    'הצהרת-נגישות/': 'accessibility.html',
    'about/community/תוכנית-מוטב-יחדיו/': 'community-motav-yachdav.html',
    'about/community/עירוני-איתוראן-קרית-שמונה/': 'community-kiryat-shmona.html',
    'about/community/מחלקת-הנוער-ובית-הספר-לכדורגל/': 'community-youth-football.html',
    'about/community/איתוראן-למען-לב-אוהב/': 'community-lev-ohev.html',
    'about/community/איתוראן-תומכת-בעמותת-אחרי-נוער-מוביל/': 'community-acharai.html',
    'about/community/community-projects/': 'community-projects.html',
    'about/community/': 'community.html',
    'about/about-2/': 'about-world.html',
    'about/action-2/': 'about-field-action.html',
    'gps-navigation/מפות-חול/': 'gps-maps-abroad.html',
    'about/community/פרויקט-אמץ-לוחם-אימוץ-גדוד-869/': 'community-adopt-a-soldier.html',
    'about/community/insurance-agents-association/': 'community-insurance-agents.html',
    'about/community/community-projects/team-in-community/': 'community-team.html',
    'איתורא-online/air/': 'fleet-tire-pressure.html',
    'איתורא-online/clock/': 'fleet-attendance-clock.html',
    'איתורא-online/dangerous/': 'fleet-hazardous-materials.html',
    'איתורא-online/managing/': 'fleet-vehicle-log.html',
    'איתורא-online/safety-mobileye/': 'fleet-safety-mobileye.html',
    'comfort-services-2/ituran-app-comfort-2/': 'comfort-new-app.html',
    'about/סיכול-גניבת-כלי-צמה-2/': 'about-stock-info.html',
    'about/wanted-copy-copy-copy/': 'about-environmental-policy.html',
    'about/code-practice/wanted-copy-copy/': 'about-business-ethics.html',
    'איתורא-online/contact-us-fleet-managment/': 'fleet-online-contact.html',
    'about/invest/שאלות-נפוצות/': 'invest-faq.html',
    'about/invest/צור-קשר-קשרי-משקיעים/': 'invest-contact.html',
    'about/invest/באי-כוח/': 'invest-proxy.html',
    'about/invest/ארכיון-אודיו/': 'invest-audio.html',
    'about/invest/מצגות-קשרי-משקיעים/': 'invest-presentations.html',
    'about/invest/financial-reports/': 'invest-financial-reports.html',
    'about/invest/דיווחי-sec-2/': 'invest-sec.html',
    'about/invest/הודעות-לעיתונות/': 'invest-press-releases.html',
    'about/invest/קשרי-משקיעים-הנהלה/': 'invest-management.html',
    'about/invest/קשרי-משקיעים/': 'invest-requirements.html',
    'about/community/מוטב-יחדיו/': 'community-motav-yachdav-program.html',
    'איתורא-online/טפסים-להורדה-2/': 'fleet-online-forms.html',
    'איתורא-online/plugin/': 'fleet-plugin.html',
    'gps-navigation/תוכנות-ניווט-בחול/': 'gps-navigation-abroad.html',
    'איתורא-online/איתוראן-flash/': 'fleet-flash-pdf.html',
    'איתורא-online/': 'ituran-online.html',
    'מבצעים-לסוכן-הביטוח/': 'insurance-agent-deals.html',
}

# Old addresses on the current site that redirect elsewhere (checked 10.11.2026)
ALIASES = {
    'about-2/': 'about/about-2/', 'פרויקט-אמץ-לוחם-אימוץ-גדוד-869/': 'about/community/פרויקט-אמץ-לוחם-אימוץ-גדוד-869/',
    'איתורא-online/safty-system/': 'fleet-management/safty-system/',
    'מכשירי-איתוראן-gps/gps-3-5-b-t/': 'gps-navigation/gps-3-5-b-t/', 'מכשירי-איתוראן-gps/gps-4-3i/': 'gps-navigation/gps-4-3i/',
    'מכשירי-איתוראן-gps/gps-4-3l/': 'gps-navigation/gps-4-3l/', 'מכשירי-איתוראן-gps/gps-5-0i/': 'gps-navigation/gps-5-0i/',
    'מכשירי-איתוראן-gps/gps-5-0xl/': 'gps-navigation/gps-5-0xl/',
    'comfort-services-2/איתור-וסיכול-גניבת-רכב/': 'safety-systems/איתור-וסיכול-גניבת-רכב/',
    'comfort-services-2/engineering-equipment/': 'safety-systems/engineering-equipment/', 'engineering-equipment/': 'safety-systems/engineering-equipment/',
    'comfort-services-2/equipment-and-goods/': 'safety-systems/equipment-and-goods/',
    'comfort-services-2/ituran-hidden-emergency-button/': 'safety-systems/ituran-hidden-emergency-button/',
    'comfort-services-2/personal-protection/': 'safety-systems/personal-protection/',
    'fleet-management/air/': 'איתורא-online/air/', 'fleet-management/clock/': 'איתורא-online/clock/',
    'fleet-management/dangerous/': 'איתורא-online/dangerous/', 'fleet-management/managing/': 'איתורא-online/managing/',
    'fleet-management/safety-mobileye/': 'איתורא-online/safety-mobileye/', 'fleet-management/ituran-app/': 'comfort-services-2/ituran-app-comfort-2/',
    'insurance-agents-association/': 'about/community/insurance-agents-association/',
    'team-in-community/': 'about/community/community-projects/team-in-community/',
    'ituranfront/safety-systems/': 'safety-systems/', 'sitemap/': 'safety-systems/sitemap/',
    'ניטור-ברכבי-השגרירות-2/': 'טעם-יקר/', 'איתוראן-online/איתוראן-flash/': 'איתורא-online/איתוראן-flash/', 'איתוראן-online/איתוראן-safety/': 'fleet-management/safty-system/',
}
# Old addresses that now redirect to an image file
TO_FILE = {
    'מכשירי-איתוראן-gps/gps-350/': BASE + 'wp-content/uploads/2025/05/gps-350.png',
    'מכשירי-איתוראן-gps/gps-430/': BASE + 'wp-content/uploads/2025/05/GPS-430.png',
    'fleet-management/plugin/': BASE + 'wp-content/uploads/2025/05/plugin.png',
    'fleet-management/task/': BASE + 'en/fleet-management-solutions/task-management-via-vehicle-end-unit/',
}
# Links that are already broken on the current site (404): the text stays, the link is removed
DEAD = {'מכשירי-איתוראן-gps/מכשיר-איתוראן-קבוע-לרכב-עם-שלט/', 'מערכת-השבתה-מתוזמנת-מרחוק/', 'מערכת-icare/', 'מרכזים-לביטוח/',
        'ניהול-ציי-רכב-באמצעות-gps/', 'עמוד-הבית-טסט/', 'תוכנת-איתוראן-gps-למערכות-מולטימדיה/', 'about/code-practice-copy/',
        'comfort-services-2/driver-safety-systems/', 'customer-service/big-call-center-2/', 'fleet-management/flash/',
        'fleet-management/fleet-management-forms-2/', 'real-time-trafic-reports/', 'sorrypage/',
        'איתוראן-online/איתוראן-דיאגנוסטיקה/', 'איתוראן-online/איתוראן-plug-in/', 'איתוראן-online/מערכת-השבתה-מתוזמנת-מרחוק/',
        'איתוראן-online/מערכת-ניהול-יומן-רכב/', 'איתוראן-online/מערכת-ניתוח-נסיעות-חריגות/', 'מערכת-ניהול-לוגיסטי/', 'מערכת-ניתוח-נסיעות-חריגות/',
        'fleet-management/app-2/', 'איתוראן-online/איתוראן-safety-עם-mobileye/', 'מערכת-ניהול-יומן-רכב/', 'איתוראן-online/בקרת-טמפרטורה/',
        'מערכת-ניהול-משימות-באמצעות-מסופון/', 'מערכת-ניטור-לחץ-אויר-בצמיגים/', 'איתוראן-online/חטיבת-איתוראן-online/איתוראן-נתיבים/',
        'ניהול-שעון-נוכחות/', 'איתוראן-online/הובלת-חומרים-מסוכנים/', 'גניבת-רכב/', 'ituranfront/documents/IflashReshetBet.mp3'}
# links outside /ituranfront/ that are 404 on the current site
DEAD_ABS = {'https://www.ituran.co.il/fleet-management/diagnostics/', 'https://www.ituran.co.il/fleet-management/gps/',
            'https://www.ituran.co.il/fleet-management/lane/', 'https://www.ituran.co.il/fleet-management/icare-system/'}
def local_name(path):
    if path in NAMES: return NAMES[path]
    slug = path.strip('/')
    for old, new in (('comfort-services-2/', 'comfort-'), ('customer-service/', 'service-'), ('fleet-management/', 'fleet-'), ('safety-systems/', 'safety-'), ('about/', 'about-'), ('gps-navigation/', 'gps-')):
        if slug.startswith(old): slug = new + slug[len(old):]; break
    slug = slug.replace('/', '-')
    if re.search(r'[^\x00-\x7f]', slug):
        raise ValueError('needs an ASCII name: ' + path)
    return slug + '.html'

PAGES = {p: local_name(p) for p in data}
# ---------- articles (WordPress posts), categories, tags ----------
POSTS = json.load(open(os.path.join(ROOT, 'data/pages-src/posts.json'), encoding='utf-8'))
for _p in POSTS['posts']:
    _p['path'] = urllib.parse.unquote(_p['link'][len(BASE):])
    _p['file'] = f"post-{_p['id']}.html"
CATS = {c[0]: {'id': c[0], 'name': c[1], 'slug': c[2], 'file': f'category-{c[2]}.html' if c[2] else None} for c in POSTS['cats']}
TAGS = {t[0]: {'id': t[0], 'name': t[1], 'slug': t[2], 'file': f'tag-{t[0]}.html'} for t in POSTS['tags'] if t[3]}
POST_MAP = {p['path']: p['file'] for p in POSTS['posts']}
POST_MAP.update({f"category/{c['slug']}/": c['file'] for c in CATS.values() if c['slug']})
POST_MAP.update({f"tag/{t['slug']}/": t['file'] for t in TAGS.values()})
ALL = dict(PAGES); ALL.update(POST_MAP); ALL.update({k: v for k, v in NAMES.items() if k in ('', 'customer-service/', 'customer-service/מרכזי-שירות-ותמיכה/', 'comfort-services-2/בדיקות-מיגון-מרחוק/')})

def map_url(u):
    """Return the local file for an original ituran URL, else the URL unchanged."""
    if u in DEAD_ABS: return '#dead'
    if not u or not u.startswith(BASE): return u
    rest = u[len(BASE):]
    while rest.startswith('ituranfront/'): rest = rest[len('ituranfront/'):]
    frag = ''
    if '#' in rest: rest, frag = rest.split('#', 1); frag = '#' + frag
    rest = urllib.parse.unquote(rest.split('?')[0])
    if rest in DEAD: return '#dead'
    if rest and not rest.endswith('/') and '.' not in rest.split('/')[-1]: rest += '/'
    if rest in TO_FILE: return TO_FILE[rest]
    rest = ALIASES.get(rest, rest)
    if rest in DEAD or rest.endswith('/null') or rest=='null': return '#dead'
    m = re.match(r'^(\d{4})/(?:(\d{2})/)?$', rest)
    if m: return 'news.html#d=' + m.group(1) + ('-' + m.group(2) if m.group(2) else '')
    if rest.startswith('tag/') and rest not in ALL: return '#dead'
    return (ALL[rest] + frag) if rest in ALL else u

def rewrite_links(s):
    def rep(m):
        url = html.unescape(m.group(2))
        new = map_url(url)
        return m.group(1) + html.escape(new, quote=True) + m.group(3) if new != url else m.group(0)
    s = re.sub(r'(href=")([^"]+)(")', rep, s)
    # unwrap links that are dead on the current site
    # this icon address is broken on the original site (404); the same WhatsApp icon exists in the site's uploads
    s = s.replace('https://www.ituran.co.il/wp-content/uploads/2025/05/whatsapp.png', BASE + 'wp-content/uploads/2025/10/whatsapp.png')
    return re.sub(r'<a [^>]*href="(?:#dead|[^"]*/null)"[^>]*>(.*?)</a>', r'\1', s, flags=re.S)

esc = lambda s: html.escape(s or '', quote=True)

# ---------- shell from an existing page ----------
shell = open(os.path.join(ROOT, 'customer-service.html'), encoding='utf-8').read()
HEAD_END = shell.index('<main id="main">')
FOOT_START = shell.index('</main>') + len('</main>')
head_tpl, foot_tpl = shell[:HEAD_END], shell[FOOT_START:]

# ---------- side menus per section ----------
SECTION_ALIAS = {'איתורא-online/': 'fleet-management/', 'gps-navigation/': 'gps-navigation/'}
def SECTION_OF(p):
    sec = p.split('/')[0] + '/'
    return SECTION_ALIAS.get(sec, sec)
side_by_section = {}
for p, r in data.items():
    if r['side']:
        side_by_section.setdefault(SECTION_OF(p), r['side'])

YT_THUMB = 'https://i.ytimg.com/vi/{}/hqdefault.jpg'

def render_html(h, title):
    # drop a leading heading that repeats the page title
    h = re.sub(r'^\s*<h[1-3]>\s*' + re.escape(title) + r'\s*</h[1-3]>', '', h)
    # youtube placeholders -> click-to-play buttons
    h = re.sub(r'<div data-yt="([\w-]{11})"></div>', lambda m: (
        f'<div class="vid"><button class="yt" type="button" data-id="{m.group(1)}" aria-label="הפעלת סרטון">'
        f'<img src="{YT_THUMB.format(m.group(1))}" alt="" loading="lazy">'
        f'<span class="play"><i class="ph-fill ph-play" aria-hidden="true"></i></span></button></div>'), h)
    h = re.sub(r'<div data-iframe="([^"]+)"></div>', lambda m: (
        f'<div class="embed"><iframe src="{m.group(1)}" loading="lazy" title="תוכן מוטמע"></iframe></div>'
        if m.group(1).startswith('http') else ''), h)
    h = h.replace('<img ', '<img loading="lazy" ')
    h = re.sub(r'<table>', '<div class="table-wrap"><table>', h).replace('</table>', '</table></div>')
    return rewrite_links(h)

def render_blocks(items):
    out = []
    for it in items:
        href = map_url(it['href'])
        img = f'<img src="{esc(it["img"])}" alt="" loading="lazy">' if it.get('img') else ''
        out.append(f'''<a class="bcard" href="{esc(href)}">{img}<span class="body"><span class="t">{esc(it["title"])}</span>'''
                   f'''{('<span class="d">'+esc(it["text"])+'</span>') if it.get("text") else ''}<span class="more">לפרטים<i class="ph ph-arrow-left" aria-hidden="true"></i></span></span></a>''')
    return '<div class="bgrid">' + ''.join(out) + '</div>'

def render_posts(items):
    out = []
    for it in items:
        href = map_url(it['href'])
        if href == '#dead' or href.endswith('/null'):
            out.append(f'''<li><div class="post"><span class="pi"><i class="ph ph-newspaper" aria-hidden="true"></i></span>'''
                       f'''<span class="pb"><span class="t">{esc(it["title"])}</span>{('<span class="dt">'+esc(it["date"])+'</span>') if it.get("date") else ''}</span></div></li>''')
            continue
        ext = not href.endswith('.html')
        out.append(f'''<li><a class="post" href="{esc(href)}"{' target="_blank" rel="noopener"' if ext else ''}>'''
                   f'''<span class="pi"><i class="ph ph-{'newspaper' if ext else 'article'}" aria-hidden="true"></i></span>'''
                   f'''<span class="pb"><span class="t">{esc(it["title"])}</span>{('<span class="dt">'+esc(it["date"])+'</span>') if it.get("date") else ''}</span>'''
                   f'''<i class="ph ph-{'arrow-square-out' if ext else 'arrow-left'} go" aria-hidden="true"></i></a></li>''')
    return '<ul class="posts">' + ''.join(out) + '</ul>'

def render_form(f, page_url, idx):
    rows = []
    for i, fld in enumerate(f['fields']):
        if fld.get('hidden'): continue
        fid = f'f{idx}_{i}'
        lab = esc(fld['label']); req = ' required' if fld.get('req') else ''
        star = '<span class="req" aria-hidden="true">*</span>' if fld.get('req') else ''
        t = fld['type']
        desc = f'<span class="fdesc">{esc(fld["desc"])}</span>' if fld.get('desc') else ''
        if t == 'html':
            if fld.get('html'): rows.append(f'<div class="frow wide fhtml">{rewrite_links(fld["html"])}</div>')
            continue
        if t in ('radio', 'checkbox') and fld.get('opts'):
            opts = ''.join(f'<label class="opt"><input type="{t}" name="{fid}"{req if t=="radio" else ""}><span>{esc(o)}</span></label>' for o in fld['opts'])
            rows.append(f'<fieldset class="frow wide"><legend>{lab}{star}</legend>{opts}{desc}</fieldset>')
            continue
        if t == 'checkbox':
            rows.append(f'<div class="frow wide"><label class="opt"><input type="checkbox" id="{fid}"{req}><span>{lab}{star}</span></label>{desc}</div>')
            continue
        if t == 'select':
            opts = ''.join(f'<option>{esc(o)}</option>' for o in (fld.get('opts') or []))
            ctl = f'<select id="{fid}"{req}>{opts}</select>'
        elif t == 'textarea':
            ctl = f'<textarea id="{fid}" rows="4"{req}></textarea>'
        else:
            itype = t if t in ('text', 'email', 'tel', 'number', 'date', 'url') else 'text'
            ctl = f'<input id="{fid}" type="{itype}"{req}>'
        wide = ' wide' if t == 'textarea' else ''
        rows.append(f'<div class="frow{wide}"><label for="{fid}">{lab}{star}</label>{ctl}{desc}</div>')
    title = f'<h2 class="ftitle">{esc(f["title"])}</h2>' if f.get('title') else ''
    desc = f'<p class="fintro">{esc(f["desc"])}</p>' if f.get('desc') else ''
    return (f'<form class="pform" data-origin="{esc(page_url)}" novalidate>{title}{desc}<div class="fgrid">{"".join(rows)}</div>'
            f'<div class="factions"><button class="btn btn-primary" type="submit">{esc(f.get("submit") or "שליחה")}</button>'
            f'<p class="fnote" role="status"></p></div></form>')

def crumbs_html(r):
    items = ['<li><a href="index.html">דף הבית</a></li>']
    cr = r['crumbs'][1:]
    for i, (t, h) in enumerate(cr):
        last = i == len(cr) - 1
        if last or not h: items.append(f'<li aria-current="page">{esc(t)}</li>')
        else: items.append(f'<li><a href="{esc(map_url(h))}">{esc(t)}</a></li>')
    return '<nav class="crumbs" aria-label="מיקום בעמוד"><ol>' + ''.join(items) + '</ol></nav>'

INVEST = [p for p in data if p.startswith('about/invest/')]
def side_html(path, r):
    side = r['side']
    if not side and path.startswith('about/invest/'):
        side = [[data[q]['title'], BASE + q, 0, 0 if q == 'about/invest/' else 1] for q in sorted(INVEST, key=lambda q: (q != 'about/invest/', q))]
    side = side or side_by_section.get(SECTION_OF(path))
    if not side: return ''
    cr = r['crumbs']
    sec_t, sec_h = (cr[1][0], map_url(cr[1][1])) if len(cr) > 1 else (r['title'], '')
    me = PAGES[path]
    links = []
    for t, h, cur, lvl in side:
        if not t or not h or h.endswith('#'): continue
        href = map_url(h)
        on = (href == me)
        cls = 'item sub' if lvl else 'item'
        links.append(f'<a class="{cls}" href="{esc(href)}"{" aria-current=\"page\"" if on else ""}>{esc(t)}' +
                     ('' if on else '<i class="ph ph-caret-left" aria-hidden="true"></i>') + '</a>')
    head = f'<a href="{esc(sec_h)}">{esc(sec_t)}</a>' if sec_h and sec_h != me else esc(sec_t)
    return f'<nav class="side-nav" aria-labelledby="sn-h"><h2 id="sn-h">{head}</h2>{"".join(links)}</nav>'

def widgets_html(r):
    out = []
    for s in r['sections']:
        if s['t'] != 'widgets': continue
        for it in s['items']:
            href = map_url(it['href'])
            if href == PAGES.get(r['path']): continue
            alt = esc(it.get('alt') or '')
            out.append(f'<a class="side-banner" href="{esc(href)}"><img src="{esc(it["img"])}" alt="{alt}" loading="lazy"></a>')
    return ''.join(out)

# new photo banners (no baked-in navy): the page title sits on the navy part in CSS
NEW_BANNERS = {
    '2025/05/Banner-profile-2.jpg': 'assets/banners/about.jpg',
    '2025/05/Banner-cehila.jpg': 'assets/banners/community.jpg',
    '2025/06/Banner-cehila.jpg': 'assets/banners/community.jpg',
    '2025/06/Banner-customers-call-center.jpg': 'assets/banners/customer-service.jpg',
    '2025/06/Banner-794-1.jpg': 'assets/banners/csr.jpg',
    '2025/05/Banner-action-1.jpg': 'assets/banners/field-action.jpg',
    '2025/05/Banner-news-1.jpg': 'assets/banners/press.jpg',
    '2025/12/3251_HR_Wanted_WebSite-Banner_HighRes.jpg': 'assets/banners/careers.jpg',
    '2025/06/Banner-איתוראן-בעולם2-1.jpg': 'assets/banners/world.jpg',
    '2025/06/Banner-big-call-center.jpg': 'assets/banners/big.jpg',
    '2025/07/1672_NEW_APP_Banner_1200x240_FINAL.jpg': 'assets/banners/app.jpg',
    '2025/06/Banner-flash.jpg': 'assets/banners/flash.jpg',
    '2025/06/banner-shirut.jpg': 'assets/banners/services.jpg',
    '2025/06/Banner-796-1.jpg': 'assets/banners/sos.jpg',
    '2025/06/Banner-796.jpg': 'assets/banners/sos.jpg',
    '2025/06/2922_Online-Fleet-App_Web-Banner.png': 'assets/banners/fleet-app.jpg',
    '2025/06/Banner-diagonsic1.jpg': 'assets/banners/diagnostics.jpg',
    '2025/06/Banner-Nesiot.jpg': 'assets/banners/trips.jpg',
    '2025/06/banner-gps.jpg': 'assets/banners/fleet-gps.jpg',
    '2025/06/163_iCARE-New-Web-Banner-Image_72dpi.jpg': 'assets/banners/icare.jpg',
    '2025/06/Banner-main.jpg': 'assets/banners/fleet-online.jpg',
    '2025/06/Banner-bitachon.jpg': 'assets/banners/lanes.jpg',
    '2025/06/Banner-logistics.jpg': 'assets/banners/logistics.jpg',
    '2025/12/3112_FLEEP-APP_520x310.png': 'assets/banners/fleet.jpg',
    '2025/06/Banner-saftey1.jpg': 'assets/banners/safety.jpg',
    '2025/06/Banner-start-2.jpg': 'assets/banners/immobilizer.jpg',
    '2025/06/Banner-temp2.jpg': 'assets/banners/temperature.jpg',
    '2025/06/Banner-789.jpg': 'assets/banners/car-theft.jpg',
    '2025/06/Banner-791.jpg': 'assets/banners/heavy-equipment.jpg',
    '2025/06/Banner-790-1.jpg': 'assets/banners/equipment.jpg',
    '2025/06/Banner-hidden-emergency-button1.jpg': 'assets/banners/panic-button.jpg',
    '2025/06/2632_ITURAN-MOTO_Banner-4-Ituran-Website-1200x240-1.jpg': 'assets/banners/moto.jpg',
    '2025/06/941_Web-Personal-Protection-Banner.jpg': 'assets/banners/keeper.jpg',
    '2025/06/Banner-migun-1-1.jpg': 'assets/banners/protection.jpg',
    '2025/06/Banner-795.jpg': 'assets/banners/documents.jpg',
    '2025/06/Banner-operational-call-center.jpg': 'assets/banners/control-room.jpg',
}
# a page that shares its old banner with an unrelated page gets its own photo
PAGE_BANNERS = {'about/privacy-policy/': 'assets/banners/privacy.jpg'}

def page(path, r):
    url = BASE + path
    title = r['title'] or r['docTitle']
    body = []
    for i, s in enumerate(r['sections']):
        if s['t'] == 'html':
            h = render_html(s['h'], title)
            if re.sub(r'<[^>]+>', '', h).strip() or '<img' in h or 'class="vid"' in h:
                body.append(f'<div class="prose">{h}</div>')
        elif s['t'] == 'blocks': body.append(render_blocks(s['items']))
        elif s['t'] == 'posts': body.append(render_posts(s['items']))
        elif s['t'] == 'form': body.append(render_form(s, url, i))
    side = side_html(path, r); wid = widgets_html(r)
    aside = f'<aside class="side" aria-label="ניווט משני">{side}{wid}</aside>' if (side or wid) else ''
    bg = r.get('heroBg') or ''
    photo = PAGE_BANNERS.get(path) or next((v for k, v in NEW_BANNERS.items() if bg.endswith(k)), None)
    hero_img = f'<img class="hero-img" src="{esc(photo or bg)}" alt="" loading="eager">' if bg else ''
    sub = f'<p class="lead">{esc(r["subtitle"])}</p>' if r.get('subtitle') else ''
    main = f'''<main id="main">
  <div class="wrap">{crumbs_html(r)}</div>
  <div class="wrap">
    <header class="ip-hero{' has-img' if hero_img else ''}{' has-photo' if photo else ''}">
      <div class="txt"><h1 class="h1">{esc(title)}</h1>{sub}</div>{hero_img}
    </header>
  </div>
  <div class="wrap pwrap{'' if aside else ' solo'}">
    <div class="content">{''.join(body) or '<div class="prose"><p>אין תוכן בעמוד זה באתר המקורי.</p></div>'}</div>
    {aside}
  </div>
</main>'''
    head = head_tpl
    head = re.sub(r'<title>.*?</title>', f'<title>{esc(title)} | איתוראן</title>', head, count=1)
    desc = r.get('metaDesc') or (r.get('subtitle') or title)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(desc)}">', head, count=1)
    head = head.replace('<link rel="stylesheet" href="css/service.css">', '<link rel="stylesheet" href="css/product.css">\n<link rel="stylesheet" href="css/page.css">')
    foot = foot_tpl.replace('<script src="js/site.js"></script>', '<script src="js/site.js"></script>\n<script src="js/product.js"></script>\n<script src="js/forms.js"></script>')
    return rewrite_links(head) + main + rewrite_links(foot)

# ---------- articles ----------
MONTHS = ['ינואר','פברואר','מרץ','אפריל','מאי','יוני','יולי','אוגוסט','ספטמבר','אוקטובר','נובמבר','דצמבר']
def hdate(iso): return f'{int(iso[8:10])} ב{MONTHS[int(iso[5:7])-1]} {iso[:4]}'
def ddate(iso): return f'{iso[8:10]}.{iso[5:7]}.{iso[:4]}'
SORTED = sorted(POSTS['posts'], key=lambda p: p['date'], reverse=True)
def main_cat(p):
    cs = [c for c in p['cats'] if c in CATS and CATS[c]['file'] and c != 25] or [c for c in p['cats'] if c in CATS and CATS[c]['file']]
    return CATS[cs[0]] if cs else None

def clean_post(h):
    h = re.sub(r'\[/?spb_[^\]]*\]', '', h)
    # youtube embeds -> the same click-to-play facade used on the other pages
    h = re.sub(r'<iframe[^>]*src="https://www\.youtube(?:-nocookie)?\.com/embed/([\w-]{11})[^"]*"[^>]*>\s*</iframe>', r'<div data-yt="\1"></div>', h)
    h = re.sub(r'\s(?:srcset|sizes|decoding|data-id)="[^"]*"', '', h)
    h = re.sub(r'(<img[^>]*?)\sstyle="[^"]*"', r'\1', h)
    h = re.sub(r'\sloading="lazy"', '', h)
    h = re.sub(r'(src|href)="/ituranfront/', r'\1="' + BASE, h)
    h = re.sub(r'(src|href)="/(?!/)', r'\1="' + BASE, h)
    return h

def list_items(posts):
    return [{'href': BASE + p['path'], 'title': html.unescape(p['title']), 'date': ddate(p['date'])} for p in posts]

def shell(title, desc, main):
    head = re.sub(r'<title>.*?</title>', f'<title>{esc(title)} | איתוראן</title>', head_tpl, count=1)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(desc)}">', head, count=1)
    head = head.replace('<link rel="stylesheet" href="css/service.css">', '<link rel="stylesheet" href="css/product.css">\n<link rel="stylesheet" href="css/page.css">')
    foot = foot_tpl.replace('<script src="js/site.js"></script>', '<script src="js/site.js"></script>\n<script src="js/product.js"></script>\n<script src="js/news.js"></script>')
    return rewrite_links(head) + main + rewrite_links(foot)

def layout(crumbs, title, lead, content, aside):
    items = ['<li><a href="index.html">דף הבית</a></li>'] + [
        (f'<li><a href="{esc(h)}">{esc(t)}</a></li>' if h else f'<li aria-current="page">{esc(t)}</li>') for t, h in crumbs]
    sub = f'<p class="lead">{lead}</p>' if lead else ''
    return f"""<main id="main">
  <div class="wrap"><nav class="crumbs" aria-label="מיקום בעמוד"><ol>{''.join(items)}</ol></nav></div>
  <div class="wrap"><header class="ip-hero"><div class="txt"><h1 class="h1">{esc(title)}</h1>{sub}</div></header></div>
  <div class="wrap pwrap"><div class="content">{content}</div><aside class="side" aria-label="ניווט משני">{aside}</aside></div>
</main>"""

def cats_nav(current=None):
    links = ['<a class="item" href="news.html"' + (' aria-current="page"' if current == 'news' else '') + '>כל הכתבות והידיעות' + ('' if current == 'news' else '<i class="ph ph-caret-left" aria-hidden="true"></i>') + '</a>']
    for c in CATS.values():
        if not c['file']: continue
        on = current == c['file']
        links.append(f'<a class="item" href="{c["file"]}"{" aria-current=\"page\"" if on else ""}>{esc(c["name"])}' + ('' if on else '<i class="ph ph-caret-left" aria-hidden="true"></i>') + '</a>')
    return f'<nav class="side-nav" aria-labelledby="sn-c"><h2 id="sn-c">קטגוריות</h2>{"".join(links)}</nav>'

def post_page(p):
    title = html.unescape(p['title']); c = main_cat(p)
    raw = clean_post(p['content'])
    norm = lambda t: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', t))).strip(' :')
    m = re.match(r'\s*<h([1-4])[^>]*>(.*?)</h\1>\s*', raw, re.S)
    if m and norm(m.group(2)) == norm(title): raw = raw[m.end():]
    body = render_html(raw, title)
    tags = [TAGS[t] for t in p.get('tags', []) if t in TAGS]
    tag_html = ('<div class="ptags"><span>תגיות:</span>' + ''.join(f'<a href="{t["file"]}">{esc(t["name"])}</a>' for t in tags) + '</div>') if tags else ''
    cat_html = ''.join(f'<a class="pcat" href="{CATS[x]["file"]}">{esc(CATS[x]["name"])}</a>' for x in p['cats'] if x in CATS and CATS[x]['file'])
    same = [q for q in SORTED if c and c['id'] in q['cats']] or SORTED
    i = same.index(p) if p in same else -1
    newer = same[i-1] if i > 0 else None; older = same[i+1] if 0 <= i < len(same)-1 else None
    pn = '<nav class="prevnext" aria-label="כתבות נוספות">' + \
         (f'<a class="pn prev" href="{newer["file"]}"><span class="k"><i class="ph ph-arrow-right" aria-hidden="true"></i>הכתבה הבאה</span><span class="t">{esc(html.unescape(newer["title"]))}</span></a>' if newer else '<span></span>') + \
         (f'<a class="pn next" href="{older["file"]}"><span class="k">הכתבה הקודמת<i class="ph ph-arrow-left" aria-hidden="true"></i></span><span class="t">{esc(html.unescape(older["title"]))}</span></a>' if older else '<span></span>') + '</nav>'
    more = [q for q in same if q is not p][:6]
    more_html = ''
    if more:
        more_html = (f'<nav class="side-nav" aria-labelledby="sn-m"><h2 id="sn-m">' + (f'<a href="{c["file"]}">עוד ב{esc(c["name"])}</a>' if c else 'כתבות נוספות') + '</h2>' +
                     ''.join(f'<a class="item" href="{q["file"]}">{esc(html.unescape(q["title"]))}<i class="ph ph-caret-left" aria-hidden="true"></i></a>' for q in more) + '</nav>')
    content = f'<div class="pmeta"><time datetime="{p["date"][:10]}">{hdate(p["date"])}</time>{cat_html}</div><div class="prose">{body}</div>{tag_html}{pn}'
    crumbs = ([(c['name'], c['file'])] if c else [('כתבות וידיעות', 'news.html')]) + [(title, '')]
    desc = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', p.get('excerpt') or ''))).strip()[:160] or title
    return shell(title, desc, layout(crumbs, title, '', content, more_html + cats_nav()))

def archive_page(title, posts, current, crumbs=None):
    content = render_posts(list_items(posts)) if posts else '<div class="prose"><p>אין כתבות בקטגוריה זו.</p></div>'
    return shell(title, title, layout(crumbs or [('כתבות וידיעות', 'news.html'), (title, '')], title, f'{len(posts)} כתבות', content, cats_nav(current)))

def news_page():
    years = sorted({p['date'][:4] for p in SORTED}, reverse=True)
    chips = ''.join(f'<label class="chip"><input type="radio" name="ncat" value="{c["id"]}"><span>{esc(c["name"])}</span></label>' for c in CATS.values() if c['file'])
    opts = ''.join(f'<option value="{y}">{y}</option>' for y in years)
    rows = []
    for p in SORTED:
        rows.append(f'<li data-d="{p["date"][:7]}" data-c=" {" ".join(map(str, p["cats"]))} "><a class="post" href="{p["file"]}"><span class="pi"><i class="ph ph-article" aria-hidden="true"></i></span>'
                    f'<span class="pb"><span class="t">{esc(html.unescape(p["title"]))}</span><span class="dt">{ddate(p["date"])}</span></span><i class="ph ph-arrow-left go" aria-hidden="true"></i></a></li>')
    content = f"""<form class="nfilter" role="search" aria-label="סינון כתבות" onsubmit="return false">
  <div class="chips"><label class="chip"><input type="radio" name="ncat" value="" checked><span>הכל</span></label>{chips}</div>
  <label class="nyear"><span>שנה</span><select id="nyear"><option value="">כל השנים</option>{opts}</select></label>
</form>
<p class="ncount" id="ncount" role="status"></p>
<ul class="posts" id="nlist">{''.join(rows)}</ul>
<p class="nempty" id="nempty" hidden>לא נמצאו כתבות לסינון הזה.</p>"""
    return shell('כתבות וידיעות', 'כל הכתבות והידיעות מאתר איתוראן', layout([('כתבות וידיעות', '')], 'כתבות וידיעות', '', content, cats_nav('news')))

def build_posts():
    out = []
    for p in POSTS['posts']:
        open(os.path.join(ROOT, p['file']), 'w', encoding='utf-8').write(post_page(p)); out.append(p['file'])
    for c in CATS.values():
        if not c['file']: continue
        ps = [p for p in SORTED if c['id'] in p['cats']]
        open(os.path.join(ROOT, c['file']), 'w', encoding='utf-8').write(archive_page(c['name'], ps, c['file'])); out.append(c['file'])
    for t in TAGS.values():
        ps = [p for p in SORTED if t['id'] in p.get('tags', [])]
        open(os.path.join(ROOT, t['file']), 'w', encoding='utf-8').write(archive_page(t['name'], ps, None)); out.append(t['file'])
    open(os.path.join(ROOT, 'news.html'), 'w', encoding='utf-8').write(news_page()); out.append('news.html')
    return out

if __name__ == '__main__':
    built = []
    for p, r in data.items():
        out = PAGES[p]
        open(os.path.join(ROOT, out), 'w', encoding='utf-8').write(page(p, r))
        built.append(out)
    built += build_posts()
    print(len(built) - len(data), 'article/archive pages built')
    # site-wide: point menu/footer/inner links of the hand-built pages to the local pages too
    for f in ['index.html', 'customer-service.html', 'service-centers.html', 'remote-check.html']:
        fp = os.path.join(ROOT, f); s = open(fp, encoding='utf-8').read()
        open(fp, 'w', encoding='utf-8').write(rewrite_links(s))
    json.dump({**{p: PAGES[p] for p in data}, **POST_MAP}, open(os.path.join(ROOT, 'data/pages-src/page-map.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(built), 'pages built')
