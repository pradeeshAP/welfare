"""Page kit: templates + component helpers. Pages are registered in PAGES and written by build.py."""
import html as _h
import re

PAGES = {}   # output path -> html (filled by render_all)
SPECS = {}   # tree-relative path -> screen spec (device, body, options)

def esc(s):
    return _h.escape(str(s), quote=True)

def ic(name, cls=''):
    return '<i class="ic ic-%s%s" aria-hidden="true"></i>' % (name, (' ' + cls) if cls else '')

# ---------------------------------------------------------------- head / document
NL = chr(10)
CSS_COMMON = ['tokens', 'base', 'components', 'icons', 'mobile-ui', 'desktop-ui']

def doc(out_path, title, css, body, body_cls=''):
    """out_path = output path (e.g. mobile/citizen/home.html); css = list of stylesheet names."""
    prefix = '../' * out_path.count('/') + 'css/'
    links = NL.join('<link rel="stylesheet" href="%s%s.css">' % (prefix, c) for c in css)
    cls = (' class="%s"' % body_cls) if body_cls else ''
    return (NL.join(['<!doctype html>', '<html lang="en">', '<head>', '<meta charset="utf-8">',
                     '<meta name="viewport" content="width=device-width,initial-scale=1">',
                     '<title>%s · WelfareTrack</title>' % esc(title), links, '</head>', '<body%s>' % cls, body, '</body>', '</html>', '']))

ROLE_SWITCH = [
 ('Visitors and citizens', [('Public visitor', 'public', 'home.html', 'globe'), ('Beneficiary', 'citizen', 'home.html', 'user'),
                            ('Community agent', 'agent', 'home.html', 'user-check'), ('Field officer', 'field', 'tasks.html', 'map-pin')]),
 ('Complaint levels', [('Case officer · L1', 'officer', 'home.html', 'flag'), ('Office head · L2', 'supervisor', 'home.html', 'building'),
                       ('District officer · L3', 'district', 'overview.html', 'map'), ('Regional director · L4', 'regional', 'overview.html', 'globe'),
                       ('HQ director · L5', 'hq', 'dashboard.html', 'chart'), ('Top leadership · L6', 'leader', 'today.html', 'star')]),
 ('Units', [('Finance officer', 'finance', 'incoming.html', 'banknote'), ('Integrity investigator', 'integrity', 'inbox.html', 'shield'),
            ('Auditor', 'audit', 'plans.html', 'clipboard'), ('Call-centre agent', 'callcentre', 'desk.html', 'phone'), ('Administrator', 'admin', 'users.html', 'sliders')]),
]

def role_switch(folder):
    """Dropdown to jump straight to another role (same view). Used beside the Mobile | Desktop switch."""
    items = []
    for g, its in ROLE_SWITCH:
        items.append('<div class="dm-head">%s</div>' % g)
        for lab, f, h, i in its:
            cur = f == folder
            items.append('<a href="../%s/%s"%s>%s<span>%s</span>%s</a>' % (f, h, ' class="current" aria-current="true"' if cur else '', ic(i), lab, ic('check', 'ic-sm') if cur else ''))
    items.append('<hr><a href="../index.html">%s<span>All roles and demo stories</span></a>' % ic('grid'))
    return ('<details class="dropdown role-switch"><summary aria-label="Switch role">%s<span>Switch role</span>%s</summary><div class="dropdown-menu">%s</div></details>'
            % (ic('repeat'), ic('chevron-down', 'ic-sm'), ''.join(items)))

def switch_ctl(view, path, cls=''):
    """Switch role dropdown + segmented Mobile | Desktop control. path = tree-relative path of the current page."""
    up = '../' * (path.count('/') + 1)
    def a(v, label, icon):
        cur = v == view
        return '<a class="%s" href="%s"%s>%s<span>%s</span></a>' % ('active' if cur else '', '#' if cur else '%s%s/%s' % (up, v, path),
                                                                    ' aria-current="true"' if cur else '', ic(icon), label)
    seg = '<div class="view-switch %s" role="group" aria-label="Switch between mobile and desktop view">%s%s</div>' % (cls, a('mobile', 'Mobile', 'smartphone'), a('desktop', 'Desktop', 'grid'))
    return '<div class="switch-group">%s%s</div>' % (role_switch(path.split('/')[0]) if '/' in path else '', seg)

# ---------------------------------------------------------------- mobile template
NAVS = {
 'public': [('Home', 'home.html', 'home', 0), ('Schemes', 'schemes.html', 'gift', 0), ('Open data', 'transparency.html', 'chart', 0),
            ('Track', 'track.html', 'search', 0), ('Help', 'help.html', 'help', 0)],
 'citizen': [('Home', 'home.html', 'home', 0), ('Benefits', 'benefits.html', 'wallet', 0), ('Complaints', 'complaints.html', 'flag', 0),
             ('Inbox', 'inbox.html', 'mail', 3), ('Me', 'menu.html', 'menu', 0)],
 'agent': [('Home', 'home.html', 'home', 0), ('Find person', 'find-person.html', 'search', 0), ('Cases', 'cases.html', 'clipboard', 0),
           ('Follow-ups', 'follow-ups.html', 'phone', 5), ('Me', 'home.html#me', 'menu', 0)],
 'field': [('Tasks', 'tasks.html', 'clipboard', 0), ('Map', 'tasks.html#map', 'map', 0), ('Capture', 'capture.html', 'camera', 0),
           ('Sync', 'sync.html', 'refresh', 2), ('Me', 'performance.html', 'user', 0)],
 'leader': [('Today', 'today.html', 'home', 0), ('Alerts', 'alerts.html', 'alert', 3), ('My level', 'my-level.html', 'chevrons-up', 2),
            ('Approve', 'approvals.html', 'check-circle', 2)],
}

MOBILE_HOME = {'citizen': 'home.html', 'public': 'home.html', 'agent': 'home.html', 'field': 'tasks.html', 'leader': 'today.html'}

def bottom_nav(nav, active):
    if not nav:
        return ''
    items = []
    for label, href, icon, badge in NAVS[nav]:
        cur = ' class="active"' if href == active else ''
        b = '<em class="nav-badge" style="font-style:normal">%s</em>' % badge if badge else ''
        items.append('<a href="%s"%s>%s%s<span>%s</span></a>' % (href, cur, ic(icon), b, label))
    return '<nav class="bottom-nav" aria-label="Main">%s</nav>' % ''.join(items)

def mobile(path, sid, name, body, **kw):
    """Register a mobile-style screen (rendered in both views)."""
    SPECS[path] = dict(device='mobile', sid=sid, name=name, body=body, kw=kw)

def bell(href='inbox.html', n=0):
    d = '<span class="dot">%s</span>' % n if n else ''
    return '<a class="icon-btn" href="%s" aria-label="Notifications">%s%s</a>' % (href, ic('bell'), d)

# ---------------------------------------------------------------- desktop template
def _g(name, items):
    return (name, items)

