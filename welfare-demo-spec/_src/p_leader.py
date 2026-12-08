from kit import *

NAV = 'leader'
CASES['C-1060'] = dict(person='Community group (housing)', cat='Housing grant stage 2 delays', prio=3, scheme='HSG', level=6, owner='Minister', status='esc', pct=40, due='Weekly review')

def menu_btn():
    return (f'<details class="dropdown"><summary class="icon-btn" aria-label="Menu" style="color:#fff">{ic("menu")}</summary><div class="dropdown-menu">'
            f'<a href="regions.html">{ic("map")} Regions compare</a><a href="digest.html">{ic("mail")} Daily digest</a><a href="trust.html">{ic("heart")} Trust index</a><hr>'
            f'<a href="../index.html">{ic("repeat")} Switch role</a></div></details>')

def lm(path, sid, name, body, active, title=None, back=None, sub=None, modals=''):
    mobile(path, sid, name, body, nav=NAV, active=active, theme='leader', title=title or name, back=back, sub=sub, right=menu_btn(), modals=modals)

# ================================================================ T1 Today
def issue(n, tone, title, line, meta, icon):
    return (f'<a class="card card-link" href="case.html"><div class="card-body"><div class="row-between"><span class="eyebrow">{ic(icon, "ic-sm")} Issue {n}</span>{bd("b-bad" if tone == "bad" else "b-warn", "Critical" if tone == "bad" else "Watch")}</div>'
            f'<p class="mt-2"><b>{title}</b></p><p class="small muted">{line}</p><div class="row-between mt-2"><span class="small" style="color:var(--c-leader)">{meta}</span>{ic("chevron-right", "chev")}</div></div></a>')
lm('leader/today.html', 'T1', 'Today', f'''
<div class="greeting"><div><p class="muted small">Thursday 20 November 2026</p><h2>Today</h2></div></div>
<div class="grid-2" style="gap:var(--s3)">{kpi('96%', 'Paid on time', tone='success', icon='clock', compact=True)}{kpi('91%', 'Confirmed full', tone='success', icon='check-circle', compact=True)}{kpi('4', 'Overdue at L5+', tone='danger', icon='alert', compact=True)}{kpi('3', 'Critical open', tone='danger', icon='zap', compact=True)}</div>
<section class="hero leader"><span class="eyebrow">{ic('coins', 'ic-sm')} Recovered this month</span><div class="hero-amount">1.2M</div><p>of misused funds returned to people</p><div class="row mt-2"><a class="btn btn-sm btn-ghost-light" href="#act-listen">{ic('volume')} Listen to summary</a></div></section>
{section_title('Top 3 issues')}
<div class="stack">
{issue(1, 'bad', 'Cash-out deductions, Branch A', 'INC-07 · 14 people received less · Integrity Unit investigating (day 2).', 'Open case', 'megaphone')}
{issue(2, 'warn', 'Region North late cases: 38', 'Regional director directed to clear them by Friday.', 'Open case', 'clock')}
{issue(3, 'warn', 'Housing grant stage 2 delays', 'Stage payments 3,000 / 3,000 / 2,000 are late in two districts.', 'Open case', 'wrench')}
</div>
<a class="btn btn-primary btn-lg btn-block" href="approvals.html">{ic('check-circle')} Approvals (2)</a>
''', 'today.html', title='WelfareTrack', sub='Top leadership')

# ================================================================ T2 Alerts
def alert_card(title, line, meta, icon, tone='danger'):
    return (f'<div class="card card-{tone}"><div class="card-body"><div class="row-between"><span class="eyebrow" style="color:var(--c-danger)">{ic(icon, "ic-sm")} Critical</span><span class="xs muted">{meta}</span></div>'
            f'<p class="mt-2"><b>{title}</b></p><p class="small muted">{line}</p></div><div class="card-footer"><a class="btn btn-sm btn-primary" href="case.html">Open</a><a class="btn btn-sm btn-secondary" href="case.html#modal-direct">Direct</a><a class="btn btn-sm btn-ghost" href="tel:+0000000000">{ic("phone")} Call</a></div></div>')
