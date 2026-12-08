"""Renders every registered screen (kit.SPECS) in BOTH views: mobile/ (phone frame) and desktop/ (full software layout)."""
import re
import kit
import actions
from kit import *

# ---------------------------------------------------------------- roles for mobile-style apps (used by the desktop view)
_cit = NAVS['citizen']
ROLES['public'] = dict(folder='public', user='Guest visitor', ini='GV', chip='Public visitor · no login', home='home.html', due=None, search='schemes.html', bell=False,
    menu=[('Log in', 'login.html', 'key'), ('Register', '../citizen/register.html', 'user'), ('Switch role (demo)', '../index.html', 'repeat')],
    groups=[('Explore', NAVS['public']), ('Get involved', [('Log in', 'login.html', 'key', 0), ('Register', '../citizen/register.html', 'user', 0), ('Report a concern', 'report-concern.html', 'megaphone', 0)])])
ROLES['citizen'] = dict(folder='citizen', user='Siti Aminah', ini='SA', chip='Beneficiary · Branch A', home='home.html', due=None, search='benefits.html', bell_href='inbox.html',
    notifs=[('banknote', '500.00 credited — please confirm', '17 Nov'), ('arrow-up', 'Case C-1042 escalated to District officer', '19 Nov'), ('calendar', 'Field visit 24 Nov for your application', '18 Nov'),
            ('alert', 'Elderly Allowance payment failed — action needed', '17 Nov'), ('megaphone', 'Payment day is the 20th of every month', '10 Nov')],
    menu=[('My profile', 'menu.html', 'user'), ('Settings', 'settings.html', 'sliders'), ('Switch role (demo)', '../index.html', 'repeat'), ('Log out', '../public/signed-out.html', 'logout')],
    groups=[('Main', [i for i in _cit if i[1] != 'menu.html']),
            ('Quick actions', [('Report a problem', 'complaint-type.html', 'flag', 0), ('Confirm payment', 'confirm-payment.html', 'check-circle', 0), ('Money trail', 'money-trail.html', 'route', 0)]),
            ('My account', [('Me', 'menu.html', 'menu', 0), ('My household', 'household.html', 'users', 0), ('Bank details', 'bank.html', 'bank', 0), ('Documents', 'documents.html', 'file', 0),
                            ('Apply for a scheme', 'apply.html', 'plus', 0), ('My applications', 'application-status.html', 'clipboard', 0), ('Appointments', 'appointments.html', 'calendar', 0),
                            ('Representatives', 'representatives.html', 'user-check', 0), ('Community list check', 'community-list.html', 'shield-check', 0), ('Projects near me', 'projects.html', 'map-pin', 0)]),
            ('Support', [('Settings', 'settings.html', 'sliders', 0), ('Help & assistant', 'help.html', 'help', 0), ('Privacy & my data', 'privacy.html', 'lock', 0), ('Report bribe or threat', 'report-protected.html', 'alert', 0)])])
ROLES['agent'] = dict(folder='agent', user='Mary Joseph', ini='MJ', chip='Community agent · Community Centre 3', home='home.html', due=None, search='find-person.html', bell_href='follow-ups.html',
    notifs=[('phone', '5 people have not confirmed their payment', 'Today'), ('flag', 'Case C-1055 was acknowledged', 'Today'), ('check-circle', 'Training: consent and privacy — 2 modules left', 'Yesterday')],
    menu=[('Settings', '../shared/settings.html', 'sliders'), ('Switch role (demo)', '../index.html', 'repeat'), ('Log out', '../public/signed-out.html', 'logout')],
    groups=[('Work', [i for i in NAVS['agent'] if i[0] != 'Me']), ('Me', [('Visit log', 'home.html#me', 'calendar', 0), ('Training', 'home.html#me', 'graduation', 0), ('Settings', '../shared/settings.html', 'sliders', 0)])])
ROLES['field'] = dict(folder='field', user='Zul Ismail', ini='ZI', chip='Field officer · L1 · Branch A', home='tasks.html', due=None, search=None, bell_href='sync.html',
    notifs=[('refresh', '2 items are waiting to sync', 'Now'), ('calendar', 'Task T-224 scheduled for 24 Nov', 'Yesterday'), ('clipboard', 'New inspection T-226 assigned', 'Yesterday')],
    menu=[('Performance', 'performance.html', 'chart'), ('Settings', '../shared/settings.html', 'sliders'), ('Switch role (demo)', '../index.html', 'repeat'), ('Log out', '../public/signed-out.html', 'logout')],
    groups=[('Work', [i for i in NAVS['field'] if i[0] != 'Me']), ('Me', [('Performance', 'performance.html', 'user', 0), ('Settings', '../shared/settings.html', 'sliders', 0)])])