def _staff_bell(role_home='home.html'):
    return [
        ('alert', 'At-risk alert: C-1051 is due today 17:00', '10 min ago'),
        ('flag', 'New case C-1053 (Mohd Faiz) assigned to you', '1 h ago'),
        ('shield', 'Red flag F-301: money held 9 days at Branch A', 'Yesterday'),
        ('check-circle', 'Approval returned: extension request on C-1044', 'Yesterday'),
        ('mail', 'Daily digest for 19 Nov is ready', '19 Nov'),
    ]

ROLES = {
 'officer': dict(folder='officer', user='Aisyah Rahman', ini='AR', chip='Case officer · L1 · Branch A', home='home.html', due='Due today: 4',
   search='cases.html', groups=[
     ('Work', [('Home', 'home.html', 'home', 0), ('My cases', 'cases.html', 'flag', 7), ('Payment exceptions', 'exceptions.html', 'alert', 2),
               ('Red flags', 'flags.html', 'zap', 0), ('Field visits', 'field-visit.html', 'map-pin', 0)]),
     ('People', [('Beneficiary search', 'beneficiary.html', 'users', 0)]),
     ('Tools', [('My schedule', 'calendar.html', 'calendar', 0), ('Messages', 'messages.html', 'message', 0), ('Knowledge base & templates', 'knowledge.html', 'file', 0),
                ('My performance', 'performance.html', 'chart', 0)]),
     ('Account', [('Notifications', '../shared/notifications.html', 'bell', 0), ('Settings', '../shared/settings.html', 'sliders', 0)])]),
 'supervisor': dict(folder='supervisor', user='Lee Mei Ling', ini='LM', chip='Local office head · L2 · Branch A', home='home.html', due='Due today: 7',
   search='cases.html', groups=[
     ('Office', [('Home', 'home.html', 'home', 0), ('All office cases', 'cases.html', 'flag', 0), ('Escalated to me', 'escalated.html', 'chevrons-up', 3),
                 ('Approvals', 'approvals.html', 'check-circle', 4), ('Team and workload', 'team.html', 'users', 0)]),
     ('Money', [('Funds at my office', 'funds.html', 'banknote', 0), ('Beneficiary lists', 'lists.html', 'users', 0)]),
     ('Performance', [('Office scorecard', 'scorecard.html', 'chart', 0), ('Review meeting pack', 'review-pack.html', 'clipboard', 0)]),
     ('Account', [('Notifications', '../shared/notifications.html', 'bell', 0), ('Settings', '../shared/settings.html', 'sliders', 0)])]),
 'district': dict(folder='district', user='Kumar Raj', ini='KR', chip='District officer · L3 · District East', home='overview.html', due=None,
   search=None, groups=[
     ('Overview', [('Overview', 'overview.html', 'home', 0), ('Map', 'map.html', 'map', 0)]),
     ('Action', [('Escalations', 'escalations.html', 'chevrons-up', 9), ('Incidents', 'incidents.html', 'megaphone', 1),
                 ('Red flags', 'flags.html', 'zap', 14), ('Order inspection', 'inspection.html', 'target', 0)]),
     ('Money', [('Fund pipeline', 'pipeline.html', 'route', 0)]),
     ('Performance', [('Branch ranking', 'ranking.html', 'trending-up', 0), ('Reports', 'reports.html', 'file', 0), ('Weekly review', 'review.html', 'calendar', 0)]),
     ('Account', [('Notifications', '../shared/notifications.html', 'bell', 0), ('Settings', '../shared/settings.html', 'sliders', 0)])]),
 'regional': dict(folder='regional', user='Dr Farid Hassan', ini='FH', chip='Regional director · L4 · Region North', home='overview.html', due=None,
   search=None, note='Showing District East example', groups=[
     ('Overview', [('Overview', 'overview.html', 'home', 0), ('Map', '../district/map.html', 'map', 0)]),
     ('Action', [('Escalations', 'escalations.html', 'chevrons-up', 6), ('Incidents', '../district/incidents.html', 'megaphone', 1),
                 ('Red flags', '../district/flags.html', 'zap', 0), ('Order inspection', '../district/inspection.html', 'target', 0)]),
     ('Money', [('Fund pipeline', '../district/pipeline.html', 'route', 0)]),
     ('Performance', [('District ranking', 'ranking.html', 'trending-up', 0), ('Reports', '../district/reports.html', 'file', 0),
                      ('Weekly review', '../district/review.html', 'calendar', 0)]),
     ('Account', [('Notifications', '../shared/notifications.html', 'bell', 0), ('Settings', '../shared/settings.html', 'sliders', 0)])]),
 'hq': dict(folder='hq', user='Nora Aziz', ini='NA', chip='HQ programme director · L5', home='dashboard.html', due=None, search=None, groups=[
     ('Overview', [('Programme dashboard', 'dashboard.html', 'home', 0), ('Policy insights', 'insights.html', 'activity', 0), ('Reports', 'reports.html', 'file', 0)]),
     ('Action', [('Escalations at L5', 'escalations.html', 'chevrons-up', 11), ('Integrity summary', 'integrity.html', 'shield', 0),
                 ('Recovery tracker', 'recovery.html', 'coins', 0)]),
     ('Money', [('Sanctions', 'sanctions.html', 'file', 0), ('Releases', 'releases.html', 'banknote', 0), ('Budget and funds', 'budget.html', 'wallet', 0)]),
     ('Schemes', [('Scheme change requests', 'scheme-requests.html', 'sliders', 0), ('Emergency mode', 'emergency.html', 'alert', 0)]),
     ('Account', [('Notifications', '../shared/notifications.html', 'bell', 0), ('Settings', '../shared/settings.html', 'sliders', 0)])]),
 'finance': dict(folder='finance', user='Wong Kar Seng', ini='WK', chip='Finance officer · Finance & Payments', home='incoming.html', due=None, search=None, groups=[
     ('Money movement', [('Incoming funds', 'incoming.html', 'download', 0), ('New release / split', 'release-new.html', 'send', 0),
                         ('Payment batches', 'batches.html', 'layers', 0), ('Returns & re-credit', 'returns.html', 'refresh', 12),
                         ('Reconciliation', 'reconciliation.html', 'scale', 0)]),
     ('Account', [('Notifications', '../shared/notifications.html', 'bell', 0), ('Settings', '../shared/settings.html', 'sliders', 0)])]),
 'integrity': dict(folder='integrity', user='Rahim Yusof', ini='RY', chip='Integrity investigator · Integrity Unit', home='inbox.html', due=None, search=None, groups=[
     ('Investigations', [('Inbox', 'inbox.html', 'mail', 4), ('New investigation', 'new.html', 'plus', 0), ('Investigation INV-58', 'case.html', 'shield', 0), ('Tasks', 'tasks.html', 'clipboard', 0),
                         ('Outcomes', 'outcome.html', 'scale', 0), ('Recoveries', 'recovery.html', 'coins', 0)]),
     ('Account', [('Notifications', '../shared/notifications.html', 'bell', 0), ('Settings', '../shared/settings.html', 'sliders', 0)])]),
 'audit': dict(folder='audit', user='Grace Lim', ini='GL', chip='Auditor · Audit Unit (read-only)', home='plans.html', due=None, search=None, groups=[
     ('Audit', [('Audit plans', 'plans.html', 'clipboard', 0), ('Sample selection', 'sample.html', 'filter', 0),
                ('Trail viewer', 'trail.html', 'route', 0), ('Findings', 'findings.html', 'flag', 0)]),
     ('Account', [('Notifications', '../shared/notifications.html', 'bell', 0), ('Settings', '../shared/settings.html', 'sliders', 0)])]),
 'callcentre': dict(folder='callcentre', user='Ahmad Faizal', ini='AF', chip='Call-centre agent · Call Centre', home='desk.html', due=None, search=None, groups=[
     ('Calls', [('Call desk', 'desk.html', 'phone', 0), ('Call log', 'call-log.html', 'list', 0), ('Callbacks', 'callbacks.html', 'calendar', 3), ('Phone complaint', 'phone-complaint.html', 'edit', 0),
                ('Outbound check-ins', 'outbound.html', 'send', 0), ('Satisfaction calls', 'satisfaction.html', 'star', 0)]),
     ('Account', [('Notifications', '../shared/notifications.html', 'bell', 0), ('Settings', '../shared/settings.html', 'sliders', 0)])]),
 'admin': dict(folder='admin', user='Kevin Ong', ini='KO', chip='System administrator · System', home='users.html', due=None, search=None, groups=[
     ('People', [('Users & roles', 'users.html', 'users', 0), ('Hierarchy', 'hierarchy.html', 'git', 0)]),
     ('Rules', [('Schemes', 'schemes.html', 'gift', 0), ('SLA & escalation', 'sla.html', 'clock', 0), ('Complaint categories', 'categories.html', 'list', 0),
                ('Red-flag rules', 'rules.html', 'zap', 0)]),
     ('Messages', [('Notification templates', 'templates.html', 'mail', 0), ('Content & languages', 'content.html', 'globe', 0)]),
     ('System', [('Calendar & holidays', 'calendar.html', 'calendar', 0), ('Public data', 'public-data.html', 'globe', 0), ('Integrations', 'integrations.html', 'link', 0),
                 ('Audit log', 'audit-log.html', 'file', 0), ('System health', 'health.html', 'activity', 0)])]),
 'shared': dict(folder='shared', user='Aisyah Rahman', ini='AR', chip='Case officer · L1 · Branch A', home='../officer/home.html', due=None, search=None, groups=[
     ('Back to my home', [('Case officer', '../officer/home.html', 'flag', 0), ('Office head', '../supervisor/home.html', 'building', 0),
                          ('District officer', '../district/overview.html', 'map', 0), ('Regional director', '../regional/overview.html', 'globe', 0),
                          ('HQ director', '../hq/dashboard.html', 'chart', 0), ('Finance', '../finance/incoming.html', 'banknote', 0),
                          ('Integrity', '../integrity/inbox.html', 'shield', 0), ('Auditor', '../audit/plans.html', 'clipboard', 0),
                          ('Call centre', '../callcentre/desk.html', 'phone', 0), ('Administrator', '../admin/users.html', 'sliders', 0)]),
     ('Account', [('Notifications', 'notifications.html', 'bell', 0), ('Profile', 'profile.html', 'user', 0), ('Settings', 'settings.html', 'sliders', 0), ('Help and support', 'help.html', 'help', 0),
                  ('About this demo', 'about-demo.html', 'info', 0)])]),
}

