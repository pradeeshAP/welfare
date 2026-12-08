from kit import *

AD = 'admin'
OK, OWN, APR, VIEW, NO = '✓', 'O', 'A', 'V', '–'
PERM_COLS = ['Ben', 'Agent', 'Field', 'L1', 'L2', 'L3', 'L4', 'L5', 'L6', 'Fin', 'Int', 'Aud', 'CC', 'Adm']
PERM = [
 ('File complaint', '✓✓✓✓✓–––––––✓–'), ('View case details', 'OOOOOOO✓✓–OVO–'), ('Acknowledge / work case', '––OOOOOO––O–––'), ('Resolve (with proof)', '–––OOOOO––O–––'),
 ('Reject as invalid', '–––AOOOO––O–––'), ('Reassign', '––––OOOO––O–––'), ('Escalate manually', '✓––✓✓✓✓✓––––✓–'), ('Direct lower level + deadline', '––––OOOO✓–––––'),
 ('Accept / reject solution', '✓✓––––––––––––'), ('Create sanction', '–––––––✓––––––'), ('Approve sanction', '––––––A✓✓–––––'), ('Record release / split', '––––OOO✓–✓–––'),
 ('Freeze beneficiary list', '––––OOAA––––––'), ('Capture field evidence', '–✓✓OO–––––O–––'), ('See red flags', '–––OOOO✓✓V✓V––'), ('Open investigation', '–––––OO✓✓–✓–––'),
 ('See protected identity', '––––––––––✓–––'), ('Record recovery', '–––––––✓–✓✓–––'), ('Export data', '–––OOOO✓✓OO✓––'), ('Configure system', '–––––––A–––––✓')]
def pcell(c):
    cls = {'✓': 'b-ok', 'O': 'b-progress', 'A': 'b-warn', 'V': 'b-grey', '–': ''}[c]
    return f'<span class="badge {cls}" style="min-width:26px;justify-content:center">{c}</span>' if c != '–' else '<span class="muted">–</span>'
perm_rows = [[a] + [pcell(c) for c in s] for a, s in PERM]
perm_tbl = ('<div class="legend mb-3"><span><i style="background:#2E7D5B"></i>✓ allowed</span><span><i style="background:#17365D"></i>O own scope</span><span><i style="background:#D9731A"></i>A needs approval</span><span><i style="background:#8A94A3"></i>V view only</span><span>– not allowed</span></div>'
            + table(['Action'] + PERM_COLS, perm_rows, cls='table-compact keep'))

USERS = [('Nora Aziz', 'HQ programme director', 'Welfare HQ', 'L5', '—', 'Active'), ('Dr Farid Hassan', 'Regional director', 'Region North', 'L4', '—', 'Active'), ('Kumar Raj', 'District officer', 'District East', 'L3', '—', 'Active'),
         ('Lee Mei Ling', 'Local office head', 'Branch A', 'L2', 'Tan Wei Jie', 'Active'), ('Tan Wei Jie', 'Local office head', 'Branch B', 'L2', '—', 'Active'), ('Rosnah Ali', 'Local office head', 'Branch C', 'L2', '—', 'Active'),
         ('David Chong', 'Local office head', 'Branch D', 'L2', '—', 'Active'), ('Aisyah Rahman', 'Case officer', 'Branch A', 'L1', 'Daniel Tan', 'Active'), ('Daniel Tan', 'Case officer', 'Branch A', 'L1', 'Hafiz Omar', 'Active'),
         ('Priya Nair', 'Case officer', 'Branch A', 'L1', 'Aisyah Rahman', 'Active'), ('Hafiz Omar', 'Case officer', 'Branch A', 'L1', 'Daniel Tan', 'Active'), ('Zul Ismail', 'Field officer', 'Branch A', 'L1', '—', 'Active'),
         ('Wong Kar Seng', 'Finance officer', 'Finance & Payments', 'Unit', '—', 'Active'), ('Rahim Yusof', 'Integrity investigator', 'Integrity Unit', 'Unit', '—', 'Active'), ('Grace Lim', 'Auditor', 'Audit Unit', 'Unit', '—', 'Active'),
         ('Ahmad Faizal', 'Call-centre agent', 'Call Centre', 'Unit', '—', 'Active'), ('Kevin Ong', 'System administrator', 'System', 'Unit', '—', 'Active'), ('Mary Joseph', 'Community agent', 'Community Centre 3', '—', '—', 'Active')]
user_rows = [[f'<span class="cell-person">{avatar("".join(w[0] for w in n.replace("Dr ", "").split()[:2]), (i % 5) + 1)}<a class="row-link" href="user-detail.html"><b>{n}</b></a></span>', r, u, f'<span class="lvl">{l}</span>' if l != '—' else '—', d, bd('b-ok', s)] for i, (n, r, u, l, d, s) in enumerate(USERS)]
def bigmodal(m, w=780):
    return m.replace('class="modal-box"', 'class="modal-box" style="max-width:%dpx"' % w)
def mactions(ok):
    return '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">%s</button></div>' % ok

desktop('admin/users.html', AD, 'AD1', 'Users & roles', f'''
{alert('success', '<b>User added.</b> An invitation was sent.', id='added')}
<div class="card"><div class="card-body">{tabs('ur', [('Users', 18, '<div class="toolbar mb-4"><div class="input-affix"><span class="affix-ic">' + ic('search') + '</span><input type="search" placeholder="Search name, role or unit" aria-label="Search users"></div><div class="field">' + sel('Unit', 'uf', ['All units', 'Branch A', 'Branch B', 'District East']) + '</div><div class="field">' + sel('Status', 'sf', ['Active', 'Suspended', 'On leave']) + '</div><a class="btn btn-secondary" href="#act-bulk-import">' + ic('upload') + ' Bulk import</a><a class="btn btn-primary" href="#modal-user">' + ic('plus') + ' Add user</a></div>' + table(['Name', 'Role', 'Unit', 'Level', 'Deputy', 'Status'], user_rows)), ('Roles & permissions', None, '<p class="small muted mb-4">Who can do what. Protected identity is always limited to the Integrity Unit and cannot be changed here.</p>' + perm_tbl)])}</div></div>
''', title='Users & roles', subtitle='Everyone who can sign in, and what they can do', crumbs=[('People', None), ('Users & roles', None)], active='users.html',
 modals=bigmodal(modal('modal-user', 'Add user', form('users.html#added',
   fsec('Person', 'user', inp('Full name', 'un', req=True) + inp('Employee ID', 'ue', ph='e.g. WF-10492', req=True) + inp('Work email', 'um', type='email', req=True) + inp('Mobile phone', 'up', type='tel', req=True)
        + inp('National ID (last 4 digits)', 'ui', ph='****') + sel('Preferred language', 'ul', ['English', 'Language 2', 'Language 3', 'Language 4']))
   + fsec('Role and place', 'building', sel('Role', 'ur', ['Case officer', 'Field officer', 'Local office head', 'District officer', 'Regional director', 'Finance officer', 'Integrity investigator', 'Auditor', 'Call-centre agent'], req=True)
        + sel('Unit', 'uu', ['Branch A', 'Branch B', 'Branch C', 'Branch D', 'District East', 'Finance & Payments', 'Integrity Unit'], req=True) + sel('Level', 'ul2', ['L1', 'L2', 'L3', 'L4', 'L5', 'Unit']) + sel('Reports to', 'urt', ['Lee Mei Ling', 'Kumar Raj', 'Dr Farid Hassan'])
        + sel('Deputy (for leave)', 'ud', ['Choose later', 'Daniel Tan', 'Hafiz Omar']) + sel('Area of access', 'ua', ['Own unit only', 'Own district', 'Own region', 'All areas']))
   + fsec('Access and security', 'lock', inp('Start date', 'us', type='date', value='2026-12-01') + inp('End date (if temporary)', 'ue2', type='date') + sel('Status', 'ust', ['Active', 'Invited', 'Suspended'])
        + checkbox('Two-step login required', 'm1', True) + checkbox('Training completed (privacy and consent)', 'm2') + checkbox('Can export data', 'm3') + checkbox('Can see protected identity (Integrity Unit only)', 'm4') + checkbox('Send invitation by email', 'm5', True))
   + mactions('Add and invite'))), 820))

