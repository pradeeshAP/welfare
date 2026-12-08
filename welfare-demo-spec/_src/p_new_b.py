"""Added screens, part B: officer, office head, district, region, HQ, finance (found missing in the review)."""
from kit import *

# ================================================================ OFFICER
desktop('officer/new-case.html', 'officer', 'O15', 'Log a new case', f'''
{facts([('Person', 'Siti Aminah'), ('ID', '<span class="mask">******-**-5521</span>'), ('Branch', 'Branch A'), ('Open cases', '1 (C-1042)'), ('Identity', badge('verified', 'Checked at counter'))])}
{fform('cases.html#created',
  fsec('How it arrived', 'inbox', sel('Channel', 'nc-ch', ['Counter (walk-in)', 'Phone call', 'Letter', 'Community agent', 'Field visit'], req=True) + inp('Date and time received', 'nc-dt', type='date', value='2026-11-20', req=True)
       + sel('Language used', 'nc-lg', ['English', 'Language 2', 'Language 3', 'Language 4']) + sel('How was identity checked?', 'nc-id', ['ID card seen', 'OTP to registered phone', 'Fingerprint', 'Not checked yet']))
  + fsec('What happened', 'flag', sel('Category', 'nc-cat', ['Money not received', 'Received less', 'Payment delayed', 'Payment failed', 'Wrongly removed / rejected', 'Wrong details', 'Project / work not done', 'Staff behaviour / service', 'Information / suggestion'], req=True)
       + sel('Linked payment', 'nc-pay', ['Household Aid · Nov 2026 · 500.00', 'Household Aid · Oct 2026 · 500.00', 'No linked payment'])
       + inp('Expected amount', 'nc-ex', value='500.00') + inp('Received amount', 'nc-rc', value='300.00')
       + wide(txt('Description in the person’s words', 'nc-ds', rows=3, req=True, ph='What did they say happened?')))
  + fsec('Priority and privacy', 'shield-check', sel('Priority (suggested by the category)', 'nc-pr', ['P2 High — answer within 1 working day', 'P1 Critical', 'P3 Medium', 'P4 Low'])
       + checkbox('The person asked to protect their identity', 'nc-pi') + checkbox('Money was demanded or a threat was made (opens a critical case)', 'nc-cr') + checkbox('The person agrees to be contacted by SMS and phone', 'nc-co', True)
       + checkbox('Vulnerable person (older, disabled or ill) — raises priority by one', 'nc-vu'))
  + fsec('Proof', 'paperclip', wide(docgrid([docrow('Photo or scan of what the person brought', 'Optional'), docrow('Bank message or receipt', 'Optional')]))),
  f'<button class="btn btn-primary" type="submit">{ic("check")} Create case</button><a class="btn btn-ghost" href="beneficiary.html">Cancel</a><span class="small muted" style="margin-left:auto">{ic("info", "ic-sm")} A receipt with the case number and answer-by date is sent to the person.</span>')}
''', title='Log a new case', crumbs=[('Home', 'home.html'), ('Beneficiary search', 'beneficiary.html'), ('New case', None)], active='beneficiary.html')

desktop('officer/request-extension.html', 'officer', 'O16', 'Request an extension', f'''
{facts([('Case', '<a href="case-detail.html">C-1051</a>'), ('Person', 'Rahman Ali'), ('Priority', prio(2)), ('Level', 'L1 · 3 days'), ('Due', 'Today 17:00')])}
<div class="card"><div class="card-body">{timer(85, 'Due today 17:00', 'At risk')}</div></div>
{fform('case-detail.html#ext-sent',
  fsec('What you need', 'clock', sel('Extra time', 'ex-len', ['+1 day (within the 50% limit)', '+0.5 day'], req=True) + inp('New due date', 'ex-due', type='date', value='2026-11-21', readonly=True)
       + sel('Reason', 'ex-rs', ['Waiting for the person’s new bank details', 'Waiting for Finance', 'Waiting for a field visit', 'Waiting for a document', 'Other'], req=True)
       + wide(txt('Explain in a few words (the person will see this)', 'ex-tx', rows=3, req=True, ph='For example: the bank letter arrives tomorrow morning.')))
  + fsec('Rules that apply', 'shield-check', wide(f'<div class="callout warn">{ic("alert")}<div><b>One extension per level, up to 50% of that level’s time.</b> The reason is shown to the person. The extension does not remove a breach if you miss the new date.</div></div>')
       + checkbox('I have told the person why', 'ex-ct', True) + checkbox('Copy the Office head', 'ex-cc', True)),
  f'<button class="btn btn-primary" type="submit">{ic("send")} Send to the Office head</button><a class="btn btn-ghost" href="case-detail.html">Cancel</a>')}
''', title='Request an extension', crumbs=[('Home', 'home.html'), ('My cases', 'cases.html'), ('C-1051', 'case-detail.html'), ('Extension', None)], active='cases.html')