for _r in ('officer', 'supervisor', 'district', 'regional', 'hq', 'finance', 'integrity', 'audit', 'callcentre', 'admin'):
    for _g, _items in ROLES[_r]['groups']:
        if _g == 'Account':
            _items.append(('Help and support', '../shared/help.html', 'help', 0))

ROLES['admin']['groups'].append(('Account', [('Notifications', '../shared/notifications.html', 'bell', 0), ('Settings', '../shared/settings.html', 'sliders', 0), ('Help and support', '../shared/help.html', 'help', 0)]))

def sidebar(role, active):
    r = ROLES[role]
    out = []
    for gname, items in r['groups']:
        out.append('<div class="nav-group">%s</div>' % gname)
        for label, href, icon, badge in items:
            cur = ' class="active" aria-current="page"' if href == active else ''
            b = '<span class="pill-count">%s</span>' % badge if badge else ''
            out.append('<a href="%s"%s>%s<span>%s</span>%s</a>' % (href, cur, ic(icon), label, b))
    if r.get('note'):
        out.append('<div class="note-chip">%s %s</div>' % (ic('info', 'ic-sm'), r['note']))
    out.append('<a class="sidebar-foot" href="../index.html">%s<span>Switch role (demo)</span></a>' % ic('repeat'))
    return '<aside class="sidebar" aria-label="Main navigation">%s</aside>' % ''.join(out)

def topbar(role, notifs=None, switch=''):
    r = ROLES[role]
    home = r['home']
    if role in ('officer', 'supervisor'):
        search = ('<form class="search" action="../shared/search.html"><input type="search" name="q" placeholder="Search case ID, name, ID number" aria-label="Search"></form>')
    else:
        search = ('<form class="search" action="%s"><input type="search" name="q" placeholder="Search" aria-label="Search"></form>' % (r.get('search') or '../shared/search.html'))
    due = '<span class="chip-due">%s %s</span>' % (ic('clock', 'ic-sm'), r['due']) if r.get('due') else ''
    bhref = r.get('bell_href', '../shared/notifications.html')
    ns = notifs or r.get('notifs') or _staff_bell()
    nitems = ''.join('<a href="%s">%s<span class="dm-note" style="padding:0">%s<small>%s</small></span></a>' % (bhref, ic(i), esc(t), w) for i, t, w in ns)
    bellmenu = '' if r.get('bell') is False else (
        '<details class="dropdown"><summary class="bell" aria-label="Notifications">%s<span class="dot">%s</span></summary>'
        '<div class="dropdown-menu"><div class="dm-head">Latest notifications</div>%s<hr><a href="%s"><b>See all notifications</b></a></div></details>' % (ic('bell'), len(ns), nitems, bhref))
    menu = r.get('menu') or [('Profile', '../shared/profile.html', 'user'), ('Settings', '../shared/settings.html', 'sliders'), ('Switch role (demo)', '../index.html', 'repeat'), ('Log out', '../public/signed-out.html', 'logout')]
    mitems = ''.join(('<hr>' if lab == 'Log out' else '') + '<a href="%s">%s %s</a>' % (h, ic(i), lab) for lab, h, i in menu)
    prof = ('<details class="dropdown"><summary><span class="avatar">%s</span><span class="who">%s<small>%s</small></span>%s</summary>'
            '<div class="dropdown-menu narrow">%s</div></details>' % (r['ini'], esc(r['user']), esc(r['chip'].split(' · ')[0]), ic('chevron-down', 'ic-sm'), mitems))
    return ('<header class="topbar"><a class="brand" href="%s"><span class="logo-mark"></span><span class="brand-text">WelfareTrack</span></a>%s<span class="spacer"></span>%s%s%s%s'
            '<span class="role-chip">%s</span></header>' % (home, search, switch, due, bellmenu, prof, esc(r['chip'])))