desktop('admin/hierarchy.html', AD, 'AD2', 'Hierarchy', f'''
{alert('success', '<b>Unit added.</b> It now appears in the tree.', id='unit-added')}
<div class="grid-main"><div class="card"><div class="card-body"><div class="faq tree">
<details open><summary>{ic('building')} Leadership Office · L6 · The Minister</summary><div class="faq-a">
 <details open><summary>Welfare HQ · L5 · Nora Aziz</summary><div class="faq-a">
  <details open><summary>Region North · L4 · Dr Farid Hassan</summary><div class="faq-a">
   <details open><summary>District East · L3 · Kumar Raj</summary><div class="faq-a stack" style="gap:var(--s2)">{''.join(f'<div class="row">{ic("building")}<b>{n}</b><span class="muted small">· {h}</span></div>' for n, h in [('Branch A · L2', 'Lee Mei Ling'), ('Branch B · L2', 'Tan Wei Jie'), ('Branch C · L2', 'Rosnah Ali'), ('Branch D · L2', 'David Chong')])}</div></details>
   <details><summary>District West · L3</summary><div class="faq-a muted small">4 branches</div></details>
   <details><summary>District Hill · L3</summary><div class="faq-a muted small">3 branches</div></details>
  </div></details>
  <details><summary>Region South · L4</summary><div class="faq-a muted small">3 districts</div></details>
  <details><summary>Region Central · L4</summary><div class="faq-a muted small">3 districts</div></details>
 </div></details></div></details></div></div></div>
<div class="stack-lg">{card('Units that work across levels', '<div class="list" style="box-shadow:none;border:0">' + ''.join(list_item(i, n, h) for i, n, h in [('banknote', 'Finance & Payments', 'Wong Kar Seng'), ('shield', 'Integrity Unit', 'Rahim Yusof'), ('clipboard', 'Audit Unit', 'Grace Lim'), ('phone', 'Call Centre', 'Ahmad Faizal'), ('handshake', 'Community Centre 3', 'Mary Joseph')]) + '</div>', flush=True)}
{card('Levels', kv_list([('L6', 'Top leadership'), ('L5', 'HQ programme director'), ('L4', 'Regional director'), ('L3', 'District officer'), ('L2', 'Local office head'), ('L1', 'Case and field officers')]) + f'<a class="btn btn-primary btn-block mt-3" href="#modal-unit">{ic("plus")} Add level / unit</a>')}</div></div>
''', title='Hierarchy', subtitle='Levels and units. Names and the number of levels are configurable.', crumbs=[('People', None), ('Hierarchy', None)], active='hierarchy.html',
 modals=bigmodal(modal('modal-unit', 'Add level or unit', form('hierarchy.html#unit-added',
   fsec('Unit', 'building', sel('Type', 'ut', ['Unit under an existing level', 'New level'], req=True) + inp('Name', 'un', req=True) + inp('Unit code', 'uc', ph='e.g. BR-E-05') + sel('Level', 'ulv', ['L1', 'L2', 'L3', 'L4', 'L5', 'L6', 'Unit'])
        + sel('Parent', 'up', ['District East', 'Region North', 'Welfare HQ'], req=True) + sel('Working calendar', 'ucal', ['Default calendar', 'Emergency calendar']))
   + fsec('Head and contact', 'user', inp('Head of unit', 'uh') + inp('Deputy head', 'ud') + inp('Phone', 'uph', type='tel') + inp('Email', 'uem', type='email') + inp('Area or geographic code', 'ug') + inp('Address', 'ua'))
   + fsec('Controls', 'shield-check', inp('Budget limit for this unit', 'ub', ph='e.g. 5,000,000.00') + checkbox('Can hold and spend funds', 'c1', True) + checkbox('Can freeze beneficiary lists', 'c2') + checkbox('Counts toward district rankings', 'c3', True))
   + mactions('Add'))), 820))

desktop('admin/schemes.html', AD, 'AD3', 'Schemes', f'''
{side_by_side(
  card('Schemes', table(['Code', 'Scheme', 'Amount', 'Schedule', 'Version', ''], [['HHA', '<b>Household Aid</b>', '500.00', 'Monthly, paid by the 20th', 'v3', f'<a class="btn btn-sm btn-ghost" href="scheme-edit.html">{ic("edit")} Edit</a>'], ['ELD', 'Elderly Allowance', '300.00', 'Monthly', 'v2', f'<a class="btn btn-sm btn-ghost" href="scheme-edit.html">{ic("edit")} Edit</a>'], ['DIS', 'Disability Allowance', '350.00', 'Monthly', 'v2', f'<a class="btn btn-sm btn-ghost" href="scheme-edit.html">{ic("edit")} Edit</a>'], ['EDU', 'Education Aid', '150.00', 'Per school term', 'v2', f'<a class="btn btn-sm btn-ghost" href="scheme-edit.html">{ic("edit")} Edit</a>'], ['EMR', 'Emergency Relief', '1,000.00', 'One-time (disaster)', 'v1', f'<a class="btn btn-sm btn-ghost" href="scheme-edit.html">{ic("edit")} Edit</a>'], ['HSG', 'Housing Repair Grant', '8,000.00', '3 stages: 3,000 / 3,000 / 2,000', 'v1', f'<a class="btn btn-sm btn-ghost" href="scheme-edit.html">{ic("edit")} Edit</a>']], num=(2,), rowcls=['row-hot'] + [''] * 5), actions=f'<a class="btn btn-sm btn-primary" href="scheme-edit.html">{ic("plus")} New scheme</a>', flush=True),
  card('Household Aid · version 3', kv([('Amount', '500.00 per month'), ('Schedule', 'Monthly, paid by the 20th'), ('Eligibility', 'Household income below the limit · lives in a covered area'), ('Holding limit per level', '<b>3 working days</b>'), ('Approval limit', 'Above 5M → Minister signature'), ('Documents', 'ID · proof of income · bank details · proof of address'), ('Verification', 'Automatic checks + field visit on a random 10% sample'), ('Appeal window', '30 days'), ('Last changed', '02 Oct 2026 · Kevin Ong')]) + '<div class="eyebrow mt-4 mb-2">Versions</div>' + timeline([('current', 'Version 4 · draft', 'Today · Kevin Ong', None, 'edit'), ('done', 'Version 3 · live', '02 Oct 2026', 'Holding limit set to 3 working days.'), ('done', 'Version 2', '14 Jul 2026', None)], 'timeline-compact'), footer=f'<a class="btn btn-sm btn-primary" href="scheme-edit.html">{ic("copy")} New version</a><a class="btn btn-sm btn-secondary" href="scheme-edit.html">{ic("edit")} Edit details</a>'), top=True)}
''', title='Schemes', subtitle='Amount rules, schedules, holding limits and documents', crumbs=[('Rules', None), ('Schemes', None)], active='schemes.html')

