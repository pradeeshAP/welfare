from kit import *

SH = 'shared'

# ================================================================ Notifications
def note(icon, tone, title, meta, when, unread=False, href='digest.html'):
    return list_item(icon, title, meta, href=href, tone=tone, unread=unread, end=f'<span>{when}</span>')
N_ESC = [note('chevrons-up', 'warning', 'C-1042 escalated to District officer', 'Money demanded rule (E7) · L3 Kumar Raj + Integrity', '19 Nov', True, '../officer/case-detail.html'), note('chevrons-up', 'warning', 'C-1033 escalated to Office head', 'Breached by Priya Nair', '18 Nov', False, '../supervisor/escalated.html')]
N_APP = [note('check-circle', 'accent', 'Extension request on C-1044 needs a decision', 'Requested by Aisyah Rahman', '20 Nov', True, '../supervisor/approvals.html'), note('check-circle', 'accent', 'Bank change for Ong Bee Hoon', 'Approval needed', '19 Nov', False, '../supervisor/approvals.html')]
N_FLAG = [note('zap', 'danger', 'F-301 Money held too long', 'Branch A · 9 days (limit 3)', '17 Nov', True, '../district/flags.html'), note('zap', 'warning', 'F-302 Low confirmation', 'Branch A · 62%', '17 Nov', False, '../district/flags.html'), note('zap', 'danger', 'F-303 Withdrawals at one agent', 'AG-77 · 41,200.00', '19 Nov', True, '../integrity/inbox.html')]
N_SYS = [note('alert', 'warning', 'SMS gateway is degraded', 'Messages use push as a fallback', '20 Nov', False, '../admin/health.html'), note('mail', '', 'Daily digest for 19 Nov is ready', '', '19 Nov', False)]
def nl(items):
    return '<div class="list" style="box-shadow:none">' + ''.join(items) + '</div>'
desktop('shared/notifications.html', SH, 'SH1', 'Notifications', f'''
{alert('success', '<b>All marked as read.</b>', id='read')}
<div class="card"><div class="card-body">{tabs('nf', [('All', 9, nl(N_ESC + N_APP + N_FLAG + N_SYS)), ('Escalations', 2, nl(N_ESC)), ('Approvals', 2, nl(N_APP)), ('Flags', 3, nl(N_FLAG)), ('System', None, nl(N_SYS))])}</div></div>
''', title='Notifications', subtitle='Everything that needs your attention', actions=f'<a class="btn btn-secondary" href="notifications.html#read">{ic("check")} Mark all as read</a>', crumbs=[('Account', None), ('Notifications', None)], active='notifications.html')

# ================================================================ Settings
rows = ['New case', 'Reminder at 50%', 'At risk at 75%', 'Escalated to me', 'Direction received', 'Approval needed', 'Red flag', 'Daily digest']
defaults = [(1, 1, 0, 0), (1, 1, 0, 0), (1, 1, 1, 0), (1, 1, 1, 1), (1, 1, 0, 0), (1, 1, 1, 0), (1, 0, 1, 0), (0, 0, 1, 0)]
matrix = table(['Event', 'In-app', 'Push', 'Email', 'SMS'], [[r] + [f'<label class="checkbox" style="padding:0"><input type="checkbox" aria-label="{r} by {c}"{" checked" if v else ""}><span class="visually-hidden">{c}</span></label>' for v, c in zip(d, ['In-app', 'Push', 'Email', 'SMS'])] for r, d in zip(rows, defaults)], cls='table-compact')
desktop('shared/settings.html', SH, 'SH2', 'Settings', f'''
{alert('success', '<b>Settings saved.</b>', id='saved')}
{form('settings.html#saved', f"""
{side_by_side(
  card('Profile', f'<div class="form-grid">{inp("Display name", "dn", value="Aisyah Rahman")}{inp("Job title", "jt", value="Case officer, Branch A")}{inp("Work email", "we", type="email", value="a.rahman@example.org")}{inp("Mobile phone", "mp", type="tel", value="012-***-7788")}{sel("Language", "lg", ["English", "Language 2", "Language 3", "Language 4"])}{sel("Time zone", "tz", ["Local time (UTC+8)", "UTC"])}</div><div class="form-grid"><div class="field"><span class="label">Theme</span>{chips("th", ["Light", "Dark"], 0)}</div><div class="field"><span class="label">Density</span>{chips("de", ["Comfortable", "Compact"], 0)}</div></div>', icon='user'),
  card('Out of office / leave', f'<div class="form-grid">{inp("From", "lf", type="date", value="2026-12-24")}{inp("To", "lt", type="date", value="2026-12-31")}{sel("Reason", "lr", ["Annual leave", "Training", "Sick leave", "Other"])}{sel("Deputy", "dp", ["Daniel Tan", "Hafiz Omar", "Priya Nair"])}</div>{txt("Auto-reply message", "ar", value="I am away until 31 Dec. Your case is handled by Daniel Tan.", rows=2)}{checkbox("Send urgent (P1) alerts to my deputy’s phone", "lu", True)}{checkbox("Hand over my red flags and approvals too", "lh", True)}<div class="callout">{ic("info")}<div>Cases will route to <b>Daniel Tan</b> while you are away. Your open cases stay yours when you return.</div></div>', icon='calendar'))}
{side_by_side(
  card('Notifications', matrix, icon='bell', flush=True),
  card('Security and digest', f'<div class="stack"><div class="row-between"><span class="small">Two-step login</span>{bd("b-ok", "On", "shield-check")}</div><div class="row-between"><span class="small">Registered devices</span><b class="small">2</b></div><div class="row-between"><span class="small">Last password change</span><b class="small">02 Oct 2026</b></div><a class="btn btn-secondary btn-block" href="change-password.html">{ic("key")} Change password</a></div><hr>{inp("Digest time", "dg", type="time", value="07:30")}<p class="hint">A short summary is sent at this time every working day.</p>', icon='lock'))}
<div class="form-actions" style="margin-top:0"><button class="btn btn-primary btn-lg" type="submit">Save</button><a class="btn btn-ghost btn-lg" href="../officer/home.html">Cancel</a></div>""")}
''', title='Settings', subtitle='Your profile, notifications, leave and security', crumbs=[('Account', None), ('Settings', None)], active='settings.html')

