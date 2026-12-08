from kit import *

# =============================================================== FINANCE
F = 'finance'
desktop('finance/incoming.html', F, 'FN1', 'Incoming funds', f'''
{alert('success', '<b>Receipt confirmed.</b> The trail step was recorded and the holding clock started.', id='received')}
<div class="kpi-row">{kpi('3', 'Transfers this cycle', icon='download')}{kpi('1', 'Waiting for receipt', tone='warning', icon='clock')}{kpi('12.0M', 'Expected next', icon='banknote')}</div>
{card('Funds received at my level', table(['Transfer', 'Sanction', 'Scheme', 'Amount', 'From', 'Date', 'Status', ''], [
 ['T-2026-118', '<a class="row-link" href="../hq/sanction-detail.html">S-2026-0441</a>', 'Household Aid · Nov', '8,400,000.00', 'Treasury', '03 Nov', badge('credited', 'Receipt confirmed'), ''],
 ['T-2026-119', '<a class="row-link" href="../hq/sanction-detail.html">S-2026-0442</a>', 'Elderly Allowance · Nov', '3,150,000.00', 'Treasury', '03 Nov', badge('credited', 'Receipt confirmed'), ''],
 ['T-2026-124', '<a class="row-link" href="../hq/sanction-detail.html">S-2026-0443</a>', 'Education Aid · Term 4', '2,400,000.00', 'Treasury', '18 Nov', bd('b-warn', 'Awaiting receipt', 'clock'), f'<a class="btn btn-sm btn-primary" href="#modal-confirm">{ic("check")} Confirm receipt</a>']], num=(3,)), flush=True)}
{side_by_side(card('What confirming does', '<ul class="stack small" style="gap:var(--s2)"><li>• Adds a signed step to the money trail with your name and the date.</li><li>• Starts the holding clock for the next level.</li><li>• Raises a red flag (RF01) if the amount differs from the transfer advice.</li></ul>', icon='info'),
              card('Next expected', kv_list([('Emergency Relief · Region South', '12,000,000.00'), ('Housing Repair Grant · stage 2', '6,500,000.00'), ('Status', 'Waiting for the Minister’s signature')]), icon='calendar'))}
''', title='Incoming funds', subtitle='Money received from the treasury, waiting for your confirmation', crumbs=[('Money', None), ('Incoming funds', None)], active='incoming.html',
 modals=modal('modal-confirm', 'Confirm receipt of funds', form('incoming.html#received', fsec('Receipt details', 'download', sel('Transfer', 'tr', ['T-2026-124 · S-2026-0443 · Education Aid · 2,400,000.00']) + inp('Amount received', 'ar', value='2,400,000.00', req=True) + inp('Date received', 'dr', type='date', value='2026-11-18', req=True)
     + inp('Receiving account (masked)', 'ra', value='****0042', readonly=True) + inp('Treasury reference', 'tf', ph='From the transfer advice', req=True) + sel('Does the amount match the advice?', 'mt', ['Yes — matches', 'No — difference (explain)'])
     + wide(txt('Note or explanation of any difference', 'nt', rows=2)) + wide(docrow('Transfer advice', 'PDF or photo', req=True)))
     + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Confirm receipt</button></div>')).replace('class="modal-box"', 'class="modal-box" style="max-width:720px"'))

desktop('finance/release-new.html', F, 'FN2', 'New release / split', f'''
{facts([('Release number', 'R-7781'), ('Prepared by', 'Wong Kar Seng'), ('Date', '04 Nov 2026'), ('Sanction status', 'Approved and signed')])}
{fform('batches.html',
  fsec('Release details', 'send',
       sel('Sanction', 'sn', ['S-2026-0441 · Household Aid · Nov 2026 · 8,400,000.00', 'S-2026-0443 · Education Aid · Term 4 · 2,400,000.00'], req=True) + sel('Tranche', 'tc', ['Full amount', 'Part 1 of 2', 'Part 2 of 2'])
       + inp('Release amount', 'am', value='8,400,000.00', req=True, hint='Cannot be more than the sanction') + sel('Destination', 'dst', ['Region North', 'Region Central', 'Region South'], selected='Region North', req=True)
       + inp('Release number', 'rn', value='R-7781', readonly=True) + inp('Value date', 'vd', type='date', value='2026-11-04', req=True))
  + fsec('Receiving account', 'bank',
       inp('Account name', 'an', value='Region North — Welfare Operations', req=True) + inp('Account number (masked)', 'ac', value='****2210', req=True) + inp('Bank', 'bk', value='Central Bank branch 12')
       + inp('Payment reference', 'pr', value='R-7781 / S-2026-0441', req=True) + inp('Narration', 'na', value='Household Aid November — District East') + sel('Payment channel', 'ch', ['Bank transfer', 'Treasury transfer']))
  + fsec('Budget check', 'scale',
       inp('Budget code', 'bc', value='SW-HHA-26', readonly=True) + inp('Released so far', 'rs', value='0.00', readonly=True) + inp('Balance after this release', 'ba', value='0.00', readonly=True)
       + checkbox('Not above the sanction', 'k1', True) + checkbox('Sanction is approved and signed', 'k2', True) + checkbox('Previous release fully received', 'k3', True))
  + fsec('Documents and approval', 'paperclip',
       docgrid([docrow('Signed order', 'From the sanction', done='Order 2026-11-HHA.pdf', req=True), docrow('Treasury advice', 'PDF', req=True), docrow('Release memo', 'Optional')])
       + sel('Approver', 'ap', ['Nora Aziz · HQ director (L5)', 'The Minister · (above limit)'], selected='Nora Aziz · HQ director (L5)') + sel('Second check by', 'sc2', ['Finance supervisor', 'Audit liaison']) + wide(txt('Remarks', 'rm', rows=2))),
  f'<a class="btn btn-primary" href="#modal-sign">{ic("key")} E-sign</a><button class="btn btn-secondary" type="submit">Submit for approval</button><a class="btn btn-ghost" href="incoming.html">Save</a><span class="small muted" style="margin-left:auto">{ic("info", "ic-sm")} Every release is added to the trail with the officer, signature and a fingerprint of the previous record.</span>')}
''', title='New release / split', subtitle='Record a release on the money trail', crumbs=[('Money', None), ('New release', None)], active='release-new.html',
 modals=modal('modal-sign', 'E-sign this release', form('batches.html', f'<div class="callout">{ic("info")}<div>Release <b>R-7781</b> · 8,400,000.00 to Region North</div></div>' + inp('Enter your PIN', 'pin', type='password', ph='• • • •', req=True) + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Sign and release</button></div>')))

desktop('finance/reconciliation.html', F, 'FN3', 'Reconciliation', f'''
<div class="kpi-row">{kpi('2,100,000.00', 'List total', icon='file')}{kpi('2,100,000.00', 'Sent in batch B-3302', icon='send')}{kpi('2,094,000.00', 'Credited', tone='success', icon='check-circle')}{kpi('6,000.00', 'Failed (12)', tone='danger', icon='x-circle')}{kpi('1,810,000.00', 'Confirmed full', icon='users')}</div>
{card('Batch B-3302 · Household Aid · Branch A', table(['Check', 'Expected', 'Actual', 'Difference', 'Result'], [
 ['List total = batch total', '2,100,000.00', '2,100,000.00', '0.00', badge('credited', 'Matches')],
 ['Sent = credited by the bank', '2,100,000.00', '2,094,000.00', '6,000.00', badge('failed', '12 payments failed')],
 ['Credited = confirmed full by people', '2,094,000.00', '1,810,000.00', '284,000.00', bd('b-warn', '568 people did not confirm full', 'alert')]], num=(1, 2, 3), rowcls=['', 'row-hot', '']), actions=f'<a class="btn btn-sm btn-secondary" href="#act-export">{ic("download")} Export</a>', flush=True)}
<div class="grid-2">{card('Where the 568 people are', bar_chart([('Reported less', 38, '214', 'warn'), ('Not received', 7, '41', 'bad'), ('No answer yet', 55, '313', '')]) + '<p class="small muted mt-3">Reminders run on day 3 and 7. Field or call checks start on day 14.</p>')}
{card('Mismatches to investigate', '<div class="list" style="box-shadow:none;border:0">' + list_item('x-circle', '12 failed payments', 'See returns & re-credit', href='returns.html', tone='danger') + list_item('alert', '214 reported less', 'Cluster in Branch A · INC-07', href='../district/incidents.html', tone='warning') + '</div>', flush=True, actions='<a class="btn btn-sm btn-primary" href="returns.html">Investigate</a>')}</div>
''', title='Reconciliation', subtitle='Batch vs bank vs confirmations', crumbs=[('Money', None), ('Reconciliation', None)], active='reconciliation.html')

desktop('finance/batches.html', F, 'FN4', 'Payment batches', f'''
{alert('success', '<b>Batch generated.</b> Check the totals, then send it to the bank.', id='generated')}
<div class="kpi-row">{kpi('3', 'Batches this cycle', icon='layers')}{kpi('1', 'Ready to send', tone='warning', icon='send')}{kpi('4,200', 'Payees in B-3302', icon='users')}</div>
{card('Batches from frozen lists', table(['Batch', 'Scheme', 'Area', 'Payees', 'Total', 'Sent', 'Status', ''], [
 ['<a class="row-link" href="batch-detail.html">B-3302</a>', 'Household Aid · Nov', 'Branch A', '4,200', '2,100,000.00', '17 Nov', badge('credited', 'Sent ✓'), f'<a class="btn btn-sm btn-ghost" href="reconciliation.html">Reconcile</a>'],
 ['B-3303', 'Household Aid · Nov', 'Branch B', '4,800', '2,400,000.00', '17 Nov', badge('credited', 'Sent ✓'), f'<a class="btn btn-sm btn-ghost" href="reconciliation.html">Reconcile</a>'],
 ['B-3306', 'Education Aid · Term 4', 'Branch A', '1,200', '180,000.00', '—', bd('b-warn', 'Ready to send', 'clock'), f'<a class="btn btn-sm btn-primary" href="#act-send-batch">{ic("send")} Send</a>']], num=(3, 4)), actions=f'<a class="btn btn-sm btn-primary" href="#modal-batch">{ic("plus")} Generate batch</a>', flush=True)}
{side_by_side(card('Rules for every batch', '<div class="stack" style="gap:var(--s2)">' + ''.join(f'<div class="row">{ic("check-circle")}<span class="small">{x}</span></div>' for x in ['Built only from a frozen, published list', 'Batch total must equal the list total', 'Each payee has a verified bank account', 'Two people check it before it is sent']) + '</div>', icon='scale'),
              card('Bank file', kv_list([('Format', 'Credit transfer file (CSV)'), ('Cut-off for same-day credit', '15:00'), ('Results come back', 'Real time / daily'), ('Retry for failures', 'Next working day')]), icon='bank'))}
''', title='Payment batches', subtitle='Batches built from frozen lists', crumbs=[('Money', None), ('Payment batches', None)], active='batches.html',
 modals=modal('modal-batch', 'Generate a payment batch', form('batches.html#generated', fsec('Batch', 'layers', sel('Scheme', 'bs', ['Education Aid · Term 4', 'Household Aid · Dec 2026'], req=True) + sel('Area', 'ba', ['Branch A', 'Branch B', 'Branch C', 'Branch D'], req=True)
     + sel('Frozen list', 'bl', ['EDU-T4-A · frozen 08 Nov · 1,200 people']) + inp('Payment date', 'bd', type='date', value='2026-11-21', req=True) + sel('Payment mode', 'bm', ['Bank transfer', 'Cash-out agent'])
     + sel('Bank file format', 'bf', ['Credit transfer file (CSV)', 'Bank API']) + inp('Number of payees', 'bn', value='1,200', readonly=True) + inp('Batch total', 'bt', value='180,000.00', readonly=True)
     + sel('Second checker', 'bc', ['Finance supervisor', 'Audit liaison']) + wide(txt('Remarks', 'br', rows=2))) + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Generate batch</button></div>')).replace('class="modal-box"', 'class="modal-box" style="max-width:720px"'))

fail_rows = [('Rahman Ali', '****7730', 'AC01', 'Account closed', True), ('M*** H***', '****8815', 'AC01', 'Account closed', False), ('T*** W***', '****3041', 'NM02', 'Name mismatch', False), ('A*** R***', '****5527', 'NM02', 'Name mismatch', False),
             ('S*** B***', '****1190', 'IN03', 'Invalid account number', False), ('L*** K***', '****6903', 'TO04', 'Bank timeout', False), ('P*** D***', '****2284', 'AC01', 'Account closed', False), ('N*** A***', '****4471', 'NM02', 'Name mismatch', False),
             ('Z*** M***', '****9902', 'AC01', 'Account closed', False), ('H*** T***', '****3318', 'NM02', 'Name mismatch', False), ('R*** J***', '****7716', 'IN03', 'Invalid account number', False), ('K*** C***', '****0529', 'NM02', 'Name mismatch', False)]
desktop('finance/returns.html', F, 'FN5', 'Returns & re-credit', f'''
{alert('success', '<b>Re-credit created.</b> The person and the case owner were told.', id='recredit')}
<div class="kpi-row">{kpi('12', 'Failed payments', tone='danger', icon='x-circle')}{kpi('6,000.00', 'Amount to fix', icon='banknote')}{kpi('4 / 5 / 2 / 1', 'Closed · mismatch · invalid · timeout', icon='list')}</div>
{card('Failed payments · batch B-3302 · Branch A', table(['Person', 'Account', 'Code', 'Reason', 'Amount', 'Actions'], [
 [(f'<a class="row-link" href="../officer/case-detail.html">{n}</a> <span class="tag">C-1051</span>' if own else n), f'<span class="mask">{a}</span>', f'<b>{c}</b>', bd('b-bad' if c == 'AC01' else 'b-warn', r), '500.00', f'<div class="row-wrap"><a class="btn btn-sm btn-primary" href="returns.html#recredit">Re-credit</a><a class="btn btn-sm btn-ghost" href="#act-return-funds">Return funds</a></div>']
 for n, a, c, r, own in fail_rows], num=(4,)), flush=True)}
<div class="callout">{ic('info')}<div>One more failure belongs to batch B-3305 (Elderly Allowance): Kavitha Subramaniam, name mismatch, 300.00 — case C-1047.</div></div>
''', title='Returns & re-credit', subtitle='Failed payments with bank reason codes', crumbs=[('Money', None), ('Returns', None)], active='returns.html')

# =============================================================== INTEGRITY
I = 'integrity'
desktop('integrity/inbox.html', I, 'IN1', 'Integrity inbox', f'''
{alert('success', '<b>Dismissed with your reason.</b> The reason is saved for audit.', id='dismissed')}
{alert('success', '<b>Investigation opened.</b> The lead investigator was told.', id='opened', icon='shield')}
{alert('info', '<b>Referred.</b> The receiving team has a deadline.', id='referred', icon='send')}
<div class="kpi-row">{kpi('4', 'New · triage within 1 day', tone='danger', icon='mail')}{kpi('23', 'Open investigations', icon='shield')}{kpi('9', 'Proven this year', icon='check-circle')}</div>
{card('Triage', table(['Item', 'What', 'Source', 'Priority', 'Received', 'Triage'], [
 [f'<b>C-1042</b>', 'Received less → money demanded by cash-out agent', 'Case escalated (E7)', prio(1), '19 Nov 14:21', f'<div class="row-wrap"><a class="btn btn-sm btn-primary" href="case.html">Investigate</a><a class="btn btn-sm btn-secondary" href="inbox.html#referred">Refer</a><a class="btn btn-sm btn-ghost" href="#modal-dismiss">Dismiss</a></div>'],
 [f'<b>C-1038</b>', 'Money demanded by agent · {protected_inline}', 'Protected report', prio(1), '19 Nov 09:05', f'<div class="row-wrap"><a class="btn btn-sm btn-primary" href="case.html">Investigate</a><a class="btn btn-sm btn-secondary" href="inbox.html#referred">Refer</a><a class="btn btn-sm btn-ghost" href="#modal-dismiss">Dismiss</a></div>'],
 [f'<b>F-303</b>', 'RF09 Many withdrawals at one agent in minutes · 41,200.00', 'Red flag', prio(1), '19 Nov 12:00', f'<div class="row-wrap"><a class="btn btn-sm btn-primary" href="case.html">Investigate</a><a class="btn btn-sm btn-secondary" href="inbox.html#referred">Refer</a><a class="btn btn-sm btn-ghost" href="#modal-dismiss">Dismiss</a></div>'],
 [f'<b>F-306</b>', 'RF08 Same photo used for 3 inspections · 24,000.00 (HSG)', 'Red flag', prio(2), '20 Nov 08:00', f'<div class="row-wrap"><a class="btn btn-sm btn-primary" href="case.html">Investigate</a><a class="btn btn-sm btn-secondary" href="inbox.html#referred">Refer</a><a class="btn btn-sm btn-ghost" href="#modal-dismiss">Dismiss</a></div>']], wrap=(1,)), flush=True)}
'''.replace('{protected_inline}', '<span class="badge b-grey"><i class="ic ic-lock ic-sm"></i> identity protected</span>'),
 title='Inbox', subtitle='Critical reports and red flags waiting for triage', crumbs=[('Investigations', None), ('Inbox', None)], active='inbox.html',
 modals=modal('modal-dismiss', 'Dismiss this item', form('inbox.html#dismissed', sel('Reason', 'dr', ['Not an integrity matter', 'Duplicate', 'Explained — legitimate', 'Other']) + txt('Explanation (saved for audit)', 'dx', rows=3, req=True) + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Dismiss</button></div>')))

desktop('integrity/case.html', I, 'IN2', 'Investigation file', f'''
<div class="case-head"><h1 class="case-id">Investigation INV-58</h1>{prio(1)}{badge('investigating')}<span class="muted small">Agent AG-77 deductions · Branch A · suspected <b>41,200.00</b></span></div>
<div class="protected">{ic('eye')}<div><b>Reporter identity visible — Integrity Unit only.</b><br>Reporter of C-1038: <b>Nor Hidayah</b>, phone <b>013-***-2290</b>. This view is logged. Do not share the identity with anyone outside the unit.</div></div>
<div class="action-bar"><a class="btn btn-primary" href="tasks.html">{ic('plus')} Add task</a><a class="btn btn-secondary" href="#act-add-evidence">{ic('upload')} Add evidence</a><span class="spacer"></span><a class="btn btn-secondary" href="outcome.html">{ic('scale')} Record outcome</a></div>
<div class="grid-main"><div class="card"><div class="card-body">{tabs('iv', [
 ('Timeline', None, timeline([('done', 'Flag F-303 raised (RF09)', '19 Nov, 12:00', 'Many withdrawals at agent AG-77 within minutes.', 'zap'), ('done', 'Case C-1038 and C-1042 linked', '19 Nov, 14:30', 'Both name the same cash-out point.'), ('done', 'Triage and investigation opened', '19 Nov, 16:00', 'Owner: Rahim Yusof.'), ('done', 'Agent suspended', '20 Nov, 09:10', 'Directed by Kumar Raj.'), ('current', 'Interviews and withdrawal logs', 'In progress', None, 'search'), ('todo', 'Outcome and recovery', 'Planned', None, 'scale')], 'timeline-compact')),
 ('Evidence', 4, '<div class="list" style="box-shadow:none"><div class="list-item"><span class="li-ic">' + ic('image') + '</span><div class="li-main"><div class="li-title">receipt.jpg</div><div class="li-meta">From C-1042 · Siti Aminah</div></div></div><div class="list-item"><span class="li-ic">' + ic('file') + '</span><div class="li-main"><div class="li-title">Bank withdrawal log — AG-77</div><div class="li-meta">17 Nov · 41 withdrawals</div></div></div><div class="list-item"><span class="li-ic">' + ic('mic') + '</span><div class="li-main"><div class="li-title">Voice note (protected report)</div><div class="li-meta">19 Nov</div></div></div><div class="list-item"><span class="li-ic">' + ic('image') + '</span><div class="li-main"><div class="li-title">Field visit photo · T-221</div><div class="li-meta">19 Nov · GPS ✓</div></div></div></div>'),
 ('Notes', 2, '<div class="stack"><div class="callout">' + ic('message') + '<div><b>Rahim Yusof · 20 Nov 10:30</b><br>Agent confirms a “fee” of 200 on larger cash-outs. 41,200 total across 41 withdrawals.</div></div>' + form('case.html', txt('Add note', 'n', rows=2) + '<button class="btn btn-secondary" type="submit">Add note</button>') + '</div>')])}</div></div>
<div class="stack-lg">{card('Linked', '<div class="list" style="box-shadow:none;border:0">' + list_item('flag', 'C-1042 · Siti Aminah', 'Case · L3', href='../officer/case-detail.html', tone='warning') + list_item('lock', 'C-1038 · protected', 'Case · L3', href='../officer/case-detail.html', tone='danger') + list_item('megaphone', 'INC-07', '14 linked cases', href='../district/incidents.html', tone='warning') + list_item('zap', 'F-303', 'RF09 withdrawals', href='../district/flags.html', tone='danger') + '</div>', flush=True)}
{card('Amounts', kv_list([('Suspected', '41,200.00'), ('Recovered so far', '12,000.00'), ('People affected', '14')]))}</div></div>
''', title='Investigation INV-58', crumbs=[('Investigations', None), ('INV-58', None)], active='case.html', header=False)

desktop('integrity/tasks.html', I, 'IN3', 'Investigation tasks', f'''
{alert('success', '<b>Task created.</b>', id='made')}
{alert('success', '<b>Task updated.</b> The status was saved on the investigation plan.', id='completed')}
{alert('success', '<b>Interview saved.</b> The signed statement is attached to INV-58.', id='done')}
{card('Plan for INV-58', table(['Task', 'Owner', 'Due', 'Status', ''], [
 ['Interview agent AG-77', 'Rahim Yusof', '21 Nov', bd('b-progress', 'In progress', 'clock'), f'<a class="btn btn-sm btn-secondary" href="tasks.html#completed">Complete</a>'],
 ['Collect bank withdrawal logs for 17 Nov', 'Rahim Yusof', '20 Nov', bd('b-ok', 'Done', 'check'), ''],
 ['Call 10 households in Streets 4, 6, 7', 'Call centre (Ahmad Faizal)', '22 Nov', bd('b-progress', 'In progress', 'clock'), f'<a class="btn btn-sm btn-secondary" href="tasks.html#completed">Complete</a>'],
 ['Check cash-out point CCTV', 'Rahim Yusof', '23 Nov', bd('b-grey', 'Not started'), f'<a class="btn btn-sm btn-secondary" href="tasks.html#completed">Start</a>']]), actions=f'<a class="btn btn-sm btn-primary" href="#modal-task">{ic("plus")} Create task</a>', flush=True)}
''', title='Tasks', subtitle='Investigation plan with deadlines', crumbs=[('Investigations', None), ('Tasks', None)], active='tasks.html',
 modals=modal('modal-task', 'Create a task', form('tasks.html#made', inp('Task', 'tt', ph='What needs to be done?', req=True) + sel('Owner', 'to', ['Rahim Yusof', 'Call centre', 'Field team']) + inp('Due', 'td', type='date', value='2026-11-24') + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Create</button></div>')))

desktop('integrity/outcome.html', I, 'IN4', 'Record outcome', f'''
{facts([('Investigation', 'INV-58'), ('Subject', 'Agent AG-77 · Branch A'), ('Suspected', '41,200.00'), ('Linked', 'C-1042 · C-1038 · INC-07 · F-303'), ('Investigator', 'Rahim Yusof')])}
{fform('recovery.html',
  fsec('Finding', 'scale',
       f'<div class="field span-all"><span class="label">Finding <span class="req">*</span></span>{chips("fnd", ["Proven", "Not proven", "Partly proven"], 0)}</div>'
       + sel('Type of misconduct', 'mt', ['Money demanded from beneficiaries', 'False names on a list', 'Diversion of funds', 'Forged documents', 'Other'], req=True) + sel('Severity', 'sv', ['High', 'Medium', 'Low'], req=True)
       + inp('Date of finding', 'df', type='date', value='2026-11-20') + inp('Amount determined', 'ad', value='41,200.00', req=True) + inp('People affected', 'pa', type='number', value='14')
       + wide(txt('Summary of the finding', 'sm', value='Agent AG-77 charged a “fee” of 200.00 on larger cash-outs between 14 and 17 Nov. 41 withdrawals confirmed. Total 41,200.00.', rows=3, req=True))
       + wide(txt('Evidence relied on', 'ev', value='Bank withdrawal log (41 entries), 3 interviews, receipt photo from C-1042, field visit T-221.', rows=2)))
  + fsec('Action taken', 'shield',
       sel('Action', 'ac', ['Agent contract terminated; referred for enforcement', 'Warning issued', 'Suspended pending hearing', 'No action'], req=True) + sel('Referred to', 'rf', ['Enforcement unit', 'Legal unit', 'Not referred']) + inp('Referral reference', 'rr', ph='e.g. ENF-2026-044')
       + inp('Decision date', 'dd', type='date', value='2026-11-20') + sel('Approved by', 'ab', ['Nora Aziz · HQ director', 'Integrity head']) + sel('Published as anonymised case study?', 'ps', ['No', 'Yes — after closure']))
  + fsec('Recovery plan', 'coins',
       inp('Amount to recover', 'rc', value='41,200.00') + inp('Recovered so far', 'rs', value='12,000.00', readonly=True) + inp('Recovery due date', 'rd', type='date', value='2026-12-20')
       + sel('Recovery method', 'rm', ['Deposit by agent', 'Deduct from agent payments', 'Court order']) + sel('Return to people by', 'rp', ['Re-credit to each person', 'Cash at counter'])
       + checkbox('Notify affected people (14) that the money will be returned', 'nt', True) + checkbox('Tell HQ and Leadership', 'nh', True) + checkbox('Open a recovery record (IN5)', 'orr', True))
  + fsec('Documents', 'paperclip', docgrid([docrow('Investigation report', 'PDF · required', req=True), docrow('Evidence index', 'List of exhibits'), docrow('Interview records', 'Optional')])),
  f'<button class="btn btn-primary" type="submit">{ic("check")} Record outcome</button><a class="btn btn-ghost" href="case.html">Cancel</a><span class="small muted" style="margin-left:auto">{ic("coins", "ic-sm")} Recording an outcome opens a recovery for 41,200.00 and tells HQ and Leadership.</span>')}
''', title='Record outcome', subtitle='INV-58 · Agent AG-77 deductions', crumbs=[('Investigations', None), ('INV-58', 'case.html'), ('Outcome', None)], active='outcome.html')

desktop('integrity/recovery.html', I, 'IN5', 'Recovery', f'''
{alert('success', '<b>Receipt added.</b> The recovery total was updated for HQ and Leadership.', id='rcpt')}
<div class="kpi-row">{kpi('41,200.00', 'Determined', icon='file')}{kpi('12,000.00', 'Received', tone='success', icon='coins')}{kpi('2,800.00', 'Re-credited to 14 people', icon='users')}{kpi('29%', 'Recovered', tone='warning', icon='trending-up')}</div>
{card('Receipts', table(['Receipt', 'From', 'Amount', 'Date', 'Note'], [['RC-55120', 'Agent AG-77 deposit', '2,000.00', '20 Nov', 'Siti Aminah re-credit (C-1042)'], ['RC-55140', 'Agent AG-77 deposit', '10,000.00', '20 Nov', 'Voluntary return']], num=(2,)), actions=f'<a class="btn btn-sm btn-primary" href="#modal-rcpt">{ic("plus")} Add receipt</a>', flush=True)}
{card('Re-credits to people', f'<div class="timer is-warn" style="height:12px"><span style="width:7%"></span></div><div class="timer-label"><span>2,800.00 of 12,000.00 received returned so far</span><b>14 of 14 people</b></div><p class="small muted mt-3">Each re-credit is a new payment with its own reference and is confirmed by the person.</p>')}
''', title='Recovery', subtitle='INV-58 · from misused money back to people', crumbs=[('Investigations', None), ('Recovery', None)], active='recovery.html',
 modals=modal('modal-rcpt', 'Add receipt', form('recovery.html#rcpt', inp('Amount received', 'ra', value='5,000.00', req=True) + inp('Reference', 'rf', value='RC-55155') + pick('Receipt', 'rc-f', 'Photo or PDF of the bank receipt') + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Add receipt</button></div>')))

# =============================================================== AUDIT
A = 'audit'
desktop('audit/plans.html', A, 'AU1', 'Audit plans', f'''
{alert('success', '<b>Audit plan created.</b> A sample can now be generated.', id='planned')}
<div class="kpi-row">{kpi('3', 'Plans', icon='clipboard')}{kpi('1', 'In progress', tone='warning', icon='clock')}{kpi('3', 'Findings open', tone='danger', icon='flag')}{kpi('25', 'Sample size (current)', icon='filter')}</div>
{card('Plans', table(['Plan', 'Scope', 'Method', 'Status', 'Findings', ''], [
 ['<b>Household Aid Q4 sample</b>', 'Nov sanctions · all regions', 'Random + risk', bd('b-progress', 'In progress', 'clock'), '1', f'<a class="btn btn-sm btn-secondary" href="sample.html">Open</a>'],
 ['Emergency Relief — flood', 'Region South', 'Risk-based', bd('b-grey', 'Planned'), '0', f'<a class="btn btn-sm btn-secondary" href="sample.html">Open</a>'],
 ['Housing grants stage 2', 'Region North · District West', 'Random', bd('b-ok', 'Complete', 'check'), '2', f'<a class="btn btn-sm btn-secondary" href="findings.html">Findings</a>']], num=(4,)), actions=f'<a class="btn btn-sm btn-primary" href="plan-new.html">{ic("plus")} New plan</a>', flush=True)}
<div class="callout">{ic('eye')}<div>Auditors have <b>read-only</b> access. You can look at everything in your sample but you cannot edit anything.</div></div>
''', title='Audit plans', subtitle='Household Aid Q4 sample is in progress', crumbs=[('Audit', None), ('Plans', None)], active='plans.html',
 modals=modal('modal-plan', 'New audit plan', form('plans.html#planned', fsec('Plan', 'clipboard', inp('Plan name', 'pn', ph='e.g. Education Aid Term 4 sample', req=True) + sel('Audit type', 'pt', ['Compliance', 'Financial', 'Performance', 'Follow-up of findings'], req=True) + sel('Scheme', 'ps', ['Household Aid', 'Elderly Allowance', 'Education Aid', 'All schemes'])
     + sel('Area', 'pa', ['All regions', 'Region North', 'Region South', 'Region Central']) + inp('Period from', 'pf', type='date', value='2026-10-01') + inp('Period to', 'pe', type='date', value='2026-12-31')
     + sel('Sampling method', 'sm', ['Random', 'Risk-based (flags first)', 'Mixed']) + inp('Sample size', 'sz', type='number', value='25') + sel('Lead auditor', 'la', ['Grace Lim', 'Another auditor'])
     + wide(txt('Objectives', 'ob', rows=2, ph='What should this audit confirm?')))
     + fsec('Risk areas to focus on', 'zap', checkbox('Holding time at levels', 'r1', True) + checkbox('Confirmation rates', 'r2', True) + checkbox('Bank account clusters', 'r3') + checkbox('Names added after freeze', 'r4') + checkbox('Project photos and GPS', 'r5') + checkbox('Cash-out points', 'r6', True))
     + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Create plan</button></div>')).replace('class="modal-box"', 'class="modal-box" style="max-width:760px"'))

sample_rows = [[f'<a class="row-link" href="trail.html">{i}</a>', s, a, amt, bd('b-ok', 'Selected')] for i, s, a, amt, n, st, c in SANCTIONS[:5]] + [[f'C-{n}', 'Case sample', 'Branch A', '—', bd('b-ok', 'Selected')] for n in (1042, 1049, 1051)]
desktop('audit/sample.html', A, 'AU2', 'Sample selection', f'''
<div class="grid-main"><div class="stack-lg">{card('Generated sample (8 of 25 shown)', table(['Item', 'Scheme · period', 'Area', 'Amount', 'Status'], sample_rows, num=(3,)) + pagination('Showing 1–8 of 25', (1, 2, 3, 4)), flush=True)}</div>
<div class="stack-lg">{card('Sample settings', form('sample.html', sel('Method', 'm', ['Random', 'Risk-based (flags first)', 'Mixed']) + sel('Population', 'p', ['Sanctions and cases · Nov 2026', 'Sanctions only', 'Cases only']) + inp('Size', 'sz', type='number', value='25') + f'<button class="btn btn-primary btn-block" type="submit">{ic("refresh")} Generate sample</button>'))}</div></div>
''', title='Sample selection', subtitle='Random or risk-based samples of sanctions and cases', crumbs=[('Audit', None), ('Sample', None)], active='sample.html')

desktop('audit/trail.html', A, 'AU3', 'Trail viewer', f'''
<div class="case-head"><h1 class="case-id">Trail S-2026-0441</h1>{bd('b-ok', 'Integrity check: ✓ all 9 records verified', 'shield-check')}<span class="muted small">Read-only · Household Aid · November · District East</span></div>
<div class="callout good">{ic('shield-check')}<div><b>Nobody has changed this history.</b> Each record is linked to the previous one by a fingerprint. All 9 records match.</div></div>
<div class="action-bar"><span class="small muted">{ic('eye', 'ic-sm')} Auditor view · cannot edit</span><span class="spacer"></span><a class="btn btn-secondary" href="#act-export">{ic('download')} Export pack</a></div>
{card('Trail', table(['#', 'Step', 'Date', 'Officer', 'Amount', 'Fingerprint', 'Check'], [
 ['1', 'Sanction created', '30 Oct', 'Nora Aziz', '8,400,000.00', '<span class="mask">9c41…e07a</span>', badge('credited', '✓')], ['2', 'Approved / e-signed', '02 Nov', 'The Minister', '8,400,000.00', '<span class="mask">a3f9…12bd</span>', badge('credited', '✓')],
 ['3', 'Released R-7781', '04 Nov', 'Wong Kar Seng', '8,400,000.00', '<span class="mask">51d2…9a30</span>', badge('credited', '✓')], ['4', 'Region → District East', '06 Nov', 'Dr Farid Hassan', '8,400,000.00', '<span class="mask">77be…c1f4</span>', badge('credited', '✓')],
 ['5', 'District → Branch A', '07 Nov', 'Kumar Raj', '2,100,000.00', '<span class="mask">0be8…44a1</span>', badge('credited', '✓')], ['6', 'List frozen', '08 Nov', 'Lee Mei Ling', '4,200 people', '<span class="mask">c902…7d15</span>', badge('credited', '✓')],
 ['7', 'Paid to banks B-3302', '17 Nov', 'Wong Kar Seng', '2,100,000.00', '<span class="mask">e4a6…b20c</span>', badge('credited', '✓')], ['8', 'Bank result', '17 Nov', 'Bank feed', '2,094,000.00', '<span class="mask">3d70…f9e8</span>', badge('credited', '✓')],
 ['9', 'Confirmations (to date)', '20 Nov', 'System', '3,620 full', '<span class="mask">8f1c…2a6b</span>', badge('credited', '✓')]], num=(4,)), flush=True)}
<div class="callout warn">{ic('alert')}<div><b>Note for finding A-12:</b> money was held at Branch A for 9 days (08–17 Nov). The limit is 3.</div></div>
''', title='Trail viewer', crumbs=[('Audit', None), ('Trail viewer', None)], active='trail.html', header=False)

desktop('audit/findings.html', A, 'AU4', 'Findings', f'''
{alert('success', '<b>Finding recorded.</b> The owner was told.', id='logged')}
<div class="kpi-row">{kpi('3', 'Findings', icon='flag')}{kpi('1', 'Open', tone='warning', icon='clock')}{kpi('1', 'In progress', icon='refresh')}{kpi('1', 'Closed', tone='success', icon='check-circle')}</div>
{card('Findings', table(['Finding', 'Title', 'Unit', 'Owner', 'Due', 'Status'], [['<a class="row-link" href="finding-detail.html">A-12</a>', 'Holding beyond limit', 'Branch A · S-2026-0441', 'Kumar Raj', '30 Nov', bd('b-warn', 'Open', 'clock')], ['A-11', 'Photo reused across inspections', 'District West', 'Kumar Raj', '25 Nov', bd('b-progress', 'In progress', 'clock')], ['A-10', 'List changed after freeze', 'Branch C', 'Rosnah Ali', '15 Nov', bd('b-ok', 'Closed', 'check')]]), actions=f'<a class="btn btn-sm btn-primary" href="#modal-find">{ic("plus")} New finding</a>', flush=True)}
''', title='Findings', subtitle='Open findings and who owns the action', crumbs=[('Audit', None), ('Findings', None)], active='findings.html',
 modals=modal('modal-find', 'New finding', form('findings.html#logged', fsec('Finding', 'flag', inp('Title', 'ft', ph='Short title', req=True) + inp('Finding number', 'fnum', value='A-13', readonly=True) + sel('Linked to', 'fl', ['S-2026-0441', 'S-2026-0442', 'C-1042']) + sel('Category', 'fc', ['Holding time', 'Missing documents', 'Data quality', 'Control weakness', 'Possible misuse'], req=True)
     + sel('Severity', 'fs', ['High', 'Medium', 'Low'], req=True) + inp('Amount involved', 'fa', ph='If any')
     + wide(txt('Condition — what did you find?', 'fd', rows=2, req=True)) + wide(txt('Criteria — what rule applies?', 'fk', rows=2, ph='e.g. Holding limit of 3 working days'))
     + wide(txt('Cause and effect', 'fe', rows=2)) + wide(txt('Recommendation', 'fr', rows=2)))
     + fsec('Action owner', 'user', sel('Owner', 'fo', ['Kumar Raj', 'Lee Mei Ling', 'Wong Kar Seng']) + inp('Due', 'fdd', type='date', value='2026-12-05') + checkbox('Owner must reply in writing', 'rw', True) + wide(docrow('Evidence', 'Photo, export or document')))
     + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Save finding</button></div>')).replace('class="modal-box"', 'class="modal-box" style="max-width:760px"'))

# =============================================================== CALL CENTRE
C = 'callcentre'
desktop('callcentre/desk.html', C, 'CC1', 'Call desk', f'''
{alert('success', '<b>Complaint filed.</b> An SMS receipt was sent to the caller.', id='filed')}
{card('', form('desk.html', f'<div class="toolbar"><div class="field" style="flex:2 1 320px">{inp("Caller phone number or ID", "q", value="012-***-4410", ph="Phone or ID number")}</div><button class="btn btn-primary" type="submit">{ic("search")} Look up</button></div>'))}
{side_by_side(card('Caller', f'<div class="row">{avatar("SA", 1, "avatar-xl")}<div class="spacer"><h2>Siti Aminah</h2><p class="muted small">ID <span class="mask">******-**-5521</span> · Branch A · English</p><div class="row-wrap mt-2">{bd("b-escalated", "1 open case", "flag")}{bd("b-ok", "Identity checked by OTP", "shield-check")}</div></div></div><div class="mt-4">{kv_list([("Phone", "012-***-4410"), ("Last call", "19 Nov · case update"), ("Benefits", "Household Aid · Elderly · Education")])}</div>'),
              card('Open case', f'<div class="row-between"><div><b>C-1042</b> · Received less → Money demanded</div>{badge("esc", level=3)}</div><div class="mt-3">{timer(78, "Due 21 Nov 17:00", "At risk")}</div><p class="small muted mt-3">Now with District officer Kumar Raj. Re-credit of 200.00 is due today by 17:00.</p>', tone='warning', footer=f'<a class="btn btn-sm btn-secondary" href="../officer/case-detail.html">Open case</a><a class="btn btn-sm btn-secondary" href="#act-update-case">Update case</a>'),
              card('Quick actions', f'<div class="stack"><a class="btn btn-primary btn-block" href="phone-complaint.html">{ic("plus")} New complaint</a><a class="btn btn-secondary btn-block" href="#act-update-case">{ic("edit")} Update case</a><a class="btn btn-secondary btn-block" href="#act-sms">{ic("send")} Send SMS</a></div><div class="callout mt-3">{ic("lock")}<div>Confirm identity with the OTP before sharing case details.</div></div>'))}
''', title='Call desk', subtitle='Look up the caller, then help them', crumbs=[('Calls', None), ('Call desk', None)], active='desk.html')

desktop('callcentre/phone-complaint.html', C, 'CC2', 'Phone complaint', f'''
<div class="eyebrow">{ic('phone', 'ic-sm')} Call script</div>
{facts([('Step 1', '<span class="small">Greet: “Thank you for calling WelfareTrack.”</span>'), ('Step 2', '<span class="small">Send the OTP to the caller’s phone and ask for the code.</span>'), ('Step 3', '<span class="small">Let them describe the problem in their own words.</span>'), ('Step 4', '<span class="small">Ask: how much expected, how much received, did anyone ask for money?</span>'), ('Step 5', '<span class="small">Read out the case number and when they will hear back.</span>')])}
{fform('desk.html#filed',
  fsec('Caller verification', 'shield-check',
       inp('Caller name', 'cn', value='Siti Aminah', req=True) + inp('ID number (last 4 digits)', 'ci', value='5521', req=True) + inp('Date of birth', 'cd', type='date', value='1984-05-15', req=True)
       + inp('Phone number calling from', 'cp', value='012-***-4410', readonly=True) + sel('Language of the call', 'cl', ['English', 'Language 2', 'Language 3', 'Language 4']) + checkbox('The caller entered the OTP correctly', 'otp', True))
  + fsec('The complaint', 'flag',
       f'<div class="field span-all"><span class="label">Problem</span>{chips("pc", ["Not received", "Received less", "Delayed", "Failed", "Money demanded", "Other"], 1)}</div>'
       + sel('Linked payment', 'lp', ['Household Aid · Nov · S-2026-0441', 'Elderly Allowance · Nov']) + inp('Expected amount', 'ea', value='500.00') + inp('Received amount', 'ra', value='300.00')
       + inp('Date it happened', 'dt', type='date', value='2026-11-17') + sel('Where did it happen?', 'wh', ['Bank', 'Cash-out agent', 'Office', 'Other'], selected='Cash-out agent') + inp('Agent name or number (if known)', 'ag')
       + wide(txt('What the caller said', 'ds', value='Cash-out agent gave me 300.00 and said 200.00 was a fee.', rows=3)))
  + fsec('Contact and consent', 'phone',
       sel('How should we contact them?', 'cm', ['SMS', 'App', 'Call back']) + sel('Best time to call', 'bt', ['Morning', 'Afternoon', 'Evening']) + inp('Alternative phone', 'ap', type='tel')
       + checkbox('The caller agreed that I file this for them', 'cn2', True) + checkbox('Protect the caller’s identity (money demanded)', 'pi') + checkbox('Send an SMS receipt now', 'sr', True)
       + inp('Call reference', 'cr', value='CALL-20Nov-0412', readonly=True) + inp('Call length (min)', 'cl2', value='6', readonly=True)),
  f'<button class="btn btn-primary" type="submit">{ic("send")} Submit &amp; send SMS receipt</button><a class="btn btn-ghost" href="desk.html">Cancel</a><span class="small muted" style="margin-left:auto">{ic("alert", "ic-sm")} If the caller says someone asked for money, choose <b>Money demanded</b>: the case goes straight to the Integrity Unit.</span>')}
''', title='Phone complaint', subtitle='Follow the script · fill the form as you talk', crumbs=[('Calls', None), ('Phone complaint', None)], active='phone-complaint.html')

out_rows = [[n, p, b, f'<div class="row-wrap">{chips(f"ans{i}", ["Full", "Less", "None"], 0)}</div>'] for i, (n, p, b) in enumerate([('S*** A***', '012-***-4410', 'Branch A'), ('R*** M***', '013-***-8820', 'Branch A'), ('T*** K***', '016-***-2216', 'Branch B'), ('L*** P***', '012-***-7711', 'Branch B'), ('H*** D***', '017-***-0123', 'Branch C')])]
desktop('callcentre/outbound.html', C, 'CC3', 'Outbound check-ins', f'''
{card('Today’s random check-ins (5 of 10 shown)', table(['Person', 'Phone', 'Area', 'Answer'], out_rows, wrap=(3,)), flush=True)}
{side_by_side(
  card('Script', '<ol class="stack small" style="gap:var(--s3)"><li>“Hello, this is WelfareTrack. We are checking that payments reach everyone.”</li><li>“Did you receive the <b>full</b> amount on the 17th?”</li><li>“Did anyone ask you for money?”</li><li>“If yes, ask how much and where it happened. Do not argue or promise a result.”</li><li>“If they are worried: tell them their name stays protected and nobody will know they called.”</li><li>“Offer to send the case number by SMS before you end the call.”</li><li>“Thank you. If anything is wrong, you can use the app any time.”</li><li class="muted">If the person is upset or confused: slow down, repeat in their language, and offer a call back with a colleague.</li><li class="muted">If they cannot speak freely: say “I will call again later” and mark the call for a callback.</li></ol><div class="callout warn mt-3">' + ic('lock') + '<div>Never ask for a PIN, OTP or full bank number on a check-in call.</div></div><div class="callout mt-3">' + ic('info') + '<div>A “less”, “none” or “asked for money” answer creates a case automatically.</div></div>', icon='message'),
  card('Result of this call', form('outbound.html', f'<div class="form-grid">{sel("Person called", "pc", ["S*** A***", "R*** M***", "T*** K***"])}{sel("Call outcome", "co", ["Answered", "No answer", "Wrong number", "Refused"])}</div><div class="field"><span class="label">Did anyone ask you for money?</span>{chips("ask", ["No", "Yes"], 0)}</div>{inp("Amount received", "am", ph="If they said less")}{txt("Notes", "nt", rows=2)}<div class="form-actions" style="margin-top:0"><button class="btn btn-primary" type="submit">{ic("check")} Record answer</button><button class="btn btn-warning" type="submit">{ic("flag")} Create case</button></div>')))}
''', title='Outbound check-in calls', subtitle='Random sample of paid people this cycle', crumbs=[('Calls', None), ('Check-ins', None)], active='outbound.html')

desktop('callcentre/satisfaction.html', C, 'CC4', 'Satisfaction calls', f'''
{alert('success', '<b>Rating recorded.</b>', id='rated')}
{card('Closed cases to call (sample)', table(['Case', 'Person', 'Closed', 'Their rating', 'Record call result', ''], [
 ['C-1035', 'Siti Aminah', '22 Oct', '<span class="stars-static">★★★★★</span>', f'<div class="row-wrap">{chips("sr1", ["1", "2", "3", "4", "5"], 4)}</div>', f'<div class="row-wrap"><a class="btn btn-sm btn-primary" href="satisfaction.html#rated">Save</a><a class="btn btn-sm btn-ghost" href="#act-reopen">Reopen</a></div>'],
 ['C-1030', 'T*** L***', '18 Nov', '<span class="stars-static">★★★★</span>', f'<div class="row-wrap">{chips("sr2", ["1", "2", "3", "4", "5"], 3)}</div>', f'<div class="row-wrap"><a class="btn btn-sm btn-primary" href="satisfaction.html#rated">Save</a><a class="btn btn-sm btn-ghost" href="#act-reopen">Reopen</a></div>'],
 ['C-1026', 'M*** R***', '17 Nov', '<span class="stars-static">★★</span>', f'<div class="row-wrap">{chips("sr3", ["1", "2", "3", "4", "5"], 1)}</div>', f'<div class="row-wrap"><a class="btn btn-sm btn-primary" href="satisfaction.html#rated">Save</a><a class="btn btn-sm btn-danger" href="#act-reopen">Reopen</a></div>']]), flush=True)}
<div class="callout">{ic('info')}<div>A sample of closed cases gets an independent call. <b>Reopen</b> sends the case one level up — never back to the same officer.</div></div>
''', title='Satisfaction calls', subtitle='Independent calls to a sample of closed cases', crumbs=[('Calls', None), ('Satisfaction', None)], active='satisfaction.html')