# ---- AD3b scheme editor (all fields needed to add or update a scheme)
def sw(label, on=True):
    return f'<div class="setting-row" style="padding:8px 0"><div class="sr-title">{label}</div>{switch(label, on)}</div>'
doc_table = table(['Document', 'Mandatory', 'Valid for (days)', 'Who can upload', 'Accepted files'], [
    [d, switch('Mandatory ' + d, m), f'<input class="input" style="min-height:36px;min-width:90px" aria-label="Validity of {d}" value="{v}">', w, f] for d, m, v, w, f in [
        ('Identity card', True, '365', 'Applicant, agent', 'PDF, JPG'), ('Proof of income (or signed statement)', True, '90', 'Applicant, agent', 'PDF, JPG'), ('Bank details or statement', True, '60', 'Applicant', 'PDF, JPG'),
        ('Proof of address (utility bill)', False, '90', 'Applicant, agent', 'PDF, JPG'), ('Medical certificate (disability)', False, '365', 'Applicant, doctor', 'PDF'), ('Birth certificate of children (education)', False, '—', 'Applicant', 'PDF, JPG'),
        ('School enrolment letter (education)', False, '120', 'Applicant, school', 'PDF'), ('Photos of damage (housing)', False, '30', 'Applicant, field officer', 'JPG with GPS')]])
income_tbl = table(['Household size', 'Monthly income limit'], [[s, f'<input class="input" style="min-height:36px;min-width:0;width:100%" aria-label="Limit for size {s}" value="{v}">'] for s, v in [('1 person', '1,200.00'), ('2 people', '1,800.00'), ('3 people', '2,300.00'), ('4 people', '2,800.00'), ('5 people', '3,200.00'), ('6 or more', '3,600.00')]], cls='table-compact')
stage_tbl = table(['Stage', 'Name', 'Amount', 'Released when'], [[n, nm, f'<input class="input" style="min-height:36px;min-width:0;width:100%" aria-label="Amount stage {n}" value="{a}">', w] for n, nm, a, w in [('1', 'Materials', '3,000.00', 'Approval'), ('2', 'Repairs under way', '3,000.00', 'Stage 1 inspection passed'), ('3', 'Completion', '2,000.00', 'Stage 2 inspection passed')]], cls='table-compact')
scheme_tabs = tabs('se', [
 ('Basics', None,
  fsec('Scheme identity', 'gift', inp('Scheme code', 'sc', value='HHA', req=True) + inp('Scheme name (English)', 'sn', value='Household Aid', req=True) + sel('Category', 'cat', ['Families', 'Elderly', 'Disability', 'Education', 'Emergency', 'Housing'], req=True)
       + sel('Status', 'st', ['Draft', 'Active', 'Suspended', 'Closed']) + inp('Version', 'ver', value='4 (new draft of 3)', readonly=True) + sel('Owner unit', 'ou', ['Welfare HQ · Programme team', 'Region North', 'District East'])
       + inp('Name in Language 2', 'n2') + inp('Name in Language 3', 'n3') + inp('Name in Language 4', 'n4')
       + wide(txt('Short description (shown to the public)', 'sd', value='Monthly help for low-income families, paid straight to your bank account.', rows=2, req=True)))
  + fsec('Dates and visibility', 'calendar', inp('Effective from', 'ef', type='date', value='2027-01-01', req=True) + inp('Effective to (leave blank if ongoing)', 'et', type='date') + inp('Policy owner', 'po', value='Nora Aziz')
       + checkbox('Show on the public schemes page', 'pv1', True) + checkbox('Include in the “Find schemes for me” check', 'pv2', True) + checkbox('Allow applications in the app', 'pv3', True))),
 ('Benefit & schedule', None,
  fsec('What the person receives', 'banknote', sel('Benefit type', 'bt', ['Cash', 'Stage payments', 'In-kind']) + sel('Amount rule', 'ar', ['Fixed per household', 'Per household member', 'By slab']) + inp('Amount', 'am', value='500.00', req=True)
       + inp('Maximum per household', 'mx', value='500.00') + sel('Frequency', 'fq', ['Monthly', 'Per school term', 'One-time', 'In stages'], req=True) + inp('Payment day of the month', 'pdm', type='number', value='20')
       + sel('Starts', 'sr', ['Next payment cycle', 'From approval date', 'From application date']) + inp('Maximum duration (months)', 'md', type='number', value='12') + inp('Review every (months)', 'rv', type='number', value='6')
       + sel('Index to cost of living', 'ix', ['No', 'Yearly']) + checkbox('Pay part-month amounts pro rata', 'p1') + checkbox('Allow back-payment for late approvals', 'p2', True))
  + fsec('Stage payments (for stage schemes such as Housing Repair Grant)', 'layers', wide(stage_tbl))),
 ('Eligibility', None,
  fsec('Who can receive it', 'users', inp('Applicant minimum age', 'amin', type='number', value='18') + inp('Applicant maximum age', 'amax', type='number', ph='No limit') + inp('Household size — minimum', 'hmin', type='number', value='1')
       + inp('Household size — maximum', 'hmax', type='number', ph='No limit') + inp('Time living in the area (months)', 'res', type='number', value='6') + sel('Employment status', 'emp', ['Any', 'Unemployed', 'Low-income worker', 'Retired'])
       + sel('Applicant must be', 'app', ['Head of household', 'Any adult in household', 'Carer or representative']) + inp('Minimum disability level (%)', 'dis', type='number', ph='Only for disability schemes') + sel('Legal residency status', 'ls', ['Resident', 'Resident or long-term permit'])
       + wide('<div class="field"><span class="label">Areas covered</span>' + chips('ar', ['All areas', 'Selected branches'], 0) + '</div>')
       + checkbox('Branch A', 'a1', True) + checkbox('Branch B', 'a2', True) + checkbox('Branch C', 'a3', True) + checkbox('Branch D', 'a4', True))
  + fsec('Income limit by household size', 'scale', wide(income_tbl))
  + fsec('Who is excluded', 'x-circle', checkbox('Already receiving the same aid', 'x1', True) + checkbox('Government employee in the household', 'x2', True) + checkbox('Deceased or duplicate record', 'x3', True) + checkbox('Owns more than one property', 'x4')
       + checkbox('Other welfare above a set amount', 'x5') + checkbox('Under a suspension order', 'x6', True) + sel('Can be combined with other schemes?', 'cmb', ['Yes — all', 'Yes — selected only', 'No']) + checkbox('Use a waiting list when the budget is full', 'wl'))),
 ('Application & documents', None,
  fsec('How people apply', 'smartphone', checkbox('In the app', 'c1', True) + checkbox('Through a community agent', 'c2', True) + checkbox('At a branch counter', 'c3', True) + checkbox('By phone (call centre)', 'c4', True)
       + inp('Applications open', 'ao', type='date', value='2027-01-01') + inp('Applications close', 'ac', type='date', ph='Leave blank if always open') + inp('Maximum applications per household', 'mah', type='number', value='1') + sel('Draft saved for', 'ds', ['30 days', '60 days', '90 days']))
  + fsec('Sections on the application form', 'list', checkbox('Person', 'f1', True) + checkbox('Household members', 'f2', True) + checkbox('Income and work', 'f3', True) + checkbox('Housing', 'f4', True) + checkbox('Health and disability', 'f5') + checkbox('Education', 'f6')
       + checkbox('Bank account', 'f7', True) + checkbox('Declaration and consent', 'f8', True))
  + fsec('Documents required', 'paperclip', wide(doc_table))),
 ('Verification', None,
  fsec('Automatic checks', 'shield-check', checkbox('Identity', 'v1', True) + checkbox('Duplicates', 'v2', True) + checkbox('Bank account ownership', 'v3', True) + checkbox('Death records', 'v4', True) + checkbox('Income records', 'v5', True) + checkbox('Address check', 'v6'))
  + fsec('Field verification', 'map-pin', sel('Home visit', 'hv', ['Random sample', 'Always', 'Only on exceptions', 'Never'], req=True) + inp('Random sample rate (%)', 'srt', type='number', value='10') + inp('Re-verify every (months)', 'rm', type='number', value='12')
       + sel('Proof of visit', 'pv', ['Photo with GPS + OTP sign-off', 'Photo with GPS', 'Signature']) + sel('Decision time after visit', 'dt', ['5 working days', '3 working days', '10 working days']) + inp('Appeal window (days)', 'aw', type='number', value='30')
       + inp('Keep documents for (years)', 'kd', type='number', value='7') + checkbox('Reject applications with missing mandatory documents after 14 days', 'v7', True) + checkbox('Ask for more information instead of rejecting', 'v8', True))),
 ('Payment & controls', None,
  fsec('Paying the money', 'bank', sel('Payment mode', 'pm', ['Bank transfer', 'Cash-out agent', 'Both']) + sel('Batch frequency', 'bf', ['Monthly', 'Per term', 'Per release']) + inp('Holding limit per level (working days)', 'hl', type='number', value='3', req=True)
       + inp('Approval limit — Minister signs above', 'al', value='5,000,000.00') + inp('Reconciliation tolerance (%)', 'rt', value='0.5') + inp('Retry failed payments after (days)', 'rf', type='number', value='1')
       + inp('Re-credit within (working days)', 'rc', type='number', value='3') + sel('Confirmation reminders', 'cr', ['Day 3 and day 7', 'Day 2, 5 and 9']) + sel('Field or call check if no answer', 'fc', ['After 14 days', 'After 10 days']))
  + fsec('Complaints for this scheme', 'flag', sel('Default complaint timers', 'ct', ['Standard P2 / P3 / P4', 'Emergency (hours)']) + checkbox('Ask the person to confirm every payment', 'k1', True) + checkbox('Create a case automatically for “less” or “none”', 'k2', True) + checkbox('Include in random check-in calls', 'k3', True))),
 ('Review & publish', None,
  fsec('Change record', 'clipboard', sel('Reason for change', 'rfc', ['New scheme', 'Amount change', 'Rule change', 'Correction']) + inp('Version note', 'vn', value='Update income limits and add proof of address', req=True) + inp('Reviewer', 'rvw', value='Nora Aziz')
       + sel('Final approver', 'fa', ['HQ director (L5)', 'Minister (L6) — above limit']) + inp('Planned go-live', 'gl', type='date', value='2027-01-01')
       + wide(txt('Impact summary', 'im', value='About 27,600 households affected. Estimated cost 13.8M per month. No change to the 500.00 amount.', rows=3)))
  + fsec('Telling people', 'bell', checkbox('Notify current beneficiaries of the change', 'tn1', True) + checkbox('Publish the updated scheme page', 'tn2', True) + checkbox('Update FAQ and help text', 'tn3', True) + sel('Message template', 'nt', ['Scheme change notice', 'New scheme notice']))
  + fsec('Documents', 'paperclip', docgrid([docrow('Policy document', 'PDF · required', req=True), docrow('Impact assessment', 'Optional'), docrow('Approval minute', 'Optional')])))])