def crumbs_html(crumbs):
    if not crumbs:
        return ''
    parts = []
    for i, (label, href) in enumerate(crumbs):
        if i:
            parts.append('<span class="sep">/</span>')
        parts.append('<a href="%s">%s</a>' % (href, esc(label)) if href else '<span aria-current="page">%s</span>' % esc(label))
    return '<nav class="breadcrumb" aria-label="Breadcrumb">%s</nav>' % ''.join(parts)

def desktop(path, role, sid, name, body, **kw):
    """Register a desktop-style screen (rendered in both views)."""
    SPECS[path] = dict(device='desktop', role=role, sid=sid, name=name, body=body, kw=kw)

LEVELS = {1: 'Case officer', 2: 'Office', 3: 'District', 4: 'Region', 5: 'HQ', 6: 'Leadership'}
PRIO = {1: 'P1 Critical', 2: 'P2 High', 3: 'P3 Medium', 4: 'P4 Low'}

def prio(n):
    return '<span class="prio p%d">%s</span>' % (n, PRIO[n])

def lvl(n, name=True):
    return '<span class="lvl">L%d%s</span>' % (n, (' ' + LEVELS[n]) if name else '')

STATUS = {
 'new': ('b-new', 'New', 'star'), 'ack': ('b-progress', 'Acknowledged', 'check'), 'progress': ('b-progress', 'In progress', 'clock'),
 'waiting': ('b-waiting', 'Waiting for citizen', 'pause'), 'referred': ('b-waiting', 'Referred', 'send'),
 'esc': ('b-escalated', 'Escalated', 'arrow-up'), 'risk': ('b-risk', 'At risk', 'alert'), 'overdue': ('b-overdue', 'Overdue', 'clock'),
 'proposed': ('b-resolved', 'Resolution proposed', 'check-circle'), 'closed': ('b-closed', 'Closed – accepted', 'check'),
 'rejected': ('b-rejected', 'Rejected', None), 'investigating': ('b-progress', 'Investigating', 'search'),
 'credited': ('b-ok', 'Credited', 'check'), 'failed': ('b-bad', 'Failed', 'x'), 'full': ('b-ok', 'Confirmed full', 'check'),
 'less': ('b-warn', 'Reported less', 'alert'), 'none': ('b-bad', 'Not received', 'x'), 'await': ('b-grey', 'Awaiting confirmation', 'clock'),
 'assigned': ('b-progress', 'Assigned', 'user'), 'active': ('b-ok', 'Active', 'check'), 'verified': ('b-ok', 'Verified', 'shield-check'),
}

def badge(key, text=None, icon=True, level=None):
    cls, label, icn = STATUS[key]
    label = text or label
    if key == 'esc' and level:
        label = 'Escalated · L%d' % level
    i = ic(icn) if (icon and icn) else ''
    return '<span class="badge %s">%s%s</span>' % (cls, i, esc(label))

def bd(cls, text, icon=None):
    return '<span class="badge %s">%s%s</span>' % (cls, ic(icon) if icon else '', text)

def tstate(pct):
    return 'is-ok' if pct < 50 else 'is-warn' if pct < 75 else 'is-risk' if pct < 100 else 'is-breach'

def timer(pct, right='', left=None, mini=False):
    st = tstate(pct)
    default = {'is-ok': 'On track', 'is-warn': 'Reminder sent', 'is-risk': 'At risk', 'is-breach': 'Escalated'}[st]
    left = left or default
    return ('<div class="timer-wrap %s%s"><div class="timer %s" role="progressbar" aria-valuenow="%d" aria-valuemin="0" aria-valuemax="100" '
            'aria-label="Time used"><span style="width:%d%%"></span></div><div class="timer-label"><b>%s · %d%% used</b><span>%s</span></div></div>'
            % (st, ' timer-mini' if mini else '', st, pct, min(pct, 100), esc(left), pct, right))

def timer_mini(pct):
    st = tstate(pct)
    return ('<div class="timer-wrap %s" style="min-width:84px"><div class="timer %s" role="progressbar" aria-valuenow="%d" aria-valuemin="0" aria-valuemax="100" '
            'aria-label="Time used"><span style="width:%d%%"></span></div><div class="timer-label"><b>%d%%</b></div></div>' % (st, st, pct, min(pct, 100), pct))

def kpi_spark(key, direction, tone):
    """Sparklines were removed (decorative noise); kept so older calls still work."""
    return ''

def kpi(value, label, *, trend=None, tone=None, icon=None, href=None, compact=False):
    """One stat. Inside a .kpi-row it becomes one cell of a single stat strip; on its own it is a small card."""
    t = ''
    if trend:
        d, txt = trend
        t = '<span class="kpi-trend %s">%s%s</span>' % (d, ic({'up': 'trending-up', 'down': 'trending-down', 'flat': 'minus'}[d], 'ic-sm'), esc(txt))
    i = ic(icon) if icon else ''
    cls = 'kpi' + (' tone-' + tone if tone else '')
    inner = '<div class="kpi-label">%s<span>%s</span></div><div class="kpi-value">%s</div>%s' % (i, label, value, t)
    if href:
        return '<a class="%s card-link" href="%s">%s</a>' % (cls, href, inner)
    return '<div class="%s">%s</div>' % (cls, inner)

def card(title='', body='', *, tone=None, actions='', footer='', cls='', flush=False, icon=None):
    c = 'card' + (' card-' + tone if tone else '') + (' card-flush' if flush else '') + ((' ' + cls) if cls else '')
    head = ''
    if title or actions:
        t = ('<h2>%s%s</h2>' % ((ic(icon) + ' ') if icon else '', title)) if title else '<span></span>'
        head = '<div class="card-header">%s<div class="row">%s</div></div>' % (t, actions)
    foot = '<div class="card-footer">%s</div>' % footer if footer else ''
    return '<section class="%s">%s<div class="card-body">%s</div>%s</section>' % (c, head, body, foot)

def alert(kind, msg, *, id=None, icon=None):
    icn = icon or {'success': 'check-circle', 'warning': 'alert', 'danger': 'alert-circle', 'info': 'info'}[kind]
    i = (' id="%s"' % id) if id else ''
    t = ' target-alert' if id else ''
    return '<div%s class="alert %s%s" role="status">%s<div>%s</div></div>' % (i, kind, t, ic(icn), msg)

def timeline(items, cls=''):
    icons = {'done': 'check', 'current': 'clock', 'problem': 'alert', 'warn': 'clock', 'todo': 'minus'}
    li = []
    for it in items:
        st, ttl, meta = it[0], it[1], it[2]
        det = it[3] if len(it) > 3 and it[3] else ''
        ico = it[4] if len(it) > 4 and it[4] else icons[st]
        li.append('<li class="%s">%s<div class="tl-title">%s</div>%s%s</li>' % (
            st, ic(ico, 'tl-ic'), ttl, ('<div class="tl-meta">%s</div>' % meta) if meta else '', ('<div class="tl-detail">%s</div>' % det) if det else ''))
    return '<ol class="timeline %s">%s</ol>' % (cls, ''.join(li))