DAYS = [('Mon 17', []), ('Tue 18', []), ('Wed 19', []), ('Thu 20 · today', [('clock', 'C-1051 due 17:00', 'danger'), ('clock', 'C-1044 due 16:00', 'danger'), ('map-pin', 'Field visit · Zul Ismail', 'accent'), ('calendar', 'Office review meeting 15:00', '')]),
        ('Fri 21', [('clock', 'C-1049 due', 'warning'), ('clock', 'C-1042 L3 deadline 17:00', 'warning')]), ('Mon 24', [('map-pin', 'Visit · Fatimah Hassan', 'accent'), ('calendar', 'Appointment · Branch A counter 10:00', '')])]
def dcol(d, items):
    body = ''.join(f'<div class="list-item" style="padding:10px 12px;min-height:0"><span class="li-ic tone-{t or "accent"}" style="width:30px;height:30px;font-size:16px">{ic(i)}</span><div class="li-main"><div class="li-title" style="font-size:12.5px">{x}</div></div></div>' for i, x, t in items) or '<p class="small muted" style="padding:var(--s3)">Nothing scheduled</p>'
    return f'<div class="card"><div class="card-header" style="padding:10px 14px"><b class="small">{d}</b></div><div class="list" style="box-shadow:none;border:0">{body}</div></div>'
desktop('officer/calendar.html', 'officer', 'O17', 'My schedule', f'''
<div class="grid-3">{''.join(dcol(d, i) for d, i in DAYS[3:])}</div>
{card('Earlier this week', '<p class="small muted">Tue 18: 3 cases acknowledged. Wed 19: 2 reminders (50%) sent, 1 at-risk alert.</p>', icon='calendar')}
''', title='My schedule', crumbs=[('Home', 'home.html'), ('My schedule', None)], active='calendar.html',
 actions=f'<a class="btn btn-secondary" href="#act-export">{ic("download")} Export</a><a class="btn btn-primary" href="field-visit.html">{ic("plus")} Field visit</a>')

# ================================================================ OFFICE HEAD
TEAM = [('Aisyah Rahman', 'AR', 1, 12, 3, 1, '91%', '4.4', bd('b-ok', 'Working', 'check')), ('Daniel Tan', 'DT', 3, 7, 1, 0, '95%', '4.5', bd('b-ok', 'Working', 'check')),
        ('Priya Nair', 'PN', 2, 15, 4, 2, '78%', '3.9', bd('b-bad', 'Overloaded', 'alert')), ('Hafiz Omar', 'HO', 4, 4, 0, 0, '97%', '4.6', bd('b-warn', 'Leave from 24 Dec', 'calendar'))]
desktop('supervisor/team.html', 'supervisor', 'S10', 'Team and workload', f'''
{alert('success', '<b>4 cases reassigned.</b> Both officers and the people were told. Timers keep running.', id='moved')}
<div class="kpi-row">{kpi('4', 'Officers', icon='users')}{kpi('38', 'Open cases', icon='flag')}{kpi('3', 'Breaches (30 days)', tone='danger', icon='alert')}{kpi('1', 'On leave soon', tone='warning', icon='calendar')}</div>
{card('Case officers', table(['Officer', 'Open cases', 'At risk', 'Breaches', 'On time', 'Rating', 'Status', ''], [[f'<span class="cell-person">{avatar(i, n)}<b>{nm}</b></span>', f'<b>{o}</b>', r, b, ot, rt, st, acts([('eye', 'Open officer', 'officer.html'), ('users', 'Reassign cases', '#modal-reassign'), ('message', 'Message', '../officer/messages.html')])] for nm, i, n, o, r, b, ot, rt, st in TEAM], num=(1, 2, 3, 4, 5)), flush=True)}
{side_by_side(card('Load', bar_chart([(nm, round(o * 100 / 15), str(o), 'bad' if o > 14 else 'good' if o < 6 else '') for nm, i, n, o, r, b, ot, rt, st in TEAM]), icon='chart'),
  card('Suggestion', f'<div class="callout warn">{ic("alert")}<div><b>Priya Nair has 15 open cases and 2 breaches.</b> Moving 4 cases to Hafiz Omar (4 open) balances the team before he goes on leave on 24 Dec.</div></div><a class="btn btn-primary btn-block mt-3" href="#modal-reassign">{ic("users")} Reassign cases</a>', icon='target'))}
''', title='Team and workload', crumbs=[('Home', 'home.html'), ('Team and workload', None)], active='team.html',
 modals=modal('modal-reassign', 'Reassign cases', form('team.html#moved', sel('From', 'tr-f', ['Priya Nair · 15 open']) + sel('To', 'tr-t', ['Hafiz Omar · 4 open · lightest load', 'Daniel Tan · 7 open']) + inp('How many cases', 'tr-n', type='number', value='4') + txt('Reason', 'tr-r', rows=2)
   + '<p class="small muted">Timers keep running. Both officers and the people are told.</p><div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Reassign</button></div>')))

