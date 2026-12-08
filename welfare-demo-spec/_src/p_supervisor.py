from kit import *

R = 'supervisor'
def chk():
    return '<input type="checkbox" aria-label="Select row">'

def _opt(i, name, sub, extra='', on=False):
    return (f'<input type="radio" name="to" id="to{i}"{" checked" if on else ""}><label class="option-card" for="to{i}" style="padding:var(--s3)">'
            f'<span class="oc-main"><span class="oc-title">{name}</span><br><span class="oc-sub">{sub}</span></span>{extra}</label>')

REASSIGN_MODAL = modal('modal-reassign', 'Reassign case', form('escalated.html#reassigned',
    '<div class="field"><label>Move to</label><div class="option-list" style="gap:var(--s2)">'
    + _opt(1, 'Daniel Tan', '7 open cases · light load', bd('b-ok', 'Recommended'), True)
    + _opt(2, 'Hafiz Omar', '4 open cases · lightest load')
    + _opt(3, 'Aisyah Rahman', '12 open cases · busy')
    + _opt(4, 'Priya Nair', '15 open cases · overloaded, 2 breaches', bd('b-bad', 'Not advised'))
    + '</div></div><p class="small muted">The timer keeps running. The new and old officer and the person are told.</p>'
    '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Reassign</button></div>'))
