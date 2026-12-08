from kit import *

R = 'officer'

def chk(i=''):
    return '<input type="checkbox" aria-label="Select row" %s>' % i

def cases_rows(ids):
    return [[chk()] + case_row(c) for c in ids]

def cases_tbl(ids):
    if not ids:
        return empty('check-circle', 'Nothing here. Great work!')
    return table([''] + CASE_HEADERS + ['Owner'], cases_rows(ids), wrap=(3,))

# ================================================================ O1 Home
due_soon = case_mini(['C-1051', 'C-1044', 'C-1049', 'C-1053', 'C-1040'])
exceptions_card = card('Payment exceptions (2)', f'''<div class="list" style="box-shadow:none;border:0">
  {list_item('alert', 'Rahman Ali · C-1051', 'Bank: credit failed — account closed', tone='danger', end=badge('failed'))}
  {list_item('alert', 'Kavitha Subramaniam · C-1047', 'Name on bank account does not match', tone='warning', end=badge('failed'))}</div>''',
  actions=f'<a class="btn btn-sm btn-secondary" href="exceptions.html">Open exceptions</a>', flush=True)
flags_card = card('Red flags on my branch (2)', f'''<div class="list" style="box-shadow:none;border:0">
  {list_item('zap', 'F-301 · Money held too long', 'Branch A · 9 days (limit 3)', href='flags.html', tone='danger')}
  {list_item('zap', 'F-302 · Low confirmation', 'Branch A · 62% vs 85% average', href='flags.html', tone='warning')}</div>''', flush=True)
notices_card = card('Notices', f'''<div class="stack">
  <div class="callout warn">{ic('alert')}<div><b>At-risk alert (E3) — C-1051</b><br>85% of time used. Due today 17:00. <a href="case-detail.html"><b>Open case</b></a></div></div>
  <div class="callout">{ic('info')}<div><b>New case C-1053</b> from Mohd Faiz needs acknowledgement by 18:00.</div></div></div>''')
desktop('officer/home.html', R, 'O1', 'Case officer home', f'''
<div class="kpi-row">
  {kpi('4', 'Due today', tone='warning', icon='clock', href='cases.html')}
  {kpi('3', 'At risk', tone='danger', icon='alert', href='cases.html')}
  {kpi('0', 'Overdue', tone='success', icon='check-circle', href='cases.html')}
  {kpi('1', 'New', tone='info', icon='star', href='cases.html')}
  {kpi('1', 'Waiting citizen', icon='pause', href='cases.html')}
</div>
<div class="grid-main">
  <div class="stack-lg">{card('My cases due soon', due_soon, actions='<a class="btn btn-sm btn-primary" href="cases.html">Open my cases</a>', flush=True)}{flags_card}</div>
  <div class="stack-lg">{notices_card}{exceptions_card}</div>
</div>
''', title='Good morning, Aisyah', subtitle='Thursday 20 November 2026 · You have 4 cases due today',
 actions=f'<a class="btn btn-secondary" href="exceptions.html">{ic("alert")} Open exceptions</a><a class="btn btn-primary" href="cases.html">{ic("flag")} Open my cases</a>', active='home.html')

# ================================================================ O2 My cases
filters = f'''<div class="toolbar-card"><form class="toolbar" action="cases.html">
  <div class="field">{sel('Scheme', 'fs', ['All schemes', 'Household Aid', 'Elderly Allowance', 'Education Aid'])}</div>
  <div class="field">{sel('Category', 'fc', ['All categories', 'Not received', 'Received less', 'Payment delayed', 'Payment failed', 'Wrong details'])}</div>
  <div class="field">{sel('Priority', 'fp', ['All priorities', 'P1 Critical', 'P2 High', 'P3 Medium', 'P4 Low'])}</div>
  <div class="field">{sel('Area', 'fa', ['Branch A', 'Branch A · Street 4', 'Branch A · Street 6'])}</div>
  <span class="spacer"></span><button class="btn btn-secondary" type="submit">{ic('filter')} Apply</button>
  <a class="btn btn-primary" href="#act-bulk-ack">{ic('check')} Acknowledge selected</a></form></div>'''
desktop('officer/cases.html', R, 'O2', 'My cases', alert('success', '<b>Case created.</b> A receipt with the case number was sent to the person.', id='created') + filters + '<div class="card card-flush"><div class="card-body" style="padding:var(--s4) var(--s5) 0">' + tabs('oc', [
  ('New', 1, cases_tbl(['C-1053'])),
  ('In progress', 4, cases_tbl(['C-1051', 'C-1049', 'C-1044', 'C-1040'])),
  ('Due soon', 3, cases_tbl(['C-1051', 'C-1044', 'C-1053'])),
  ('Overdue', 0, cases_tbl([])),
  ('Waiting', 1, cases_tbl(['C-1047'])),
  ('Referred', 0, cases_tbl([])),
  ('Escalated away', 2, cases_tbl(['C-1042', 'C-1033']) + f'<p class="small muted mt-3">{ic("info","ic-sm")} These cases moved to a higher level after a deadline or a critical rule. You can still follow them.</p>')]) + pagination('Showing 1–5 of 12') + '</div></div>',
 subtitle='Sorted by deadline · cases that are due first appear at the top', crumbs=[('Home', 'home.html'), ('My cases', None)], active='cases.html', actions=f'<a class="btn btn-secondary" href="new-case.html">{ic("plus")} Log a new case</a>')