def tabs(name, items, default=0, pill=False, side=False):
    """items: [(label, count, html)]"""
    inputs, labels, panels = [], [], []
    for i, (label, count, content) in enumerate(items):
        iid = '%s-%d' % (name, i + 1)
        chk = ' checked' if i == default else ''
        inputs.append('<input type="radio" name="%s" id="%s"%s>' % (name, iid, chk))
        c = ' <span class="pill-count">%s</span>' % count if count not in (None, '') else ''
        labels.append('<label for="%s">%s%s</label>' % (iid, label, c))
        panels.append('<section class="panel">%s</section>' % content)
    return ('<div class="tabs%s%s">%s<div class="tab-labels">%s</div><div class="tab-panels">%s</div></div>'
            % (' tabs-pill' if pill else '', ' tabs-side' if side else '', ''.join(inputs), ''.join(labels), ''.join(panels)))

def filter_chips(name, options):
    """Working filter chips without JavaScript. Put the result and the items it filters inside <div class="filterable">;
    give each item class "fi" plus "k<N>" where N is its option number (the first option, All, is number 1)."""
    return chips(name, options, 0, cls='chip-filter')

def _modal_parts(body, actions):
    """Split a modal body into (form open, scrolling content, pinned action bar, form close) so only the content scrolls, inside the box."""
    if actions:
        return '', body, '<div class="modal-actions">%s</div>' % actions, ''
    m = re.match(r'^(\s*<form[^>]*>)?(.*?)(<div class="modal-actions">(?:(?!</div>).)*</div>)\s*(</form>)?\s*$', body, re.S)
    if m and (m.group(1) is None) == (m.group(4) is None):
        return m.group(1) or '', m.group(2), m.group(3), m.group(4) or ''
    return '', body, '', ''

def modal(id, title, body, actions='', desc='', wide=0):
    if actions and '<' not in actions and not desc:   # plain text passed as 4th arg = description
        actions, desc = '', actions
    d = '<p class="modal-desc">%s</p>' % desc if desc else ''
    fo, inner, act, fc = _modal_parts(body, actions)
    style = (' style="max-width:%dpx"' % wide) if wide else ''
    return ('<div id="%s" class="modal" role="dialog" aria-modal="true" aria-label="%s"><div class="modal-box"%s>'
            '<div class="modal-head"><h2>%s</h2><a class="modal-x" href="#" aria-label="Close">%s</a></div>%s%s'
            '<div class="modal-scroll">%s</div>%s%s</div></div>' % (id, esc(re.sub(r'<[^>]+>', '', title)), style, title, ic('x'), d, fo, inner, act, fc))

def side_drawer(id, title, body, actions='', label=None):
    """Right-hand side drawer (same inner-scroll structure as a modal)."""
    return ('<div id="%s" class="modal side" role="dialog" aria-modal="true" aria-label="%s"><div class="modal-box">'
            '<div class="modal-head"><h2>%s</h2><a class="modal-x" href="#" aria-label="Close">%s</a></div>'
            '<div class="modal-scroll">%s</div><div class="modal-actions">%s</div></div></div>' % (id, esc(label or re.sub(r'<[^>]+>', '', title)), title, ic('x'), body, actions))

CANCEL = '<a href="#" class="btn btn-ghost">Cancel</a>'

def inp(label, id, *, type='text', value='', ph='', hint='', req=False, readonly=False, name=None):
    r = ' <span class="req" aria-hidden="true">*</span>' if req else ''
    ro = ' readonly' if readonly else ''
    v = (' value="%s"' % esc(value)) if value != '' else ''
    p = (' placeholder="%s"' % esc(ph)) if ph else ''
    h = '<span class="hint">%s</span>' % hint if hint else ''
    return '<div class="field"><label for="%s">%s%s</label><input type="%s" id="%s" name="%s"%s%s%s%s>%s</div>' % (
        id, label, r, type, id, name or id, v, p, ro, ' required' if req else '', h)

def sel(label, id, options, *, selected=None, hint='', req=False):
    opts = ''.join('<option%s>%s</option>' % (' selected' if o == selected else '', esc(o)) for o in options)
    r = ' <span class="req" aria-hidden="true">*</span>' if req else ''
    h = '<span class="hint">%s</span>' % hint if hint else ''
    return '<div class="field"><label for="%s">%s%s</label><select id="%s" name="%s">%s</select>%s</div>' % (id, label, r, id, id, opts, h)

def txt(label, id, *, value='', ph='', hint='', rows=4, req=False):
    r = ' <span class="req" aria-hidden="true">*</span>' if req else ''
    h = '<span class="hint">%s</span>' % hint if hint else ''
    return '<div class="field"><label for="%s">%s%s</label><textarea id="%s" name="%s" rows="%d" placeholder="%s">%s</textarea>%s</div>' % (
        id, label, r, id, id, rows, esc(ph), esc(value), h)

def chips(name, options, checked=0, *, cls=''):
    out = []
    for i, o in enumerate(options):
        iid = '%s-%d' % (name, i)
        out.append('<input type="radio" name="%s" id="%s"%s><label for="%s">%s</label>' % (name, iid, ' checked' if i == checked else '', iid, o))
    return '<div class="chip-group %s" role="radiogroup">%s</div>' % (cls, ''.join(out))

def checkbox(label, id, checked=False, name=None):
    return '<label class="checkbox"><input type="checkbox" id="%s" name="%s"%s><span>%s</span></label>' % (id, name or id, ' checked' if checked else '', label)

def radio(label, name, id, checked=False):
    return '<label class="radio"><input type="radio" name="%s" id="%s"%s><span>%s</span></label>' % (name, id, ' checked' if checked else '', label)

def switch(label, checked=True):
    return '<label class="switch"><input type="checkbox"%s aria-label="%s"><span></span></label>' % (' checked' if checked else '', esc(label))

def setting_row(title, sub='', control=''):
    s = '<div class="sr-sub">%s</div>' % sub if sub else ''
    return '<div class="setting-row"><div><div class="sr-title">%s</div>%s</div>%s</div>' % (title, s, control)

def table(headers, rows, *, cls='', num=(), rowcls=None, wrap=()):
    th = ''.join('<th%s>%s</th>' % (' class="num"' if i in num else '', h) for i, h in enumerate(headers))
    trs = []
    labels = [esc(re.sub(r'<[^>]+>', '', h)) for h in headers]
    def _c(i):
        k = (['num'] if i in num else []) + (['wrap'] if i in wrap else [])
        lab = labels[i] if i < len(labels) else ''
        return ((' class="%s"' % ' '.join(k)) if k else '') + ' data-label="%s"' % lab
    for ri, r in enumerate(rows):
        rc = (' class="%s"' % rowcls[ri]) if rowcls and rowcls[ri] else ''
        trs.append('<tr%s>%s</tr>' % (rc, ''.join('<td%s>%s</td>' % (_c(i), c) for i, c in enumerate(r))))
    return '<div class="table-wrap"><table class="table %s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (cls, th, ''.join(trs))