ESC_MODAL = modal('modal-esc', 'Escalate to District officer (L3)', form('escalated.html', txt('Reason', 'er', ph='Why can this not be solved at your level?', rows=3, req=True) + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-warning" type="submit">Escalate to L3</button></div>'))

# ================================================================ S1 Home
workload = bar_chart([('Aisyah Rahman', 80, '12'), ('Daniel Tan', 47, '7'), ('Priya Nair', 100, '15', 'bad'), ('Hafiz Omar', 27, '4', 'good')])
at_risk = case_mini(['C-1044', 'C-1051', 'C-1046', 'C-1048', 'C-1050', 'C-1049'])
esc_items = ''.join(list_item('chevrons-up', f'{c} · {CASES[c]["person"]}', f'{CASES[c]["cat"]} · breached by {b}', href='escalated.html', tone='warning', end=timer_mini(CASES[c]['pct']))
                    for c, b in [('C-1033', 'Priya Nair'), ('C-1056', 'Priya Nair'), ('C-1058', 'Daniel Tan')])
esc_prev = card('Escalated to me (3)', '<div class="list" style="box-shadow:none;border:0">' + esc_items + '</div>', actions='<a class="btn btn-sm btn-primary" href="escalated.html">Open</a>', flush=True)
appr_items = ''.join(list_item(i, t, m, href='approvals.html') for i, t, m in [('x-circle', 'Rejection request', 'C-1040 · by Aisyah Rahman'), ('clock', 'Extension request', 'C-1044 · by Aisyah Rahman'), ('users', 'Beneficiary list change', '2 late names · by Hafiz Omar'), ('bank', 'Bank detail change', 'Ong Bee Hoon')])
appr_prev = card('Approvals waiting (4)', '<div class="list" style="box-shadow:none;border:0">' + appr_items + '</div>', actions='<a class="btn btn-sm btn-secondary" href="approvals.html">Open</a>', flush=True)
desktop('supervisor/home.html', R, 'S1', 'Office head home', f'''
<div class="kpi-row">
  {kpi('38', 'Open cases', icon='flag')}{kpi('7', 'Due today', tone='warning', icon='clock')}{kpi('6', 'At risk', tone='danger', icon='alert')}{kpi('2', 'Overdue', tone='danger', icon='x-circle')}{kpi('3', 'Escalated in', tone='warning', icon='chevrons-up', href='escalated.html')}
</div>
{alert('danger', '<b>Funds held 9 days</b> at this office (limit 3) · <a href="funds.html"><b>Open funds</b></a>', icon='banknote')}
<div class="grid-main"><div class="stack-lg">{card('At-risk cases (6)', at_risk, actions='<a class="btn btn-sm btn-secondary" href="cases.html">All cases</a>', flush=True)}
{card('Team workload (open cases)', workload + '<p class="small muted mt-3">' + ic('alert', 'ic-sm') + ' Priya Nair has <b>15 open cases and 2 breaches</b>. Consider reassigning.</p>', actions='<a class="btn btn-sm btn-secondary" href="cases.html">Reassign cases</a>')}</div>
<div class="stack-lg">{esc_prev}{appr_prev}{card('Office scorecard', bar_chart([('On time', 82, '82%', 'warn'), ('Confirmed full', 62, '62%', 'bad'), ('Satisfaction', 72, '3.6 / 5', 'warn')]) + '<div class="mt-3">' + kv_list([('Confirmed full vs district', bd('b-bad', '24 pts below', 'trending-down')), ('Average days to resolve', '3.4 days')]) + '</div>', actions='<a class="btn btn-sm btn-ghost" href="scorecard.html">Open</a>')}</div></div>
''', title='Good morning, Lee Mei Ling', subtitle='Branch A · Thursday 20 November 2026', actions=f'<a class="btn btn-secondary" href="lists.html">{ic("users")} Open lists</a><a class="btn btn-primary" href="escalated.html">{ic("chevrons-up")} Escalated to me</a>', active='home.html', modals=REASSIGN_MODAL)

# ================================================================ S2 All office cases
ids2 = ['C-1051', 'C-1049', 'C-1047', 'C-1044', 'C-1040', 'C-1053', 'C-1046', 'C-1048', 'C-1050', 'C-1052', 'C-1033', 'C-1056', 'C-1058']
rows2 = [[chk()] + case_row(c) + [acts([('users', 'Reassign', '#modal-reassign')])] for c in ids2]
desktop('supervisor/cases.html', R, 'S2', 'All office cases', f'''
<div class="toolbar-card"><form class="toolbar" action="cases.html">
  <div class="field">{sel('Owner', 'fo', ['All officers', 'Aisyah Rahman', 'Daniel Tan', 'Priya Nair', 'Hafiz Omar'])}</div>
  <div class="field">{sel('Scheme', 'fs', ['All schemes', 'Household Aid', 'Elderly Allowance', 'Education Aid'])}</div>
  <div class="field">{sel('Priority', 'fp', ['All priorities', 'P1', 'P2', 'P3', 'P4'])}</div>
  <div class="field">{sel('Status', 'fst', ['All open', 'At risk', 'Overdue', 'Escalated', 'Waiting'])}</div>
  <span class="spacer"></span><button class="btn btn-secondary" type="submit">{ic('filter')} Apply</button><a class="btn btn-primary" href="#modal-reassign">{ic('users')} Reassign selected</a></form></div>
{card('', table([''] + CASE_HEADERS + ['Owner', ''], rows2, wrap=(3,)) + pagination('Showing 1–13 of 38'), flush=True)}
''', title='All office cases', subtitle='Every case in Branch A, with owner', crumbs=[('Home', 'home.html'), ('All office cases', None)], active='cases.html', modals=REASSIGN_MODAL)

# ================================================================ S3 Approvals
def appr(title, who, body, ok='Approve'):
    return f'''<div class="card"><div class="card-body"><div class="row-between"><div class="row">{avatar(who[0], who[1])}<div><b>{title}</b><div class="small muted">Requested by {who[2]} · today</div></div></div>{bd('b-warn', 'Needs your decision', 'clock')}</div>
<div class="callout mt-4">{body}</div></div><div class="card-footer"><a class="btn btn-success" href="approvals.html#approved">{ic('check')} {ok}</a><a class="btn btn-secondary" href="#modal-return">{ic('arrow-left')} Return with comment</a></div></div>'''
desktop('supervisor/approvals.html', R, 'S3', 'Approvals', f'''
{alert('success', '<b>Approved.</b> The officer and (where needed) the person have been told.', id='approved')}
{alert('info', '<b>Returned with your comment.</b> The officer was notified.', id='returned', icon='arrow-left')}
{tabs('ap', [
 ('Rejections', 1, appr('Reject case C-1040 as invalid', ('AR', 1, 'Aisyah Rahman'), f'<div>{ic("info")}</div><div><b>Reason:</b> duplicate of an earlier address change already completed.<br><b>Rule cited:</b> Duplicate of an existing case · <a href="../officer/case-detail.html">Open case</a></div>')),
 ('Extensions', 1, appr('Extension for case C-1044', ('AR', 1, 'Aisyah Rahman'), f'<div>{ic("clock")}</div><div><b>Request:</b> +1 day (within the 50% limit) · <b>Reason:</b> waiting for the school to confirm the term fee.<br>The person will see the extension and the reason.</div>')),
 ('List changes', 1, appr('Add 2 names to the Household Aid list', ('HO', 3, 'Hafiz Omar'), f'<div>{ic("users")}</div><div><b>Change:</b> 2 late registrations after freeze. The list is frozen, so district approval is also needed (RF07 check).</div>', 'Approve &amp; forward to L3')),
 ('Bank changes', 1, appr('Bank change for Ong Bee Hoon', ('OH', 4, 'Ong Bee Hoon'), f'<div>{ic("bank")}</div><div><b>Change:</b> <span class="mask">****1984</span> → <span class="mask">****2231</span>. 3-day safety wait ends 22 Nov. SMS sent to the old number.</div>'))])}
''', title='Approvals', subtitle='Decisions waiting for you · 4', crumbs=[('Home', 'home.html'), ('Approvals', None)], active='approvals.html',
 modals=modal('modal-return', 'Return with comment', form('approvals.html#returned', txt('Your comment', 'cm', ph='What should the officer change?', rows=3, req=True) + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Return</button></div>')))

# ================================================================ S4 Escalated to me
esc_rows = []
for c, b in [('C-1033', 'Priya Nair'), ('C-1056', 'Priya Nair'), ('C-1058', 'Daniel Tan')]:
    r = case_row(c)[:7]
    r.append(f'<span class="badge b-bad">{ic("x","ic-sm")} {b}</span>')
    r.append(acts([('clipboard', 'Solve myself', '../officer/action-report.html', 'primary'), ('send', 'Direct officer', 'direct.html'), ('users', 'Reassign', '#modal-reassign'), ('arrow-up', 'Escalate', '#modal-esc', 'warn')]))
    esc_rows.append(r)
chain = (f'<div class="chain"><div class="link breach">{ic("x-circle")}<span><b>L1 · Priya Nair</b> missed the deadline (3 days)</span><span class="spacer"></span>{bd("b-bad", "Breached")}</div>'
         f'<div class="link now">{ic("user")}<span><b>L2 · Lee Mei Ling (you)</b> own it now · 2 days</span><span class="spacer"></span>{bd("b-escalated", "Now", "arrow-up")}</div>'
         f'<div class="link skip">{ic("building")}<span>L3 · Kumar Raj · next if the deadline passes</span></div></div>')
desktop('supervisor/escalated.html', R, 'S4', 'Escalated to me', f'''
{alert('success', '<b>Direction sent</b> — due 21 Nov 12:00. You stay accountable.', id='sent')}
{alert('success', '<b>Reassigned to Daniel Tan.</b> The timer keeps running; both officers and the person were told.', id='reassigned')}
<div class="callout warn">{ic('chevrons-up')}<div><b>You now own these cases.</b> Your deadline for each case is shown in the Timer column (2 working days at Level 2). If it passes, the case moves to the District officer. You cannot send it back down to restart the clock.</div></div>
{card('3 cases escalated to Level 2', table(['Case', 'Person', 'Category', 'Priority', 'Level', 'Status', 'Timer', 'Breached by', 'What would you like to do?'], esc_rows, wrap=(2,)), flush=True)}
{card('The path so far', chain)}
''', title='Escalated to me', subtitle='Cases that missed their deadline at Level 1', crumbs=[('Home', 'home.html'), ('Escalated to me', None)], active='escalated.html', modals=REASSIGN_MODAL + ESC_MODAL)

# ================================================================ S5 Direct officer
desktop('supervisor/direct.html', R, 'S5', 'Direct an officer', f'''
{facts([('Case', 'C-1033'), ('Person', 'Ong Bee Hoon'), ('Category', 'Received less'), ('Priority', prio(2)), ('Owner', 'Lee Mei Ling (L2)'), ('Breached by', 'Priya Nair (L1)')])}
<div class="card"><div class="card-body">{timer(60, 'Due 21 Nov', 'Reminder sent')}</div></div>
{fform('escalated.html#sent',
  fsec('Who and by when', 'user',
       sel('Officer', 'off', ['Priya Nair · 15 open cases', 'Daniel Tan · 7 open cases', 'Hafiz Omar · 4 open cases', 'Aisyah Rahman · 12 open cases'], req=True)
       + inp('New deadline (date)', 'dd', type='date', value='2026-11-21', req=True) + inp('Time', 'dt', type='time', value='12:00')
       + sel('Priority of this direction', 'dp', ['Normal', 'Urgent']) + sel('Report back by', 'rb', ['Message in the case', 'Action report with proof', 'Call me']))
  + fsec('What they must do', 'clipboard',
       wide(txt('Instruction', 'ins', value='Call Ong Bee Hoon today, check the cash-out record for 17 Nov, and prepare a re-credit if 200.00 was deducted. Report back with a payment reference.', rows=3, req=True))
       + checkbox('A payment reference is required as proof', 'pr', True) + checkbox('Contact the person today', 'ct', True) + checkbox('Check linked cases (INC-07)', 'lk', True)
       + checkbox('Tell the person about this direction', 'tp') + checkbox('Copy the District officer', 'cd'))
  + fsec('Accountability', 'shield-check',
       checkbox('I stay accountable for this case', 'acc', True) + checkbox('If the new deadline is missed, record a second breach', 'br', True)
       + wide(docrow('Attach a brief or guideline', 'Optional'))),
  f'<button class="btn btn-primary" type="submit">{ic("send")} Send direction</button><a class="btn btn-ghost" href="escalated.html">Cancel</a><span class="small muted" style="margin-left:auto">{ic("info", "ic-sm")} Directing someone does not pass the case down. You stay the owner and your timer keeps running.</span>')}
''', title='Direct an officer', subtitle='Case C-1033 · give a written instruction and a short deadline', crumbs=[('Home', 'home.html'), ('Escalated to me', 'escalated.html'), ('Direct officer', None)], active='escalated.html')

# ================================================================ S6 Lists
lists_tl = timeline([('done', 'List uploaded', '07 Nov', '4,200 people with entitlement 500.00 each (2,100,000.00).'), ('done', 'Validated', '07 Nov', 'ID, bank, duplicates, death records, eligibility checked.'),
                     ('done', 'Frozen', '08 Nov', 'Approved by the District officer. Later changes need approval.', 'lock'), ('done', 'Published to people', '08 Nov', 'Every person sees their entitlement before payment.')], 'timeline-compact')
valid_tbl = table(['Check', 'Result', 'Details'], [['Identity', badge('credited', 'Passed'), '4,200 matched'], ['Bank account ownership', badge('failed', '12 exceptions'), '4 closed · 5 name mismatch · 2 invalid · 1 timeout'], ['Duplicates', badge('credited', 'Passed'), 'None found'], ['Death records (RF06)', badge('credited', 'Passed'), 'No matches'], ['Eligibility', badge('credited', 'Passed'), 'All within limits']])
list_bar = (f'<div class="action-bar"><span class="small muted">{ic("lock", "ic-sm")} List is frozen. Changes need approval.</span><span class="spacer"></span><a class="btn btn-secondary" href="#modal-upload">{ic("upload")} Upload list</a>'
            f'<a class="btn btn-secondary" href="#act-validate">{ic("check-circle")} Validate</a><span class="btn btn-secondary is-disabled">{ic("lock")} Freeze (done)</span><span class="btn btn-secondary is-disabled">{ic("send")} Publish (done)</span></div>')
upload_modal = modal('modal-upload', 'Upload a beneficiary list', form('lists.html', fsec('List details', 'file', sel('Scheme', 'ls', ['Household Aid', 'Elderly Allowance', 'Disability Allowance', 'Education Aid'], req=True) + sel('Payment period', 'lp', ['December 2026', 'November 2026'], req=True)
       + inp('Entitlement per person', 'le', value='500.00', req=True) + inp('Number of people in the file', 'ln', type='number', value='4,200'.replace(',', ''), req=True) + sel('Source of the list', 'lsrc', ['Registry export', 'Branch update', 'Approved applications'])
       + sel('Area', 'la', ['Branch A', 'Branch B', 'Branch C', 'Branch D']))
       + wide(docrow('List file (CSV or spreadsheet)', 'Columns: ID, name, bank account, entitlement', req=True)) + wide(txt('Remarks', 'lr', rows=2, ph='Anything the district should know'))
       + fsec('Checks to run', 'shield-check', checkbox('Identity', 'v1', True) + checkbox('Bank ownership', 'v2', True) + checkbox('Duplicates', 'v3', True) + checkbox('Death records', 'v4', True) + checkbox('Eligibility limits', 'v5', True) + checkbox('Compare with last month', 'v6', True))
       + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Upload and validate</button></div>'))
upload_modal = upload_modal.replace('class="modal-box"', 'class="modal-box" style="max-width:760px"')
desktop('supervisor/lists.html', R, 'S6', 'Beneficiary lists', f'''
<div class="kpi-row">{kpi('4,200', 'People on the list', icon='users')}{kpi('4,188', 'Passed validation', tone='success', icon='check-circle')}{kpi('12', 'Exceptions', tone='warning', icon='alert')}{kpi('08 Nov', 'Frozen on', icon='lock')}</div>
{list_bar}
{side_by_side(card('Household Aid · November 2026 · Branch A', lists_tl, actions=bd('b-ok', 'Published', 'check')), card('Validation results', valid_tbl, flush=True))}
<div class="callout warn">{ic('alert')}<div>Names added after the freeze raise <b>RF07</b> for the District officer. To add or remove a name, request approval in the approvals queue.</div></div>
''', title='Beneficiary lists', subtitle='Upload, validate, freeze and publish', crumbs=[('Home', 'home.html'), ('Beneficiary lists', None)], active='lists.html', modals=upload_modal)

# ================================================================ S7 Funds
def fund_actions(a):
    return f'<div class="row-wrap">{a}</div>'
rcpt_done = f'<span class="btn btn-sm btn-secondary is-disabled">Receipt confirmed</span><a class="btn btn-sm btn-secondary" href="#modal-spend">Record spend</a><a class="btn btn-sm btn-ghost" href="#modal-docs">Attach docs</a>'
funds_rows = [
 ['<a class="row-link" href="../hq/sanction-detail.html">S-2026-0441</a>', 'Household Aid · Nov', '2,100,000.00', '2,100,000.00', '0.00', '0.00', bd('b-bad', '9 days (limit 3)', 'alert'), fund_actions(rcpt_done)],
 ['<a class="row-link" href="../hq/sanction-detail.html">S-2026-0440</a>', 'Disability Allowance · Nov', '420,000.00', '420,000.00', '0.00', '0.00', bd('b-ok', '2 days', 'check'), fund_actions(rcpt_done)],
 ['<a class="row-link" href="../hq/sanction-detail.html">S-2026-0443</a>', 'Education Aid · Term 4', '180,000.00', '0.00', '0.00', '180,000.00', bd('b-warn', 'Day 2 of 3', 'clock'), fund_actions('<a class="btn btn-sm btn-primary" href="#modal-receipt">Confirm receipt</a><a class="btn btn-sm btn-secondary" href="#modal-spend">Record spend</a><a class="btn btn-sm btn-ghost" href="#modal-docs">Attach docs</a>')]]
def wmodal(mid, title, inner, ok, desc=''):
    m = modal(mid, title, form('funds.html#recorded', inner + f'<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">{ok}</button></div>'), '', desc)
    return m.replace('class="modal-box"', 'class="modal-box" style="max-width:720px"')
fund_modals = (
  wmodal('modal-receipt', 'Confirm receipt of funds', fsec('Receipt', 'download', sel('Sanction', 'rs', ['S-2026-0443 · Education Aid · Term 4']) + inp('Amount received', 'ra', value='180,000.00', req=True) + inp('Date received', 'rd', type='date', value='2026-11-18', req=True)
         + inp('Transfer reference', 'rr', ph='From the district transfer advice', req=True) + inp('Received by', 'rb', value='Lee Mei Ling') + sel('Amount matches the advice?', 'rm', ['Yes — matches', 'No — difference (explain below)'])
         + wide(txt('Difference or note', 'rn', rows=2)) + wide(docrow('Transfer advice', 'PDF or photo', req=True))), 'Confirm receipt', 'This starts the holding clock (limit 3 working days).')
  + wmodal('modal-spend', 'Record spending', fsec('Spend', 'banknote', sel('Sanction', 'ss', ['S-2026-0443 · Education Aid · Term 4', 'S-2026-0441 · Household Aid · Nov']) + inp('Amount spent', 'sa', req=True) + inp('Date', 'sd', type='date', value='2026-11-20')
         + sel('Spend category', 'sc', ['Payment to beneficiaries', 'Bank charges', 'Printing and notices', 'Transport for field visits', 'Other']) + inp('Paid to', 'sp') + inp('Invoice or voucher number', 'sv', req=True)
         + wide(txt('Purpose', 'spu', rows=2)) + wide(docrow('Invoice or voucher', 'Required for any spending', req=True))), 'Record spend')
  + wmodal('modal-docs', 'Attach supporting documents', fsec('Documents', 'paperclip', sel('Sanction', 'ds', ['S-2026-0441', 'S-2026-0440', 'S-2026-0443']) + sel('Document type', 'dt', ['Transfer advice', 'Invoice or voucher', 'Bank statement', 'Explanation for delay', 'Other'])
         + wide(docrow('Choose a file', 'PDF or photo up to 10 MB', req=True)) + wide(txt('Description', 'dd', rows=2))), 'Attach'))
desktop('supervisor/funds.html', R, 'S7', 'Funds at my office', f'''
{alert('success', '<b>Saved.</b> The entry was added to the money trail.', id='recorded')}
<div class="callout bad">{ic('alert-circle')}<div><b>S-2026-0441 was held 9 days at Branch A.</b> The limit is 3 working days. This raised red flag F-301 and is shown in every person’s money trail.</div></div>
{card('Money at Branch A', table(['Sanction', 'Scheme', 'Received', 'Split / forwarded', 'Spent (with docs)', 'Still held', 'Held days', 'Actions'], funds_rows, num=(2, 3, 4, 5)), flush=True)}
<div class="callout">{ic('scale')}<div><b>Balance rule:</b> received = forwarded + spent (with documents) + held. A mismatch raises red flag RF01.</div></div>
''', title='Funds at my office', subtitle='Received, split, spent and held days per sanction', crumbs=[('Home', 'home.html'), ('Funds', None)], active='funds.html', modals=fund_modals)

# ================================================================ S8 Scorecard
desktop('supervisor/scorecard.html', R, 'S8', 'Office scorecard', f'''
<div class="kpi-row">{kpi('82%', 'On time', tone='warning', icon='clock', trend=('down', '6 pts below district'))}{kpi('3', 'Breaches this month', tone='danger', icon='alert')}{kpi('7%', 'Reopen rate', icon='refresh')}{kpi('3.6 / 5', 'Satisfaction', icon='star')}{kpi('62%', 'Confirmed full', tone='danger', icon='check-circle')}{kpi('9 days', 'Funds held', tone='danger', icon='banknote')}</div>
<div class="grid-2">{card('Branch A vs District East average', bar_chart([('On time', 82, '82% / 88%', 'warn'), ('Confirmed full', 62, '62% / 86%', 'bad'), ('Satisfaction', 72, '3.6 / 4.1', 'warn'), ('Reopen (lower is better)', 7, '7% / 5%', 'warn')]) + '<div class="legend mt-3"><span>Figures: Branch A / district average</span></div>', actions='<a class="btn btn-sm btn-secondary" href="#act-compare">Compare</a><a class="btn btn-sm btn-secondary" href="#act-export">' + ic('download') + ' Export</a>')}
{card('Held days by branch (Nov)', bar_chart([('Branch A', 90, '9', 'bad'), ('Branch B', 20, '2', 'good'), ('Branch C', 30, '3', 'good'), ('Branch D', 10, '1', 'good')]) + '<p class="small muted mt-3">The limit is 3 working days.</p>')}</div>
''', title='Office scorecard', subtitle='Branch A · November 2026', crumbs=[('Home', 'home.html'), ('Office scorecard', None)], active='scorecard.html')

# ================================================================ S9 Review pack
pack_tl = timeline([
 ('problem', '1 · Breaches this week', 'Priya Nair — 2 (C-1033, C-1056) · Daniel Tan — 1 (C-1058)', 'Discuss workload (Priya has 15 open cases) and support.', 'alert'),
 ('problem', '2 · Red flags', 'F-301 money held 9 days · F-302 low confirmation 62%', 'Owner: Kumar Raj (District). Prepare an explanation for the holding delay.', 'zap'),
 ('warn', '3 · Incident INC-07', '14 “received less” complaints in Branch A', 'Agent AG-77 suspected. The Integrity Unit is investigating (INV-58).', 'megaphone'),
 ('current', '4 · Actions from last meeting', 'Owner and date', 'Reduce holding time to 3 days — Lee Mei Ling — 30 Nov · Reassign overloaded cases — Lee Mei Ling — 21 Nov · Confirm-payment reminders in all languages — Hafiz Omar — 25 Nov', 'clipboard')])
desktop('supervisor/review-pack.html', R, 'S9', 'Review meeting pack', f'''
<div class="card"><div class="card-body">{pack_tl}</div>
<div class="card-footer"><a class="btn btn-secondary" href="#act-download">{ic('download')} Download</a><a class="btn btn-primary" href="#act-mark-discussed">{ic('check')} Mark discussed</a></div></div>
''', title='Review meeting pack', subtitle='Auto-built agenda for the weekly office review', crumbs=[('Home', 'home.html'), ('Review pack', None)], active='review-pack.html')