# ================================================================ O3 Case file (C-1051)
trail_c1051 = timeline([
 ('done', 'Sanction S-2026-0441 approved', '02 Nov', None), ('done', 'Released → Region → District → Branch A', '04 – 07 Nov', None),
 ('problem', 'Held at Branch A 9 days (limit 3)', '08 – 17 Nov', 'Red flag F-301 raised.', 'alert'),
 ('done', 'Payment batch B-3302 sent to bank', '17 Nov', '500.00 for Rahman Ali'),
 ('problem', 'Bank result: credit failed', '17 Nov', 'Reason: <b>account closed</b>. The person has not received 500.00.', 'x'),
 ('current', 'Waiting for a fix and re-credit', 'Now', 'Update the bank record, then request a re-credit.', 'clock')], 'timeline-compact')
pay_tbl = table(['Month', 'Due', 'Amount', 'Bank result', 'Confirmation'], [
 ['Nov', '20 Nov', '500.00', badge('failed', 'Failed — account closed'), badge('none')],
 ['Oct', '20 Oct', '500.00', badge('credited'), badge('full')], ['Sep', '20 Sep', '500.00', badge('credited'), badge('full')],
 ['Aug', '20 Aug', '500.00', badge('credited'), badge('full')]], num=(2,))
tab_summary = f'''<div class="stack-lg">
{kv([('Complaint', 'I did not receive my 500.00 for November. The message says it was paid but my bank shows nothing.'), ('Category', 'Not received · P2 High'), ('Channel', 'App'), ('Filed', '18 Nov, 09:12'), ('Scheme', 'Household Aid · November · S-2026-0441'), ('Amount in question', '<b>500.00</b>')])}
<div class="callout bad">{ic('alert-circle')}<div><b>Bank says: account closed.</b> Ask Rahman Ali for new bank details, correct the record, then request a re-credit. See Payment exceptions.</div></div>
<div class="grid-2"><div><div class="eyebrow mb-2">Payment snapshot</div>{kv_list([('Sanction', 'S-2026-0441'), ('Batch', 'B-3302'), ('Bank account', '<span class="mask">****7730</span> · closed'), ('Bank code', 'AC01'), ('Related flag', 'F-301 (held 9 days)')])}</div><div><div class="eyebrow mb-2">Suggested next steps</div><div class="stack" style="gap:var(--s2)">{checkbox('Call Rahman Ali and get new bank details', 'ns1')}{checkbox('Correct the record (Payment exceptions)', 'ns2')}{checkbox('Request a re-credit from Finance', 'ns3')}{checkbox('Send the acknowledgement message', 'ns4', True)}</div></div></div></div>'''
tab_ben = f'''<div class="grid-2"><div>{kv([('Name', 'Rahman Ali'), ('ID number', '<span class="mask">******-**-3317</span>'), ('Phone', '<span class="mask">013-***-8820</span>'), ('Language', 'English'), ('Office', 'Branch A · District East'), ('Bank', '<span class="mask">****7730</span> · closed')])}</div>
<div><div class="eyebrow mb-3">Household (5)</div><div class="stack" style="gap:var(--s2)">''' + ''.join(f'<div class="row">{avatar(i, n)}<div><b class="small">{nm}</b><div class="xs muted">{r}</div></div></div>' for i, nm, r, n in [('RA', 'Rahman Ali', 'Head · 51', 1), ('NA', 'Noraini Ali', 'Spouse · 47', 2), ('HA', 'Hakim', 'Son · 17', 3), ('ZA', 'Zara', 'Daughter · 14', 4), ('IA', 'Ismail', 'Father · 79', 5)]) + f'''</div></div></div>
<div class="eyebrow mt-5 mb-2">Other cases</div><p class="small muted">None in the last 12 months.</p>'''
tab_evid = f'<div class="grid-3">{ph("Bank app screenshot · 18 Nov", "image")}{ph("Message from bank · 18 Nov", "image")}</div>'
tab_hist = timeline([
 ('done', 'Filed by Rahman Ali (App)', '18 Nov, 09:12', 'Not received · 500.00. Routed to Aisyah Rahman, due 20 Nov 17:00.'),
 ('done', 'Opened by Aisyah Rahman', '18 Nov, 11:40', 'Acknowledgement message has not yet been sent to the person.'),
 ('done', 'Reminder (E2) — 50% used', '19 Nov, 14:00', 'Sent to owner.'),
 ('problem', 'Bank result checked: account closed', '20 Nov, 09:30', 'Payment exception created.', 'x'),
 ('warn', 'At-risk alert (E3) — 85% used', '20 Nov, 14:00', 'Sent to Aisyah Rahman and Lee Mei Ling.', 'clock'),
 ('todo', 'Auto-escalation (E4) to L2 Lee Mei Ling', 'Today 17:00 if not solved', None, 'arrow-up')], 'timeline-compact')