desktop('supervisor/officer.html', 'supervisor', 'S11', 'Officer detail', f'''
{alert('success', '<b>Coaching note saved.</b> Priya Nair can see it in her performance page.', id='coach')}
<div class="card"><div class="card-body row">{avatar('PN', 2, 'avatar-xl')}<div class="spacer"><h2>Priya Nair</h2><p class="muted small">Case officer · Branch A · reports to you</p><div class="row-wrap mt-2">{bd('b-bad', 'Overloaded', 'alert')}{bd('b-progress', 'Deputy: Daniel Tan')}</div></div><a class="btn btn-primary" href="team.html#modal-reassign">{ic('users')} Reassign cases</a></div></div>
<div class="kpi-row">{kpi('15', 'Open cases', tone='danger', icon='flag')}{kpi('4', 'At risk', tone='warning', icon='alert')}{kpi('2', 'Breaches (30 days)', tone='danger', icon='x-circle')}{kpi('78%', 'On time', tone='warning', icon='clock')}{kpi('3.9', 'Rating', icon='star')}</div>
<div class="grid-main">{card('Her cases', case_mini(['C-1046', 'C-1048', 'C-1050', 'C-1033', 'C-1056']), flush=True)}
<div class="stack-lg">{card('Breaches', timeline([('problem', 'C-1033 missed L1 deadline', '17 Nov', 'Moved to you (L2).', 'x'), ('problem', 'C-1056 missed L1 deadline', '18 Nov', 'Moved to you (L2).', 'x')], 'timeline-compact'))}
{card('Coaching note', form('officer.html#coach', txt('Note (she can see it)', 'cn', rows=3, ph='What went well? What should change?') + f'<button class="btn btn-secondary mt-3" type="submit">{ic("check")} Save note</button>'))}</div></div>
''', title='Priya Nair', crumbs=[('Home', 'home.html'), ('Team', 'team.html'), ('Priya Nair', None)], active='team.html')

# ================================================================ DISTRICT
desktop('district/branch.html', 'district', 'R11', 'Branch detail', f'''
{facts([('Branch', 'Branch A'), ('Head', 'Lee Mei Ling'), ('People on the list', '4,200'), ('Officers', '4'), ('Open cases', '38')])}
<div class="kpi-row">{kpi('62%', 'Confirmed full', tone='danger', icon='check-circle', trend=('down', '24 pts below district'))}{kpi('82%', 'On time', tone='warning', icon='clock')}{kpi('3', 'Breaches', tone='danger', icon='alert')}{kpi('9 days', 'Funds held (limit 3)', tone='danger', icon='banknote')}{kpi('3.6', 'Satisfaction', icon='star')}</div>
<div class="grid-main"><div class="stack-lg">{card('Confirmed full by week', col_chart([('W44', '81%', 81), ('W45', '78%', 78), ('W46', '70%', 70), ('W47', '62%', 62)]), icon='chart')}
{card('Open cases at risk', case_mini(['C-1044', 'C-1051', 'C-1046']), actions='<a class="btn btn-sm btn-secondary" href="../supervisor/cases.html">All cases</a>', flush=True)}</div>
<div class="stack-lg">{card('Red flags', '<div class="list" style="box-shadow:none;border:0">' + list_item('zap', 'F-301 · Money held too long', '9 days (limit 3)', href='flags.html', tone='danger') + list_item('zap', 'F-302 · Low confirmation', '62% vs 85%', href='flags.html', tone='warning') + '</div>', flush=True)}
{card('Next steps', f'<div class="stack"><a class="btn btn-primary btn-block" href="inspection.html">{ic("target")} Order inspection</a><a class="btn btn-secondary btn-block" href="pipeline.html">{ic("route")} See fund pipeline</a><a class="btn btn-secondary btn-block" href="#act-notify">{ic("send")} Notify the holder</a></div>')}</div></div>
''', title='Branch A', crumbs=[('Overview', 'overview.html'), ('Branch ranking', 'ranking.html'), ('Branch A', None)], active='ranking.html')