def acts(items):
    """Compact row actions: [(icon, label, href[, cls])] -> icon buttons with tooltips (the words show in the phone cards)."""
    out = []
    for it in items:
        icn, label, href = it[0], it[1], it[2]
        cls = (' ' + it[3]) if len(it) > 3 and it[3] else ''
        out.append('<a class="icon-act%s" href="%s" title="%s" aria-label="%s">%s<span class="ia-label">%s</span></a>' % (cls, href, esc(label), esc(label), ic(icn), esc(label)))
    return '<span class="row-actions">%s</span>' % ''.join(out)

def list_item(icon, title, meta='', *, end='', href=None, tone=None, unread=False, chev=False):
    t = (' tone-' + tone) if tone else ''
    inner = ('<span class="li-ic%s">%s</span><div class="li-main"><div class="li-title">%s</div>%s</div>%s%s'
             % (t, ic(icon), title, ('<div class="li-meta">%s</div>' % meta) if meta else '',
                ('<div class="li-end">%s</div>' % end) if end else '', ic('chevron-right', 'chev') if (chev or href) and not end else ''))
    cls = 'list-item' + (' unread' if unread else '')
    if href:
        return '<a class="%s" href="%s">%s</a>' % (cls, href, inner)
    return '<div class="%s">%s</div>' % (cls, inner)

def form(action, inner, cls=''):
    return '<form action="%s" method="get"%s>%s</form>' % (action, (' class="%s"' % cls) if cls else '', inner)

def avatar(ini, n=1, cls=''):
    return '<span class="avatar%s%s">%s</span>' % ((' a%d' % n) if n > 1 else '', (' ' + cls) if cls else '', ini)

def tile(href, icon, label, tone='', small=''):
    s = '<small>%s</small>' % small if small else ''
    return '<a class="tile" href="%s"><span class="t-ic%s">%s</span><span>%s%s</span></a>' % (href, (' tone-' + tone) if tone else '', ic(icon), label, s)

def bar_chart(rows):
    """rows: (label, pct, value_text, fillcls)"""
    out = []
    for r in rows:
        label, pct, val = r[0], r[1], r[2]
        fc = r[3] if len(r) > 3 else ''
        out.append('<div class="bar-row"><span class="bar-label">%s</span><span class="bar-track"><span class="bar-fill %s" style="width:%s%%"></span></span>'
                   '<span class="bar-value">%s</span></div>' % (label, fc, pct, val))
    return '<div class="bar-chart">%s</div>' % ''.join(out)

def donut(pct, label, sub='', color='var(--c-success)', cls=''):
    s = '<small>%s</small>' % sub if sub else ''
    return ('<div class="donut %s" style="--p:%s;--c:%s" role="img" aria-label="%s %s"><div class="donut-label">%s%s</div></div>'
            % (cls, pct, color, esc(label), esc(sub), label, s))

def col_chart(items):
    """items: (label, value_text, height_pct)"""
    return '<div class="col-chart">%s</div>' % ''.join(
        '<div class="col"><b>%s</b><i style="height:%s%%"></i><span>%s</span></div>' % (v, h, l) for l, v, h in items)

def kv_list(pairs):
    return '<div class="kv-list">%s</div>' % ''.join('<div class="kv-row"><span>%s</span><span>%s</span></div>' % (k, v) for k, v in pairs)

def kv(pairs):
    return '<dl class="kv">%s</dl>' % ''.join('<dt>%s</dt><dd>%s</dd>' % (k, v) for k, v in pairs)

def ph(caption='', icon='image', ratio=None):
    c = '<span class="ph-cap">%s</span>' % caption if caption else ''
    st = (' style="aspect-ratio:%s"' % ratio) if ratio else ''
    return '<div class="ph"%s>%s%s</div>' % (st, ic(icon), c)

def stepper(n, total, label=''):
    steps = ''.join('<span class="step %s"></span>' % ('done' if i < n - 1 else 'current' if i == n - 1 else '') for i in range(total))
    return '<div class="stepper" role="img" aria-label="Step %d of %d">%s</div><div class="step-label"><b>Step %d of %d</b><span>%s</span></div>' % (n, total, steps, n, total, label)

def ladder(rungs):
    """rungs: [(label, state)] state in done/skip/current/breach/''"""
    return '<div class="ladder">%s</div>' % ''.join('<div class="rung %s"><b>%s</b></div>' % (s, l) for l, s in rungs)

def protected(text='Reporter identity protected — visible only to the Integrity Unit'):
    return '<div class="protected">%s<div>%s</div></div>' % (ic('lock'), text)

def faq(items):
    return '<div class="faq">%s</div>' % ''.join(
        '<details%s><summary>%s</summary><div class="faq-a">%s</div></details>' % (' open' if i == 0 else '', q, a) for i, (q, a) in enumerate(items))

def section_title(title, link=None, href='#'):
    a = '<a href="%s">%s</a>' % (href, link) if link else ''
    return '<div class="section-title"><h2>%s</h2>%s</div>' % (title, a)

def empty(icon, text, btn=''):
    return '<div class="empty">%s<p>%s</p>%s</div>' % (ic(icon), text, btn)

def spark(points, color='#2F6BA8', w=200, h=44):
    mx, mn = max(points), min(points)
    rng = (mx - mn) or 1
    pts = ' '.join('%.1f,%.1f' % (i * (w - 4) / (len(points) - 1) + 2, h - 4 - (p - mn) * (h - 8) / rng) for i, p in enumerate(points))
    return ('<svg class="spark" viewBox="0 0 %d %d" preserveAspectRatio="none" role="img" aria-label="Trend"><polyline points="%s" fill="none" stroke="%s" '
            'stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>' % (w, h, pts, color))

def pagination(info='Showing 1–10 of 38', pages=(1, 2, 3, 4)):
    ps = ''.join('<%s%s>%s</%s>' % ('span class="current"' if p == 1 else 'a href="#act-page"', '', p, 'span' if p == 1 else 'a') for p in pages)
    return '<div class="pagination"><span class="info">%s</span>%s</div>' % (info, ps)