tab_notes = f'''<div class="stack"><div class="callout">{ic('message')}<div><b>Aisyah Rahman · 20 Nov 09:45</b><br>Called the number on file twice — no answer. Will try again after lunch and message via the app.</div></div>
{form('case-detail.html', txt('Add an internal note', 'note', ph='Only staff can see notes', rows=3) + f'<button class="btn btn-secondary" type="submit">{ic("plus")} Add note</button>')}</div>'''
sla = f'''<div class="sla-box"><h3>{ic('clock')} SLA &amp; escalation</h3>
{kv_list([('Acknowledge', '✓ opened 18 Nov 11:40'), ('Resolve due', '<b>Today 17:00</b>'), ('Time used', '85%'), ('Escalation path', 'Next: <b>Lee Mei Ling (L2)</b> at 17:00')])}
<div class="mt-3">{ladder([('L1', 'current'), ('L2', ''), ('L3', ''), ('L4', ''), ('L5', ''), ('L6', '')])}</div>
<p class="xs muted mt-2">Clock rules: pauses only while waiting for the person (max 7 days). One extension per level (up to 50%, reason required, visible to the person). A breach stays on your record even if solved later.</p></div>'''
related = card('Related cases', f'<div class="list" style="box-shadow:none;border:0">{list_item("flag", "C-1049 · Tan Ah Kow", "Same scheme (HHA Nov) · received less", href="case-detail.html", end=prio(2))}</div>', flush=True)
def mform(action, inner, ok='Send', cls='btn-primary'):
    return form(action, inner + f'<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn {cls}" type="submit">{ok}</button></div>')
modals_o3 = (
 modal('modal-ack', 'Acknowledge this case', mform('case-detail.html#ack-done', f'<div class="field"><label>Message to the person (preview)</label><div class="callout">Hello Rahman, we received your complaint C-1051 about the missing 500.00. Your case officer Aisyah Rahman is checking it and will update you by 20 Nov 17:00.</div></div>', f'{ic("send")} Send'), 'A template message is sent to the person in their language.')
 + modal('modal-call', 'Call the beneficiary', mform('case-detail.html', f'<a class="btn btn-secondary btn-block mb-4" href="tel:+0000000000">{ic("phone")} Call <span class="mask">013-***-8820</span></a>' + sel('Call outcome', 'oc', ['Spoke to the person', 'No answer', 'Wrong number', 'Will call back']) + txt('Note', 'cn', rows=2), 'Save call'), 'The full number is hidden. The call is made through the system and logged.')
 + modal('modal-info', 'Request information', mform('case-detail.html#info-done', sel('Type of request', 'rt', ['More documents', 'Bank details', 'Clarify what happened', 'Confirm identity', 'Other']) + txt('What do you need from the person?', 'need', value='Please send the name and number of your new bank account, or a letter from your bank.', rows=3) + checkbox('New bank account number', 'q1', True) + checkbox('Letter from the bank', 'q2', True) + checkbox('Photo of ID', 'q3') + sel('Send by', 'sb', ['App and SMS', 'App only', 'SMS only', 'Call']) + inp('Reply needed by', 'by', type='date', value='2026-11-27') + f'<div class="callout warn">{ic("pause")}<div><b>The clock pauses</b> while we wait (max 7 days, 2 reminders).</div></div>', 'Send request'))
 + modal('modal-merge', 'Mark as duplicate', mform('case-detail.html', sel('Merge into case', 'mg', ['C-1049 · Tan Ah Kow', 'C-1053 · Mohd Faiz']) + txt('Reason', 'mr', rows=2), 'Merge'), 'The person is told. This case closes as “Merged”.')
 + modal('modal-esc', 'Escalate to L2', mform('case-detail.html', txt('Reason for escalating', 'er', ph='Why can this not be solved at your level?', rows=3, req=True) + f'<div class="callout">{ic("arrow-up")}<div>Lee Mei Ling (L2) becomes the owner with a new, shorter deadline. You stay on record.</div></div>', 'Escalate to L2', 'btn-warning')))
more = f'<details class="dropdown"><summary>More {ic("chevron-down","ic-sm")}</summary><div class="dropdown-menu"><a href="#modal-merge">{ic("copy")} Mark duplicate</a><a href="request-extension.html">{ic("clock")} Request extension</a><a href="request-rejection.html">{ic("x-circle")} Request rejection</a><hr><a href="#modal-esc">{ic("arrow-up")} Escalate</a></div></details>'
actions_bar = f'''<div class="action-bar"><a class="btn btn-secondary" href="#modal-ack">{ic('check')} Acknowledge</a><a class="btn btn-secondary" href="#modal-call">{ic('phone')} Call</a><a class="btn btn-secondary" href="#modal-info">{ic('message')} Request info</a>
<a class="btn btn-secondary" href="field-visit.html">{ic('map-pin')} Field visit</a><a class="btn btn-secondary" href="refer.html">{ic('send')} Refer</a><span class="spacer"></span>{more}<a class="btn btn-primary" href="action-report.html">{ic('clipboard')} Propose solution</a></div>'''
desktop('officer/case-detail.html', R, 'O3', 'Case file', f'''
{alert('success', '<b>Acknowledgement sent</b> to the citizen.', id='ack-done')}
{alert('info', '<b>Extension request sent</b> to the Office head. The clock keeps running until it is decided.', id='ext-sent', icon='clock')}
{alert('info', '<b>Clock paused</b> — waiting for the citizen to reply (max 7 days).', id='info-done', icon='pause')}
{alert('success', '<b>Field-visit task created</b> for Zul Ismail.', id='task-done')}
{alert('success', '<b>Referral sent</b> to Finance &amp; Payments. A separate timer is running.', id='ref-done')}
{alert('success', '<b>Sent to citizen for review.</b> Status is now Resolution proposed.', id='proposed')}
<div class="case-head"><h1 class="case-id">Case C-1051</h1>{prio(2)}{lvl(1, False)}<span class="st-main">{badge('progress')}</span><span class="st-alt">{badge('proposed')}</span><span class="muted small">Rahman Ali · Not received 500.00 · Household Aid</span></div>
<div class="card"><div class="card-body">{timer(85, 'Due today 17:00', 'At risk')}</div></div>
{actions_bar}
<div class="grid-main"><div class="card"><div class="card-body">{tabs('cd', [('Summary', None, tab_summary), ('Money trail', None, trail_c1051), ('Beneficiary', None, tab_ben), ('Payments', None, pay_tbl), ('Evidence', 2, tab_evid), ('History', None, tab_hist), ('Notes', 1, tab_notes)])}</div></div>
<div class="stack-lg">{sla}{related}</div></div>
''', title='Case C-1051', subtitle='Not received (500.00) — account closed', crumbs=[('Home', 'home.html'), ('My cases', 'cases.html'), ('C-1051', None)], active='cases.html', modals=modals_o3, header=False)