# ================================================================ Profile
desktop('shared/profile.html', SH, 'SH3', 'Profile', f'''
<div class="card"><div class="card-body row">{avatar('AR', 1, 'avatar-xl')}<div class="spacer"><h2>Aisyah Rahman</h2><p class="muted small">Case officer · Branch A · District East</p><div class="row-wrap mt-2">{bd('b-ok', 'Active', 'check')}{bd('b-ok', 'Two-step login on', 'shield-check')}{bd('b-progress', 'Employee WF-10231', 'id-card')}</div></div><a class="btn btn-secondary" href="settings.html">{ic('edit')} Edit settings</a></div></div>
<div class="kpi-row">{kpi('64', 'Cases handled', icon='flag')}{kpi('91%', 'On time', tone='success', icon='clock')}{kpi('1', 'Breaches', tone='warning', icon='alert')}{kpi('4.4', 'Rating', tone='success', icon='star')}</div>
{side_by_side(
  card('Details', kv([('Role', 'Case officer (R06)'), ('Unit', 'Branch A'), ('Level', 'L1'), ('Reports to', 'Lee Mei Ling · L2'), ('Deputy', 'Daniel Tan'), ('Phone', '<span class="mask">012-***-7788</span>'), ('Email', 'a.rahman@example.org'), ('Joined', '03 Feb 2023'), ('Training', 'Privacy and consent · completed')])),
  card('What I can do', '<div class="stack" style="gap:var(--s2)">' + ''.join(f'<div class="row">{ic("check-circle")}<span class="small">{x}</span></div>' for x in ['File and work complaints in my own cases', 'Acknowledge, request information, refer, propose a solution with proof', 'Request a field visit and see Branch A beneficiaries', 'See red flags on my branch', 'Request rejection (needs approval)']) + '</div><hr><div class="stack" style="gap:var(--s2)">' + ''.join(f'<div class="row">{ic("x-circle")}<span class="small muted">{x}</span></div>' for x in ['See protected identities', 'See other branches', 'Create sanctions or releases']) + '</div>', icon='shield-check'),
  card('Active sessions', '<div class="list" style="box-shadow:none;border:0">' + list_item('server', 'This browser · Branch A office', 'Now · signed in 08:12', tone='success', end='<span class="badge b-ok">Current</span>') + list_item('smartphone', 'Phone · Android', 'Yesterday 17:40', end='<a class="btn btn-sm btn-ghost" href="#act-sign-out-device">Sign out</a>') + list_item('server', 'Tablet · Community Centre 3', '12 Nov 09:20', end='<a class="btn btn-sm btn-ghost" href="#act-sign-out-device">Sign out</a>') + '</div>', flush=True))}
''', title='Profile', subtitle='Who you are in the system', crumbs=[('Account', None), ('Profile', None)], active='profile.html')