# ---------------------------------------------------------------- shared demo data (BUILD_SPEC §6)
CASES = {
 'C-1042': dict(person='Siti Aminah', cat='Received less (300 of 500)', prio=1, scheme='HHA Nov', level=3, owner='Kumar Raj', status='esc', pct=78, due='21 Nov 17:00'),
 'C-1051': dict(person='Rahman Ali', cat='Not received (500.00) — account closed', prio=2, scheme='HHA Nov', level=1, owner='Aisyah Rahman', status='progress', pct=85, due='Today 17:00'),
 'C-1049': dict(person='Tan Ah Kow', cat='Received less (350 of 500)', prio=2, scheme='HHA Nov', level=1, owner='Aisyah Rahman', status='progress', pct=55, due='21 Nov'),
 'C-1047': dict(person='Kavitha Subramaniam', cat='Payment failed (name mismatch)', prio=3, scheme='ELD Nov', level=1, owner='Aisyah Rahman', status='waiting', pct=40, due='Paused'),
 'C-1044': dict(person='Lim Siew Ling', cat='Payment delayed', prio=3, scheme='EDU', level=1, owner='Aisyah Rahman', status='progress', pct=90, due='Today 16:00'),
 'C-1040': dict(person='Ahmad Zaki', cat='Wrong details (address)', prio=4, scheme='HHA', level=1, owner='Aisyah Rahman', status='ack', pct=20, due='25 Nov'),
 'C-1053': dict(person='Mohd Faiz', cat='Not received', prio=2, scheme='HHA Nov', level=1, owner='Aisyah Rahman', status='new', pct=0, due='Ack due today 18:00'),
 'C-1038': dict(person='Protected identity', cat='Money demanded by agent', prio=1, scheme='HHA', level=3, owner='Kumar Raj + Integrity', status='investigating', pct=50, due='21 Nov'),
 'C-1033': dict(person='Ong Bee Hoon', cat='Received less', prio=2, scheme='HHA', level=2, owner='Lee Mei Ling', status='esc', pct=60, due='21 Nov'),
 'C-1029': dict(person='Ravi Kumar', cat='Wrongly removed from list', prio=2, scheme='DIS', level=5, owner='Nora Aziz', status='esc', pct=40, due='21 Nov'),
 'C-1021': dict(person='Community group (14 cases)', cat='Cluster: received less, Branch A', prio=1, scheme='HHA', level=6, owner='Minister', status='esc', pct=30, due='Daily review'),
 'C-1018': dict(person='Halim Rosli', cat='Project not done (house repair)', prio=3, scheme='HSG', level=3, owner='Kumar Raj', status='esc', pct=65, due='22 Nov'),
}

def case_link(cid, base='../officer/case-detail.html'):
    return '<a class="row-link" href="%s">%s</a>' % (base, cid)

def case_row(cid, base='../officer/case-detail.html', owner=True):
    c = CASES[cid]
    st = badge(c['status'], level=c['level'] if c['status'] == 'esc' else None)
    person = ('<span class="cell-person">%s<span>%s</span></span>' % (ic('lock', 'ic-sm'), c['person'])) if 'Protected' in c['person'] else c['person']
    row = [case_link(cid, base), person, c['cat'], prio(c['prio']), lvl(c['level'], False), st, timer_mini(c['pct']) + '<small>%s</small>' % c['due']]
    if owner:
        row.append(c['owner'])
    return row

CASE_HEADERS = ['Case', 'Person', 'Category', 'Priority', 'Level', 'Status', 'Timer · due']

def case_mini(ids, base='../officer/case-detail.html'):
    """Narrow case list for half-width cards: 5 columns that always fit (person + issue stacked, timer + due stacked)."""
    rows = []
    for cid in ids:
        c = CASES[cid]
        st = badge(c['status'], level=c['level'] if c['status'] == 'esc' else None)
        person = ('<span class="cell-person">%s<span>%s</span></span>' % (ic('lock', 'ic-sm'), c['person'])) if 'Protected' in c['person'] else c['person']
        rows.append([case_link(cid, base), '<b>%s</b><small>%s</small>' % (person, c['cat']), prio(c['prio']), st,
                     timer_mini(c['pct']) + '<small>%s</small>' % c['due']])
    return table(['Case', 'Person and issue', 'Priority', 'Status', 'Time used'], rows, wrap=(1,))

def case_table(ids, base='../officer/case-detail.html', owner=True, extra_head=None, extra_cells=None, rowcls=None):
    heads = CASE_HEADERS + (['Owner'] if owner else [])
    rows = [case_row(c, base, owner) for c in ids]
    if extra_head:
        heads = heads + extra_head
        rows = [r + extra_cells[i] for i, r in enumerate(rows)]
    return table(heads, rows, wrap=(2,), rowcls=rowcls)

# ---------------------------------------------------------------- map + shared sanctions
def _scale(v, kind):
    if kind == 'conf':
        return '#2E7D5B' if v >= 90 else '#79B896' if v >= 80 else '#E9A55A' if v >= 70 else '#D85A5A'
    if kind == 'held':  # days held at a branch (limit 3)
        return '#2E7D5B' if v <= 2 else '#79B896' if v <= 3 else '#E9A55A' if v <= 6 else '#D85A5A'
    if kind == 'cmp':   # complaints: fewer is better
        return '#2E7D5B' if v <= 8 else '#79B896' if v <= 15 else '#E9A55A' if v <= 25 else '#D85A5A'
    return '#9DB3CE'

BRANCH_POLY = {
    'A': ('30,40 190,26 212,120 122,150 40,132', (112, 88)),
    'B': ('190,26 372,52 362,130 212,120', (284, 82)),
    'C': ('40,132 122,150 212,120 232,232 62,226', (130, 188)),
    'D': ('212,120 362,130 352,226 232,232', (292, 184)),
}

def branch_map(kind='conf', *, vals=None, href='area-map.html', pins=None, big=False, targets=None):
    """Inline SVG map of Branch A-D coloured by value. vals: dict A..D -> number."""
    vals = vals or {'A': 62, 'B': 88, 'C': 81, 'D': 93}
    suffix = '%' if kind == 'conf' else ' d' if kind == 'held' else ''
    out = ['<svg viewBox="0 0 400 260" role="img" aria-label="Map of Branch A to D" xmlns="http://www.w3.org/2000/svg">',
           '<rect width="400" height="260" fill="none"/>']
    for b, (pts, (cx, cy)) in BRANCH_POLY.items():
        tgt = (targets or {}).get(b, href)
        out.append('<a href="%s" aria-label="Branch %s"><polygon points="%s" fill="%s" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>' % (tgt, b, pts, _scale(vals[b], kind) if kind != 'proj' else '#C9D6E6'))
        out.append('<text x="%d" y="%d" text-anchor="middle" font-family="Poppins,system-ui,sans-serif" font-size="13" font-weight="600" fill="%s">Branch %s</text>' % (cx, cy - 4, '#fff' if kind != 'proj' and vals[b] and _scale(vals[b], kind) in ('#2E7D5B', '#D85A5A') else '#1E2329', b))
        if kind != 'proj':
            out.append('<text x="%d" y="%d" text-anchor="middle" font-family="Poppins,system-ui,sans-serif" font-size="17" font-weight="700" fill="%s">%s%s</text></a>' % (cx, cy + 16, '#fff' if _scale(vals[b], kind) in ('#2E7D5B', '#D85A5A') else '#1E2329', vals[b], suffix))
        else:
            out.append('</a>')
    for (x, y, label, h) in (pins or []):
        out.append('<a href="%s" aria-label="%s"><circle cx="%d" cy="%d" r="9" fill="#B83A3A" stroke="#fff" stroke-width="3"/><circle cx="%d" cy="%d" r="3" fill="#fff"/></a>' % (h, label, x, y, x, y))
    out.append('</svg>')
    return '<div class="map">%s</div>' % ''.join(out)