desktop('admin/scheme-edit.html', AD, 'AD3b', 'Add or update a scheme', f'''
{alert('success', '<b>Draft saved.</b> Nothing changes for people until you publish.', id='saved')}
{facts([('Scheme', 'Household Aid (HHA)'), ('Editing', 'Version 4 · draft'), ('Based on', 'Version 3 · live'), ('Last saved', 'Today 10:02'), ('Editor', 'Kevin Ong')])}
{form('scheme-edit.html#saved', f'<section class="card form-card"><div class="card-body">{scheme_tabs}</div><div class="form-actions-bar"><button class="btn btn-primary" type="submit">{ic("check")} Save draft</button><a class="btn btn-secondary" href="schemes.html">Submit for approval</a><a class="btn btn-ghost" href="schemes.html">Cancel</a><span class="small muted" style="margin-left:auto">{ic("info", "ic-sm")} New versions apply to new cases and payments only.</span></div></section>')}
''', title='Add or update a scheme', subtitle='Every field needed to set up a scheme without code changes', crumbs=[('Rules', None), ('Schemes', 'schemes.html'), ('Scheme editor', None)], active='schemes.html')

# ---- SLA
levels = ['L1', 'L2', 'L3', 'L4', 'L5', 'L6']
SLA = [('P1 Critical', 'p1', '2 hours', ['skip', 'skip', '1 day + Integrity', '1 day', '1 day', 'live alert; daily'], '3–5 days'),
       ('P2 High', 'p2', '1 day', ['3', '2', '2', '1', '1', 'daily review'], '10 days'),
       ('P3 Medium', 'p3', '1 day', ['5', '3', '3', '2', '2', 'weekly review'], '15 days'),
       ('P4 Low', 'p4', '2 days', ['7', '5', '5', 'stops', '–', '–'], '17 days')]