lm('leader/alerts.html', 'T2', 'Alerts', f'''
<div><h2 class="page-title">Critical alerts</h2><p class="page-sub">Bribery, fraud and emergency cases. You are told the moment they are filed.</p></div>
{alert_card('INC-07 · Cash-out deductions', 'Branch A · 14 people · Integrity Unit working on it (day 2).', '2 days ago', 'megaphone')}
{alert_card('C-1038 · Money demanded by an agent', 'Reporter identity protected · Integrity Unit and District officer.', 'Today', 'lock')}
{alert_card('Flood area — Emergency Relief delays', 'Region South · emergency timers are running in hours.', '3 h ago', 'cloud-rain')}
''', 'alerts.html', title='Alerts')

# ================================================================ T3 My level
lm('leader/my-level.html', 'T3', 'My level', f'''
<div><h2 class="page-title">Cases at my level</h2><p class="page-sub">These cases came all the way up. Every level below could not solve them in time.</p></div>
<a class="card card-link" href="case.html"><div class="card-body"><div class="row-between"><b>C-1021</b>{badge('esc', level=6)}</div><p class="mt-2">Cluster: received less, Branch A</p><div class="row-wrap mt-2">{prio(1)}{lvl(6)}{bd('b-bad', 'INC-07')}</div><p class="small muted mt-2">14 linked cases · Daily review</p></div></a>
<a class="card card-link" href="case.html"><div class="card-body"><div class="row-between"><b>C-1060</b>{badge('esc', level=6)}</div><p class="mt-2">Housing grant stage 2 delays</p><div class="row-wrap mt-2">{prio(3)}{lvl(6)}</div><p class="small muted mt-2">Weekly review</p></div></a>
''', 'my-level.html', title='My level')

# ================================================================ T4 Case
chain_t4 = [('x-circle', 'L1 · Priya Nair · Case officer', 'Deadline missed (3 days)', 'breach'), ('x-circle', 'L2 · Lee Mei Ling · Office head', 'Deadline missed (2 days)', 'breach'),
            ('x-circle', 'L3 · Kumar Raj · District officer', 'Deadline missed — cluster not yet solved (Integrity working)', 'breach'), ('bell', 'L4 · Dr Farid Hassan', 'Notified', ''), ('bell', 'L5 · Nora Aziz', 'Notified', ''), ('chevrons-up', 'L6 · The Minister', 'Owns it now · daily review', 'now')]
