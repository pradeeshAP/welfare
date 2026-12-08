from kit import *

R = 'district'

def reassign_modal(page):
    return modal('modal-reassign', 'Reassign case', form(page + '#reassigned', sel('Move to', 'ra', ['Lee Mei Ling · Branch A head', 'Tan Wei Jie · Branch B head', 'Rosnah Ali · Branch C head', 'David Chong · Branch D head', 'Another district officer']) + txt('Reason', 'rr', rows=2, ph='Why move it?') + '<p class="small muted">The timer keeps running. Both owners and the person are told.</p><div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Reassign</button></div>'))

def escalate_modal(page, level_to):
    return modal('modal-esc', 'Escalate to %s' % level_to, form(page, txt('Reason', 'er', rows=3, req=True, ph='Why can this not be solved at your level?') + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-warning" type="submit">Escalate</button></div>'))

def drawer(cid, insp, direct, page, nxt, solve='../officer/action-report.html', case='../officer/case-detail.html'):
    c = CASES[cid]
    chain = {
        'C-1042': [('x-circle', 'L1 · Aisyah Rahman', 'missed 75% alert; critical rule E7 skipped L2', 'breach'), ('chevrons-up', 'L3 · Kumar Raj + Integrity', 'owns it now · due 21 Nov 17:00', 'now'), ('bell', 'L5 and L6', 'notified', 'skip')],
        'C-1038': [('lock', 'Protected report', 'Skipped to L3 + Integrity (E7)', 'breach'), ('chevrons-up', 'L3 · Kumar Raj + Integrity', 'owns it now', 'now')],
    }.get(cid, [('x-circle', 'L1 · %s' % c['owner'].split(' + ')[0] if c['level'] <= 3 else 'L1 · Priya Nair', 'missed the deadline', 'breach'), ('chevrons-up', 'L%d · %s' % (c['level'], c['owner']), 'owns it now', 'now')])
    ch = '<div class="chain">%s</div>' % ''.join('<div class="link %s">%s<span><b>%s</b> %s</span></div>' % (k, ic(i), a, b) for i, a, b, k in chain)
    body = (f'<div class="row-wrap mb-3">{prio(c["prio"])}{lvl(c["level"])}{badge(c["status"], level=c["level"] if c["status"] == "esc" else None)}</div><p><b>{c["person"]}</b></p><p class="small muted">{c["cat"]}</p>'
            f'<div class="mt-3">{timer(c["pct"], "Due " + c["due"])}</div><h3 class="mt-5 mb-3">Who missed what</h3>{ch}'
            f'<h3 class="mt-5 mb-3">What would you like to do?</h3><div class="stack">'
            f'<a class="btn btn-primary btn-block" href="{solve}">{ic("clipboard")} Solve myself</a><a class="btn btn-secondary btn-block" href="{direct}">{ic("send")} Direct lower officer</a>'
            f'<a class="btn btn-secondary btn-block" href="#modal-reassign">{ic("users")} Reassign</a><a class="btn btn-secondary btn-block" href="{insp}">{ic("target")} Order inspection</a>'
            f'<a class="btn btn-ghost btn-block" href="#modal-esc">{ic("arrow-up")} Escalate to {nxt}</a></div>'
            f'<div class="note-box mt-4">{ic("external" if False else "link")}<span>The full case file opens in the case view.</span></div>')
    return side_drawer('d-' + cid, 'Case ' + cid, body, '<a href="%s" class="btn btn-secondary">Open case file</a><a href="#" class="btn btn-ghost">Close</a>' % case)

def esc_table(ids, case='../officer/case-detail.html', extra=None):
    rows = []
    for c in ids:
        r = case_row(c, case)
        r.append(acts([('eye', 'Open case', case), ('chevrons-up', 'Actions', f'#d-{c}', 'primary')]))
        rows.append(r)
    return table(CASE_HEADERS + ['Owner', ''], rows, wrap=(2,))

# ================================================================ R1 Overview
esc_prev = '<div class="list" style="box-shadow:none;border:0">' + ''.join(list_item('chevrons-up', f'{c} · {CASES[c]["cat"]}', f'{CASES[c]["person"]} · due {CASES[c]["due"]}', href='escalations.html', tone='danger' if CASES[c]['prio'] == 1 else 'warning', end=prio(CASES[c]['prio'])) for c in ['C-1042', 'C-1038', 'C-1018']) + '</div>'
flags_prev = '<div class="list" style="box-shadow:none;border:0">' + ''.join(list_item('zap', f'{f} · {t}', m, href='flags.html', tone=tn) for f, t, m, tn in [('F-301', 'RF02 Money held too long', 'Branch A · 9 days (limit 3)', 'danger'), ('F-302', 'RF04 Low confirmation', 'Branch A · 62% vs 85%', 'warning'), ('F-303', 'RF09 Withdrawals at one agent', 'AG-77 · 41,200.00', 'danger')]) + '</div>'
desktop('district/overview.html', R, 'R1', 'District overview', f'''
{alert('success', '<b>Inspection created.</b> Field tasks were assigned and the Integrity Unit was told.', id='insp')}
<div class="kpi-row">{kpi('126', 'Open cases', icon='flag')}{kpi('14', 'Overdue', tone='danger', icon='clock')}{kpi('9', 'At my level', tone='warning', icon='chevrons-up', href='escalations.html')}{kpi('14', 'Red flags', tone='danger', icon='zap', href='flags.html')}{kpi('1', 'Incident', tone='warning', icon='megaphone', href='incidents.html')}</div>
<div class="grid-3">
  {card('Amount confirmed in full', f'<div class="row" style="gap:var(--s5)">{donut(94, "94%", "of amount")}<div class="stack" style="flex:1;gap:0">' + kv_list([('Sanctioned', '<b>8.4M</b>'), ('Released', '8.4M'), ('Credited by banks', '8.05M'), ('Confirmed in full', '<b>7.9M</b>'), ('Gap still traced', '<b style="color:var(--c-danger)">0.5M</b>')]) + '</div></div>')}
  {card('Confirmed full by branch (% of people)', bar_chart([('Branch A', 62, '62%', 'bad'), ('Branch B', 88, '88%', 'warn'), ('Branch C', 81, '81%', 'warn'), ('Branch D', 93, '93%', 'good')]), actions='<a class="btn btn-sm btn-ghost" href="map.html">Map</a>')}
  {card('Funds held too long', f'<div class="callout bad">{ic("alert-circle")}<div><b>Branch A held 2,100,000.00 for 9 days</b> (limit 3).<br><a href="pipeline.html"><b>See fund pipeline</b></a></div></div><div class="mt-3">{bar_chart([("Branch A", 90, "9 d", "bad"), ("Branch B", 20, "2 d", "good"), ("Branch C", 30, "3 d", "good"), ("Branch D", 10, "1 d", "good")])}</div>')}
</div>
<div class="grid-3">
  {card('Escalations at my level (9)', esc_prev, actions='<a class="btn btn-sm btn-primary" href="escalations.html">Open all</a>', flush=True)}
  {card('Incident INC-07', f'<div class="row-wrap mb-3">{bd("b-escalated", "Open · day 2", "megaphone")}{bd("b-bad", "14 linked cases")}</div><p class="small mb-3">Many people in <b>Branch A</b> report “received less” after cash-out. Suspected cause: <b>Agent AG-77</b> deductions.</p>{kv_list([("Suspected amount", "41,200.00"), ("Recovered so far", "12,000.00"), ("People affected", "14"), ("Investigation", "INV-58 · Rahim Yusof")])}<a class="btn btn-secondary btn-block mt-3" href="incidents.html">Open incident</a>', tone='warning')}
  {card('Red flags (14)', flags_prev, actions='<a class="btn btn-sm btn-secondary" href="flags.html">Open all</a>', flush=True)}
</div>
''', title='District East', subtitle='Good morning, Kumar Raj · Thursday 20 November 2026', actions=f'<a class="btn btn-secondary" href="inspection.html">{ic("target")} Order inspection</a><a class="btn btn-primary" href="escalations.html">{ic("chevrons-up")} Escalations (9)</a>', active='overview.html')

# ================================================================ R2 Map
map_actions = {b: 'overview.html' for b in 'ABCD'}
desktop('district/map.html', R, 'R2', 'District map', f'''
<div class="grid-main"><div class="card"><div class="card-body">{tabs('mp', [
 ('Confirmed full', None, branch_map('conf', targets=map_actions) + map_legend('conf')),
 ('Complaints', None, branch_map('cmp', vals={'A': 38, 'B': 12, 'C': 17, 'D': 6}, targets=map_actions) + map_legend('cmp')),
 ('Held days', None, branch_map('held', vals={'A': 9, 'B': 2, 'C': 3, 'D': 1}, targets=map_actions) + map_legend('held'))], pill=True)}</div></div>
<div class="stack-lg">{card('Reading the map', '<p class="small">Choose a measure above. Each area is coloured by its value. Click an area to open the district overview for it.</p>' + f'<div class="callout bad mt-3">{ic("alert-circle")}<div><b>Branch A stands out</b> on all three measures: lowest confirmation (62%), most open complaints (38) and 9 days held.</div></div>')}
{card('Branch heads', '<div class="list" style="box-shadow:none;border:0">' + ''.join(list_item('user', n, b) for n, b in [('Lee Mei Ling', 'Branch A'), ('Tan Wei Jie', 'Branch B'), ('Rosnah Ali', 'Branch C'), ('David Chong', 'Branch D')]) + '</div>', flush=True)}</div></div>
''', title='Map', subtitle='District East by branch area', crumbs=[('Overview', 'overview.html'), ('Map', None)], active='map.html')

# ================================================================ R3 Escalations
R3_IDS = ['C-1042', 'C-1038', 'C-1018', 'C-1027', 'C-1031', 'C-1034', 'C-1037', 'C-1039', 'C-1033']
CASES['C-1033'] = dict(CASES['C-1033'])
drawers = ''.join(drawer(c, 'inspection.html', '../supervisor/direct.html', 'escalations.html', 'L4 Regional director') for c in R3_IDS[:8])
desktop('district/escalations.html', R, 'R3', 'Escalations at my level', f'''
{alert('success', '<b>Done.</b> The action was recorded on the case.', id='reassigned')}
<div class="callout warn">{ic('chevrons-up')}<div><b>9 cases are yours now.</b> Each shows who missed the deadline before you. P1 cases skipped lower levels and have the Integrity Unit alongside.</div></div>
{card('Cases at Level 3 — District East', esc_table(R3_IDS[:8] ), flush=True)}
''', title='Escalations at my level', subtitle='Cases escalated to Level 3 · pick Actions on a row', crumbs=[('Overview', 'overview.html'), ('Escalations', None)], active='escalations.html',
 modals=drawers + reassign_modal('escalations.html') + escalate_modal('escalations.html', 'L4 Regional director'))

# ================================================================ R4 Ranking
desktop('district/ranking.html', R, 'R4', 'Branch ranking', f'''
{card('Branches ranked by composite score', table(['Rank', 'Branch', 'Confirmed full', 'On time', 'Breaches', 'Held days', 'Satisfaction', 'Score', 'Trend'], [
 ['1', '<a class=\"row-link\" href=\"branch.html\"><b>Branch D</b></a> · David Chong', '93%', '95%', '0', '1', '4.4', '<b>92</b>', bd('b-ok', 'Up', 'trending-up')],
 ['2', '<a class=\"row-link\" href=\"branch.html\"><b>Branch B</b></a> · Tan Wei Jie', '88%', '91%', '1', '2', '4.2', '<b>86</b>', bd('b-grey', 'Flat', 'minus')],
 ['3', '<a class=\"row-link\" href=\"branch.html\"><b>Branch C</b></a> · Rosnah Ali', '81%', '86%', '2', '3', '4.0', '<b>79</b>', bd('b-bad', 'Down', 'trending-down')],
 ['4', '<a class=\"row-link\" href=\"branch.html\"><b>Branch A</b></a> · Lee Mei Ling', '62%', '82%', '3', '9', '3.6', '<b>58</b>', bd('b-bad', 'Down', 'trending-down')]], num=(2, 3, 4, 5, 6, 7), rowcls=['', '', '', 'row-hot']), actions='<a class="btn btn-sm btn-secondary" href="#act-sort">Sort</a><a class="btn btn-sm btn-secondary" href="#act-export">' + ic('download') + ' Export</a>', flush=True)}
<div class="callout">{ic('info')}<div>Score = 40% confirmed full + 25% on time + 15% held days + 10% satisfaction + 10% breaches. Weights are set by the administrator.</div></div>
''', title='Branch ranking', subtitle='District East · November 2026', crumbs=[('Overview', 'overview.html'), ('Branch ranking', None)], active='ranking.html')

# ================================================================ R5 Incidents
inc_rows = [[f'<a class="row-link" href="../officer/case-detail.html">{c}</a>', n, d, prio(2), timer_mini(p)] for c, n, d, p in [('C-1042', 'Siti Aminah', '17 Nov', 78), ('C-1049', 'Tan Ah Kow', '17 Nov', 55), ('C-1033', 'Ong Bee Hoon', '16 Nov', 60), ('C-1048', 'Chong Mei Yin', '18 Nov', 78), ('C-1058', 'Muthu Raman', '18 Nov', 20)]]
desktop('district/incidents.html', R, 'R5', 'Incidents', f'''
{alert('success', '<b>14 people notified.</b> They were told what we know and what to do next.', id='bulk-done')}
{alert('success', '<b>Task force assigned.</b> Each member has a task and a reporting date.', id='tf-done', icon='users')}
<div class="grid-main"><div class="stack-lg">
{card('INC-07 · Cluster of “received less” in Branch A', f'''<div class="row-wrap mb-4">{bd('b-escalated', 'Open · day 2', 'megaphone')}{bd('b-bad', '14 cases in 7 days')}{prio(1)}</div>
{kv([('Root cause (suspected)', '<b>Agent AG-77 deductions</b> at the cash-out point'), ('Area', 'Branch A · Streets 4, 6, 7'), ('Rule', 'E8 — 10+ similar complaints in 7 days'), ('Task force', 'Kumar Raj · Rahim Yusof (Integrity) · Lee Mei Ling'), ('Linked', '<a href="../integrity/case.html">INV-58</a> · F-303 · C-1042 · C-1038')])}''', tone='warning', actions=f'<a class="btn btn-secondary" href="task-force.html">{ic("users")} Assign task force</a><a class="btn btn-primary" href="#modal-bulk">{ic("send")} Message all affected</a>')}
{card('Linked cases (5 of 14 shown)', table(['Case', 'Person', 'Filed', 'Priority', 'Timer'], inc_rows), flush=True)}</div>
<div class="stack-lg">{card('Where it happened', branch_map('cmp', vals={'A': 38, 'B': 12, 'C': 17, 'D': 6}, targets={b: 'overview.html' for b in 'ABCD'}, pins=[(100, 90, 'Agent AG-77 cash-out point', '../integrity/case.html')]), flush=True)}
{card('Next steps', timeline([('done', 'Incident created automatically', '18 Nov', 'Rule E8'), ('done', 'Integrity Unit started INV-58', '19 Nov', None), ('current', 'Agent AG-77 suspended', '20 Nov', 'Directed by Kumar Raj'), ('todo', 'Re-credit affected people', 'Due 24 Nov', None)], 'timeline-compact'))}</div></div>
''', title='Incidents', subtitle='Groups of related complaints · 1 open', crumbs=[('Overview', 'overview.html'), ('Incidents', None)], active='incidents.html',
 modals=modal('modal-bulk', 'Message all affected', form('incidents.html#bulk-done', txt('Message (sent by SMS and in the app)', 'bm', value='We know some people received less than 500.00 on 17 Nov at a cash-out point. We are investigating and will return any missing money. Do not give money to anyone. Reply in the app to report a problem.', rows=5) + f'<p class="small muted">14 people will receive this message in their language.</p><div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">{ic("send")} Send to 14 people</button></div>')))

# ================================================================ R6 Pipeline
pipe_rows = [
 ['<a class="row-link" href="../hq/sanction-detail.html">S-2026-0441</a>', 'Household Aid · Nov', '8,400,000.00', '0.00', '0.00', '0.00', '8,050,000.00', '7,900,000.00', bd('b-bad', 'Branch A · 9 days', 'alert'), acts([('eye', 'Open sanction', '../hq/sanction-detail.html')])],
 ['<a class="row-link" href="../hq/sanction-detail.html">S-2026-0443</a>', 'Education Aid · Term 4', '1,100,000.00', '0.00', '180,000.00', '0.00', '0.00', '0.00', bd('b-warn', 'Branch A · day 2 of 3', 'clock'), acts([('send', 'Notify holder', '#act-notify', 'warn')])],
 ['<a class="row-link" href="../hq/sanction-detail.html">S-2026-0440</a>', 'Disability Allowance · Nov', '1,200,000.00', '0.00', '0.00', '0.00', '1,180,000.00', '1,150,000.00', bd('b-ok', '2 days', 'check'), acts([('eye', 'Open sanction', '../hq/sanction-detail.html')])]]
desktop('district/pipeline.html', R, 'R6', 'Fund pipeline', f'''
{card('Money at each step · District East', table(['Sanction', 'Scheme', 'Sanctioned', 'At region', 'At district / branch', 'Held (not yet paid)', 'Paid to banks', 'Confirmed full', 'Days held', ''], pipe_rows, num=(2, 3, 4, 5, 6, 7), rowcls=['row-hot', '', ''], cls='table-compact'), flush=True)}
{card('S-2026-0441 by branch', table(['Branch', 'Received', 'Paid to banks', 'Days held', 'Limit', 'Confirmed full (people)'], [
 ['Branch A · Lee Mei Ling', '2,100,000.00', '2,100,000.00', bd('b-bad', '9 days', 'alert'), '3', '62%'], ['Branch B · Tan Wei Jie', '2,400,000.00', '2,400,000.00', bd('b-ok', '2 days'), '3', '88%'],
 ['Branch C · Rosnah Ali', '2,100,000.00', '2,100,000.00', bd('b-ok', '3 days'), '3', '81%'], ['Branch D · David Chong', '1,800,000.00', '1,800,000.00', bd('b-ok', '1 day'), '3', '93%']], num=(1, 2, 5), rowcls=['row-hot', '', '', '']), actions='<a class="btn btn-sm btn-primary" href="#act-notify">Notify holder</a>', flush=True)}
<div class="callout">{ic('scale')}<div>Each level must forward or spend what it receives within <b>3 working days</b>. Longer holding raises <b>RF02</b> and notifies the next level.</div></div>
''', title='Fund pipeline', subtitle='Where each sanction is right now, with days held', crumbs=[('Overview', 'overview.html'), ('Fund pipeline', None)], active='pipeline.html')

# ================================================================ R7 Flags
FLAG_ROWS = [
 ('F-301', 'RF02 Money held too long (9 days, limit 3)', 'Branch A', '2,100,000.00', 'Kumar Raj', 'assigned'),
 ('F-302', 'RF04 Low confirmation (62% vs 85% avg)', 'Branch A', '—', 'Kumar Raj', 'assigned'),
 ('F-303', 'RF09 Many withdrawals at one agent in minutes', 'Agent AG-77, Branch A', '41,200.00', 'Rahim Yusof', 'investigating'),
 ('F-304', 'RF05 One bank account used by 6 beneficiaries', 'Branch C', '3,000.00', 'Rahim Yusof', 'new'),
 ('F-305', 'RF06 Beneficiary matches death record', 'Branch D', '1,500.00', 'David Chong', 'new'),
 ('F-306', 'RF08 Same photo used for 3 inspections', 'District West', '24,000.00 (HSG)', 'Rahim Yusof', 'new')]
FS = {'assigned': ('b-progress', 'Assigned', 'user'), 'investigating': ('b-escalated', 'Investigating', 'search'), 'new': ('b-new', 'New', 'star')}
flag_tbl = table(['Flag', 'Rule', 'Unit', 'Amount', 'Owner', 'Status', 'Actions'], [
    [f'<b>{f}</b>', r, u, a, o, bd(FS[s][0], FS[s][1], FS[s][2]),
     acts([('user-check', 'Assign', '#act-assign'), ('search', 'Open investigation', '../integrity/case.html', 'primary'), ('x', 'Dismiss', '#modal-dismiss')])]
    for f, r, u, a, o, s in FLAG_ROWS], num=(3,), wrap=(1,))
desktop('district/flags.html', R, 'R7', 'Red flags', f'''
<div class="toolbar-card"><form class="toolbar" action="flags.html"><div class="field">{sel('Rule', 'rl', ['All rules', 'RF02 Holding', 'RF04 Confirmation', 'RF05 Bank account', 'RF06 Death record', 'RF08 Photo', 'RF09 Withdrawals'])}</div><div class="field">{sel('Status', 'fs', ['All', 'New', 'Assigned', 'Investigating'])}</div><div class="field">{sel('Unit', 'fu', ['All units', 'Branch A', 'Branch C', 'Branch D', 'District West'])}</div><span class="spacer"></span><button class="btn btn-secondary" type="submit">{ic('filter')} Apply</button></form></div>
{card('14 red flags in District East (6 shown)', flag_tbl + pagination('Showing 1–6 of 14', (1, 2, 3)), flush=True)}
<div class="callout">{ic('info')}<div>Red flags are raised automatically. Each one needs an owner, a next action and a deadline. Dismissing needs a written reason that is saved for audit.</div></div>
''', title='Red flags', subtitle='Automatic warnings that something looks wrong', crumbs=[('Overview', 'overview.html'), ('Red flags', None)], active='flags.html',
 modals=modal('modal-dismiss', 'Dismiss red flag', form('flags.html', sel('Reason', 'dr', ['Explained — legitimate reason', 'Data error corrected', 'Duplicate of another flag', 'Other']) + txt('Explanation (saved for audit)', 'dx', rows=3, req=True) + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Dismiss flag</button></div>')))

# ================================================================ R8 Inspection
desktop('district/inspection.html', R, 'R8', 'Order inspection', f'''
{facts([('District', 'District East'), ('Linked incident', '<a href="incidents.html">INC-07</a>'), ('Linked flags', '<a href="flags.html">F-301 · F-303</a>'), ('Ordered by', 'Kumar Raj · L3'), ('Date', '20 Nov 2026')])}
{fform('overview.html#insp',
  fsec('What to inspect', 'target',
       sel('Inspection type', 'it', ['Household cash check', 'Cash-out point check', 'Project and works check', 'Bank account cluster check', 'List verification'], req=True)
       + sel('Target', 'tg', ['Branch A — sample of households', 'Branch A — cash-out points', 'Branch C — bank account cluster', 'District West — project photos'], req=True)
       + sel('Sample method', 'sm', ['Random', 'Risk-based (flags first)', 'Everyone affected by INC-07']) + sel('Sample size', 'ss', ['25 households', '50 households', '100 households'])
       + inp('Period covered — from', 'pf', type='date', value='2026-11-14') + inp('Period covered — to', 'pt', type='date', value='2026-11-20')
       + wide(txt('Reason for the inspection', 'rs', value='Confirm how much cash people actually received on 17 Nov and whether anyone was charged a fee. Linked to incident INC-07 and flag F-303.', rows=3, req=True)))
  + fsec('Who and when', 'users',
       sel('Assign field team', 'ft', ['Branch A field team (Zul Ismail + 2)', 'District field pool'], req=True) + sel('Team lead', 'tl', ['Zul Ismail', 'Another field officer']) + inp('Start date', 'sd', type='date', value='2026-11-21')
       + inp('Due date', 'dd', type='date', value='2026-11-24', req=True) + sel('Priority', 'ip', ['High', 'Normal', 'Urgent — 24 hours']) + sel('Report to', 'rt', ['District officer', 'District officer and Integrity Unit']))
  + fsec('What the team must collect', 'clipboard',
       checkbox('Amount of cash received', 'k1', True) + checkbox('Whether anyone asked for money', 'k2', True) + checkbox('Name or number of the agent', 'k3', True) + checkbox('Receipt or slip, if any', 'k4', True)
       + checkbox('Geo-tagged photo of the cash-out point', 'k5', True) + checkbox('Person’s OTP sign-off', 'k6', True) + checkbox('Bank withdrawal evidence', 'k7') + checkbox('Neighbour confirmation', 'k8'))
  + fsec('Notifications', 'bell', checkbox('Tell the Integrity Unit (Rahim Yusof)', 'n1', True) + checkbox('Tell the Office head of the branch', 'n2', True) + checkbox('Tell the Regional director', 'n3') + checkbox('Pre-announce to people in the sample by SMS', 'n4', True)),
  f'<button class="btn btn-primary" type="submit">{ic("target")} Create inspection</button><a class="btn btn-ghost" href="overview.html">Cancel</a><span class="small muted" style="margin-left:auto">{ic("info", "ic-sm")} Field tasks are created with a deadline. Results come back to you and the Integrity Unit.</span>')}
''', title='Order inspection', subtitle='Create field tasks with a deadline', crumbs=[('Overview', 'overview.html'), ('Order inspection', None)], active='inspection.html')

# ================================================================ R9 Reports
reports = [('Sanction-to-confirmation', 'From approval to the person’s answer, by step and area', 'file'), ('Fund pipeline', 'Money at each level and days held', 'route'), ('SLA performance', 'On-time rates, breaches and extensions', 'clock'), ('Escalations', 'Cases escalated, by level and reason', 'chevrons-up'), ('Satisfaction', 'Ratings and reopen rates', 'star'), ('Exclusion', 'People removed or rejected, with rules cited', 'user-x')]
desktop('district/reports.html', R, 'R9', 'Reports', '<div class="grid-3">' + ''.join(card(t, f'<p class="small muted">{d}</p>', icon=i, footer=f'<a class="btn btn-sm btn-primary" href="#act-generate">Generate</a><a class="btn btn-sm btn-secondary" href="#act-schedule">{ic("calendar")} Schedule</a>') for t, d, i in reports) + '</div>',
 title='Reports', subtitle='Standard reports for District East', crumbs=[('Overview', 'overview.html'), ('Reports', None)], active='reports.html')

# ================================================================ R10 Weekly review
desktop('district/review.html', R, 'R10', 'Weekly review', f'''
<div class="card"><div class="card-body">{timeline([
 ('problem', '1 · Escalations at my level (9)', 'C-1042 P1 · C-1038 P1 · C-1018 · +6', 'Decision needed on C-1018 (housing project). Add a note below.', 'chevrons-up'),
 ('problem', '2 · Incident INC-07', '14 cases · AG-77 suspended', 'Confirm re-credit plan (due 24 Nov) and customer message.', 'megaphone'),
 ('warn', '3 · Red flags (14)', 'F-301 · F-302 need explanation from Branch A', 'Assign follow-up to Lee Mei Ling.', 'zap'),
 ('current', '4 · Funds held too long', 'Branch A · 9 days', 'Ask Branch A to explain by 21 Nov.', 'banknote')])}
<hr>{form('review.html', txt('Decisions made', 'dec', ph='Write the decisions for each item…', rows=4) + f'<div class="field-row">{sel("Follow-up owner", "fo", ["Lee Mei Ling", "Rahim Yusof", "Wong Kar Seng"])}{inp("Due", "fd", type="date", value="2026-11-24")}</div><div class="row"><button class="btn btn-primary" type="submit">{ic("check")} Record decision</button><a class="btn btn-secondary" href="#act-assign-followup">{ic("plus")} Assign follow-up</a></div>')}</div></div>
''', title='Weekly review', subtitle='Auto-built agenda · Thursday 20 November 2026', crumbs=[('Overview', 'overview.html'), ('Weekly review', None)], active='review.html')

# ================================================================ Regional
RG = 'regional'
dist_bars = bar_chart([('District East', 86, '86%', 'warn'), ('District West', 91, '91%', 'good'), ('District Hill', 90, '90%', 'good')])
rg_prev = '<div class="list" style="box-shadow:none;border:0">' + ''.join(list_item('chevrons-up', f'{c} · {CASES[c]["cat"]}', f'{CASES[c]["person"]} · due {CASES[c]["due"]}', href='escalations.html', tone='warning', end=timer_mini(CASES[c]['pct'])) for c in ['C-1019', 'C-1013', 'C-1011']) + '</div>'
desktop('regional/overview.html', RG, 'RG1', 'Regional overview', f'''
<div class="kpi-row">{kpi('3', 'Districts', icon='building')}{kpi('24.6M', 'Sanctioned', icon='file')}{kpi('89%', 'Confirmed full', tone='warning', icon='check-circle')}{kpi('402', 'Open cases', icon='flag')}{kpi('6', 'At my level', tone='warning', icon='chevrons-up', href='escalations.html')}{kpi('38', 'Overdue', tone='danger', icon='clock')}</div>
<div class="grid-3">{card('Confirmed full by district', dist_bars + '<p class="small muted mt-3">Click-through uses District East as the worked example.</p>', actions='<a class="btn btn-sm btn-ghost" href="../district/overview.html">District East</a>')}
{card('Escalations at Level 4 (6)', rg_prev, actions='<a class="btn btn-sm btn-primary" href="escalations.html">Open all</a>', flush=True)}
{card('Late cases', f'<div class="kpi-value" style="color:var(--c-danger)">38</div><p class="small muted">cases are overdue across Region North.</p><div class="mt-3">{bar_chart([("District East", 37, "14", "bad"), ("District West", 29, "11", "warn"), ("District Hill", 34, "13", "warn")])}</div><div class="callout warn mt-3">{ic("send")}<div>Directions with a deadline were sent to the three District officers. <a href="escalations.html"><b>Open escalations</b></a></div></div>', tone='danger')}</div>
<div class="callout">{ic('info')}<div>The links in the sidebar below <b>Overview</b> open the District East pages as a worked example. Every district has the same screens.</div></div>
''', title='Region North', subtitle='Good morning, Dr Farid Hassan · Thursday 20 November 2026', actions=f'<a class="btn btn-primary" href="escalations.html">{ic("chevrons-up")} Escalations (6)</a>', active='overview.html')

RG_IDS = ['C-1019', 'C-1013', 'C-1011', 'C-1016', 'C-1024']
rg_drawers = ''.join(drawer(c, '../district/inspection.html', '../supervisor/direct.html', 'escalations.html', 'L5 HQ director') for c in RG_IDS + ['C-1029'])
rg_rows = []
for c in RG_IDS:
    r = case_row(c)
    r.append(acts([('eye', 'Open case', '../officer/case-detail.html'), ('chevrons-up', 'Actions', f'#d-{c}', 'primary')]))
    rg_rows.append(r)
c29 = case_row('C-1029')
c29[5] = bd('b-grey', 'Moved to L5', 'arrow-up'); c29[4] = lvl(5)
c29.append(f'<span class="small muted">History: breached L1, L2, L3, L4</span>')
rg_rows.append(c29)
desktop('regional/escalations.html', RG, 'RG2', 'Regional escalations', f'''
{alert('success', '<b>Done.</b> The action was recorded on the case.', id='reassigned')}
<div class="callout warn">{ic('chevrons-up')}<div><b>6 cases at Level 4.</b> The last row shows C-1029 for reference: it breached L1 to L4 and is now owned by the HQ director.</div></div>
{card('Cases at Level 4 — Region North', table(CASE_HEADERS + ['Owner', ''], rg_rows, wrap=(2,), rowcls=['', '', '', '', '', 'row-hot']), flush=True)}
''', title='Escalations at my level', subtitle='Cases escalated to Level 4', crumbs=[('Overview', 'overview.html'), ('Escalations', None)], active='escalations.html',
 modals=rg_drawers + reassign_modal('escalations.html') + escalate_modal('escalations.html', 'L5 HQ director'))
