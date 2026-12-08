"""Added screens, part C: integrity, audit, call centre, admin (found missing in the review)."""
from kit import *

# ================================================================ INTEGRITY
desktop('integrity/new.html', 'integrity', 'IN6', 'Open an investigation', f'''
{fform('inbox.html#opened',
  fsec('Where it came from', 'inbox', sel('Source', 'ni-s', ['Red flag', 'Citizen report', 'Audit finding', 'Leadership request', 'Own initiative'], req=True) + inp('Reference', 'ni-r', ph='e.g. F-303, C-1038, A-12') + sel('Rule or category', 'ni-c', ['RF02 Money held too long', 'RF09 Withdrawals at one agent', 'Money demanded', 'Fraud suspected', 'Other'])
       + sel('Severity', 'ni-v', ['Critical', 'High', 'Medium']))
  + fsec('Subject', 'user', sel('Subject type', 'ni-t', ['Cash-out agent', 'Officer', 'Office', 'Bank branch', 'Unknown']) + inp('Name or code', 'ni-n', ph='e.g. Agent AG-77') + sel('Area', 'ni-a', ['Branch A · District East', 'Branch B', 'Branch C', 'Branch D']) + inp('Amount suspected', 'ni-m', value='41,200.00')
       + wide(txt('What is alleged', 'ni-d', rows=3, req=True)))
  + fsec('Plan', 'clipboard', sel('Lead investigator', 'ni-l', ['Rahim Yusof'], req=True) + inp('First review by', 'ni-f', type='date', value='2026-11-21') + checkbox('Reporter identity is protected', 'ni-p', True) + checkbox('Notify District officer (without the reporter’s name)', 'ni-d3', True) + checkbox('Notify HQ director and leadership', 'ni-hq')
       + wide(docgrid([docrow('Evidence already held', 'Optional')]))),
  f'<button class="btn btn-primary" type="submit">{ic("shield")} Open investigation</button><a class="btn btn-ghost" href="inbox.html">Cancel</a>')}
''', title='Open an investigation', crumbs=[('Investigations', None), ('Inbox', 'inbox.html'), ('New', None)], active='new.html')

desktop('integrity/interview.html', 'integrity', 'IN7', 'Interview record', f'''
{facts([('Investigation', '<a href="case.html">INV-58</a>'), ('Task', 'Interview agent AG-77'), ('Status', bd('b-progress', 'In progress', 'clock')), ('Due', '22 Nov')])}
{fform('tasks.html#done',
  fsec('Who and when', 'users', inp('Person interviewed', 'iv-n', value='Agent AG-77', req=True) + sel('Role', 'iv-r', ['Subject', 'Witness', 'Complainant', 'Officer']) + inp('Date', 'iv-d', type='date', value='2026-11-21', req=True) + inp('Start time', 'iv-t', type='time', value='10:00')
       + inp('Place', 'iv-p', value='District East office, room 2') + inp('Interviewers', 'iv-i', value='Rahim Yusof + 1') + checkbox('Warned about rights and how the record will be used', 'iv-w', True) + checkbox('Interview recorded (with consent)', 'iv-c'))
  + fsec('Record', 'file', wide(txt('Key statements', 'iv-k', rows=5, req=True, ph='In their words where possible')) + wide(txt('Documents shown', 'iv-s', rows=2)) + sel('Credibility notes', 'iv-cr', ['Consistent with evidence', 'Partly consistent', 'Inconsistent', 'Not assessed']) + sel('Follow-up needed', 'iv-fu', ['None', 'Second interview', 'Bank records', 'Field visit']))
  + fsec('Sign-off', 'shield-check', wide(docgrid([docrow('Signed statement', 'Scan or photo of the signed page', req=True)])) + checkbox('The person read and agreed with the record', 'iv-a', True)),
  f'<button class="btn btn-primary" type="submit">{ic("check")} Save interview</button><a class="btn btn-ghost" href="tasks.html">Cancel</a>')}
''', title='Interview record', crumbs=[('Investigations', None), ('Tasks', 'tasks.html'), ('Interview', None)], active='tasks.html')