# ================================================================ O4 Field visit
CASE_STRIP = facts([('Case', '<a href="case-detail.html">C-1051</a>'), ('Person', 'Rahman Ali'), ('Issue', 'Not received · 500.00'), ('Priority', prio(2)), ('Due', 'Today 17:00')])
desktop('officer/field-visit.html', R, 'O4', 'Field visit request', f'''
{CASE_STRIP}
{fform('case-detail.html#task-done',
  fsec('Visit details', 'map-pin',
       sel('Assign field officer', 'fo', ['Zul Ismail · Branch A (3 visits today)', 'Another field officer'], req=True)
       + sel('Visit type', 'vt', ['Verify cash received', 'Household verification', 'Collect documents', 'Check for money demanded'], req=True)
       + sel('Priority', 'fpri', ['Normal', 'Urgent (within 24 hours)'])
       + inp('Due date', 'fd', type='date', value='2026-11-24', req=True)
       + sel('Preferred time window', 'tw', ['Morning 08:00–12:00', 'Afternoon 12:00–17:00', 'Any time'])
       + sel('Language for the visit', 'lg', ['English', 'Language 2', 'Language 3', 'Language 4']))
  + fsec('Where and who', 'user',
       inp('Address to visit', 'ad', value='Street 4, Branch A (from the record)', readonly=True)
       + inp('Contact person at the address', 'cp', value='Rahman Ali')
       + inp('Contact phone', 'cph', value='013-***-8820', readonly=True)
       + sel('Accessibility needs', 'an', ['None', 'Person cannot travel', 'Needs an interpreter', 'Elderly or sick person at home'])
       + wide(txt('Access or safety notes', 'sn', rows=2, ph='For example: call before arriving; dog at the gate; visit with a second officer')))
  + fsec('Checklist for the field officer', 'clipboard',
       checkbox('Confirm the person lives at the address', 'c1', True) + checkbox('Ask how much cash was received', 'c2', True) + checkbox('Ask whether anyone asked for money', 'c3', True)
       + checkbox('Collect new bank details or a bank letter', 'c4', True) + checkbox('Check the identity card', 'c5', True) + checkbox('Photograph the household (GPS and time)', 'c6')
       + checkbox('Take the person’s OTP sign-off', 'c7', True) + checkbox('Copy of proof of address', 'c8') + checkbox('Send the person an SMS before the visit', 'c9', True)
       + wide(txt('Reason for the visit', 'rsn', value='Check with the household whether they received 500.00, and whether anyone asked for money. The bank shows the account is closed.', rows=3, req=True))),
  f'<button class="btn btn-primary" type="submit">{ic("map-pin")} Create task</button><a class="btn btn-ghost" href="case-detail.html">Cancel</a><span class="small muted" style="margin-left:auto">{ic("info", "ic-sm")} A field visit does not pause the case clock. If it is late, the case still moves up.</span>')}
''', title='Request a field visit', subtitle='Case C-1051 · Rahman Ali', crumbs=[('Home', 'home.html'), ('C-1051', 'case-detail.html'), ('Field visit', None)], active='field-visit.html')