# ================================================================ About demo
def box(t, sub='', cls=''):
    return f'<div class="chain" style="min-width:0"><div class="link {cls}" style="flex-direction:column;align-items:flex-start;gap:2px"><b>{t}</b><span class="xs muted">{sub}</span></div></div>'
flow = f'''<div class="grid-3" style="align-items:stretch">
<div class="stack">{box('Beneficiary registry')}{box('Finance / treasury')}{box('Banks')}{box('Identity check')}{box('Other records', 'deaths, payroll, income')}{box('Citizen channels', 'app · SMS · phone · counter · agent')}</div>
<div class="stack" style="justify-content:center"><div class="card card-info"><div class="card-body center"><b>Integration layer</b><p class="xs muted">APIs · file feeds · queues</p></div></div><div class="center">{ic('arrow-down')}</div><div class="card" style="border:2px solid var(--c-primary)"><div class="card-body center"><b>Core platform</b><p class="xs muted">Schemes · sanction &amp; trail ledger · beneficiaries · payments · cases · escalation engine · red-flag rules · notifications · evidence</p></div></div></div>
<div class="stack">{box('Officer &amp; leadership apps')}{box('Citizen app &amp; messages')}{box('Audit &amp; integrity')}{box('Analytics (anonymised)', 'hourly aggregates')}<div class="center">{ic('arrow-down')}</div>{box('Public dashboards &amp; open data')}</div></div>'''
ladder6 = ladder([('L1', 'done'), ('L2', 'done'), ('L3', 'current'), ('L4', ''), ('L5', ''), ('L6', '')]) + '<div class="legend" style="justify-content:space-between"><span>Case officer</span><span>Office head</span><span>District</span><span>Region</span><span>HQ</span><span>Leadership</span></div>'
legend_badges = '<div class="row-wrap">' + ''.join(badge(k) for k in ['new', 'progress', 'waiting', 'esc', 'risk', 'overdue', 'proposed', 'closed', 'rejected']) + '</div>'
legend_timer = ''.join(f'<div class="mb-3">{timer(p, "", l)}</div>' for p, l in [(30, 'Running (0–49%)'), (60, 'Reminder (50–74%)'), (85, 'At risk (75–99%)'), (100, 'Escalated (100%)')])
desktop('shared/about-demo.html', SH, 'SH4', 'About this demo', f'''
<div class="hero-banner"><span class="eyebrow" style="color:rgba(255,255,255,.7)">{ic('info', 'ic-sm')} Interactive demo</span><h1 style="margin:6px 0 8px">WelfareTrack in your browser</h1><p style="max-width:62ch">A click-through demo of the welfare fund tracking and grievance escalation app. It has no server: every number is example data, and the date is fixed to <b>Thursday 20 November 2026</b>.</p><div class="row mt-4"><a class="btn btn-light" style="background:#fff;color:var(--c-primary)" href="../index.html">{ic('repeat')} Back to role switcher</a></div></div>
<div class="grid-2">{card('How to explore', '<ol class="stack small" style="gap:var(--s3)"><li><b>1 ·</b> Choose Mobile view or Desktop view, then pick a role. Use the switch at the top of any screen to change views.</li><li><b>2 ·</b> Click through. Buttons open the next screen. Pop-ups, tabs and menus all work.</li><li><b>3 ·</b> Follow a guided story to see money and complaints travel up and down the levels.</li><li><b>4 ·</b> Use <b>Switch role</b> at the top of any screen to jump to another person’s view without going back to the start.</li></ol>', icon='play')}
{card('The idea in one line', '<p>Every sanctioned amount reaches every person in full — and every complaint keeps rising, level by level, until it is solved.</p><hr>' + kv_list([('1 · Track every amount', 'Money trail from approval to the person'), ('2 · Easy complaints', 'App, phone, SMS, counter or agent'), ('3 · Guaranteed fast solution', 'Owner and deadline; auto-escalation to the top')]), icon='target')}</div>
{card('Data flow', flow, icon='route')}
{card('Escalation ladder', ladder6 + '<p class="small muted mt-3">When a deadline is missed the case moves up one level, with a new, shorter deadline, all the way to top leadership.</p>', icon='chevrons-up')}
<div class="grid-2">{card('Status badges', legend_badges + '<hr><div class="row-wrap">' + prio(1) + prio(2) + prio(3) + prio(4) + lvl(1) + lvl(3) + lvl(6) + '</div>', icon='flag')}{card('Timer colours', legend_timer, icon='clock')}</div>
''', title='About this demo', subtitle='What it is, how data flows, and how to read the colours', crumbs=[('Account', None), ('About this demo', None)], active='about-demo.html', header=False)
