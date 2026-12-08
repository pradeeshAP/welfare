from kit import *

ROLES_LAUNCH = [
 ('Citizens & public', 'People who receive or ask about benefits.', [
   ('Public visitor', 'No login', 'Browse schemes, check eligibility, see open data, report a concern anonymously.', 'public/language.html', 'globe', 'teal', 'Mobile', None),
   ('Beneficiary', 'Siti Aminah', 'See benefits, follow the money trail, confirm payments, file and track complaints.', 'citizen/home.html', 'user', '', 'Mobile', ('Start from registration', 'citizen/register.html')),
   ('Community agent', 'Mary Joseph', 'Helps people without phones: finds them, takes consent, files complaints for them.', 'agent/home.html', 'handshake', 'teal', 'Mobile', None)]),
 ('Field and front line', 'Level 1: the first people who own a complaint.', [
   ('Field officer', 'Zul Ismail · L1', 'Home visits, geo-tagged photos and inspections that work offline.', 'field/tasks.html', 'map-pin', 'green', 'Mobile', None),
   ('Case officer', 'Aisyah Rahman · L1', 'First owner of every complaint. Investigates and solves with proof, against a deadline.', 'officer/home.html', 'flag', '', 'Desktop', None),
   ('Call-centre agent', 'Ahmad Faizal', 'Takes phone complaints, makes check-in calls and satisfaction calls.', 'callcentre/desk.html', 'phone', 'orange', 'Desktop', None)]),
 ('Management levels', 'When a deadline is missed, the case moves up to the next level.', [
   ('Local office head', 'Lee Mei Ling · L2', 'Leads the branch team, takes first escalations, approves, watches funds.', 'supervisor/home.html', 'building', '', 'Desktop', None),
   ('District officer', 'Kumar Raj · L3', 'Second escalation. Incidents, red flags, inspections, fund pipeline.', 'district/overview.html', 'map', '', 'Desktop', None),
   ('Regional director', 'Dr Farid Hassan · L4', 'Third escalation. Compares districts and clears late cases.', 'regional/overview.html', 'globe', '', 'Desktop', None),
   ('HQ programme director', 'Nora Aziz · L5', 'Creates sanctions, sees the whole programme, tracks recovery.', 'hq/dashboard.html', 'chart', '', 'Desktop', None),
   ('Top leadership', 'The Minister · L6', 'Five headline numbers, critical alerts, approvals and one-tap direction.', 'leader/today.html', 'chevrons-up', 'purple', 'Mobile', None)]),
 ('Units and administration', 'Teams that work across all levels.', [
   ('Finance officer', 'Wong Kar Seng', 'Releases money, builds payment batches, fixes bank returns.', 'finance/incoming.html', 'banknote', 'green', 'Desktop', None),
   ('Integrity investigator', 'Rahim Yusof', 'Investigates bribery and fraud. The only role that sees protected identity.', 'integrity/inbox.html', 'shield', 'red', 'Desktop', None),
   ('Auditor', 'Grace Lim', 'Read-only trails, samples and findings with an integrity check.', 'audit/plans.html', 'clipboard', 'teal', 'Desktop', None),
   ('System administrator', 'Kevin Ong', 'Users, hierarchy, timers, categories, templates and rules. No code needed.', 'admin/users.html', 'sliders', 'orange', 'Desktop', None)]),
]
STORIES = [
 ('Money reached me — but not all of it', 'Citizen · from the inbox to an escalated case', 'citizen/inbox.html'),
 ('The officer’s day', 'Case officer · acknowledge, propose a solution', 'officer/home.html'),
 ('Nobody can sit on a complaint', 'Office → District → Region → HQ → Minister', 'supervisor/escalated.html'),
 ('Follow the money', 'Sanction → pipeline → red flag → money trail', 'hq/sanction-detail.html'),
 ('From red flag to recovery', 'Flag → investigation → outcome → recovery', 'district/flags.html'),
]
LCSS = ['tokens', 'base', 'components', 'icons', 'launcher']


