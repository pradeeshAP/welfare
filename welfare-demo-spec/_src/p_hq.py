from kit import *

R = 'hq'

# extra L5 cases (masked)
for i, (cid, cat, pct) in enumerate([('C-1002', 'Not received (Region South)', 30), ('C-1004', 'Received less (Region Central)', 45), ('C-1005', 'Wrongly removed from list', 55), ('C-1007', 'Payment failed (Region North)', 20),
                                     ('C-1008', 'Project not done (Region South)', 70), ('C-1009', 'Not received (Region North)', 35), ('C-1010', 'Staff behaviour (Region Central)', 25),
                                     ('C-1012', 'Received less (Region South)', 60), ('C-1014', 'Payment delayed (Region North)', 40), ('C-1015', 'Emergency aid not received (Region South)', 80)]):
    CASES[cid] = dict(person='%s*** %s***' % ('ABCDEFGHJK'[i], 'MNPRSTLWYZ'[i]), cat=cat, prio=1 if 'Emergency' in cat else 2, scheme='HHA', level=5, owner='Nora Aziz', status='esc', pct=pct, due='21 Nov')
CASES['C-1029']['level'] = 5

# ================================================================ H1 Dashboard
scheme_rows = [['Household Aid', '620M', '90%', '1,120', '4.3'], ['Elderly Allowance', '280M', '94%', '310', '3.4'], ['Disability Allowance', '140M', '93%', '130', '4.0'],
               ['Education Aid', '95M', '95%', '190', '3.8'], ['Emergency Relief', '25M', '88%', '60', '5.2'], ['Housing Repair Grant', '40M', '85%', '130', '6.1']]
desktop('hq/dashboard.html', R, 'H1', 'Programme dashboard', f'''
<div class="kpi-row">{kpi('1.2B', 'Paid this year', icon='banknote', trend=('up', '+8% vs last year'))}{kpi('92%', 'Confirmed full', tone='success', icon='check-circle')}{kpi('4,210', 'Open cases', icon='flag')}{kpi('88%', 'On time', tone='warning', icon='clock')}{kpi('11', 'At L5 level', tone='warning', icon='chevrons-up', href='escalations.html')}{kpi('23', 'Open investigations', tone='danger', icon='shield', href='integrity.html')}</div>
<div class="grid-main"><div class="stack-lg">{card('Schemes', table(['Scheme', 'Paid this year', 'Confirmed full', 'Complaints (month)', 'Avg days to resolve'], scheme_rows, num=(1, 2, 3, 4)) , actions='<a class="btn btn-sm btn-secondary" href="#act-export">Export</a>', flush=True)}
{card('Confirmed full by region', bar_chart([('Region North', 89, '89%', 'warn'), ('Region South', 93, '93%', 'good'), ('Region Central', 94, '94%', 'good')]) + '<p class="small muted mt-3">Drill down: <a href="../regional/overview.html">Region North</a></p>')}</div>
<div class="stack-lg">{card('Alerts', f'<div class="stack"><div class="callout bad">{ic("alert-circle")}<div><b>Cash-out deductions · Branch A</b><br>INC-07 · Integrity Unit investigating (day 2). <a href="../integrity/case.html">Open INV-58</a></div></div><div class="callout warn">{ic("clock")}<div><b>Region North: 38 cases late</b><br>Regional director has been directed.</div></div><div class="callout warn">{ic("alert")}<div><b>Branch A held funds 9 days</b><br>Sanction S-2026-0441 · <a href="sanction-detail.html">Open trail</a></div></div></div>', icon='bell')}
{card('Recovery of misused money', f'<div class="row-between mb-3"><b class="amount-xl">3.45M</b><span class="muted small">of 5.10M confirmed misused</span></div>' + bar_chart([('Recovered', 68, '68%', 'good')]), actions='<a class="btn btn-sm btn-secondary" href="recovery.html">Open</a>')}
{card('Approvals above limit', f'<p class="small muted">2 sanctions wait for the Minister’s signature.</p><a class="btn btn-secondary btn-block mt-3" href="sanctions.html">View sanctions</a>')}</div></div>
''', title='Programme dashboard', subtitle='Good morning, Nora Aziz · National view · 20 November 2026', actions=f'<a class="btn btn-secondary" href="#act-export">{ic("download")} Export</a><a class="btn btn-primary" href="sanction-new.html">{ic("plus")} New sanction</a>', active='dashboard.html')