sla_rows = [[f'<span class="prio {k}">{p}</span>', f'<input class="input" style="min-height:36px;min-width:0;width:100%" aria-label="{p} acknowledge" value="{a}">'] + [(f'<textarea class="input sla-long" rows="2" aria-label="{p} {levels[i]}">{v}</textarea>' if len(v) > 6 else f'<input class="input" style="min-height:36px;min-width:0;width:100%" aria-label="{p} {levels[i]}" value="{v}">') for i, v in enumerate(vals)] + [f'<b>{m}</b>'] for p, k, a, vals, m in SLA]
desktop('admin/sla.html', AD, 'AD4', 'SLA & escalation', f'''
{alert('success', '<b>Version 4 published.</b> It applies to new cases from now. Open cases keep their timer version.', id='published')}
<div class="callout">{ic('info')}<div><b>Working days unless stated.</b> Emergency aid starts at L2 with timers in hours (24 hours per level). P1 cases notify L5 and L6 when filed.</div></div>
{card('Time allowed at each level', table(['Priority', 'Acknowledge', 'L1', 'L2', 'L3', 'L4', 'L5', 'L6', 'Max total'], sla_rows, cls='sla-table'), flush=True)}
<div class="grid-2">{card('Timer rules', form('sla.html#published', f"""<div class="field-row">{inp('Reminder at (% of time)', 'r', value='50')}{inp('At-risk alert at (%)', 'ar', value='75')}</div><div class="field-row">{inp('Cluster threshold (cases in 7 days)', 'ct', value='10')}{inp('Pause limit (days)', 'pl', value='7')}</div>{sel('Extension rule', 'ex', ['One per level, up to 50%, reason required', 'None'])}{sel('Escalation stops at', 'st', ['Level 6 (Top leadership)', 'Level 5'])}
<div class="form-actions" style="margin-top:0"><a class="btn btn-secondary" href="#modal-sim">{ic('play')} Simulate</a><button class="btn btn-primary" type="submit">{ic('check')} Publish</button></div>""")) }
{card('Version history', kv_list([('Live now', 'Version 3'), ('Draft', 'Version 4 · Kevin Ong'), ('Applies to', 'New cases only')]) + timeline([('current', 'Version 4 · draft', 'Today · Kevin Ong', 'Max total for P2 raised to 10 days.', 'edit'), ('done', 'Version 3', '02 Oct · Kevin Ong', 'Reminder 50%, at-risk 75%.'), ('done', 'Version 2', '14 Jul', None), ('done', 'Version 1', '01 Jan', None)], 'timeline-compact'))}</div>
''', title='SLA & escalation', subtitle='Timers per priority and level — change without new code', crumbs=[('Rules', None), ('SLA & escalation', None)], active='sla.html',
 modals=modal('modal-sim', 'Simulation · P2 High case', timeline([('done', 'Day 0 · filed', 'L1 · 3 days', None), ('warn', 'Day 1.5 · reminder at 50%', 'Owner told (E2)', None, 'bell'), ('problem', 'Day 2.25 · at-risk at 75%', 'Owner and office head told (E3)', None, 'alert'), ('problem', 'Day 3 · escalates to L2', 'New owner, 2 days (E4)', None, 'arrow-up'), ('problem', 'Day 5 · escalates to L3', '2 days', None, 'arrow-up'), ('done', 'Day 10 · max reached', 'L6 daily review', None, 'clock')], 'timeline-compact'), '<a href="#" class="btn btn-primary">Close</a>', 'How a typical case would move with these settings.'))

CATS = [('Money not received', 'P2 High', 'L1', 'not received, missing, nothing'), ('Received less', 'P2 High', 'L1', 'less, deducted, fee'), ('Wrongly removed / rejected', 'P2 High', 'L1', 'removed, rejected, unfair'),
        ('Payment delayed', 'P3 Medium', 'L1', 'late, delayed, waiting'), ('Payment failed', 'P3 Medium', 'L1', 'failed, bank, closed'), ('Project / work not done', 'P3 Medium', 'L2', 'repair, project, quality'),
        ('Staff behaviour / service', 'P3 Medium', 'L2', 'rude, closed, absent'), ('Money demanded (bribe)', 'P1 Critical', 'L3 + Integrity', 'bribe, asked for money, fee'), ('Threat / harassment', 'P1 Critical', 'L3 + Integrity', 'threat, abuse, harass'),
        ('Fraud suspected', 'P1 Critical', 'Integrity + L3', 'fake, forged, someone else'), ('Emergency aid not received', 'P1 Critical', 'L2 (hours)', 'flood, disaster, emergency'), ('Wrong details', 'P4 Low', 'L1', 'name, address, bank'), ('Information / suggestion', 'P4 Low', 'L1 / call centre', 'question, idea')]
cat_modal = bigmodal(modal('modal-cat', 'Add or edit a complaint category', form('categories.html#cat-saved',
   fsec('Category', 'list', inp('Category name', 'cn', ph='e.g. Money not received', req=True) + inp('Code', 'cc', ph='e.g. CAT-01') + sel('Default priority', 'cp', ['P1 Critical', 'P2 High', 'P3 Medium', 'P4 Low'], req=True)
        + sel('Starts at', 'cs', ['L1', 'L2', 'L3 + Integrity', 'Integrity + L3', 'L1 / call centre'], req=True) + inp('Timer override (hours, optional)', 'ct', type='number') + sel('Applies to schemes', 'cz', ['All schemes', 'Selected schemes'])
        + wide(txt('Keywords that raise priority', 'ck', rows=2, ph='Separate with commas, e.g. bribe, asked for money, fee')))
   + fsec('Rules', 'shield-check', checkbox('Hide the person’s identity (protected)', 'p1') + checkbox('Must be linked to a payment', 'p2', True) + checkbox('Proof required to close', 'p3', True) + checkbox('Notify L5 and L6 when filed', 'p4')
        + checkbox('Counts toward cluster incidents (E8)', 'p5', True) + checkbox('Active', 'p6', True))
   + mactions('Save category'))), 760)
desktop('admin/categories.html', AD, 'AD5', 'Complaint categories', f'''
{alert('success', '<b>Category saved.</b> It applies to new complaints.', id='cat-saved')}
<div class="kpi-row">{kpi('13', 'Categories', icon='list')}{kpi('4', 'Critical (P1)', tone='danger', icon='zap')}{kpi('3', 'High (P2)', tone='warning', icon='alert')}{kpi('4', 'Medium (P3)', icon='clock')}{kpi('2', 'Low (P4)', icon='minus')}</div>
{card('Categories', table(['Category', 'Default priority', 'Starts at', 'Keywords that raise priority', ''], [[f'<b>{c}</b>', f'<span class="prio p{p[1]}">{p}</span>', s, f'<span class="small muted">{k}</span>', f'<a class="btn btn-sm btn-ghost" href="#modal-cat">{ic("edit")} Edit</a>'] for c, p, s, k in CATS]), actions=f'<a class="btn btn-sm btn-primary" href="#modal-cat">{ic("plus")} Add</a>', flush=True)}
<div class="callout">{ic('info')}<div>Automatic raises: vulnerable person +1, large amount +1, third complaint on the same issue +1 and one level higher.</div></div>
''', title='Complaint categories', subtitle='Default priority and where each type starts', crumbs=[('Rules', None), ('Categories', None)], active='categories.html', modals=cat_modal)