desktop('district/task-force.html', 'district', 'R12', 'Assign a task force', f'''
{facts([('Incident', 'INC-07'), ('Cluster', '14 “received less” cases'), ('Area', 'Branch A · Streets 4, 6, 7'), ('Linked', 'INV-58 · F-303')])}
{fform('incidents.html#tf-done',
  fsec('Team', 'users', sel('Lead', 'tf-l', ['Kumar Raj · District officer', 'Lee Mei Ling · Branch A head'], req=True) + sel('Integrity', 'tf-i', ['Rahim Yusof · Integrity Unit']) + sel('Finance', 'tf-f', ['Wong Kar Seng · Finance']) + sel('Field team', 'tf-fl', ['Zul Ismail + 1 officer', 'Two field officers'])
       + sel('Call centre', 'tf-c', ['Ahmad Faizal · 10 check-in calls', 'None']) + inp('Start', 'tf-s', type='date', value='2026-11-20'))
  + fsec('Goals and reporting', 'target', wide(txt('Objectives', 'tf-o', value='Find every person deducted at the cash-out point, return the missing money by 24 Nov, and secure evidence for the Integrity Unit.', rows=3, req=True))
       + sel('Report back', 'tf-r', ['Every day 17:00', 'Every 2 days', 'Weekly']) + inp('Finish by', 'tf-e', type='date', value='2026-11-27') + checkbox('Tell the people affected', 'tf-p', True) + checkbox('Notify HQ director and leadership', 'tf-n', True)),
  f'<button class="btn btn-primary" type="submit">{ic("check")} Assign task force</button><a class="btn btn-ghost" href="incidents.html">Cancel</a>')}
''', title='Assign a task force', crumbs=[('Overview', 'overview.html'), ('Incidents', 'incidents.html'), ('Task force', None)], active='incidents.html')

INSP = [('INS-31', 'Branch A · cash-out point AG-77', 'Money held and deductions', '24 Nov', 'Zul Ismail + 1', bd('b-progress', 'In progress', 'clock')), ('INS-30', 'Branch A · 40 households', 'Low confirmation (F-302)', '22 Nov', 'Zul Ismail', bd('b-warn', 'Due soon', 'clock')),
        ('INS-28', 'House repair · Village 12', 'Stage 2 quality', '18 Nov', 'Field team 2', bd('b-ok', 'Done', 'check')), ('INS-27', 'Branch C · bank window', 'Delays', '12 Nov', 'Field team 1', bd('b-ok', 'Done', 'check'))]
desktop('district/inspections.html', 'district', 'R13', 'Inspections', f'''
<div class="kpi-row">{kpi('2', 'Open', icon='target')}{kpi('1', 'Due this week', tone='warning', icon='clock')}{kpi('2', 'Done this month', tone='success', icon='check-circle')}</div>
{card('Inspections ordered', table(['Inspection', 'Target', 'Reason', 'Due', 'Team', 'Status', ''], [[f'<b>{a}</b>', b, c, d, e, f, acts([('eye', 'Open result', 'inspection.html')])] for a, b, c, d, e, f in INSP], wrap=(1, 2)), actions=f'<a class="btn btn-sm btn-primary" href="inspection.html">{ic("plus")} Order inspection</a>', flush=True)}
''', title='Inspections', crumbs=[('Overview', 'overview.html'), ('Inspections', None)], active='inspections.html')