# ================================================================ H2 Escalations at L5
H2_IDS = ['C-1029', 'C-1015', 'C-1002', 'C-1004', 'C-1005', 'C-1012', 'C-1008', 'C-1009', 'C-1014', 'C-1007', 'C-1010']
def h2_drawer(cid):
    c = CASES[cid]
    if cid == 'C-1029':
        chain = [('x-circle', 'L1 · Hafiz Omar', 'breached (3 days)', 'breach'), ('x-circle', 'L2 · Lee Mei Ling', 'breached (2 days)', 'breach'), ('x-circle', 'L3 · Kumar Raj', 'breached (2 days)', 'breach'), ('x-circle', 'L4 · Dr Farid Hassan', 'breached (1 day)', 'breach'), ('chevrons-up', 'L5 · Nora Aziz (you)', 'owns it now · 1 day', 'now')]
    else:
        chain = [('x-circle', 'L1–L3', 'deadlines missed', 'breach'), ('x-circle', 'L4 · Dr Farid Hassan', 'breached', 'breach'), ('chevrons-up', 'L5 · Nora Aziz (you)', 'owns it now', 'now')]
    ch = '<div class="chain">%s</div>' % ''.join('<div class="link %s">%s<span><b>%s</b> %s</span></div>' % (k, ic(i), a, b) for i, a, b, k in chain)
    body = (f'<div class="row-wrap mb-3">{prio(c["prio"])}{lvl(5)}{badge("esc", level=5)}</div><p><b>{c["person"]}</b></p><p class="small muted">{c["cat"]}</p><div class="mt-3">{timer(c["pct"], "Due " + c["due"])}</div>'
            f'<h3 class="mt-5 mb-3">Chain of breaches</h3>{ch}<h3 class="mt-5 mb-3">Options</h3><div class="stack"><a class="btn btn-primary btn-block" href="../officer/action-report.html">{ic("clipboard")} Solve myself</a>'
            f'<a class="btn btn-secondary btn-block" href="../supervisor/direct.html">{ic("send")} Direct lower officer</a><a class="btn btn-secondary btn-block" href="#modal-reassign">{ic("users")} Reassign</a>'
            f'<a class="btn btn-ghost btn-block" href="#modal-esc">{ic("arrow-up")} Escalate to Minister (L6)</a></div>')
    return side_drawer('d-' + cid, 'Case ' + cid, body, '<a href="../officer/case-detail.html" class="btn btn-secondary">Open case file</a><a href="#" class="btn btn-ghost">Close</a>')
h2_rows = []
for c in H2_IDS:
    r = case_row(c)
    r.append(acts([('eye', 'Open case', '../officer/case-detail.html'), ('chevrons-up', 'Actions', f'#d-{c}', 'primary')]))
    h2_rows.append(r)