ROLES['leader'] = dict(folder='leader', user='The Minister', ini='MN', chip='Top leadership · L6', home='today.html', due=None, search=None, bell_href='alerts.html',
    notifs=[('alert', 'INC-07 cash-out deductions — Integrity day 2', 'Today'), ('lock', 'C-1038 money demanded by an agent', 'Today'), ('check-circle', '2 sanctions need your signature', 'Today')],
    menu=[('Regions compared', 'regions.html', 'map'), ('Daily digest', 'digest.html', 'mail'), ('Switch role (demo)', '../index.html', 'repeat'), ('Log out', '../public/signed-out.html', 'logout')],
    groups=[('Today', NAVS['leader']), ('More', [('Regions compared', 'regions.html', 'map', 0), ('Daily digest', 'digest.html', 'mail', 0), ('Trust index', 'trust.html', 'heart', 0)])])

PHONE_STATUS = '<div class="status-bar"><span>10:00</span><span class="sb-icons"><i class="sb-sig"></i><i class="sb-bat"></i></span></div>'
STATIC_TITLES = {'WelfareTrack'}

# ---------------------------------------------------------------- shared phone builder
def phone_page(path, sid, name, body, *, title, nav_html='', back=None, right='', theme=None, sub=None, modals='', fab='', brand=False, plain=False, screen_cls=''):
    left = ('<a class="app-back" href="%s" aria-label="Back">%s</a>' % (back, ic('chevron-left'))) if back else ''
    if brand:
        h = '<h1 class="brand-lockup"><span class="logo-mark" style="width:28px;height:28px;background:linear-gradient(135deg,#fff,#BFE3E8)"></span><b>WelfareTrack</b></h1>'
    else:
        h = '<h1>%s</h1>' % esc(title or name)
    bar = ('<header class="app-bar%s">%s<div class="app-bar-row">%s%s<div class="row">%s</div></div></header>' % (' plain' if plain else '', PHONE_STATUS, left, h, right))
    html = ('<div class="frame-caption"><b>%s</b> · %s%s</div>\n'
            '<div class="phone">\n%s\n<main class="screen%s">\n%s\n</main>\n%s%s%s\n</div>'
            % (sid, esc(name), switch_ctl('mobile', path), bar, (' ' + screen_cls) if screen_cls else '', body, fab, nav_html, modals))
    return doc('mobile/' + path, name, CSS_COMMON + ['mobile'], html, 'theme-leader' if theme == 'leader' else '')

# ---------------------------------------------------------------- mobile-style screen
def render_mobile_native(path, spec):
    kw = spec['kw']
    nav, right = kw.get('nav'), kw.get('right', '')
    if not nav and not right:
        home = MOBILE_HOME.get(path.split('/')[0])
        if home:
            right = '<a class="icon-btn" href="%s" aria-label="Home">%s</a>' % (home, ic('home'))
    return phone_page(path, spec['sid'], spec['name'], dedupe_heading(spec['body'], kw.get('title') or spec['name']), title=kw.get('title'), nav_html=bottom_nav(nav, kw.get('active')), back=kw.get('back'), right=right,
                      theme=kw.get('theme'), sub=kw.get('sub'), modals=kw.get('modals', ''), fab=kw.get('fab', ''), brand=kw.get('brand', False), plain=kw.get('plain', False))

def render_desktop_from_mobile(path, spec):
    folder = path.split('/')[0]
    kw = spec['kw']
    title = kw.get('title') or spec['name']
    if kw.get('brand') or title in STATIC_TITLES:
        title = spec['name']
    back = kw.get('back')
    crumb = ('<nav class="breadcrumb" aria-label="Breadcrumb"><a href="%s">%s Back</a></nav>' % (back, ic('arrow-left', 'ic-sm'))) if back else ''
    head = '<div class="page-header"><div><h1>%s</h1></div></div>' % esc(title)
    main = '<main class="main"><div class="web-col"><span class="visually-hidden">%s · %s</span>%s%s\n%s</div></main>' % (spec['sid'], esc(spec['name']), crumb, head, dedupe_heading(spec['body'], title))
    full = '<div class="shell">\n%s\n%s\n%s\n</div>\n%s%s' % (topbar(folder, None, switch_ctl('desktop', path)), sidebar(folder, kw.get('active')), main, kw.get('fab', ''), kw.get('modals', ''))
    return doc('desktop/' + path, spec['name'], CSS_COMMON + ['desktop'], full, 'theme-leader' if kw.get('theme') == 'leader' else '')