# ================================================================ REGION
desktop('regional/ranking.html', 'regional', 'RG3', 'District ranking', f'''
{card('Districts ranked by composite score · Region North', table(['Rank', 'District', 'Confirmed full', 'On time', 'Breaches', 'Held days', 'Satisfaction', 'Score', 'Trend'], [
 ['1', '<b>District Hill</b> · Aziz Karim', '91%', '93%', '2', '2', '4.3', '<b>89</b>', bd('b-ok', 'Up', 'trending-up')],
 ['2', '<b>District West</b> · Mei Tan', '88%', '90%', '4', '2', '4.1', '<b>84</b>', bd('b-grey', 'Flat', 'minus')],
 ['3', '<b>District East</b> · Kumar Raj', '84%', '88%', '6', '9', '3.9', '<b>73</b>', bd('b-bad', 'Down', 'trending-down')]], num=(2, 3, 4, 5, 6, 7), rowcls=['', '', 'row-hot']), actions='<a class="btn btn-sm btn-secondary" href="#act-sort">Sort</a><a class="btn btn-sm btn-secondary" href="#act-export">' + ic('download') + ' Export</a>', flush=True)}
<div class="callout bad">{ic('alert-circle')}<div><b>District East is lowest.</b> Branch A holds funds 9 days and has 62% confirmation. <a href="../district/ranking.html"><b>See its branches</b></a></div></div>
''', title='District ranking', crumbs=[('Overview', 'overview.html'), ('District ranking', None)], active='ranking.html')

# ================================================================ HQ
AREAS = [('Region South · flood area', True, 'Since 18 Nov 08:00'), ('Region North', False, ''), ('Region Central', False, '')]
desktop('hq/emergency.html', 'hq', 'H11', 'Emergency mode', f'''
{alert('success', '<b>Emergency mode is on</b> for Region South. Timers now count in hours and leadership gets a digest every 6 hours.', id='activated')}
<div class="grid-main"><div class="stack-lg">
{card('Areas', '<div class="list" style="box-shadow:none;border:0">' + ''.join(list_item('alert' if on else 'map', n, since or 'Normal mode', tone='danger' if on else '', end=bd('b-bad', 'Emergency', 'alert') if on else bd('b-grey', 'Normal')) for n, on, since in AREAS) + '</div>', flush=True)}
{card('What changes in emergency mode', '<div class="stack" style="gap:var(--s2)">' + ''.join(f'<div class="row">{ic("check-circle", "ic-sm")}<span class="small">{x}</span></div>' for x in ['Emergency aid is the first category people see and starts at Level 2', 'Timers count in hours — 24 hours per level', 'Leadership gets a digest every 6 hours', 'Counters can file cases in bulk for a whole street', 'Payments can be released in smaller, faster batches']) + '</div>', icon='zap')}</div>
{fform('emergency.html#activated', fsec('Switch on for an area', 'alert', sel('Area', 'em-a', ['Region Central', 'Region North', 'Region South (already on)'], req=True) + sel('Reason', 'em-r', ['Flood', 'Storm', 'Earthquake', 'Fire', 'Other'], req=True) + inp('Review on', 'em-d', type='date', value='2026-11-27') + wide(txt('Message to officers', 'em-m', rows=3, ph='What should staff do first?')) + inp('Enter your PIN to confirm', 'em-p', type='password', ph='• • • •', req=True)),
  f'<button class="btn btn-danger" type="submit">{ic("alert")} Switch on</button><a class="btn btn-ghost" href="dashboard.html">Cancel</a>')}</div>
''', title='Emergency mode', crumbs=[('Dashboard', 'dashboard.html'), ('Emergency mode', None)], active='emergency.html')

BUD = [('Household Aid', 620, 620, 600, 560, 90), ('Elderly Allowance', 300, 280, 280, 263, 94), ('Disability Allowance', 150, 140, 140, 130, 93), ('Education Aid', 100, 95, 95, 90, 95), ('Emergency Relief', 60, 25, 25, 22, 88), ('Housing Repair Grant', 60, 40, 30, 22, 85)]
desktop('hq/budget.html', 'hq', 'H12', 'Budget and funds', f'''
<div class="kpi-row">{kpi('1.29B', 'Budget 2026', icon='wallet')}{kpi('1.20B', 'Sanctioned', icon='file')}{kpi('1.17B', 'Released', icon='send')}{kpi('1.09B', 'Paid', icon='banknote')}{kpi('90M', 'Unspent', tone='warning', icon='coins')}</div>
{card('By scheme (millions)', table(['Scheme', 'Budget', 'Sanctioned', 'Released', 'Paid', 'Used', 'Confirmed full'], [[f'<b>{n}</b>', b, s, r, p, f'{round(p * 100 / b)}%', f'{c}%'] for n, b, s, r, p, c in BUD], num=(1, 2, 3, 4, 6)), actions=f'<a class="btn btn-sm btn-secondary" href="#act-export">{ic("download")} Export</a>', flush=True)}
<div class="callout">{ic('info')}<div>Housing Repair Grant is paid in stages, so “Paid” trails “Released”. Emergency Relief is drawn only when an emergency is declared.</div></div>
''', title='Budget and funds', crumbs=[('Dashboard', 'dashboard.html'), ('Budget', None)], active='budget.html')