ch4 = '<div class="chain">' + ''.join(f'<div class="link {k}">{ic(i)}<span><b>{a}</b><br><span class="xs muted">{b}</span></span></div>' for i, a, b, k in chain_t4) + '</div>'
lm('leader/case.html', 'T4', 'Case', f'''
<div id="directed" class="alert success target-alert" role="status">{ic('check-circle')}<div><b>Direction sent to the Regional director.</b> They have until the deadline you set.</div></div>
<section class="card card-warning"><div class="card-body"><div class="row-between"><span class="case-id" style="font-size:var(--fs-xl)">C-1021</span>{badge('esc', level=6)}</div><p class="mt-2"><b>Cluster: received less — Branch A</b></p><p class="small muted">Incident INC-07 · 14 people · suspected Agent AG-77</p>
<div class="row-wrap mt-3">{prio(1)}{lvl(6)}{bd('b-progress', 'Integrity: day 2', 'search')}</div></div></section>
{card('Who missed what', ch4, icon='chevrons-up')}
{card('Where it stands', kv_list([('Agent AG-77', 'Suspended 20 Nov'), ('Suspected', '41,200.00'), ('Recovered', '12,000.00'), ('Re-credit plan', 'Due 24 Nov')]))}
<div class="stack">
  <a class="btn btn-primary btn-lg btn-block" href="#modal-direct">{ic('send')} Direct with deadline</a>
  <a class="btn btn-secondary btn-block" href="#modal-inv">{ic('shield')} Assign investigation</a>
  <a class="btn btn-secondary btn-block" href="tel:+0000000000">{ic('phone')} Call responsible officer</a>
  <span class="btn btn-secondary btn-block is-disabled">{ic('lock')} Close with proof</span><p class="hint center" style="margin-top:-6px">Available once proof of recovery is attached.</p>
</div>
''', 'my-level.html', title='Case C-1021', back='my-level.html', sub='INC-07 · Branch A',
 modals=modal('modal-direct', 'Direct with a deadline', form('case.html#directed', sel('Choose official', 'off', ['Dr Farid Hassan · Regional director (L4)', 'Nora Aziz · HQ director (L5)']) + txt('Instruction', 'ins', value='Confirm every affected person has their money back and report a recovery plan.', rows=3, req=True) + inp('Deadline', 'dl', type='date', value='2026-11-24') + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Send direction</button></div>'), 'The official is told at once. They stay accountable.')
 + modal('modal-inv', 'Assign an investigation', form('case.html#directed', sel('Assign to', 'iv', ['Rahim Yusof · Integrity Unit']) + txt('Scope', 'sc', value='Extend INV-58 to all cash-out points in Branch A.', rows=3) + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Assign</button></div>')))

# ================================================================ T5 Approvals
def appr_card(sid, title, amt, area, people):
    return (f'<div class="card"><div class="card-body"><div class="row-between"><b>{title}</b>{bd("b-warn", "Needs signature", "clock")}</div><div class="amount-xl mt-2" style="font-size:var(--fs-2xl)">{amt}</div>'
            f'<p class="small muted">{sid} · {area} · {people} people</p><p class="small mt-2">{ic("shield-check", "ic-sm")} Above the approval limit — your signature is required.</p></div>'
            f'<div class="card-footer"><a class="btn btn-sm btn-secondary" href="../hq/sanction-detail.html">Review</a><a class="btn btn-sm btn-success" href="#modal-sign">Approve &amp; sign</a><a class="btn btn-sm btn-ghost" href="approvals.html#returned">Return</a></div></div>')
lm('leader/approvals.html', 'T5', 'Approve', f'''
<div id="returned" class="alert info target-alert" role="status">{ic('arrow-left')}<div><b>Returned to HQ</b> with your comment request.</div></div>
<div id="signed" class="alert success target-alert" role="status">{ic('check-circle')}<div><b>Signed.</b> HQ and Finance have been told.</div></div>
<div><h2 class="page-title">Sanctions to approve</h2><p class="page-sub">2 sanctions above the approval limit.</p></div>
{appr_card('S-2026-0452', 'Emergency Relief — flood', '12,000,000.00', 'Region South', '12,000')}
{appr_card('S-2026-0453', 'Housing Repair Grant — stage 2', '6,500,000.00', 'Region North', '2,167')}
''', 'approvals.html', title='Approvals',
 modals=modal('modal-sign', 'Approve and sign', form('approvals.html#signed', f'<div class="callout">{ic("info")}<div>You are signing sanction <b>S-2026-0452 · 12,000,000.00</b>.</div></div>' + inp('Enter your PIN to sign', 'sp', type='password', ph='• • • •', req=True) + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-success" type="submit">Sign</button></div>'), 'Your PIN creates a digital signature that cannot be changed later.'))

# ================================================================ T6 Regions
lm('leader/regions.html', 'T6', 'Regions', f'''
<div><h2 class="page-title">Regions compared</h2><p class="page-sub">Confirmed received in full.</p></div>
{card('', ''.join(list_item('map', f'{n}', f'Open cases {c}', tone=t, end=f'<b style="font-size:var(--fs-md)">{v}%</b>{bd(bc, tr, ti)}', href='../regional/overview.html' if n == 'Region North' else None) for n, c, v, t, bc, tr, ti in [('Region Central', '310', 94, 'success', 'b-ok', 'Up', 'trending-up'), ('Region South', '255', 93, 'success', 'b-ok', 'Flat', 'minus'), ('Region North', '402', 89, 'warning', 'b-bad', 'Down', 'trending-down')]), flush=True)}
<div class="note-box">{ic('info')}<span>Region North is lowest. Its district East has Branch A at 62%.</span></div>
''', 'my-level.html', title='Regions', back='today.html')

# ================================================================ T7 Digest
lm('leader/digest.html', 'T7', 'Daily digest', f'''
<div><h2 class="page-title">Daily digest</h2><p class="page-sub">Thursday 20 November 2026 · 07:30</p></div>
{card('Money', '<p class="small">1.2B paid this year. 96% on time. 2 sanctions (18.5M) wait for your signature. Branch A held money 9 days.</p>', icon='banknote')}
{card('Complaints', '<p class="small">1,940 this month. 4.1 days average to resolve. 14 people in Branch A report “received less”.</p>', icon='flag')}
{card('Escalations', '<p class="small">4 overdue at L5 or above. 11 cases at HQ director. 2 cases with you.</p>', icon='chevrons-up')}
{card('Integrity', '<p class="small">23 investigations open. Agent AG-77 suspended. 1.2M recovered this month.</p>', icon='shield')}
{section_title('Archive')}
<div class="list">{''.join(list_item('mail', f'Digest · {d}', m, href='digest-day.html') for d, m in [('19 Nov', '3 critical · 96% on time'), ('18 Nov', '2 critical · 95% on time'), ('17 Nov', '2 critical · 96% on time')])}</div>
''', 'today.html', title='Daily digest', back='today.html')

# ================================================================ T8 Trust
lm('leader/trust.html', 'T8', 'Trust index', f'''
<section class="hero leader"><span class="eyebrow">Trust index</span><div class="row" style="gap:var(--s5);margin-top:var(--s2)"><div class="hero-amount" style="font-size:56px">78</div><p>out of 100<br><span style="opacity:.8">+3 vs last month</span></p></div></section>
<div class="grid-2" style="gap:var(--s3)">{kpi('4.1', 'Satisfaction (of 5)', icon='star', compact=True, tone='success')}{kpi('7%', 'Reopen rate', icon='refresh', compact=True)}{kpi('71%', 'Confirmation rate', icon='check-circle', compact=True, tone='warning')}{kpi('4.1 d', 'Days to resolve', icon='clock', compact=True)}</div>
{card('What moves the index', bar_chart([('Satisfaction', 82, '4.1', 'good'), ('Confirmation', 71, '71%', 'warn'), ('Reopen (lower is better)', 93, '7%', 'good')]))}
<div class="note-box">{ic('info')}<span>Confirmation is lowest. Reminders on day 3 and 7 and agent follow-ups raise it.</span></div>
''', 'today.html', title='Trust index', back='today.html')

# ================================================================ T9 Digest of an earlier day
lm('leader/digest-day.html', 'T9', 'Digest · 18 Nov', f'''
{card('Money', '<p class="small">1.19B paid this year. 95% on time. Branch A held funds for 7 days at that point.</p>', icon='banknote')}
{card('Complaints', '<p class="small">1,880 this month. 4.2 days average to resolve. First 6 “received less” reports in Branch A.</p>', icon='flag')}
{card('Escalations', '<p class="small">3 overdue at L5 or above. C-1029 moved to HQ director.</p>', icon='chevrons-up')}
{card('Integrity', '<p class="small">21 investigations open. F-303 raised for withdrawals at one agent.</p>', icon='shield')}
<a class="btn btn-secondary btn-block" href="digest.html">{ic('arrow-left')} Back to today’s digest</a>
''', 'today.html', title='Digest · 18 Nov', back='digest.html')