# ================================================================ AUDIT
desktop('audit/plan-new.html', 'audit', 'AU5', 'New audit plan', f'''
{fform('plans.html#planned',
  fsec('Scope', 'clipboard', inp('Plan name', 'ap-n', value='Education Aid Q4 sample', req=True) + sel('Scheme', 'ap-s', ['Household Aid', 'Elderly Allowance', 'Disability Allowance', 'Education Aid', 'Emergency Relief', 'Housing Repair Grant'], req=True) + sel('Period', 'ap-p', ['Q4 2026', 'Q3 2026', 'Q2 2026'])
       + sel('Area', 'ap-a', ['All regions', 'Region North', 'Region South', 'Region Central']) + sel('What to test', 'ap-t', ['Trail and balances', 'Confirmation vs bank', 'Complaints handling', 'List changes after freeze']))
  + fsec('Sample', 'filter', sel('Method', 'ap-m', ['Risk-based', 'Random', 'Both']) + inp('Sample size', 'ap-z', type='number', value='25') + inp('Confidence level (%)', 'ap-c', type='number', value='95') + checkbox('Include every red-flagged sanction', 'ap-f', True) + checkbox('Include cases reopened more than once', 'ap-r', True))
  + fsec('Team and timing', 'users', sel('Lead auditor', 'ap-l', ['Grace Lim']) + inp('Start', 'ap-st', type='date', value='2026-12-01') + inp('Finish', 'ap-en', type='date', value='2026-12-19') + sel('Report to', 'ap-rp', ['HQ director', 'Leadership office', 'Both'])),
  f'<button class="btn btn-primary" type="submit">{ic("check")} Create plan</button><a class="btn btn-ghost" href="plans.html">Cancel</a>')}
''', title='New audit plan', crumbs=[('Audit', None), ('Plans', 'plans.html'), ('New plan', None)], active='plans.html')

desktop('audit/finding-detail.html', 'audit', 'AU6', 'Finding detail', f'''
{alert('success', '<b>Response saved.</b> The owner’s action plan is now tracked.', id='saved')}
{facts([('Finding', 'A-12'), ('Risk', bd('b-bad', 'High')), ('Owner', 'Kumar Raj'), ('Due', '30 Nov'), ('Status', bd('b-warn', 'Open', 'clock'))])}
<div class="grid-main"><div class="stack-lg">
{card('Finding', '<h3 class="mb-2">Funds held beyond the limit at Branch A</h3><p class="small">Sanction S-2026-0441: 2,100,000.00 stayed at the office for 9 working days. The limit is 3. No reason was recorded on the trail and no red flag was explained within 2 days.</p>' + kv([('Criteria', 'Holding limit of 3 working days'), ('Cause', 'List frozen late; bank file waited for a second checker'), ('Effect', 'People were paid 9 days late'), ('Sample', 'A-12 of 25 sanctions tested')]), icon='flag')}
{card('Evidence', f'<div class="grid-3">{ph("Trail extract · S-2026-0441", "file")}{ph("Red flag F-301", "zap")}{ph("Batch B-3302 timing", "clock")}</div>', icon='paperclip')}</div>
<div class="stack-lg">{card('Owner response', form('finding-detail.html#saved', txt('Response and action plan', 'fr', rows=4, value='A second checker is now on call. We will release within 3 days and write the reason on the trail.') + inp('Action due', 'fd', type='date', value='2026-11-30') + f'<button class="btn btn-secondary mt-3" type="submit">{ic("check")} Save response</button>'), icon='message')}
{card('History', timeline([('done', 'Finding raised', '18 Nov', 'Grace Lim'), ('done', 'Sent to owner', '18 Nov', 'Kumar Raj'), ('current', 'Waiting for the action plan', 'Due 30 Nov', None, 'clock')], 'timeline-compact'))}</div></div>
''', title='Finding A-12', crumbs=[('Audit', None), ('Findings', 'findings.html'), ('A-12', None)], active='findings.html')

# ================================================================ CALL CENTRE
CALLS = [('09:02', 'S*** A***', 'Payment confirmation', 'Case C-1042 updated', '4:10', 'ok'), ('09:20', 'R*** M***', 'Where is my payment?', 'Information given', '2:35', 'grey'), ('09:41', 'T*** K***', 'Bank details changed', 'Referred to counter', '5:05', 'warn'),
         ('10:15', 'N*** H***', 'Received less', 'Case filed · C-1059', '6:40', 'ok'), ('10:50', 'L*** C***', 'Appeal question', 'Information given', '3:12', 'grey'), ('11:08', 'M*** Y***', 'Money demanded', 'Protected report · P1', '7:30', 'bad')]