desktop('hq/reports.html', 'hq', 'H13', 'Reports', f'''
{card('National reports', table(['Report', 'What it shows', ''], [[f'<b>{n}</b>', d, f'<span class="row-actions"><a class="btn btn-sm btn-primary" href="#act-generate">Generate</a><a class="btn btn-sm btn-secondary" href="#act-schedule">Schedule</a></span>'] for n, d in [('Sanction to confirmation', 'From approval to the person, by scheme and region'), ('Fund pipeline', 'Money at each level and days held'), ('SLA performance', 'On time, breaches and reopen by level'), ('Escalations', 'Cases that reached each level and why'), ('Satisfaction', 'Ratings and follow-up calls'), ('Recovery', 'Misused money found, recovered and re-credited')]], wrap=(1,)), flush=True)}
{side_by_side(card('Scheduled', '<div class="list" style="box-shadow:none;border:0">' + list_item('calendar', 'Sanction to confirmation', 'Monthly · first working day · to HQ team', end=bd('b-ok', 'Active')) + list_item('calendar', 'SLA performance', 'Weekly · Monday 07:30 · to Regional directors', end=bd('b-ok', 'Active')) + '</div>', flush=True),
  card('Ready to download', '<div class="list" style="box-shadow:none;border:0">' + list_item('file', 'Sanction to confirmation · Oct 2026', '01 Nov · 1.2 MB', end='<a class="btn btn-sm btn-ghost" href="#act-download">' + ic('download') + '</a>') + list_item('file', 'Fund pipeline · Q3 2026', '03 Oct · 0.8 MB', end='<a class="btn btn-sm btn-ghost" href="#act-download">' + ic('download') + '</a>') + '</div>', flush=True))}
''', title='Reports', crumbs=[('Dashboard', 'dashboard.html'), ('Reports', None)], active='reports.html')

# ================================================================ FINANCE
LINES = [('S*** A***', '****4521', '500.00', 'RC-90114', badge('credited')), ('R*** A***', '****7730', '500.00', 'AC01', badge('failed', 'Failed · account closed')), ('K*** S***', '****2210', '500.00', 'NM02', badge('failed', 'Failed · name mismatch')),
         ('T*** A*** K***', '****1177', '500.00', 'RC-90118', badge('credited')), ('O*** B*** H***', '****1984', '500.00', 'RC-90121', badge('credited')), ('L*** S*** L***', '****6305', '500.00', 'RC-90127', badge('credited'))]
desktop('finance/batch-detail.html', 'finance', 'FN6', 'Batch detail', f'''
{facts([('Batch', 'B-3302'), ('Sanction', '<a href="../hq/sanction-detail.html">S-2026-0441</a>'), ('Scheme', 'Household Aid · Nov'), ('Area', 'Branch A'), ('Sent', '17 Nov 06:00')])}
<div class="kpi-row">{kpi('4,200', 'People', icon='users')}{kpi('2,100,000.00', 'Sent', icon='send')}{kpi('2,094,000.00', 'Credited', tone='success', icon='check-circle')}{kpi('12', 'Failed (6,000.00)', tone='danger', icon='x-circle', href='returns.html')}</div>
<div class="grid-main">{card('Sample of lines (6 of 4,200)', table(['Person', 'Account', 'Amount', 'Bank code or ref', 'Result'], [list(l) for l in LINES], num=(2,)), actions='<a class="btn btn-sm btn-secondary" href="#act-export">' + ic('download') + ' Export all</a>', flush=True)}
<div class="stack-lg">{card('Steps', timeline([('done', 'Generated from the frozen list', '16 Nov', 'Checked by Wong Kar Seng'), ('done', 'Second checker approved', '16 Nov', 'Finance supervisor'), ('done', 'Signed and sent to the bank', '17 Nov 06:00', None), ('done', 'Bank results received', '17 Nov 11:30', '4,188 credited · 12 failed')], 'timeline-compact'))}
{card('Next', f'<a class="btn btn-primary btn-block" href="reconciliation.html">{ic("scale")} Open reconciliation</a><a class="btn btn-secondary btn-block mt-2" href="returns.html">{ic("refresh")} Fix the 12 failures</a>')}</div></div>
''', title='Batch B-3302', crumbs=[('Money', None), ('Payment batches', 'batches.html'), ('B-3302', None)], active='batches.html')