TPL = [('Payment credited', 'Push + SMS', 'banknote', '{amount} was credited to your account {bank_last4} on {date} for {scheme}. Please confirm you received it in full.', ('{amount}', '{bank_last4}', '{date}', '{scheme}'), (1, 1, 1, 0)),
       ('Payment failed', 'Push + SMS', 'alert', 'Your {scheme} payment of {amount} could not be credited: {reason}. Open the app to fix it. We will pay again once it is corrected.', ('{amount}', '{scheme}', '{reason}'), (1, 1, 1, 0)),
       ('Case submitted', 'SMS + push', 'flag', 'We received your complaint {case_id}. {owner_role} will answer by {due}. Keep this number to follow up.', ('{case_id}', '{owner_role}', '{due}'), (1, 1, 1, 0)),
       ('Acknowledged', 'Push', 'check', '{owner} is now looking at your case {case_id}. You will hear back by {due}.', ('{case_id}', '{owner}', '{due}'), (1, 1, 0, 0)),
       ('Case escalated', 'Push + SMS, email', 'chevrons-up', 'Your case {case_id} has moved up to {level}. {owner} now owns it. You will hear back by {due}.', ('{case_id}', '{level}', '{owner}', '{due}'), (1, 1, 1, 1)),
       ('Solution proposed', 'Push + SMS', 'clipboard', 'A solution is ready for case {case_id}. Please review it within 7 days. Only you can close the case.', ('{case_id}', '{due}'), (1, 1, 1, 0)),
       ('Closed', 'Push', 'check-circle', 'Your case {case_id} is closed. How did we do? Please rate us in the app.', ('{case_id}',), (1, 1, 0, 0))]
def tpl_panel(i, t):
    name, chs, icn, text, phs, on = t
    langs = tabs('lg%d' % i, [('English', None, txt('Message', 'en%d' % i, value=text, rows=3)), ('Language 2', None, txt('Message', 'l2%d' % i, value='[Translated message with ' + ', '.join(phs) + ']', rows=3)),
                              ('Language 3', None, txt('Message', 'l3%d' % i, value='[Translated message with ' + ', '.join(phs) + ']', rows=3)), ('Language 4', None, txt('Message', 'l4%d' % i, value='[Translated message with ' + ', '.join(phs) + ']', rows=3))], pill=True)
    prev = text.replace('{case_id}', 'C-1042').replace('{level}', 'L3 District').replace('{owner}', 'Kumar Raj').replace('{due}', '21 Nov 17:00').replace('{amount}', '500.00').replace('{bank_last4}', '****4521').replace('{date}', '17 Nov').replace('{scheme}', 'Household Aid').replace('{reason}', 'the name on the account does not match').replace('{owner_role}', 'Your case officer')
    chn = ''.join(f'<label class="checkbox" style="padding:0"><input type="checkbox" aria-label="{n} for {name}"{" checked" if v else ""}><span>{n}</span></label>' for n, v in zip(['In-app', 'Push', 'SMS', 'Email'], on))
    return (f'<div class="row-between mb-3"><h3>{name}</h3>{bd("b-ok", "Active", "check")}</div><div class="eyebrow mb-2">Channels</div><div class="row-wrap mb-4" style="gap:var(--s5)">{chn}</div>'
            f'<div class="callout mb-4">{ic("info")}<div>Placeholders: ' + ' · '.join(f'<b>{p}</b>' for p in phs) + f'</div></div>{langs}<div class="callout good mt-3">{ic("eye")}<div><b>Preview:</b> {prev}</div></div>'
            f'<div class="row mt-4"><a class="btn btn-primary" href="#act-save">{ic("check")} Save</a><a class="btn btn-secondary" href="#act-preview">{ic("eye")} Preview</a><a class="btn btn-secondary" href="templates.html#tested">{ic("send")} Test send</a></div>')
desktop('admin/templates.html', AD, 'AD6', 'Templates', f'''
{alert('success', '<b>Test message sent</b> to your phone.', id='tested')}
{card('Messages by event', tabs('ev', [(f'<b>{t[0]}</b><small>{t[1]}</small>', None, tpl_panel(i, t)) for i, t in enumerate(TPL)], default=4, side=True))}
''', title='Notification templates', crumbs=[('Messages', None), ('Templates', None)], active='templates.html')

desktop('admin/calendar.html', AD, 'AD7', 'Calendar & holidays', f'''
{alert('success', '<b>Holiday added.</b> Timers skip this day for the areas chosen.', id='hol-added')}
{side_by_side(
  card('Working hours', form('calendar.html', f'<div class="form-grid">{inp("Opens", "o", type="time", value="08:00")}{inp("Closes", "c", type="time", value="17:00")}{sel("Working days", "wd", ["Monday – Friday", "Monday – Saturday"])}{sel("Time zone", "tz", ["Local time (UTC+8)", "UTC"])}{inp("Lunch break from", "lb", type="time", value="12:30")}{inp("Lunch break to", "le", type="time", value="13:30")}{sel("Saturday", "sat", ["Closed", "Half day", "Open"])}{sel("After-hours cover", "ah", ["On-call officer", "Call centre only", "None"])}</div><button class="btn btn-primary" type="submit">Save</button>'), icon='clock'),
  card('Emergency mode by area', setting_row('Region South', 'Flood · timers in hours · digest every 6 hours', switch('Region South emergency', True)) + setting_row('Region North', 'Normal working days', switch('Region North emergency', False)) + setting_row('Region Central', 'Normal working days', switch('Region Central emergency', False)) + setting_row('Tell all staff in the area when switched on', 'Push and email', switch('Notify staff', True)) + setting_row('Show a banner to people in the area', 'On the citizen home screen', switch('Show banner', True)) + setting_row('Digest every', '', '<span class="badge b-grey">6 hours when on</span>') + kv_list([('Last switched on', '14 Nov by Nora Aziz'), ('Digest goes to', 'L5 and L6'), ('Timers when on', '24 hours per level')]) + '<div class="callout warn mt-3">' + ic('alert') + '<div>Emergency mode makes every timer run in hours and sends leadership a digest every 6 hours.</div></div>', icon='alert'))}
{card('Holidays', table(['Date', 'Holiday', 'Type', 'Area', 'Timers'], [['25 Dec', 'Year-end holiday', 'Public', 'All areas', 'Day skipped'], ['01 Jan', 'New Year', 'Public', 'All areas', 'Day skipped'], ['14 Feb', 'Local festival', 'Local', 'District East', 'Day skipped'], ['05 Mar', 'Regional day', 'Regional', 'Region South', 'Half day']]), actions=f'<a class="btn btn-sm btn-primary" href="#modal-hol">{ic("plus")} Add holiday</a>', flush=True)}
''', title='Calendar & holidays', subtitle='Timers only count working days', crumbs=[('System', None), ('Calendar', None)], active='calendar.html',
 modals=bigmodal(modal('modal-hol', 'Add a holiday', form('calendar.html#hol-added', fsec('Holiday', 'calendar', inp('Date', 'hd', type='date', req=True) + inp('Name', 'hn', req=True) + sel('Type', 'ht', ['Public', 'Regional', 'Local', 'Emergency closure']) + sel('Area', 'ha', ['All areas', 'Region North', 'Region South', 'Region Central', 'District East'])
     + sel('Effect on timers', 'he', ['Day skipped (no timers run)', 'Half day', 'Timers keep running']) + checkbox('Repeat every year', 'hr') + checkbox('Tell staff by notification', 'hs', True)) + mactions('Add holiday'))), 680))