desktop('hq/escalations.html', R, 'H2', 'Escalations at L5', f'''
<div class="callout warn">{ic('chevrons-up')}<div><b>11 cases are with you.</b> They breached up to Level 4. C-1029 breached every level from L1 to L4 — open Actions to see the chain.</div></div>
{card('Cases at Level 5 — national', table(CASE_HEADERS + ['Owner', ''], h2_rows, wrap=(2,), rowcls=['row-hot'] + [''] * 10) + pagination('Showing 1–11 of 11', (1,)), flush=True)}
''', title='Escalations at L5', subtitle='Cases breached up to Level 4', crumbs=[('Dashboard', 'dashboard.html'), ('Escalations', None)], active='escalations.html',
 modals=''.join(h2_drawer(c) for c in H2_IDS) + modal('modal-reassign', 'Reassign case', form('escalations.html', sel('Move to', 'ra', ['Dr Farid Hassan · Region North', 'Regional director · Region South', 'Regional director · Region Central']) + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Reassign</button></div>'))
 + modal('modal-esc', 'Escalate to the Minister (L6)', form('escalations.html', txt('Reason', 'er', rows=3, req=True) + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-warning" type="submit">Escalate to L6</button></div>')))

# ================================================================ H3 Sanctions
sn_rows = [[f'<a class="row-link" href="sanction-detail.html">{i}</a>', s, a, f'<b>{amt}</b>', n, bd(c, st), f'<a class="btn btn-sm btn-secondary" href="sanction-detail.html">Open</a>'] for i, s, a, amt, n, st, c in SANCTIONS]
desktop('hq/sanctions.html', R, 'H3', 'Sanctions', f'''
<div class="kpi-row">{kpi('6', 'This cycle', icon='file')}{kpi('2', 'Pending approval', tone='warning', icon='clock')}{kpi('3', 'Distributed', tone='success', icon='check-circle')}{kpi('34.55M', 'Total sanctioned', icon='banknote')}</div>
{card('Sanctions · November 2026', table(['Sanction', 'Scheme · period', 'Area', 'Amount', 'People', 'Status', ''], sn_rows, num=(3, 4)), flush=True)}
''', title='Sanctions', subtitle='Create, approve and follow every amount', actions=f'<a class="btn btn-primary" href="sanction-new.html">{ic("plus")} New sanction</a>', crumbs=[('Dashboard', 'dashboard.html'), ('Sanctions', None)], active='sanctions.html')

# ================================================================ H4 New sanction
split_rows = [['District East', '8,400,000.00', '16,800', 'Kumar Raj'], ['District West', '3,150,000.00', '6,300', 'Region North · West head'], ['District Hill', '2,250,000.00', '4,500', 'Region North · Hill head']]
split_tbl = table(['Area', 'Amount', 'People', 'Receiving head'], [[n, f'<input class="input" type="text" aria-label="Amount for {n}" value="{a}" style="min-width:150px;min-height:38px">', p, h] for n, a, p, h in split_rows] + [['<b>Total</b>', '<b>13,800,000.00</b>', '<b>27,600</b>', '']], num=(1, 2))
desktop('hq/sanction-new.html', R, 'H4', 'New sanction', f'''
{facts([('Created by', 'Nora Aziz · L5'), ('Draft number', 'S-2026-0454 (draft)'), ('Date', '20 Nov 2026'), ('Approval route', 'L5 → Minister (above 5M)')])}
{fform('sanction-detail.html#sent',
  fsec('Basics', 'file',
       inp('Sanction title', 'st', value='Household Aid · December 2026', req=True) + sel('Scheme', 'sc', ['Household Aid', 'Elderly Allowance', 'Disability Allowance', 'Education Aid', 'Emergency Relief', 'Housing Repair Grant'], req=True)
       + sel('Financial year', 'fy', ['2026', '2027']) + sel('Payment period', 'pr', ['December 2026', 'November 2026', 'Term 1 2027'], req=True) + sel('Instalment', 'in', ['Monthly instalment', 'Stage 1', 'Stage 2', 'Stage 3', 'One-time'])
       + inp('Payment date (latest)', 'pd', type='date', value='2026-12-20', req=True))
  + fsec('Amount and people', 'banknote',
       inp('Total amount', 'tot', value='13,800,000.00', req=True) + inp('Target number of people', 'tg', value='27,600', req=True) + inp('Entitlement per person', 'ent', value='500.00', readonly=True)
       + sel('Amount rule', 'ar', ['Fixed per person', 'Per household member', 'By slab']) + sel('Beneficiary list source', 'ls', ['Frozen branch lists', 'Registry export']) + inp('List cut-off date', 'lc', type='date', value='2026-12-05'))
  + fsec('Funding', 'coins',
       sel('Budget head', 'bh', ['Social welfare — household aid', 'Social welfare — elderly', 'Emergency fund']) + inp('Budget code', 'bc', value='SW-HHA-26') + sel('Funding source', 'fs', ['Annual budget', 'Supplementary budget', 'Emergency reserve'])
       + inp('Funding reference', 'fr', ph='e.g. FIN-2026-1182') + inp('Budget available', 'ba', value='44,000,000.00', readonly=True) + inp('Budget check', 'bk', value='Within budget', readonly=True))
  + fsec('Payment and controls', 'shield-check',
       sel('Payment mode', 'pm', ['Bank transfer', 'Cash-out agent', 'Both']) + sel('Release approach', 'ra', ['All regions at once', 'Region by region']) + inp('Holding limit per level (working days)', 'hl', value='3')
       + inp('Reconciliation tolerance (%)', 'rt', value='0.5') + sel('Confirmation reminders', 'cr', ['Day 3 and day 7', 'Day 2, 5 and 9']) + sel('Field check if no answer', 'fc', ['After 14 days', 'After 10 days'])
       + checkbox('Exclude deceased and duplicate records', 'e1', True) + checkbox('Exclude suspended agents’ cash-out points', 'e2', True) + checkbox('Publish the sanction page to the public (anonymised)', 'e3', True))
  + fsec('Area split', 'map', wide(split_tbl))
  + fsec('Documents', 'paperclip', docgrid([docrow('Signed order', 'PDF · required', done='Order 2026-12-HHA.pdf · 410 KB', req=True), docrow('Budget approval letter', 'PDF', req=True), docrow('Beneficiary count certificate', 'From the registry'), docrow('Other supporting file', 'Optional')]))
  + wide(txt('Remarks for approvers', 'rm', rows=2, ph='Anything the approvers should know')),
  f'<button class="btn btn-primary" type="submit">{ic("send")} Submit for approval</button><a class="btn btn-secondary" href="sanctions.html">Save draft</a><a class="btn btn-ghost" href="sanctions.html">Cancel</a>')}
{side_by_side(
  card('Approval route', f'<div class="callout warn">{ic("key")}<div><b>Above 5M → Minister signature.</b> This amount (13.8M) needs the Minister to sign. You approve first; the Minister signs second.</div></div><div class="mt-3">{timeline([("current", "You submit", "Nora Aziz · L5", None), ("todo", "Minister e-signs", "Leadership · L6", None), ("todo", "Finance can release", "Wong Kar Seng", None)], "timeline-compact")}</div>'),
  card('Checks', '<div class="stack" style="gap:var(--s2)">' + ''.join(f'<div class="row">{ic("check-circle")}<span class="small">{x}</span></div>' for x in ['Within the scheme budget', 'Area split equals the total', 'Target count matches the lists', 'Scheme rules are current', 'Signed order attached', 'Budget code is open for this period', 'Receiving heads are named']) + '</div>', icon='shield-check'))}
''', title='New sanction', subtitle='Scheme, amount, area split and approval route', crumbs=[('Dashboard', 'dashboard.html'), ('Sanctions', 'sanctions.html'), ('New', None)], active='sanctions.html')

# ================================================================ H5 Sanction detail
trail_names = timeline([
 ('done', '1 · Sanction created', '30 Oct · Nora Aziz (L5)', '8,400,000.00 for 16,800 households · District East · fingerprint <span class="mask">9c41…e07a</span>'),
 ('done', '2 · Approved / e-signed', '02 Nov · The Minister (L6)', 'Above the approval limit. Signature <span class="mask">a3f9…12bd</span>'),
 ('done', '3 · Released', '04 Nov · Wong Kar Seng (Finance)', 'Release R-7781 · 8,400,000.00 to Region North'),
 ('done', '4 · Region North receives and splits', '06 Nov · Dr Farid Hassan (L4)', '8,400,000.00 to District East'),
 ('done', '5 · District East receives and splits', '07 Nov · Kumar Raj (L3)', 'To Branch A 2,100,000.00 for 4,200 households (and B, C, D)'),
 ('problem', '6 · Branch A holds the money', '08 – 17 Nov · Lee Mei Ling (L2)', '<b>9 days (limit 3)</b> → red flag F-301 (RF02)', 'alert'),
 ('done', '7 · List frozen', '08 Nov · Lee Mei Ling, approved by Kumar Raj', '4,200 people validated (4,188 ok, 12 exceptions)'),
 ('done', '8 · Payment batch to bank', '17 Nov · Wong Kar Seng', 'Batch B-3302 · 4,200 payees · 2,100,000.00'),
 ('done', '9 · Bank credit / failure', '17 Nov · bank feed', '4,188 credited · 12 failed'),
 ('done', '10 · People notified', '17 Nov', 'Push and SMS in their language'),
 ('current', '11 · People confirm', 'To date', '3,620 full · 214 less · 41 none · 313 no answer yet'),
 ('todo', '12 · Close trail or open case', 'Running', '255 cases opened automatically (E12 / confirmations)', 'clock')], 'timeline-compact')
sd_tabs = tabs('sd', [
 ('Trail', None, trail_names),
 ('Approvals', 2, table(['Approver', 'Role', 'When', 'Signature'], [['Nora Aziz', 'HQ director (L5)', '30 Oct', '<span class="mask">9c41…e07a</span>'], ['The Minister', 'Leadership (L6)', '02 Nov', '<span class="mask">a3f9…12bd</span>']])),
 ('Releases', 1, table(['Release', 'Amount', 'To', 'Date', 'By'], [['R-7781', '8,400,000.00', 'Region North', '04 Nov', 'Wong Kar Seng']], num=(1,))),
 ('Lists & confirmations', None, kv([('People sanctioned', '16,800'), ('Branch A list', '4,200 · 4,188 ok · 12 exceptions'), ('Credited / failed', '4,188 / 12'), ('Confirmed full', '3,620'), ('Reported less', '214'), ('Not received', '41'), ('No answer yet', '313 · reminders day 3 and 7')])),
 ('Linked', 4, '<div class="list" style="box-shadow:none"><a class="list-item" href="../district/flags.html"><span class="li-ic tone-danger">' + ic('zap') + '</span><div class="li-main"><div class="li-title">F-301 · Money held too long</div><div class="li-meta">Branch A · 9 days</div></div></a><a class="list-item" href="../district/flags.html"><span class="li-ic tone-warning">' + ic('zap') + '</span><div class="li-main"><div class="li-title">F-302 · Low confirmation</div><div class="li-meta">Branch A · 62%</div></div></a><a class="list-item" href="../officer/case-detail.html"><span class="li-ic">' + ic('flag') + '</span><div class="li-main"><div class="li-title">C-1042 · Siti Aminah</div><div class="li-meta">Escalated · L3</div></div></a><a class="list-item" href="../district/incidents.html"><span class="li-ic tone-warning">' + ic('megaphone') + '</span><div class="li-main"><div class="li-title">INC-07 · 14 linked cases</div></div></a></div>')])
desktop('hq/sanction-detail.html', R, 'H5', 'Sanction detail', f'''
{alert('success', '<b>Sent for Minister approval.</b> The Minister has been notified.', id='sent')}
<div class="case-head"><h1 class="case-id">Sanction S-2026-0441</h1>{bd('b-ok', 'Distributed', 'check')}<span class="muted small">Household Aid · November 2026 · District East · 8,400,000.00 · 16,800 households</span></div>
<div class="callout bad">{ic('alert-circle')}<div><b>Held at Branch A for 9 days (limit 3).</b> The person’s money trail also shows this. <a href="../district/pipeline.html"><b>Open the fund pipeline</b></a></div></div>
<div class="action-bar"><a class="btn btn-secondary" href="#act-notify">{ic('send')} Notify holder</a><a class="btn btn-secondary" href="#act-export">{ic('download')} Export</a><span class="spacer"></span><a class="btn btn-ghost" href="../citizen/money-trail.html">{ic('eye')} See as the person sees it</a></div>
<div class="card"><div class="card-body">{sd_tabs}</div></div>
''', title='Sanction S-2026-0441', crumbs=[('Dashboard', 'dashboard.html'), ('Sanctions', 'sanctions.html'), ('S-2026-0441', None)], active='sanctions.html', header=False)

# ================================================================ H6 Releases
desktop('hq/releases.html', R, 'H6', 'Releases', f'''
{card('Releases against sanctions', table(['Release', 'Sanction', 'Amount released', 'Sanctioned', '% released', 'Destination', 'Date', 'Days held at next level'], [
 ['R-7781', '<a class="row-link" href="sanction-detail.html">S-2026-0441</a>', '8,400,000.00', '8,400,000.00', '100%', 'Region North', '04 Nov', bd('b-bad', '9 days at Branch A', 'alert')],
 ['R-7782', '<a class="row-link" href="sanction-detail.html">S-2026-0442</a>', '3,150,000.00', '3,150,000.00', '100%', 'Region North (District West)', '04 Nov', bd('b-ok', '2 days')],
 ['R-7790', '<a class="row-link" href="sanction-detail.html">S-2026-0440</a>', '2,100,000.00', '2,100,000.00', '100%', 'Region North', '06 Nov', bd('b-ok', '2 days')],
 ['R-7801', '<a class="row-link" href="sanction-detail.html">S-2026-0443</a>', '2,400,000.00', '2,400,000.00', '100%', 'Region Central', '18 Nov', bd('b-warn', 'Day 2 of 3', 'clock')],
 ['—', '<a class="row-link" href="sanction-detail.html">S-2026-0452</a>', '0.00', '12,000,000.00', '0%', 'Region South', 'Awaiting signature', bd('b-grey', 'Not released')]], num=(2, 3, 4), rowcls=['row-hot', '', '', '', '']), flush=True)}
''', title='Releases', subtitle='Money released versus sanctioned, with days held', crumbs=[('Dashboard', 'dashboard.html'), ('Releases', None)], active='releases.html')

# ================================================================ H7 Scheme requests
def req_card(title, who, body, impact):
    return card(title, f'<div class="row-wrap mb-3">{bd("b-new", "Proposed", "star")}<span class="small muted">by {who}</span></div><p class="small">{body}</p><div class="callout mt-3">{ic("info")}<div><b>Impact:</b> {impact}</div></div>',
                footer=f'<a class="btn btn-success" href="scheme-requests.html#approved">{ic("check")} Approve</a><a class="btn btn-outline-danger" href="scheme-requests.html#rejected">{ic("x")} Reject</a><a class="btn btn-ghost" href="#act-ask-changes">Ask for changes</a>')
desktop('hq/scheme-requests.html', R, 'H7', 'Scheme requests', f'''
{alert('success', '<b>Approved.</b> It goes to the administrator to publish as a new scheme version.', id='approved')}
{alert('info', '<b>Rejected.</b> The requester was told why.', id='rejected', icon='x-circle')}
<div class="grid-2">{req_card('Raise Elderly Allowance from 300.00 to 330.00', 'Policy team', 'Cost of living has risen. The change applies from the January 2027 payment.', '≈ 10,500 people · +315,000.00 per month')}
{req_card('Allow Emergency Relief to start at Level 2 with 24-hour timers in every region', 'Region South director', 'After the flood, emergency cases should always start at L2 with timers in hours.', 'Applies to all emergency complaints · no cost change')}</div>
''', title='Scheme change requests', subtitle='Proposed rule or amount changes · 2 waiting', crumbs=[('Dashboard', 'dashboard.html'), ('Scheme requests', None)], active='scheme-requests.html')

# ================================================================ H8 Integrity summary
desktop('hq/integrity.html', R, 'H8', 'Integrity summary', f'''
<div class="kpi-row">{kpi('23', 'Open investigations', tone='danger', icon='shield')}{kpi('4', 'New this week', tone='warning', icon='star')}{kpi('9', 'Proven this year', icon='check-circle')}{kpi('68%', 'Recovered', tone='success', icon='coins')}</div>
<div class="grid-main"><div class="stack-lg">{card('INV-58 · Agent AG-77 deductions', f'<div class="row-wrap mb-3">{bd("b-escalated", "Investigating", "search")}{prio(1)}</div>{kv([("Linked", "C-1042 · C-1038 · INC-07 · F-303"), ("Suspected", "41,200.00"), ("Recovered so far", "12,000.00"), ("Investigator", "Rahim Yusof")])}', actions='<a class="btn btn-sm btn-primary" href="../integrity/case.html">Open</a>', tone='warning')}</div>
{card('Outcomes (this year)', bar_chart([('Proven', 39, '9', 'bad'), ('Not proven', 22, '5', 'good'), ('Referred for action', 30, '7', 'warn'), ('Dismissed', 9, '2', '')]))}</div>
''', title='Integrity summary', subtitle='Investigations across the programme', crumbs=[('Dashboard', 'dashboard.html'), ('Integrity summary', None)], active='integrity.html')

# ================================================================ H9 Recovery
rec_rows = [['<a class="row-link" href="../integrity/recovery.html">INV-58</a>', 'Agent AG-77 deductions · Branch A', '41,200.00', '12,000.00', '2,800.00', bd('b-escalated', 'In progress', 'clock')],
            ['INV-52', 'Ghost beneficiaries · Region South', '1,850,000.00', '1,420,000.00', '1,100,000.00', bd('b-progress', 'In progress', 'clock')],
            ['INV-49', 'Funds diverted while held · District West', '2,300,000.00', '1,500,000.00', '900,000.00', bd('b-progress', 'In progress', 'clock')],
            ['INV-44', 'Forged signatures · Region Central', '620,000.00', '410,000.00', '300,000.00', bd('b-progress', 'In progress', 'clock')],
            ['18 smaller investigations', 'Various', '288,800.00', '108,000.00', '60,000.00', bd('b-grey', 'Mixed')],
            ['<b>Total</b>', '', '<b>5,100,000.00</b>', '<b>3,450,000.00</b>', '<b>2,362,800.00</b>', '<b>68% recovered</b>']]
desktop('hq/recovery.html', R, 'H9', 'Recovery tracker', f'''
<div class="kpi-row">{kpi('5.10M', 'Confirmed misused', icon='alert')}{kpi('3.45M', 'Recovered', tone='success', icon='coins')}{kpi('68%', 'Recovery rate', tone='success', icon='trending-up')}{kpi('2.36M', 'Re-credited to people', icon='users')}{kpi('1.2M', 'Recovered this month', icon='calendar')}</div>
{card('Recovery by investigation', table(['Investigation', 'Description', 'Amount determined', 'Recovered', 'Re-credited to people', 'Status'], rec_rows, num=(2, 3, 4)), actions='<a class="btn btn-sm btn-secondary" href="#act-export">Export</a>', flush=True)}
{card('Progress to 100%', f'<div class="timer is-ok" style="height:14px"><span style="width:68%"></span></div><div class="timer-label"><span>Recovered</span><b>68% of 5.10M</b></div><p class="small muted mt-3">Visible to L5 and L6 until it reaches 100%.</p>')}
''', title='Recovery tracker', subtitle='From “confirmed misused” to money back with the people', crumbs=[('Dashboard', 'dashboard.html'), ('Recovery', None)], active='recovery.html')

# ================================================================ H10 Insights
desktop('hq/insights.html', R, 'H10', 'Policy insights', f'''
<div class="alert success target-alert" id="action-ok" role="status">{ic('check-circle')}<div>Improvement action created and assigned.</div></div>
<div class="grid-2">{card('Top complaint causes (this month)', bar_chart([('Received less', 86, '620', 'bad'), ('Not received', 62, '450', 'warn'), ('Payment delayed', 40, '290', ''), ('Payment failed', 28, '200', ''), ('Wrong details', 20, '150', 'teal'), ('Other', 32, '230', '')]))}
{card('Root-cause tags', '<div class="row-wrap">' + ''.join(f'<span class="tag">{t}</span>' for t in ['Cash-out deductions', 'Holding too long', 'Bank account closed', 'Name mismatch', 'Unclear messages', 'Agent behaviour', 'Housing stage delays']) + f'</div><div class="callout mt-4">{ic("info")}<div>“Cash-out deductions” grew from 3% to 9% of all complaints in 30 days.</div></div>', actions=f'<a class="btn btn-primary btn-sm" href="#modal-action">{ic("plus")} Create improvement action</a>')}</div>
{card('Complaints per month', col_chart([('Jun', '1.2k', 55), ('Jul', '1.3k', 60), ('Aug', '1.4k', 65), ('Sep', '1.5k', 70), ('Oct', '1.7k', 80), ('Nov', '1.9k', 90)]))}
''', title='Policy insights', subtitle='Top complaint causes and trends', crumbs=[('Dashboard', 'dashboard.html'), ('Policy insights', None)], active='insights.html',
 modals=modal('modal-action', 'Create improvement action', form('insights.html#action-ok', inp('Action', 'ia', value='Move cash-out payments from agents to bank branches in Branch A', req=True) + sel('Owner', 'io', ['Wong Kar Seng · Finance', 'Kumar Raj · District East', 'Dr Farid Hassan · Region North']) + inp('Due', 'id', type='date', value='2026-12-15') + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Create</button></div>')))