# ================================================================ O5 Refer
desktop('officer/refer.html', R, 'O5', 'Refer case', f'''
{CASE_STRIP}
{fform('case-detail.html#ref-done',
  fsec('Who should act', 'send',
       sel('Send to team', 'team', ['Finance & Payments', 'Bank liaison', 'Other department'], req=True)
       + sel('Contact queue', 'queue', ['Re-credit desk', 'Bank returns', 'Account verification', 'Policy query'])
       + sel('Referral type', 'rt', ['Re-credit', 'Bank confirmation', 'Account change check', 'Information request'], req=True)
       + sel('Priority', 'rp', ['Normal', 'Urgent'])
       + inp('Answer needed by', 'rb', type='date', value='2026-11-21', req=True)
       + checkbox('Copy my office head (Lee Mei Ling)', 'cc', True))
  + fsec('What it is about', 'banknote',
       inp('Amount involved', 'ra', value='500.00') + inp('Bank account (masked)', 'ba', value='****7730', readonly=True) + inp('Payment batch', 'pb', value='B-3302', readonly=True)
       + inp('Bank return code', 'rc', value='AC01 · Account closed', readonly=True) + inp('Bank reference (if known)', 'br', ph='e.g. BK-209918') + inp('Sanction', 'sn', value='S-2026-0441', readonly=True)
       + wide(txt('What do you need them to do?', 'q', value='Please check why account ****7730 was closed and issue a re-credit of 500.00 once the new account is verified.', rows=3, req=True))
       + wide(txt('Expected outcome', 'eo', value='Re-credit made and a payment reference sent to me so I can close the case with proof.', rows=2)))
  + fsec('Attachments', 'paperclip', docrow('Bank return notice', 'PDF from the bank feed', done='AC01-return-17Nov.pdf') + docrow('New bank details from the person', 'Letter or screenshot') + docrow('Supporting note', 'Optional')),
  f'<button class="btn btn-primary" type="submit">{ic("send")} Refer</button><a class="btn btn-ghost" href="case-detail.html">Cancel</a><span class="small muted" style="margin-left:auto">{ic("clock", "ic-sm")} The referral has its own deadline (E10). The case itself still escalates on time if it is not solved.</span>')}
''', title='Refer to another team', subtitle='Case C-1051', crumbs=[('Home', 'home.html'), ('C-1051', 'case-detail.html'), ('Refer', None)], active='cases.html')

# ================================================================ O6 Action report
desktop('officer/action-report.html', R, 'O6', 'Action report', f'''
{CASE_STRIP}
{fform('case-detail.html#proposed',
  fsec('What was done', 'clipboard',
       '<div class="field span-all"><span class="label">Outcome <span class="req">*</span></span>' + chips('out', ['Paid', 'Corrected', 'Explained', 'Other'], 0) + '</div>'
       + sel('Root cause', 'rcz', ['Bank account closed', 'Name mismatch', 'Agent deduction', 'Holding delay', 'Data entry error', 'No error found'], req=True)
       + sel('Corrective action', 'ca', ['Re-credit to person', 'Record corrected', 'Agent suspended', 'Explained to person', 'Referred to Integrity'], req=True)
       + wide(txt('What you did, step by step', 'steps', value='Confirmed the account was closed. Collected new bank details from Rahman Ali by phone, corrected the record and asked Finance for a re-credit.', rows=3, req=True)))
  + fsec('Proof of payment', 'banknote',
       inp('Payment reference', 'ref', value='RC-55131', req=True, hint='Required. You cannot close without proof.') + inp('Amount paid', 'amt', value='500.00', req=True) + inp('Payment date', 'pdt', type='date', value='2026-11-20')
       + sel('Paid to', 'pto', ['New bank account ****9042', 'Original account ****7730', 'Cash office']) + sel('Paid by', 'pby', ['Finance & Payments', 'Branch A office', 'District East']) + inp('Approved by', 'apb', value='Lee Mei Ling · L2')
       + wide(docrow('Attach proof — re-credit slip', 'PDF or photo', done='RC-55131-slip.pdf · 220 KB', req=True)))
  + fsec('Message to the person', 'message',
       sel('Message template', 'tpl', ['Paid — re-credited', 'Corrected record', 'Explained — no error', 'Other']) + sel('Send by', 'sb', ['App and SMS', 'App only', 'SMS only', 'Call centre call'])
       + wide(txt('Message to the citizen', 'msg', value='Hello Rahman, we have corrected your bank details and re-credited 500.00 to your new account (ref RC-55131). Please confirm that you have received it.', rows=3))
       + wide(txt('Internal note (not shown to the person)', 'inote', rows=2, ph='For the case history'))
       + checkbox('I confirm the proof above is genuine and complete', 'conf', True)),
  f'<button class="btn btn-primary" type="submit">{ic("send")} Submit for citizen review</button><a class="btn btn-ghost" href="case-detail.html">Cancel</a><span class="small muted" style="margin-left:auto">{ic("lock", "ic-sm")} Proof, not words: a “paid” outcome needs a payment reference.</span>')}
{side_by_side(
  card('What the citizen will see', f'<div class="callout good">{ic("check-circle")}<div><b>Proposed solution</b><br>500.00 re-credited to your new bank account on 20 Nov (ref RC-55131).</div></div><p class="small muted mt-3">They can <b>Accept &amp; close</b> or <b>Reject</b>. If they reject, the case goes up a level — never back to you.</p>', icon='eye'),
  card('Before you submit', '<div class="stack" style="gap:var(--s2)">' + ''.join(f'<div class="row">{ic("check-circle")}<span class="small">{x}</span></div>' for x in ['Payment reference is filled in', 'Proof document is attached', 'Amount matches what was missing', 'Message is clear and polite', 'The person’s language is used']) + '</div>', icon='shield-check'))}
''', title='Action report', subtitle='Case C-1051 · propose a solution with proof', crumbs=[('Home', 'home.html'), ('C-1051', 'case-detail.html'), ('Action report', None)], active='cases.html')