def integ(name, desc, state, tone, icon):
    return card(name, f'<p class="small muted">{desc}</p><div class="mt-3">{bd(tone, state, "check" if tone == "b-ok" else "alert")}</div>', icon=icon, footer=f'<a class="btn btn-sm btn-primary" href="#modal-int">{ic("sliders")} Configure</a><a class="btn btn-sm btn-secondary" href="integrations.html#tested">{ic("refresh")} Test</a>')
desktop('admin/integrations.html', AD, 'AD8', 'Integrations', f'''
{alert('success', '<b>Connection test passed.</b> The last message was received 2 seconds ago.', id='tested')}
{alert('success', '<b>Settings saved.</b>', id='int-saved')}
<div class="grid-3">{integ('Bank feed', 'Credit and failure results per person', 'Connected', 'b-ok', 'bank')}{integ('Finance system', 'Releases, receipts and balances', 'Connected', 'b-ok', 'banknote')}{integ('Identity check', 'Match results only (yes / no and reason)', 'Connected', 'b-ok', 'id-card')}
{integ('SMS', 'Alerts, receipts and reminders · 12 failed in the last hour', 'Degraded', 'b-warn', 'message')}{integ('Records', 'Death, payroll and income match results', 'Connected', 'b-ok', 'database')}
{card('Add an integration', '<p class="small muted">Connect a new bank, records source or messaging provider.</p>', icon='plus', footer=f'<a class="btn btn-sm btn-secondary" href="#modal-int">{ic("plus")} Add connection</a>')}</div>
<div class="callout warn">{ic('alert')}<div><b>SMS is degraded.</b> Messages fall back to push if SMS is not delivered within 15 minutes. See <a href="health.html">System health</a>.</div></div>
''', title='Integrations', subtitle='Connections to other systems', crumbs=[('System', None), ('Integrations', None)], active='integrations.html',
 modals=bigmodal(modal('modal-int', 'Connection settings', form('integrations.html#int-saved', fsec('Connection', 'link', inp('Connection name', 'in', value='Bank feed', req=True) + sel('Type', 'it', ['Bank feed', 'Finance system', 'Identity check', 'SMS provider', 'Records match']) + inp('Endpoint', 'ie', value='https://bank-feed.example.org/v2', req=True)
     + sel('Sign-in method', 'ia', ['Certificate', 'API key', 'Token']) + inp('Key or secret (hidden)', 'ik', type='password', value='••••••••') + sel('Data direction', 'id', ['Both ways', 'We send', 'We receive']))
     + fsec('Schedule and safety', 'clock', sel('How often', 'ifq', ['Real time', 'Hourly', 'Daily at 02:00']) + inp('Timeout (seconds)', 'ito', type='number', value='30') + inp('Retry attempts', 'ire', type='number', value='3') + inp('Last successful sync', 'ils', value='20 Nov 09:58', readonly=True)
     + inp('Alert email on failure', 'iam', type='email', value='ops@example.org') + checkbox('Pause this connection', 'ip') + checkbox('Log every message', 'il', True) + checkbox('Mask personal data in logs', 'im', True))
     + mactions('Save settings'))), 760))

desktop('admin/audit-log.html', AD, 'AD9', 'Audit log', f'''
<div class="toolbar-card"><form class="toolbar" action="audit-log.html"><div class="input-affix"><span class="affix-ic">{ic('search')}</span><input type="search" placeholder="Search user, action or object" aria-label="Search audit log"></div><div class="field">{sel('Action', 'a', ['All actions', 'Viewed', 'Edited', 'Approved', 'Exported', 'Signed in'])}</div><button class="btn btn-secondary" type="submit">{ic('filter')} Filter</button><a class="btn btn-secondary" href="#act-export">{ic('download')} Export</a></form></div>
{card('Latest actions', table(['Time', 'User', 'Action', 'Object', 'Device'], [
 ['20 Nov 10:02', 'Kumar Raj', 'Viewed', 'C-1042', 'Web · District office'], ['20 Nov 09:10', 'Kumar Raj', 'Directed', 'C-1042 → Branch A', 'Web · District office'], ['20 Nov 09:05', 'Rahim Yusof', 'Viewed (protected identity)', 'C-1038', 'Web · Integrity'],
 ['19 Nov 14:21', 'System', 'Auto-escalated (E7)', 'C-1042 → L3', 'Server'], ['19 Nov 14:20', 'Zul Ismail', 'Uploaded visit', 'T-221', 'Mobile · offline sync'], ['19 Nov 10:00', 'System', 'At-risk alert (E3)', 'C-1042', 'Server'],
 ['17 Nov 15:30', 'Aisyah Rahman', 'Acknowledged', 'C-1042', 'Web · Branch A'], ['17 Nov 10:05', 'Siti Aminah', 'Filed complaint', 'C-1042', 'Mobile · app']]) + pagination('Showing 1–8 of 12,402', (1, 2, 3, 4)), flush=True)}
''', title='Audit log', subtitle='Every user action is written here and cannot be changed', crumbs=[('System', None), ('Audit log', None)], active='audit-log.html')

desktop('admin/health.html', AD, 'AD10', 'System health', f'''
{alert('success', '<b>Retry started.</b> 12 messages are being sent again.', id='retried')}
<div class="kpi-row">{kpi('99.97%', 'Uptime (30 days)', tone='success', icon='activity')}{kpi('4', 'Queue backlog', icon='layers')}{kpi('12', 'Failed messages', tone='warning', icon='alert')}{kpi('0.8 s', 'Page response', icon='clock')}</div>
{side_by_side(
  card('Services', table(['Service', 'Status', 'Latency'], [['Complaints & cases', badge('credited', 'Healthy'), '120 ms'], ['Escalation engine', badge('credited', 'Healthy'), '80 ms'], ['Bank feed', badge('credited', 'Healthy'), '340 ms'], ['SMS gateway', bd('b-warn', 'Degraded', 'alert'), '2.4 s']]), flush=True),
  card('Failed messages (12)', table(['Channel', 'Reason', 'Count', 'Fallback'], [['SMS', 'Gateway timeout', '9', 'Push sent'], ['SMS', 'Invalid number', '2', 'Call centre'], ['Push', 'Device offline', '1', 'SMS sent']], num=(2,)) + f'<div style="padding:var(--s4) var(--s5)"><a class="btn btn-primary" href="health.html#retried">{ic("refresh")} Retry all 12</a></div>', flush=True))}
''', title='System health', subtitle='Uptime, queues and failed messages', crumbs=[('System', None), ('Health', None)], active='health.html')