def _o(k, t):
    return {'ok': bd('b-ok', t, 'check'), 'grey': bd('b-grey', t), 'warn': bd('b-warn', t, 'send'), 'bad': bd('b-bad', t, 'alert')}[k]
desktop('callcentre/call-log.html', 'callcentre', 'CC5', 'Call log', f'''
<div class="kpi-row">{kpi('42', 'Calls today', icon='phone')}{kpi('38', 'Answered', tone='success', icon='check-circle')}{kpi('4:10', 'Average call', icon='clock')}{kpi('9', 'Cases filed', icon='flag')}{kpi('1', 'Critical reports', tone='danger', icon='lock')}</div>
<div class="toolbar-card"><form class="toolbar" action="call-log.html"><div class="input-affix"><span class="affix-ic">{ic('search')}</span><input type="search" placeholder="Search by reason or case" aria-label="Search calls"></div><div class="field">{sel('Outcome', 'cl-o', ['All outcomes', 'Case filed', 'Information given', 'Referred', 'Critical'])}</div><a class="btn btn-secondary" href="#act-export">{ic('download')} Export</a></form></div>
{card('Today’s calls', table(['Time', 'Caller', 'Reason', 'Outcome', 'Length', ''], [[t, c, r, _o(k, o), l, acts([('eye', 'Open record', 'desk.html'), ('send', 'Send SMS', '#act-sms')])] for t, c, r, o, l, k in CALLS], num=(4,), wrap=(2,)) + pagination('Showing 1–6 of 42'), flush=True)}
''', title='Call log', crumbs=[('Calls', None), ('Call log', None)], active='call-log.html')