# ================================================================ O7 Request rejection
desktop('officer/request-rejection.html', R, 'O7', 'Request rejection', f'''
{CASE_STRIP}
<div class="callout warn">{ic('alert')}<div>Only your office head can reject a case as invalid. Your request goes to <b>Lee Mei Ling (L2)</b> for approval. The person is not told until she approves.</div></div>
{fform('../supervisor/approvals.html',
  fsec('Why this case is invalid', 'x-circle',
       sel('Rejection category', 'rcat', ['Duplicate of an existing case', 'Payment received in full (bank proof)', 'Person not eligible', 'Outside the scheme period', 'Cannot be traced', 'Other'], req=True)
       + sel('Rule cited', 'rule', ['Duplicate of an existing case', 'Payment was received in full (bank proof)', 'Person not eligible under scheme rule', 'Outside the scheme period', 'Other (explain)'], req=True)
       + inp('Related case or record', 'rel', ph='e.g. C-1049')
       + wide(txt('Reason', 'rr', ph='Explain why this complaint is invalid', rows=3, req=True)))
  + fsec('Checks you made', 'search',
       checkbox('I checked the bank statement', 'k1') + checkbox('I contacted the person', 'k2') + checkbox('I checked the money trail', 'k3') + checkbox('I checked for a duplicate case', 'k4')
       + inp('Date person was contacted', 'dc', type='date') + sel('Contact result', 'cr', ['Person agrees', 'Person disagrees', 'No answer', 'Not contacted']))
  + fsec('Evidence', 'paperclip', docrow('Bank statement or record', 'Required for a payment-received rejection', req=True) + docrow('Call or message log', 'Optional') + docrow('Other evidence', 'Optional'))
  + wide(checkbox('I confirm the information above is true and complete', 'decl', True)),
  f'<button class="btn btn-primary" type="submit">{ic("send")} Send to supervisor</button><a class="btn btn-ghost" href="case-detail.html">Cancel</a>')}
''', title='Request rejection', subtitle='Case C-1051', crumbs=[('Home', 'home.html'), ('C-1051', 'case-detail.html'), ('Request rejection', None)], active='cases.html')

# ================================================================ O8 Exceptions
exc_rows = [['<a class="row-link" href="case-detail.html">C-1051</a>', 'Rahman Ali', '<span class="mask">****7730</span>', '500.00', bd('b-bad', 'Account closed', 'x'), '17 Nov', f'<div class="row"><a class="btn btn-sm btn-primary" href="beneficiary.html">Fix record</a><a class="btn btn-sm btn-secondary" href="case-detail.html#modal-call">Contact</a><a class="btn btn-sm btn-ghost" href="#modal-recredit">Re-credit request</a></div>'],
            ['<a class="row-link" href="case-detail.html">C-1047</a>', 'Kavitha Subramaniam', '<span class="mask">****2208</span>', '300.00', bd('b-warn', 'Name mismatch', 'alert'), '17 Nov', f'<div class="row"><a class="btn btn-sm btn-primary" href="beneficiary.html">Fix record</a><a class="btn btn-sm btn-secondary" href="#act-contact">Contact</a><a class="btn btn-sm btn-ghost" href="#modal-recredit">Re-credit request</a></div>']]
others = [['T*** W***', '****3041', '500.00', 'Name mismatch', 'Priya Nair'], ['M*** H***', '****8815', '500.00', 'Account closed', 'Daniel Tan'], ['S*** B***', '****1190', '500.00', 'Invalid account number', 'Hafiz Omar'], ['A*** R***', '****5527', '500.00', 'Name mismatch', 'Daniel Tan'], ['L*** K***', '****6903', '300.00', 'Bank timeout', 'Priya Nair']]
desktop('officer/exceptions.html', R, 'O8', 'Payment exceptions', f'''
<div class="kpi-row">{kpi('2', 'Need your action', tone='danger', icon='alert')}{kpi('11', 'Handled by colleagues', icon='users')}{kpi('12', 'Failed in batch B-3302', tone='warning', icon='x-circle')}{kpi('4,188', 'Credited OK', tone='success', icon='check-circle')}</div>
{card('Assigned to me', table(['Case', 'Person', 'Bank account', 'Amount', 'Reason', 'Failed', 'Actions'], exc_rows, num=(3,)), flush=True)}
{card('Other failures in batch B-3302 (11)', table(['Person', 'Bank account', 'Amount', 'Reason', 'Owner'], others, num=(2,)) + f'<p class="small muted" style="padding:var(--s3) var(--s5)">5 of 11 shown · names are masked for officers who do not own the case. Kavitha’s payment is from batch B-3305 (Elderly Allowance).</p>', flush=True)}
{card('Reasons for failure', bar_chart([('Name mismatch', 42, '5', 'warn'), ('Account closed', 33, '4', 'bad'), ('Invalid account no.', 17, '2', ''), ('Bank timeout', 8, '1', 'teal')]))}
''', title='Payment exceptions', subtitle='Failed payments and validation issues, with reasons · batch B-3302', crumbs=[('Home', 'home.html'), ('Payment exceptions', None)], active='exceptions.html',
 modals=modal('modal-recredit', 'Request a re-credit', form('exceptions.html', sel('Case', 'rc', ['C-1051 · Rahman Ali · 500.00', 'C-1047 · Kavitha Subramaniam · 300.00']) + txt('Note to Finance', 'rn', value='Bank details corrected and verified.', rows=2) + f'<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">{ic("send")} Send to Finance</button></div>')))