# ---------------------------------------------------------------- desktop-style screen
def render_desktop_native(path, spec):
    kw, role = spec['kw'], spec['role']
    head = ''
    if kw.get('header', True):
        head = ('<div class="page-header"><div><h1>%s</h1></div><div class="actions">%s</div></div>'
                % (kw.get('title') or spec['name'], kw.get('actions', '')))
    main = '<main class="main"><span class="visually-hidden">%s · %s</span>%s%s\n%s</main>' % (spec['sid'], esc(spec['name']), crumbs_html(kw.get('crumbs')), head, spec['body'])
    full = '<div class="shell">\n%s\n%s\n%s\n</div>\n%s' % (topbar(role, kw.get('notifs'), switch_ctl('desktop', path)), sidebar(role, kw.get('active')), main, kw.get('modals', ''))
    return doc('desktop/' + path, spec['name'], CSS_COMMON + ['desktop'], full)

def _nav_items(role):
    groups = ROLES[role]['groups']
    keep = 'Account' if role == 'shared' else None
    items = [i for g, its in groups if (g == keep if keep else g != 'Account') for i in its]
    return items

def render_mobile_from_desktop(path, spec):
    role, kw = spec['role'], spec['kw']
    r = ROLES[role]
    active = kw.get('active')
    items = _nav_items(role)
    top = items[:4]
    links = []
    for label, href, icon, badge in top:
        cur = ' class="active"' if href == active else ''
        b = '<em class="nav-badge" style="font-style:normal">%s</em>' % badge if badge else ''
        links.append('<a href="%s"%s>%s%s<span>%s</span></a>' % (href, cur, ic(icon), b, label))
    more_active = active and active not in [i[1] for i in top]
    links.append('<a href="#nav-more"%s>%s<span>More</span></a>' % (' class="active"' if more_active else '', ic('menu')))
    nav_html = '<nav class="bottom-nav" aria-label="Main">%s</nav>' % ''.join(links)
    sheet = ''
    for g, its in r['groups']:
        sheet += '<div class="nav-group">%s</div>' % g
        for label, href, icon, badge in its:
            sheet += '<a href="%s"%s>%s<span>%s</span>%s</a>' % (href, ' class="active"' if href == active else '', ic(icon), label, ('<span class="pill-count">%s</span>' % badge) if badge else '')
    sheet += '<div class="nav-group">Demo</div><a href="../index.html">%s<span>Switch role</span></a><a href="../public/signed-out.html">%s<span>Log out</span></a>' % (ic('repeat'), ic('logout'))
    more = modal('nav-more', 'Menu', '<div class="nav-sheet">%s</div>' % sheet, '<a href="#" class="btn btn-secondary">Close</a>')
    crumbs = kw.get('crumbs') or []
    back = None
    if len(crumbs) >= 2 and crumbs[-2][1]:
        back = crumbs[-2][1]
    elif path.split('/')[-1] != r['home'] and active != r['home']:
        back = r['home']
    bhref = r.get('bell_href', '../shared/notifications.html')
    right = '<a class="icon-btn" href="%s" aria-label="Notifications">%s<span class="dot">5</span></a>' % (bhref, ic('bell'))
    pre = ''
    if kw.get('actions'):
        pre += '<div class="row-wrap">%s</div>' % kw['actions']
    title = kw.get('title') or spec['name']
    body = spec['body'].replace('<h1', '<h2').replace('</h1>', '</h2>')   # the phone app bar already holds the page h1
    return phone_page(path, spec['sid'], spec['name'], pre + '\n' + body, title=title, nav_html=nav_html, back=back, right=right, modals=kw.get('modals', '') + more, screen_cls='from-desktop')

_DESC = re.compile(r'(<h[12] class="page-title">.*?</h[12]>)\s*<p class="page-sub"[^>]*>.*?</p>', re.S)

def strip_desc(body):
    """No description text under page headings (client request)."""
    return _DESC.sub(r'\1', body)

_HEAD = re.compile(r'^((?:\s*<div[^>]*target-alert[^>]*>.*?</div></div>)*)\s*<div>\s*<h2 class="page-title">(.*?)</h2>\s*</div>', re.S)

def _words(t):
    return set(re.findall(r'[a-z0-9]+', re.sub(r'<[^>]+>|&amp;', ' ', t.lower())))

def dedupe_heading(body, title):
    """The page title is already shown in the app bar / page header: drop a body heading that only repeats it."""
    m = _HEAD.match(body)
    if not m:
        return body
    h, t = _words(m.group(2)), _words(title)
    if h and t and (t <= h or h <= t):
        return m.group(1) + body[m.end():]
    return body

def render_all():
    for path, spec in kit.SPECS.items():
        spec['body'] = strip_desc(spec['body'])
        actions.build_actions(path, spec)
        if spec['device'] == 'mobile':
            kit.PAGES['mobile/' + path] = render_mobile_native(path, spec)
            kit.PAGES['desktop/' + path] = render_desktop_from_mobile(path, spec)
        else:
            kit.PAGES['desktop/' + path] = render_desktop_native(path, spec)
            kit.PAGES['mobile/' + path] = render_mobile_from_desktop(path, spec)