desktop('callcentre/callbacks.html', 'callcentre', 'CC6', 'Callbacks', f'''
{alert('success', '<b>Callback scheduled.</b> It appears in the list below.', id='sched')}
{card('Callbacks due', table(['When', 'Person', 'Reason', 'Language', 'Status', ''], [[w, p, r, l, s, acts([('phone', 'Call now', 'desk.html', 'primary'), ('calendar', 'Reschedule', '#act-reschedule'), ('check', 'Mark done', '#act-mark-discussed')])] for w, p, r, l, s in [
 ('Today 14:00', 'T*** K***', 'Bank change status', 'English', bd('b-warn', 'Due soon', 'clock')), ('Today 16:30', 'N*** H***', 'Case C-1059 update', 'Language 2', bd('b-progress', 'Booked')), ('Tomorrow 10:00', 'R*** M***', 'Payment confirmation', 'English', bd('b-progress', 'Booked')), ('Fri 09:30', 'A*** B***', 'Check-in call', 'Language 3', bd('b-progress', 'Booked'))]], wrap=(2,)), actions=f'<a class="btn btn-sm btn-primary" href="#modal-cb">{ic("plus")} Schedule</a>', flush=True)}
''', title='Callbacks', crumbs=[('Calls', None), ('Callbacks', None)], active='callbacks.html',
 modals=modal('modal-cb', 'Schedule a callback', form('callbacks.html#sched', inp('Caller phone or ID', 'cb-p', ph='Phone or ID number', req=True) + inp('Date', 'cb-d', type='date', value='2026-11-21') + inp('Time', 'cb-t', type='time', value='10:00') + sel('Language', 'cb-l', ['English', 'Language 2', 'Language 3', 'Language 4']) + txt('Reason', 'cb-r', rows=2)
   + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Schedule</button></div>')))

# ================================================================ ADMIN
desktop('admin/user-detail.html', 'admin', 'AD13', 'User detail', f'''
{alert('success', '<b>Saved.</b> The change was written to the audit log.', id='saved')}
<div class="card"><div class="card-body row">{avatar('PN', 2, 'avatar-xl')}<div class="spacer"><h2>Priya Nair</h2><p class="muted small">Case officer · Branch A · employee WF-10244</p><div class="row-wrap mt-2">{bd('b-ok', 'Active', 'check')}{bd('b-ok', 'Two-step on', 'shield-check')}{bd('b-progress', 'Deputy: Daniel Tan')}</div></div>
<a class="btn btn-secondary" href="#act-update-case">{ic('refresh')} Transfer</a><a class="btn btn-outline-danger" href="#modal-suspend">{ic('user-x')} Suspend</a></div></div>
{tabs('ud', [
 ('Profile', None, form('user-detail.html#saved', f'<div class="form-grid">{inp("Full name", "u-n", value="Priya Nair")}{inp("Work email", "u-e", type="email", value="p.nair@example.org")}{inp("Phone", "u-p", type="tel", value="012-***-5530")}{sel("Language", "u-l", ["English", "Language 2"])}{inp("Employee ID", "u-i", value="WF-10244", readonly=True)}{inp("Joined", "u-j", type="date", value="2024-06-03")}</div><button class="btn btn-primary" type="submit">{ic("check")} Save</button>')),
 ('Role and scope', None, form('user-detail.html#saved', f'<div class="form-grid">{sel("Role", "r-r", ["Case officer (L1)", "Office head (L2)", "Field officer"])}{sel("Unit", "r-u", ["Branch A", "Branch B", "District East"])}{sel("Reports to", "r-t", ["Lee Mei Ling"])}{sel("Deputy", "r-d", ["Daniel Tan", "Hafiz Omar"])}</div>{checkbox("Can request rejection (needs approval)", "r-1", True)}{checkbox("Can export data in own scope", "r-2", True)}{checkbox("Can see protected identities", "r-3")}<button class="btn btn-primary mt-3" type="submit">{ic("check")} Save</button>')),
 ('Security', None, f'<div class="stack">{setting_row("Two-step login", "Authenticator app", bd("b-ok", "On", "shield-check"))}{setting_row("Registered devices", "2 devices", "<b>2</b>")}{setting_row("Last sign-in", "20 Nov 08:12 · Branch A office", "")}<div class="row-wrap"><a class="btn btn-secondary" href="#act-update-case">{ic("key")} Reset two-step</a><a class="btn btn-secondary" href="#act-sign-out-device">{ic("logout")} Sign out all devices</a></div></div>'),
 ('Activity', None, table(['When', 'Action', 'Object'], [['20 Nov 09:45', 'Viewed', 'Case C-1051'], ['20 Nov 09:30', 'Edited', 'Payment exception C-1051'], ['19 Nov 16:02', 'Exported', 'My cases list'], ['19 Nov 14:20', 'Signed in', 'Branch A office']]))])}
''', title='Priya Nair', crumbs=[('People', None), ('Users & roles', 'users.html'), ('Priya Nair', None)], active='users.html',
 modals=modal('modal-suspend', 'Suspend this user?', form('user-detail.html#saved', sel('Reason', 'su-r', ['Leave', 'Investigation', 'Left the organisation', 'Other']) + txt('Note (audit log)', 'su-n', rows=2) + '<p class="small muted">Their open cases move to the deputy, Daniel Tan.</p><div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-danger" type="submit">Suspend</button></div>')))

desktop('admin/public-data.html', 'admin', 'AD14', 'Public data and retention', f'''
{alert('success', '<b>Settings published.</b> Public pages update within the hour.', id='pub')}
{fform('public-data.html#pub',
  fsec('What the public sees', 'globe', checkbox('Totals paid and confirmed full', 'pd1', True) + checkbox('Sanction pages with the anonymised money trail', 'pd2', True) + checkbox('Area map by branch', 'pd3', True) + checkbox('Project pages with photos', 'pd4', True) + checkbox('Complaint counts by area', 'pd5', True) + checkbox('Names of officers on breached cases', 'pd6'))
  + fsec('Masking and refresh', 'lock', sel('Smallest area shown', 'pm-a', ['Branch', 'District', 'Region']) + sel('Hide numbers below', 'pm-n', ['5 people', '10 people', '20 people']) + sel('Refresh', 'pm-r', ['Hourly', 'Daily', 'Weekly']) + sel('Open data download', 'pm-d', ['CSV and JSON', 'CSV only', 'Off']))
  + fsec('How long we keep data', 'calendar', sel('Closed cases', 'rt-c', ['7 years', '5 years', '10 years']) + sel('Protected reports', 'rt-p', ['10 years', '7 years']) + sel('Payment records', 'rt-y', ['10 years', '7 years']) + sel('Access logs', 'rt-l', ['3 years', '5 years']) + sel('Draft applications', 'rt-d', ['90 days', '30 days'])),
  f'<button class="btn btn-primary" type="submit">{ic("check")} Publish settings</button><a class="btn btn-ghost" href="users.html">Cancel</a><span class="small muted" style="margin-left:auto">{ic("info", "ic-sm")} Changes need HQ approval before they go live.</span>')}
''', title='Public data and retention', crumbs=[('System', None), ('Public data', None)], active='public-data.html')