# ================================================================ O9 Beneficiary
desktop('officer/beneficiary.html', R, 'O9', 'Beneficiary record', f'''
<div class="card"><div class="card-body row">{avatar('SA', 1, 'avatar-xl')}<div class="spacer"><h2>Siti Aminah</h2><p class="muted small">ID <span class="mask">******-**-5521</span> · phone <span class="mask">012-***-4410</span> · Branch A · District East</p><div class="row mt-2">{bd('b-ok', '3 active benefits', 'check')}{bd('b-escalated', '1 open case', 'flag')}</div></div><a class="btn btn-primary" href="new-case.html">{ic('plus')} New case for person</a></div></div>
<div class="card"><div class="card-body">{tabs('bn', [
 ('Profile', None, kv([('Full name', 'Siti Aminah'), ('Age', '42'), ('Language', 'English'), ('Bank', '<span class="mask">****4521</span> · Verified'), ('Vulnerability flag', 'None'), ('Registered', '14 Dec 2025')])),
 ('Household', 4, table(['Name', 'Relation', 'Age', 'Notes'], [['Siti Aminah', 'Head', '42', '—'], ['Fatimah Hassan', 'Mother', '74', 'Elderly care'], ['Adam', 'Son', '12', 'In school'], ['Nur Aisyah', 'Daughter', '9', 'In school']])),
 ('Benefits', 3, table(['Scheme', 'Amount', 'For', 'Status'], [['Household Aid', '500.00', 'Siti Aminah', badge('active')], ['Elderly Allowance', '300.00', 'Fatimah Hassan (rep: Siti)', badge('active')], ['Education Aid', '150.00', 'Adam', badge('active')]], num=(1,))),
 ('Payments', None, table(['Month', 'Credited', 'Confirmation'], [['Nov', '500.00 · 17 Nov', badge('less', 'Reported 300.00')], ['Oct', '500.00', badge('full')], ['Sep', '500.00', badge('full')], ['Aug', '500.00', badge('full')]], num=(1,))),
 ('Cases', 2, table(['Case', 'Category', 'Status'], [[case_link('C-1042', 'case-detail.html'), 'Received less → Money demanded', badge('esc', level=3)], ['C-1035', 'Elderly Allowance Oct delayed', badge('closed')]])),
 ('Access log', None, table(['When', 'Who', 'Why'], [['20 Nov 09:10', 'Kumar Raj (District officer)', 'Case C-1042 direction'], ['19 Nov 14:20', 'Zul Ismail (Field officer)', 'Verification visit T-221'], ['17 Nov 15:30', 'Aisyah Rahman (Case officer)', 'Acknowledged C-1042']]))])}</div></div>
''', title='Siti Aminah', subtitle='Beneficiary record · every view is logged', crumbs=[('Home', 'home.html'), ('Beneficiary search', None)], active='beneficiary.html')

# ================================================================ O10 My red flags
def flag_card(fid, title, rule, amt, body, tone):
    return card(f'{fid} · {title}', f'''<div class="row-wrap mb-3">{bd('b-bad' if tone == 'danger' else 'b-warn', rule, 'zap')}{bd('b-progress', 'Assigned to Kumar Raj', 'user')}{(f'<span class="small muted">Amount: <b>{amt}</b></span>') if amt else ''}</div><p class="small">{body}</p>''', tone=tone,
      footer=f'<a class="btn btn-sm btn-secondary" href="#act-explain">{ic("message")} Explain</a><a class="btn btn-sm btn-secondary" href="exceptions.html">{ic("edit")} Correct</a><a class="btn btn-sm btn-warning" href="#act-escalate-flag">{ic("arrow-up")} Escalate</a>')
desktop('officer/flags.html', R, 'O10', 'My red flags', f'''
<div class="grid-2">{flag_card('F-301', 'Money held too long', 'RF02', '2,100,000.00', 'Sanction S-2026-0441 stayed at Branch A for <b>9 days</b> (08–17 Nov). The limit is 3 working days. The district officer has been notified. If you know why, add an explanation.', 'danger')}
{flag_card('F-302', 'Low confirmation rate', 'RF04', '', 'Only <b>62%</b> of people in Branch A confirmed receiving the full amount, compared with 85% on average. This can happen even when books balance, so it is a signal to look closer.', 'warning')}</div>
{card('How red flags work', f'<ol class="stack" style="gap:var(--s2)"><li class="small">The system raises a flag automatically when a rule is broken.</li><li class="small">Every flag has an owner, a deadline and a next action.</li><li class="small">You can <b>explain</b> what happened, <b>correct</b> the record, or <b>escalate</b> to the district officer.</li></ol>', icon='info')}
''', title='Red flags on my branch', subtitle='2 flags · visible to you because they involve Branch A', crumbs=[('Home', 'home.html'), ('Red flags', None)], active='flags.html')