def map_legend(kind='conf'):
    if kind == 'conf':
        items = [('#D85A5A', 'Below 70%'), ('#E9A55A', '70–79%'), ('#79B896', '80–89%'), ('#2E7D5B', '90% and above')]
    elif kind == 'cmp':
        items = [('#2E7D5B', '8 or fewer'), ('#79B896', '9–15'), ('#E9A55A', '16–25'), ('#D85A5A', 'More than 25')]
    elif kind == 'held':
        items = [('#2E7D5B', '1–2 days'), ('#79B896', '3 days (limit)'), ('#E9A55A', '4–6 days'), ('#D85A5A', 'More than 6 days')]
    else:
        items = [('#B83A3A', 'Project pin')]
    return '<div class="legend mt-3">%s</div>' % ''.join('<span><i style="background:%s"></i>%s</span>' % (c, t) for c, t in items)

SANCTIONS = [
    ('S-2026-0441', 'Household Aid · Nov 2026', 'District East', '8,400,000.00', '16,800', 'Distributed', 'b-ok'),
    ('S-2026-0442', 'Elderly Allowance · Nov 2026', 'District West', '3,150,000.00', '10,500', 'Distributed', 'b-ok'),
    ('S-2026-0440', 'Disability Allowance · Nov 2026', 'Region North', '2,100,000.00', '6,000', 'Distributed', 'b-ok'),
    ('S-2026-0443', 'Education Aid · Term 4', 'Region Central', '2,400,000.00', '16,000', 'Released', 'b-progress'),
    ('S-2026-0452', 'Emergency Relief · flood', 'Region South', '12,000,000.00', '12,000', 'Pending approval', 'b-warn'),
    ('S-2026-0453', 'Housing Repair Grant · Stage 2', 'Region North', '6,500,000.00', '2,167', 'Pending approval', 'b-warn'),
]

# extra demo cases (spec §13 mentions further IDs; other names are masked)
CASES.update({
 'C-1056': dict(person='Zainab Idris', cat='Not received', prio=2, scheme='HHA Nov', level=2, owner='Lee Mei Ling', status='esc', pct=35, due='21 Nov'),
 'C-1058': dict(person='Muthu Raman', cat='Received less (400 of 500)', prio=2, scheme='HHA Nov', level=2, owner='Lee Mei Ling', status='esc', pct=20, due='22 Nov'),
 'C-1046': dict(person='Salmah Daud', cat='Payment delayed', prio=3, scheme='HHA Nov', level=1, owner='Priya Nair', status='progress', pct=80, due='Today'),
 'C-1048': dict(person='Chong Mei Yin', cat='Not received', prio=2, scheme='HHA Nov', level=1, owner='Priya Nair', status='progress', pct=78, due='Today'),
 'C-1050': dict(person='Yusof Karim', cat='Payment failed', prio=3, scheme='EDU', level=1, owner='Priya Nair', status='progress', pct=76, due='21 Nov'),
 'C-1052': dict(person='Devi Pillai', cat='Wrong details (name)', prio=4, scheme='HHA', level=1, owner='Daniel Tan', status='ack', pct=30, due='26 Nov'),
 'C-1027': dict(person='N*** B***', cat='Received less', prio=2, scheme='HHA Nov', level=3, owner='Kumar Raj', status='esc', pct=45, due='21 Nov'),
 'C-1031': dict(person='H*** L***', cat='Payment failed', prio=3, scheme='ELD', level=3, owner='Kumar Raj', status='esc', pct=30, due='22 Nov'),
 'C-1034': dict(person='R*** M***', cat='Wrongly removed from list', prio=2, scheme='DIS', level=3, owner='Kumar Raj', status='esc', pct=55, due='21 Nov'),
 'C-1037': dict(person='S*** T***', cat='Not received', prio=2, scheme='HHA Nov', level=3, owner='Kumar Raj', status='esc', pct=60, due='21 Nov'),
 'C-1039': dict(person='A*** W***', cat='Project not done', prio=3, scheme='HSG', level=3, owner='Kumar Raj', status='esc', pct=35, due='23 Nov'),
 'C-1011': dict(person='P*** K***', cat='Not received (District West)', prio=2, scheme='HHA Nov', level=4, owner='Dr Farid Hassan', status='esc', pct=40, due='21 Nov'),
 'C-1013': dict(person='D*** S***', cat='Received less (District Hill)', prio=2, scheme='HHA Nov', level=4, owner='Dr Farid Hassan', status='esc', pct=65, due='21 Nov'),
 'C-1016': dict(person='M*** Z***', cat='Payment delayed (District East)', prio=3, scheme='EDU', level=4, owner='Dr Farid Hassan', status='esc', pct=30, due='22 Nov'),
 'C-1019': dict(person='G*** T***', cat='Wrongly removed from list', prio=2, scheme='DIS', level=4, owner='Dr Farid Hassan', status='esc', pct=80, due='21 Nov'),
 'C-1024': dict(person='J*** L***', cat='Project not done (District Hill)', prio=3, scheme='HSG', level=4, owner='Dr Farid Hassan', status='esc', pct=20, due='24 Nov'),
})


# ---------------------------------------------------------------- form-page helpers (desktop forms fill the width)
def fsec(title, icon, inner):
    """Form section: heading + fields flowing across 2-3 columns."""
    return '<div class="form-section"><div class="form-section-title">%s%s</div><div class="form-grid">%s</div></div>' % (ic(icon), title, inner)

def wide(inner):
    return '<div class="span-all">%s</div>' % inner

def facts(items):
    """Strip of key facts [(label, value)] — fills the width, no empty space."""
    return '<div class="facts">%s</div>' % ''.join('<div><span>%s</span><b>%s</b></div>' % (l, v) for l, v in items)

def docrow(label, hint='', *, done=None, req=False, icon='file'):
    """Document requirement row with upload / uploaded state."""
    r = ' <span class="req">*</span>' if req else ''
    if done:
        act = '<span class="badge b-ok">%s Uploaded</span>' % ic('check')
        sub = '<small>%s</small>' % done
    else:
        act = '<a class="btn btn-sm btn-secondary" href="#act-upload">%s Upload</a>' % ic('upload')
        sub = ('<small>%s</small>' % hint) if hint else ''
    return '<div class="doc-row"><span class="li-ic">%s</span><div class="doc-main"><b>%s%s</b>%s</div>%s</div>' % (ic(icon), label, r, sub, act)

def docgrid(rows):
    return '<div class="doc-grid">%s</div>' % ''.join(rows)

def pick(label, id, hint='PDF, JPG or PNG · up to 10 MB', icon='upload', accept=''):
    """Real file chooser (works without JavaScript)."""
    return ('<div class="field"><label for="%s">%s</label><label class="upload" for="%s">%s<b>Choose a file</b><span class="hint">%s</span></label>'
            '<input class="file-input" type="file" id="%s" name="%s"%s></div>' % (id, label, id, ic(icon), hint, id, id, (' accept="%s"' % accept) if accept else ''))

def tiles2(a, b):
    return '<div class="grid-2 mb-4">%s%s</div>' % (a, b)

def side_by_side(*cards, top=False):
    return '<div class="grid-%d%s">%s</div>' % (len(cards), ' top' if top else '', ''.join(cards))


def fform(action, sections, actions):
    """Full-width form card with a footer action bar."""
    html = '<section class="card form-card"><div class="card-body">%s</div><div class="form-actions-bar">%s</div></section>' % (sections, actions)
    return form(action, html) if action else html