def launcher(view):
    cards = ''
    for title, sub, items in ROLES_LAUNCH:
        cards += f'<section class="l-section"><h2>{title}</h2><p>{sub}</p><div class="roles">'
        for name, who, desc, href, icn, tone, dev, extra in items:
            ex = f'<a class="btn btn-ghost btn-sm" href="{extra[1]}">{extra[0]}</a>' if extra else ''
            dev_ic = ic('smartphone' if dev == 'Mobile' else 'grid', 'ic-sm')
            cards += (f'<article class="role t-{tone}"><div class="r-top"><span class="r-ic">{ic(icn)}</span><span class="dev" title="Designed for this device">{dev_ic} Made for {dev.lower()}</span></div>'
                      f'<div><h3>{name}</h3></div><div class="r-sub">{who}</div><p>{desc}</p><div class="r-foot"><a class="btn btn-primary btn-sm" href="{href}">Open view {ic("arrow-right")}</a>{ex}</div></article>')
        cards += '</div></section>'
    stories = ''.join(f'<a class="story" href="{h}"><span class="n">{i}</span><b>{t}</b><span>{s_}</span></a>' for i, (t, s_, h) in enumerate(STORIES, 1))
    lad = ''.join(f'<div class="st"><i>L{n}</i><b>{t}</b><small>{d}</small></div>' for n, t, d in [(1, 'Case officer', '3 days'), (2, 'Office head', '2 days'), (3, 'District officer', '2 days'), (4, 'Regional director', '1 day'), (5, 'HQ director', '1 day'), (6, 'Top leadership', 'daily review')])
    vname = 'Mobile view' if view == 'mobile' else 'Desktop view'
    vdesc = 'every screen is shown inside a phone.' if view == 'mobile' else 'every screen is shown full size, like software on a computer.'
    vic = ic('smartphone' if view == 'mobile' else 'grid', 'ic-sm')
    body = f'''<header class="l-hero"><div class="wrap">
<div class="l-top"><div class="l-brand"><span class="logo-mark" style="width:36px;height:36px"></span>WelfareTrack</div>{switch_ctl(view, 'index.html', 'view-switch-lg')}</div>
<h1>Interactive demo</h1>
<p class="lead">Every sanctioned amount reaches every person in full — and every complaint keeps rising, level by level, until it is solved. Choose a role to see its view.</p>
<div class="l-chips"><span class="l-chip">{vic} {vname}: {vdesc}</span><span class="l-chip">{ic('calendar', 'ic-sm')} Demo date: Thu 20 Nov 2026</span><span class="l-chip">{ic('users', 'ic-sm')} 15 roles</span></div>
<p class="l-hint">You can change between mobile and desktop on any screen with the switch at the top.</p>
</div></header>
<main class="wrap l-main">
<section class="l-section" style="margin-top:0"><h2>Guided demo stories</h2><p>Five click paths to tell the whole story. Start here if you are showing this to someone.</p><div class="stories">{stories}</div></section>
{cards}
<section class="l-section"><h2>The escalation ladder</h2><p>If a deadline is missed, the case moves up automatically with a new, shorter deadline. Example for a P2 High complaint (working days).</p><div class="l-ladder">{lad}</div></section>
<p class="l-foot">All data is example data. <a href="shared/about-demo.html">About this demo</a> · <a href="../index.html">Choose view again</a></p>
</main>'''
    return doc(view + '/index.html', 'Interactive demo · ' + vname, LCSS, body)


def chooser():
    def card(v, icn, title, text, bullets):
        li = ''.join(f'<li>{ic("check-circle", "ic-sm")} {b}</li>' for b in bullets)
        return (f'<a class="view-card" href="{v}/index.html"><span class="vc-ic">{ic(icn, "ic-lg")}</span><h2>{title}</h2><p>{text}</p><ul>{li}</ul>'
                f'<span class="btn btn-primary btn-lg">Open {title.lower()} {ic("arrow-right")}</span></a>')
    body = f'''<header class="l-hero"><div class="wrap"><div class="l-top"><div class="l-brand"><span class="logo-mark" style="width:36px;height:36px"></span>WelfareTrack</div></div>
<h1>Interactive demo</h1><p class="lead">Choose how you want to see the screens. You can switch at any time from the top of every page.</p></div></header>
<main class="wrap l-main"><div class="view-cards">
{card('mobile', 'smartphone', 'Mobile view', 'See every screen inside a phone, as people will use the app on their handset.', ['Phone frame with status bar and bottom menu', 'Staff screens fit a phone: stacked cards, scrolling tables, a More menu', 'Fills the whole screen on a real phone'])}
{card('desktop', 'grid', 'Desktop view', 'See every screen full size, like a website or software on a computer.', ['Side menu, top bar and wide layouts', 'Citizen and public screens shown as a web portal', 'Adjusts to tablets and small windows'])}
</div><p class="l-foot">All data is example data · Demo date: Thu 20 Nov 2026</p></main>'''
    return doc('index.html', 'Interactive demo', LCSS, body)


PAGES['index.html'] = chooser()
PAGES['mobile/index.html'] = launcher('mobile')
PAGES['desktop/index.html'] = launcher('desktop')