# ================================================================ O11 Messages
threads = [('LM', 'Lee Mei Ling', 'Local office head · online', 'Please clear C-1051 before 17:00', '10:12', 1, 'C-1051',
            [('in', 'Good morning Aisyah. C-1051 is at 85% — can you clear it before 17:00?', '10:12'), ('out', 'Yes. The bank says the account is closed. I am waiting for the new details and will request a re-credit today.', '10:20'), ('in', 'Thanks. If you need an extension, send me the reason in the approvals queue.', '10:22')]),
           ('ZI', 'Zul Ismail', 'Field officer · in the field', 'Visit report for T-221 uploaded', '09:40', 3, 'T-221',
            [('in', 'Visit for T-221 is done. Photos and the signed OTP are uploaded.', '09:38'), ('out', 'Thank you Zul. Did anyone ask the family for money?', '09:40'), ('in', 'No. They confirmed they received the full amount.', '09:41')]),
           ('FP', 'Finance & Payments', 'Finance team', 'Re-credit request received', 'Yesterday', 2, 'C-1051',
            [('out', 'Re-credit request for C-1051 sent. New account details attached.', 'Yesterday 15:10'), ('in', 'Received. We will include it in the next batch (B-3306). Reference RC-55131.', 'Yesterday 15:42')])]
def msg_panel(i, nm, role, last, t, n, link, bubbles):
    chat = ''.join(f'<div class="bubble {k}">{x}<small>{w}</small></div>' for k, x, w in bubbles)
    return (f'<div class="pane-thread" style="padding:0"><div class="row-between"><div class="row">{avatar(i, n)}<div><b>{nm}</b><div class="xs muted">{role}</div></div></div><span class="chip">{ic("link", "ic-sm")} Linked: {link}</span></div><hr style="margin:var(--s3) 0">'
            f'<div class="chat" style="min-height:260px">{chat}</div>'
            f'<form class="row mt-4" action="messages.html#sent"><div class="input-affix" style="flex:1"><input type="text" placeholder="Write a message…" aria-label="Message to {nm}"></div><a class="btn btn-secondary" href="#act-attach-case">{ic("paperclip")} Attach case</a><button class="btn btn-primary" type="submit">{ic("send")} Send</button></form></div>')
desktop('officer/messages.html', R, 'O11', 'Messages', f'''
{alert('success', '<b>Message sent.</b>', id='sent', icon='send')}
{card('', tabs('mg', [(f'<span class="row" style="gap:var(--s3)">{avatar(i, n)}<span><b>{nm}</b><small>{last}</small></span></span>', None, msg_panel(i, nm, role, last, t, n, link, bub)) for i, nm, role, last, t, n, link, bub in threads], side=True))}
''', title='Messages', crumbs=[('Home', 'home.html'), ('Messages', None)], active='messages.html')

# ================================================================ O12 Knowledge
desktop('officer/knowledge.html', R, 'O12', 'Knowledge base', f'''
<form class="toolbar-card" action="knowledge.html"><div class="input-affix"><span class="affix-ic">{ic('search')}</span><input type="search" placeholder="Search articles and templates" aria-label="Search knowledge base"></div></form>
<div class="grid-2">
{card('Articles', '<div class="list" style="box-shadow:none;border:0">' + ''.join(list_item('file', t, m, href='article.html') for t, m in [('How to handle “account closed” bank failures', 'Payments · updated 12 Nov'), ('When a case becomes critical (rule E7)', 'Escalation · updated 02 Nov'), ('Asking a person for more information (clock rules)', 'Case handling · updated 28 Oct'), ('Proof you need before proposing a solution', 'Case handling · updated 28 Oct'), ('Protected identity — what you can and cannot see', 'Privacy · updated 15 Oct')]) + '</div>', flush=True)}
{card('Reply templates', '<div class="list" style="box-shadow:none;border:0">' + ''.join(list_item('message', t, m, end=f'<a class="btn btn-sm btn-secondary" href="#act-insert">Insert</a>') for t, m in [('Acknowledgement', 'Hello, we received your complaint…'), ('Need more information', 'To continue, please send us…'), ('Paid — re-credited', 'We have re-credited…'), ('Explained — no error', 'We checked your payment and…'), ('Escalated notice', 'Your case has moved to…')]) + '</div>', flush=True)}</div>
''', title='Knowledge base & templates', subtitle='Guides and ready-made replies in every language', crumbs=[('Home', 'home.html'), ('Knowledge base', None)], active='knowledge.html')

# ================================================================ O13 Performance
desktop('officer/performance.html', R, 'O13', 'My performance', f'''
<div class="kpi-row">{kpi('64', 'Cases handled', icon='flag')}{kpi('91%', 'On time', tone='success', icon='clock', trend=('up', '+3 pts'))}{kpi('1', 'Breaches', tone='warning', icon='alert')}{kpi('4%', 'Reopened', icon='refresh')}{kpi('4.4', 'Rating (of 5)', tone='success', icon='star', trend=('up', '+0.2'))}</div>
<div class="grid-2">{card('Cases handled by month', col_chart([('Jun', '9', 55), ('Jul', '10', 62), ('Aug', '11', 68), ('Sep', '12', 75), ('Oct', '10', 62), ('Nov', '12', 75)]))}
{card('On-time rate', bar_chart([('Jun', 88, '88%', 'good'), ('Jul', 90, '90%', 'good'), ('Aug', 92, '92%', 'good'), ('Sep', 89, '89%', 'warn'), ('Oct', 93, '93%', 'good'), ('Nov', 91, '91%', 'good')]))}</div>
<div class="callout warn">{ic('alert')}<div><b>1 breach on record.</b> A breach stays on your record even when the case is solved later. It was a P3 case in September.</div></div>
''', title='My performance', subtitle='Based on the last 6 months', actions=chips('per', ['Last 6 months', 'This month', 'This year'], 0), crumbs=[('Home', 'home.html'), ('My performance', None)], active='performance.html')