desktop('admin/content.html', AD, 'AD11', 'Content & languages', f'''
{alert('success', '<b>Published.</b> The change is live in every language you updated.', id='pub')}
{side_by_side(
  card('Announcement on citizen home', form('content.html#pub', f'<div class="form-grid">{sel("Audience", "au", ["All beneficiaries", "Branch A only", "Representatives"])}{sel("Language", "al", ["English", "Language 2", "Language 3", "Language 4"])}{inp("Show from", "sf", type="date", value="2026-11-20")}{inp("Show until", "su", type="date", value="2026-12-20")}</div>' + txt('Text', 'an', value='Payment day is the 20th of every month. Nobody may ask you for money to receive your aid.', rows=3) + f'<div class="row"><button class="btn btn-primary" type="submit">{ic("check")} Publish</button><a class="btn btn-secondary" href="#act-save-draft">Save draft</a></div>')),
  card('Preview — as the person sees it', f'<div class="card" style="box-shadow:var(--shadow-2)"><div class="card-body"><span class="eyebrow">{ic("megaphone", "ic-sm")} Announcement</span><p class="mt-2"><b>Payment day is the 20th of every month.</b></p><p class="small muted">Nobody may ask you for money to receive your aid. If someone does, tell us in the app — your name stays protected.</p></div></div><p class="small muted mt-3">Shown on the beneficiary home screen until 20 Dec.</p><hr><div class="eyebrow mb-2">SMS version</div><div class="bubble in" style="max-width:100%">WelfareTrack: Payment day is the 20th. Nobody may ask you for money. Report it in the app.<small>Sent to 38,400 people</small></div><div class="kv-list mt-3"><div class="kv-row"><span>Reach</span><span>All beneficiaries</span></div><div class="kv-row"><span>Languages</span><span>4</span></div><div class="kv-row"><span>Status</span><span>Live · edited by Kevin Ong</span></div><div class="kv-row"><span>Opened by</span><span>71% of people so far</span></div></div>'))}
{side_by_side(
  card('FAQ', '<div class="list" style="box-shadow:none;border:0">' + ''.join(list_item('help', q, 'Updated 12 Nov · 4 languages', end=f'<a class="btn btn-sm btn-ghost" href="#modal-faq">{ic("edit")} Edit</a>') for q in ['When will I be paid?', 'What if I received less than I should?', 'Can someone ask me for money?', 'How do I change my bank account?']) + '</div>', actions=f'<a class="btn btn-sm btn-primary" href="#modal-faq">{ic("plus")} Add</a>', flush=True),
  card('Languages', '<div class="list" style="box-shadow:none;border:0">' + ''.join(list_item('globe', n, s, end=bd(c, p)) for n, s, c, p in [('English', 'Default', 'b-ok', '100%'), ('Language 2', 'Translated', 'b-ok', '96%'), ('Language 3', 'Translated', 'b-warn', '82%'), ('Language 4', 'Translated', 'b-warn', '78%')]) + '</div>', flush=True))}
''', title='Content & languages', subtitle='FAQ and announcements in every language', crumbs=[('Messages', None), ('Content', None)], active='content.html',
 modals=bigmodal(modal('modal-faq', 'Add or edit a question', form('content.html#pub', fsec('Question and answer', 'help', inp('Question', 'fq', req=True) + sel('Topic', 'ft', ['Payments', 'Complaints', 'Bank account', 'Eligibility', 'Privacy']) + sel('Shown to', 'fs', ['Everyone', 'Beneficiaries only', 'Staff only'])
     + inp('Publish on', 'fp', type='date', value='2026-11-20') + wide(txt('Answer', 'fa', rows=3, req=True)) + checkbox('Needs translation in all languages', 'f1', True) + checkbox('Show in the Help screen', 'f2', True)) + mactions('Save question'))), 700))

RFS = [('RF01', 'Balance mismatch at a level', 'More than 1% difference', 'Next level + HQ', True), ('RF02', 'Money held longer than allowed', '3 working days', 'Next level', True), ('RF03', 'Paid count differs from sanctioned count', 'Any gap', 'L3', True),
       ('RF04', 'Area confirmation rate far below average', '20 pts below average', 'L3 + Integrity', True), ('RF05', 'One bank account / phone used by many', '4 or more people', 'Integrity', True), ('RF06', 'Beneficiary matches death / employee / high-income records', 'Any match', 'L2 review', True),
       ('RF07', 'Names added after list freeze', 'Any name', 'L3', True), ('RF08', 'Same photo or GPS point reused', '3 or more uses', 'L3 + Integrity', True), ('RF09', 'Many withdrawals at one agent within minutes', '20 in 30 minutes', 'Integrity', True),
       ('RF10', 'Several bribe reports about one office / person', '3 in 30 days', 'Integrity + L5', True), ('RF11', 'Officer closes fast but has high reopen rate', 'Reopen above 15%', 'Supervisor', False), ('RF12', 'Sudden rise in failures / removals in an area', '2× the usual', 'L3', True)]
desktop('admin/rules.html', AD, 'AD12', 'Red-flag rules', f'''
{alert('success', '<b>Rule saved.</b> Run a backtest before you switch it on.', id='rule-saved')}
{card('Rules', table(['Rule', 'What it looks for', 'Threshold', 'Sent to', 'On', ''], [[f'<b>{c}</b>', r, f'<input class="input" style="min-height:36px;min-width:160px" aria-label="Threshold {c}" value="{t}">', d, switch(f'Enable {c}', on), f'<a class="btn btn-sm btn-secondary" href="#modal-test">Backtest</a>'] for c, r, t, d, on in RFS], wrap=(1,)), actions=f'<a class="btn btn-sm btn-primary" href="#modal-rule">{ic("plus")} Add rule</a>', flush=True)}
<div class="callout">{ic('info')}<div>Always run a <b>backtest</b> before enabling a rule. It shows how many flags it would have raised on last month’s data.</div></div>
''', title='Red-flag rules', subtitle='Rules, thresholds and where each flag goes', crumbs=[('Rules', None), ('Red-flag rules', None)], active='rules.html',
 modals=modal('modal-test', 'Backtest result · RF09', f'<div class="kpi-row" style="grid-template-columns:repeat(3,1fr)">{kpi("3", "Flags raised", compact=True, tone="warning")}{kpi("1", "True positive", compact=True, tone="success")}{kpi("0", "Missed", compact=True)}</div><p class="small muted mt-3">On last month’s data the rule would have flagged agent AG-77 (41,200.00) and two lower-risk agents.</p>', '<a href="#" class="btn btn-primary">Close</a>')
 + bigmodal(modal('modal-rule', 'Add a red-flag rule', form('rules.html#rule-saved', fsec('Rule', 'zap', inp('Rule code', 'rc', value='RF13', readonly=True) + inp('Rule name', 'rn', req=True, ph='e.g. Late list changes') + sel('Data source', 'ds', ['Payments', 'Beneficiary lists', 'Complaints', 'Field evidence', 'Bank feed', 'Other records'], req=True)
     + inp('Look back (days)', 'lb', type='number', value='30') + inp('Threshold', 'th', ph='e.g. 5 in 7 days', req=True) + sel('Severity', 'sv', ['High', 'Medium', 'Low'])
     + wide(txt('What it looks for', 'wd', rows=2, req=True)))
     + fsec('What happens', 'send', sel('Send to', 'st', ['L2 review', 'L3', 'L3 + Integrity', 'Integrity', 'Integrity + L5', 'Supervisor']) + sel('Create a case automatically at', 'cl', ['No case', 'L1', 'L2', 'L3']) + inp('Owner must act within (days)', 'oa', type='number', value='2')
     + checkbox('Start disabled until backtested', 'e1', True) + checkbox('Tell HQ when it fires', 'e2') + checkbox('Show to auditors', 'e3', True))
     + mactions('Save rule'))), 760))
