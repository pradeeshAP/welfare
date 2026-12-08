from kit import *

NAV = 'citizen'

# ================================================================ B24 Household
members = [('SA', 'Siti Aminah', 'Head of household · 42', '', 1), ('FH', 'Fatimah Hassan', 'Mother · 74', 'Needs: elderly care', 3), ('AD', 'Adam', 'Son · 12', 'In school', 2), ('NA', 'Nur Aisyah', 'Daughter · 9', 'In school', 4)]
def sheet(m):
    return m.replace('class="modal-box"', 'class="modal-box" style="max-width:760px"')
mobile('citizen/household.html', 'B24', 'My household', f'''
<div class="alert success target-alert" id="req-sent" role="status">{ic('check-circle')}<div>Your change request was sent to Aisyah Rahman.</div></div>
<div><h2 class="page-title">My household</h2><p class="page-sub">4 people · Branch A</p></div>
<div class="list">{''.join(f'<div class="list-item">{avatar(i, n)}<div class="li-main"><div class="li-title">{name}</div><div class="li-meta">{rel}{(" · " + need) if need else ""}</div></div></div>' for i, name, rel, need, n in members)}</div>
<div class="note-box">{ic('info')}<span>If someone is missing or the details are wrong, ask us to change them. An officer will check before it is updated.</span></div>
<a class="btn btn-primary btn-block" href="#modal-change">{ic('edit')} Request a change</a>
''', back='menu.html', title='My household',
 modals=sheet(modal('modal-change', 'Request a household change', form('household.html#req-sent',
   fsec('What changes', 'users', sel('What needs to change?', 'what', ['Add a member', 'Remove a member', 'Correct a name or age', 'Special needs', 'Someone moved out'], req=True) + inp('Effective from', 'eff', type='date', value='2026-12-01') + wide(txt('Why?', 'dtl', ph='Tell us what is different', rows=2)))
   + fsec('The person', 'user', inp('Full name', 'mn', req=True) + sel('Relationship to you', 'mr', ['Spouse', 'Son', 'Daughter', 'Mother', 'Father', 'Other relative', 'Other']) + inp('Date of birth', 'md', type='date') + sel('Gender', 'mg', ['Female', 'Male', 'Prefer not to say'])
        + inp('ID or birth certificate number', 'mi') + sel('Lives with you?', 'ml', ['Yes', 'No — lives elsewhere']) + sel('In school?', 'ms', ['Not applicable', 'Yes', 'No']) + sel('Special needs', 'mx', ['None', 'Elderly care', 'Disability', 'Long-term illness']))
   + fsec('Proof', 'paperclip', wide(docgrid([docrow('Birth certificate or ID', 'Required for adding a member', req=True), docrow('Medical certificate', 'If special needs'), docrow('Other proof', 'Optional')])))
   + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Send request</button></div>'))))

# ================================================================ B25 Bank
mobile('citizen/bank.html', 'B25', 'Bank details', f'''
<div class="alert success target-alert" id="bank-sent" role="status">{ic('check-circle')}<div>Request sent. For your safety there is a 3-day wait and we sent an SMS to your old number.</div></div>
<section class="hero teal"><span class="eyebrow">{ic('bank','ic-sm')} Payments go to</span><div class="hero-amount mask" style="font-size:var(--fs-2xl)">****4521</div><div class="row">{bd('b-ok', 'Verified', 'shield-check')}<span style="font-size:var(--fs-xs);opacity:.85">Account holder: Siti Aminah</span></div></section>
{card('History', timeline([('done', 'Account verified', '02 Jan 2026', 'The bank confirmed the account belongs to you.'), ('done', 'Account added at registration', '14 Dec 2025', None)], 'timeline-compact'))}
<div class="alert warning">{ic('lock')}<div><b>Keep it safe.</b> Staff will never ask for your PIN or full account number. A bank change needs a 3-day safety wait.</div></div>
<a class="btn btn-primary btn-block" href="#modal-bank">{ic('edit')} Request change</a>
''', back='menu.html', title='Bank details',
 modals=sheet(modal('modal-bank', 'Change bank account', form('bank.html#bank-sent',
   fsec('New account', 'bank', inp('Account holder name', 'holder', value='Siti Aminah', req=True) + sel('Bank', 'bk', ['Central Bank', 'Community Bank', 'Savings Bank', 'Other'], req=True) + inp('Branch', 'br') + sel('Account type', 'at', ['Savings', 'Current'])
        + inp('New account number', 'acct', ph='Enter new number', req=True) + inp('Confirm account number', 'acct2', ph='Enter it again', req=True))
   + fsec('Why and when', 'info', sel('Reason', 'rs', ['Account closed', 'Changed bank', 'Wrong number on record', 'Name changed', 'Other'], req=True) + inp('Use from', 'uf', type='date', value='2026-12-01') + wide(txt('Anything else we should know', 'nt', rows=2)))
   + fsec('Proof of ownership', 'paperclip', wide(docgrid([docrow('Bank letter or first page of statement', 'Must show your name and the account number', req=True), docrow('Photo of your ID', 'Front side', done='ID-front.jpg')])) + inp('Enter your PIN to confirm', 'pin', type='password', ph='• • • •', req=True))
   + f'<div class="alert warning">{ic("clock")}<div><b>3-day safety wait.</b> We will send an SMS to your old number so you can stop the change if it was not you.</div></div><div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Request change</button></div>'))))

# ================================================================ B26 Documents
mobile('citizen/documents.html', 'B26', 'Documents', f'''
<div class="alert success target-alert" id="uploaded" role="status">{ic('check-circle')}<div>Document uploaded. An officer will check it.</div></div>
<div><h2 class="page-title">My documents</h2><p class="page-sub">Letters, statements and decisions about your benefits, and papers you have sent us.</p></div>
<div class="list">
  {list_item('file', 'Approval letter', 'Household Aid · 02 Jan 2026', tone='accent', end=f'<a class="btn btn-sm btn-ghost" href="#act-view-doc">{ic("eye")} View</a>')}
  {list_item('file', 'Payment statement — October', 'Household Aid · 31 Oct 2026', tone='accent', end=f'<a class="btn btn-sm btn-ghost" href="#act-download">{ic("download")} Download</a>')}
  {list_item('file', 'Case C-1035 decision', 'Elderly Allowance · closed 22 Oct 2026', tone='accent', end=f'<a class="btn btn-sm btn-ghost" href="#act-view-doc">{ic("eye")} View</a>')}
</div>
{section_title('Papers I sent')}
<div class="list">
  {list_item('id-card', 'Identity card — front and back', 'Verified 14 Dec 2025 · valid to 2030', tone='success', end=badge('verified'))}
  {list_item('file', 'Medical report — Fatimah Hassan', 'Sent 10 Nov 2026 · for Disability Allowance', tone='warning', end=bd('b-warn', 'Being checked', 'clock'))}
  {list_item('image', 'receipt.jpg', 'Sent 17 Nov 2026 · Case C-1042', tone='', end=bd('b-ok', 'Received', 'check'))}
</div>
<a class="btn btn-primary btn-block" href="#modal-upload">{ic('upload')} Upload a document</a>
''', back='menu.html', title='Documents',
 modals=sheet(modal('modal-upload', 'Upload a document', form('documents.html#uploaded',
   fsec('About the document', 'file', sel('Document type', 'dt', ['Identity card', 'Proof of income', 'Bank statement or letter', 'Proof of address', 'Medical certificate', 'Birth certificate', 'School letter', 'Other'], req=True)
        + sel('What is it for?', 'df', ['Household Aid', 'Elderly Allowance', 'Education Aid', 'Disability Allowance application', 'Case C-1042', 'General']) + sel('Whose document is it?', 'dw', ['Mine', 'Fatimah Hassan', 'Adam', 'Nur Aisyah'])
        + inp('Date on the document', 'dd', type='date') + inp('Expiry date (if any)', 'de', type='date') + wide(txt('Note (optional)', 'dn', rows=2)))
   + fsec('File', 'upload', wide(docrow('Choose a file', 'PDF or photo · up to 10 MB', req=True)) + wide(checkbox('This is a true copy of the original', 'tc', True)))
   + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Upload</button></div>'))))

# ================================================================ B27 Apply
mobile('citizen/apply.html', 'B27', 'Apply for a scheme', f'''
<div class="stepper-labeled"><div class="st done" data-n="1">Person</div><div class="st current" data-n="2">Situation</div><div class="st" data-n="3">Documents</div><div class="st" data-n="4">Review</div></div>
<div><h2 class="page-title">Apply for a scheme</h2><p class="page-sub">Fill each part. You can save a draft and come back for up to 90 days.</p></div>
{form('application-status.html', f"""
{card('1 · Person', fsec('Which scheme and who for', 'user', sel('Scheme', 'scheme', ['Disability Allowance', 'Household Aid', 'Elderly Allowance', 'Education Aid', 'Emergency Relief', 'Housing Repair Grant'], selected='Disability Allowance', req=True)
     + sel('Who is applying?', 'who', ['Fatimah Hassan (mother)', 'Siti Aminah (myself)', 'Adam (son)', 'Nur Aisyah (daughter)'], selected='Fatimah Hassan (mother)', req=True) + sel('I am applying as', 'as', ['Representative', 'The person themselves', 'Community agent'])
     + inp('Full name of the person', 'pn', value='Fatimah Hassan', req=True) + inp('ID number', 'pid', value='510402-10-7788', req=True) + inp('Date of birth', 'pdob', type='date', value='1951-04-02', req=True)
     + sel('Gender', 'pg', ['Female', 'Male', 'Prefer not to say']) + inp('Phone (if any)', 'pph', type='tel') + sel('Language', 'pl', ['English', 'Language 2', 'Language 3', 'Language 4'])))}
{card('2 · Situation', fsec('Health and disability', 'heart', sel('Type of disability', 'dt', ['Mobility', 'Vision', 'Hearing', 'Long-term illness', 'Mental health', 'Other'], req=True) + inp('Since when?', 'ds', type='date', value='2025-03-01') + inp('Disability level (%) on the certificate', 'dl', type='number', value='60')
     + inp('Medical certificate number', 'mc', value='MC-2025-88142', req=True) + inp('Issued by (doctor or hospital)', 'mh', value='District Hospital') + sel('Needs help every day?', 'nd', ['Yes', 'Sometimes', 'No']) + checkbox('Uses a wheelchair or walking aid', 'aid', True) + checkbox('Needs someone to travel with them', 'trv', True)
     + wide(txt('Describe the situation', 'sit', value='My mother has had limited movement since an illness in 2025 and needs help every day.', rows=3)))
   + fsec('Household and money', 'users', inp('People living in the home', 'hh', type='number', value='4') + sel('Work in the household', 'wk', ['One adult working', 'Nobody working', 'More than one working']) + inp('Total monthly household income', 'inc', value='1,450.00')
     + sel('Main income source', 'src', ['Wages', 'Self-employment', 'Family support', 'Pension or other aid', 'No income']) + sel('Other welfare received', 'ow', ['Elderly Allowance', 'Household Aid', 'Education Aid', 'None']) + sel('Home is', 'own', ['Owned', 'Rented', 'Family home']))
   + fsec('Where they live and how we pay', 'bank', checkbox('Address is the same as on my registration', 'same', True) + inp('Bank account holder', 'bh', value='Fatimah Hassan') + sel('Bank', 'bk', ['Central Bank', 'Community Bank', 'Savings Bank']) + inp('Account number', 'ba', value='****0912')
     + sel('Home visit', 'visit', ['Yes, please visit', 'No, I can come to the office']) + sel('Best time for a visit', 'bt', ['Morning', 'Afternoon', 'Any time'])))}
{card('3 · Documents', docgrid([docrow('Identity card of the person', 'Front and back', done='ID-fatimah.pdf', req=True), docrow('Medical certificate', 'Must show the disability level', done='Medical report.pdf · 1.8 MB', req=True), docrow('Proof of household income', 'Or a signed statement', req=True), docrow('Bank letter or statement', 'First page', req=True), docrow('Proof of address', 'Utility bill, optional'), docrow('Recent photo of the person', 'Optional', icon='camera')]))}
{card('4 · Review and declare', kv([('Scheme', 'Disability Allowance · 350.00 / month'), ('For', 'Fatimah Hassan'), ('Documents', '2 attached, 2 still needed'), ('Next step', 'We check your details, then a field officer visits')])
   + checkbox('I declare that everything I wrote is true.', 'd1', True) + checkbox('I agree that you may check these details with official records.', 'd2', True) + checkbox('I agree to a home visit if one is needed.', 'd3', True) + checkbox('I understand that false information can end the benefit.', 'd4', True))}
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">{ic('send')} Submit application</button><a class="btn btn-secondary btn-block" href="benefits.html">Save draft</a></div>
""", 'stack-lg')}
''', back='benefits.html', title='Apply', sub='4 short steps')

# ================================================================ B28 Application status
mobile('citizen/application-status.html', 'B28', 'Application status', f'''
<section class="hero teal"><span class="eyebrow">Disability Allowance</span><h2 style="margin-top:4px">For Fatimah Hassan</h2><p>350.00 per month if approved</p><div class="row mt-2">{bd('b-resolved','In review','search')}</div></section>
{card('Where is my application?', timeline([
 ('done', 'Submitted', '10 Nov', 'We received your application and documents.'),
 ('done', 'Automatic checks passed', '11 Nov', 'Identity, bank account and records were checked.'),
 ('current', 'Field visit scheduled — 24 Nov, 10:00', 'Field officer Zul Ismail will visit your home', 'Please have your mother’s ID card and medical report ready.', 'calendar'),
 ('todo', 'Decision', 'Within 5 working days after the visit', 'You will be told the result, and the rule used to decide. You can appeal.', 'scale'),
]))}
<div class="stack">
  <a class="btn btn-primary btn-block" href="complaint-evidence.html">{ic('upload')} Provide information</a>
  <a class="btn btn-secondary btn-block" href="appointments.html">{ic('calendar')} Reschedule visit</a>
</div>
''', back='benefits.html', title='Application')

# ================================================================ B29 Appointments
mobile('citizen/appointments.html', 'B29', 'Appointments', f'''
<div id="booked" class="alert success target-alert" role="status">{ic('check-circle')}<div><b>Appointment booked.</b> We sent the details by SMS.</div></div>
{section_title('Upcoming')}
<div class="card card-info"><div class="card-body row"><span class="li-ic" style="width:48px;height:48px;border-radius:14px;display:grid;place-items:center;background:var(--c-info-50);color:var(--c-info);font-size:22px">{ic('calendar-clock')}</span><div class="spacer"><b>Field visit — 24 Nov, 10:00</b><div class="small muted">Disability Allowance for Fatimah Hassan · Zul Ismail</div></div></div>
<div class="card-footer"><a class="btn btn-sm btn-secondary" href="#book">Reschedule</a><a class="btn btn-sm btn-ghost" href="#act-cancel-visit">Cancel visit</a></div></div>
<div id="book"></div>
{section_title('Book a new appointment')}
{form('appointments.html#booked', f"""
<section class="card"><div class="card-body">
{fsec('What for', 'clipboard', sel('Purpose', 'pu', ['Bring documents', 'Fix my bank details', 'Talk about a complaint', 'Help with an application', 'Collect a letter'], req=True) + sel('Linked to', 'lk', ['Nothing in particular', 'Case C-1042', 'Disability Allowance application', 'Elderly Allowance payment problem']) + wide(txt('Anything we should prepare?', 'nt', rows=2)))}
{fsec('Where and when', 'calendar', sel('Where?', 'office', ['Branch A counter', 'Community Centre 3'], req=True) + inp('Date', 'adate', type='date', value='2026-11-26', req=True) + wide('<div class="field"><span class="label">Time slot</span>' + chips('slot', ['09:00', '10:30', '13:00', '14:30', '16:00'], 1) + '</div>'))}
{fsec('Who is coming', 'users', sel('Who will attend?', 'who', ['Me', 'My representative', 'Me and a helper']) + inp('Phone for reminders', 'ph', type='tel', value='012-***-4410') + checkbox('Remind me by SMS the day before', 'rm', True) + checkbox('I need an interpreter or help to move around', 'acc'))}
{fsec('Please bring', 'paperclip', checkbox('Identity card', 'b1', True) + checkbox('Bank letter or statement', 'b2', True) + checkbox('Latest payment statement', 'b3') + checkbox('Medical certificate', 'b4') + checkbox('Proof of address', 'b5'))}
</div></section>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">Book</button></div>
""", 'stack-lg')}
''', back='menu.html', title='Appointments')

# ================================================================ B30 Representatives
mobile('citizen/representatives.html', 'B30', 'Representatives', f'''
<div class="alert success target-alert" id="removed" role="status">{ic('check-circle')}<div>Fatimah Hassan was removed as someone you act for. She was told.</div></div>
<div class="alert success target-alert" id="rep-ok" role="status">{ic('check-circle')}<div>Request sent. The other person will get a code to agree.</div></div>
{card('You act for', f'<div class="row">{avatar("FH", 3, "avatar-lg")}<div class="spacer"><b>Fatimah Hassan</b><div class="small muted">Mother · valid to Dec 2027</div></div><a class="btn btn-sm btn-ghost" style="color:var(--c-danger)" href="#modal-remove">Remove</a></div>', icon='user-check')}
{card('Acting for you', empty('users', 'No one is acting for you.'), icon='users')}
<div class="stack">
  <a class="btn btn-primary btn-block" href="#modal-add">{ic('plus')} Add a representative</a>
  <a class="btn btn-secondary btn-block" href="#act-actions-log">{ic('list')} View actions log</a>
</div>
<div class="note-box">{ic('info')}<span>A representative can see and act on your benefits. We check their identity and ask you to agree with a code. Everything they do is written in the log as “by representative”.</span></div>
''', back='menu.html', title='Representatives',
 modals=sheet(modal('modal-add', 'Add a representative', form('representatives.html#rep-ok',
   fsec('The representative', 'user', inp('Full name', 'rn', req=True) + inp('ID number', 'rid', ph='e.g. 790101-10-1234', req=True) + inp('Date of birth', 'rdb', type='date') + sel('Relationship to you', 'rr', ['Son or daughter', 'Spouse', 'Brother or sister', 'Carer', 'Friend', 'Other'], req=True)
        + inp('Phone number', 'rph', type='tel', req=True) + inp('Email (optional)', 'rem', type='email') + wide(inp('Address', 'rad')))
   + fsec('What they may do', 'key', checkbox('See my benefits and payments', 'p1', True) + checkbox('Confirm payments for me', 'p2', True) + checkbox('File and follow complaints', 'p3', True) + checkbox('Apply for schemes for me', 'p4') + checkbox('Receive my messages', 'p5', True) + checkbox('Change my bank details (never allowed)', 'p6') + sel('Valid for', 'rv', ['6 months', '1 year', '2 years']) + inp('Starts on', 'rs', type='date', value='2026-11-21')
        + sel('Reason', 'rsn', ['Age', 'Illness', 'Disability', 'Travel or work', 'Other']))
   + fsec('Proof', 'paperclip', wide(docgrid([docrow('Photo of their ID', 'Front and back', req=True), docrow('Signed authorisation letter', 'Required', req=True), docrow('Medical certificate', 'If illness or disability')])) + wide(checkbox('I agree that this person may act for me and I will confirm with a code on my phone.', 'agree', True)))
   + '<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Send request</button></div>')))
 + modal('modal-remove', 'Stop acting for Fatimah Hassan?', '', f'<a href="#" class="btn btn-ghost">Cancel</a><a href="representatives.html#removed" class="btn btn-danger">Remove</a>', 'You will no longer be able to see or act on her benefits.'))

# ================================================================ B31 Report protected
mobile('citizen/report-protected.html', 'B31', 'Report bribe or threat', f'''
{protected('<b>Your name is protected.</b> Only the Integrity Unit can see who you are. The people you report — and their bosses — will never see your name.')}
{form('complaint-submitted.html#protected', f"""
<section class="card"><div class="card-body">
{fsec('What happened', 'alert', f'<div class="field span-all"><span class="label">What happened?</span>{chips("what", ["Asked for money", "Threatened me", "Took part of my money", "Other"], 0)}</div>'
     + sel('Who was it?', 'role', ['Cash-out agent', 'Branch officer', 'Field officer', 'Community agent', 'Someone else']) + inp('Name or description (optional)', 'who', ph='Name, description or agent number') + sel('How many times?', 'times', ['Once', 'A few times', 'Often'])
     + sel('How do you know?', 'know', ['It happened to me', 'I saw it happen', 'Someone told me']) + inp('Amount (if any)', 'amt', type='number', value='200.00'))}
{fsec('Where and when', 'map-pin', inp('Where did it happen?', 'where', ph='Place or office') + inp('Date', 'when', type='date', value='2026-11-17') + inp('About what time?', 'wt', type='time') + sel('Scheme it was about', 'sch', ['Household Aid', 'Elderly Allowance', 'Education Aid', 'Other']))}
{fsec('Tell us more', 'message', wide(txt('What was said or done?', 'more', rows=4, ph='Write what you remember')) + checkbox('Others saw or heard it', 'wit') + checkbox('I have a receipt or message', 'rec'))}
{fsec('Evidence and contact', 'paperclip', wide(docgrid([docrow('Photo', 'Receipt, slip or message', icon='camera'), docrow('Voice note', 'Up to 2 minutes', icon='mic')])) + sel('May we contact you?', 'cc', ['Yes — by app only', 'Yes — by phone', 'No, do not contact me']) + checkbox('Keep my name hidden from everyone except the Integrity Unit', 'prot', True))}
</div></section>
<div class="alert info mt-4">{ic('zap')}<div>This goes straight to the <b>Integrity Unit</b> as <b>P1 Critical</b>. Top officials are told at once.</div></div>
<div class="cta-bar"><button class="btn btn-danger btn-lg btn-block" type="submit">{ic('lock')} Submit protected report</button></div>
""", 'stack-lg')}
''', back='complaint-type.html', title='Report bribe or threat', sub='Identity protected')

# ================================================================ B32 Community list
rows32 = [('S*** A***', 'Street 4'), ('R*** A***', 'Street 4'), ('T*** A*** K***', 'Street 6'), ('K*** S***', 'Street 7'), ('L*** S*** L***', 'Street 9')]
mobile('citizen/community-list.html', 'B32', 'Community list', f'''
<div class="alert success target-alert" id="flagged" role="status">{ic('check-circle')}<div>Thank you. We will check this record.</div></div>
<div><h2 class="page-title">Household Aid · your community</h2><p class="page-sub">Names are hidden. If you do not know a person, or someone listed has moved or passed away, tell us.</p></div>
<div class="list">{''.join(list_item('user', n, a, end=f'<a class="btn btn-sm btn-secondary" href="#modal-unknown">I don’t know this person</a>') for n, a in rows32)}</div>
<div class="note-box">{ic('shield-check')}<span>Your answer helps us find false names on lists. It is kept private.</span></div>
''', back='menu.html', title='Community list',
 modals=modal('modal-unknown', 'Report this record?', '', f'<a href="#" class="btn btn-ghost">Cancel</a><a href="community-list.html#flagged" class="btn btn-primary">Yes, report</a>', 'You are telling us you do not know this person. An officer will check it. Your name is not shared.'))

# ================================================================ B33 Projects
def proj(name, place, pct, budget, st):
    return f'''<div class="card"><div class="card-body"><div class="row-between"><b>{name}</b>{st}</div><p class="small muted">{place} · budget {budget}</p>
    <div class="mt-3"><div class="timer is-ok"><span style="width:{pct}%"></span></div><div class="timer-label"><span>Progress</span><b>{pct}%</b></div></div>
    <div class="row mt-3"><a class="btn btn-sm btn-secondary" href="#act-photo">{ic('camera')} Upload photo</a><a class="btn btn-sm btn-ghost" href="../public/project.html">Open</a></div></div></div>'''
mobile('citizen/projects.html', 'B33', 'Projects near me', f'''
<div><h2 class="page-title">Projects near me</h2><p class="page-sub">Works paid for with welfare funds. See the photos and tell us if something is wrong.</p></div>
{proj('House repair grants — Village 12', 'Branch A · 1.4 km', 66, '240,000.00', bd('b-progress', 'In progress', 'clock'))}
{proj('Community centre roof', 'Branch A · 2.1 km', 90, '85,000.00', bd('b-ok', 'Nearly done', 'check'))}
{proj('Water tank repair — Village 9', 'Branch B · 4.8 km', 25, '40,000.00', bd('b-warn', 'Slow', 'alert'))}
''', back='menu.html', title='Projects near me')

# ================================================================ B34 Settings
_chn = [0]
def chans(*opts):
    out = []
    for l, on in opts:
        _chn[0] += 1
        out.append(checkbox(l, 'ch%d' % _chn[0], on))
    return '<div class="row-wrap">' + ''.join(out) + '</div>'
lang_html = ''.join(radio(n, 'lang', 'l%d' % i, i == 1) for i, n in enumerate(['English', 'Language 2', 'Language 3', 'Language 4'], 1))
display_card = card('Language & display',
    '<div class="field"><span class="label">Language</span><div class="stack" style="gap:0">' + lang_html + '</div></div>'
    '<div class="field"><span class="label">Text size</span>' + chips('tsize', ['Small', 'Normal', 'Large', 'Extra large'], 1) + '</div>'
    + setting_row('Read aloud', 'Hear screens read to you', switch('Read aloud', False))
    + setting_row('High contrast', 'Stronger colours and borders', switch('High contrast', False))
    + setting_row('Dark mode', '', switch('Dark mode', False)), icon='type')
notif_card = card('Notifications',
    setting_row('Payment alerts', 'When money is credited or fails', chans(('App', True), ('SMS', True), ('Call', False)))
    + setting_row('Case updates', 'When your case moves', chans(('App', True), ('SMS', True)))
    + setting_row('News', 'Announcements and tips', chans(('App', False)))
    + '<div class="field mt-3"><label for="quiet">Quiet hours</label><input type="text" id="quiet" value="22:00 – 07:00" readonly><span class="hint">Only urgent messages come through.</span></div>', icon='bell')
dev_list = ('<div class="list" style="box-shadow:none">'
    + list_item('smartphone', 'This phone · Android', 'Now', end='<span class="badge b-ok">Current</span>')
    + list_item('smartphone', 'Tablet · Community Centre 3', 'Last seen 12 Nov', end='<a class="btn btn-sm btn-ghost" href="#act-sign-out-device">Sign out</a>') + '</div>')
sec_card = card('Security',
    '<a class="list-item" href="change-pin.html" style="padding:12px 0">' + ic('key') + '<div class="li-main"><div class="li-title">Change PIN</div></div>' + ic('chevron-right', 'chev') + '</a>'
    + setting_row('Fingerprint / face login', '', switch('Fingerprint login', True))
    + '<div class="eyebrow mt-4 mb-2">Logged-in devices</div>' + dev_list, icon='lock')
mobile('citizen/settings.html', 'B34', 'Settings', f'''
<div id="saved" class="alert success target-alert" role="status">{ic('check-circle')}<div>Settings saved.</div></div>
{form('settings.html#saved', display_card + notif_card + sec_card + f"""
<div class="list">{list_item("user-check", "Representatives", "", href="representatives.html")}{list_item("shield-check", "Privacy &amp; my data", "", href="privacy.html")}</div>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">Save</button><a class="btn btn-outline-danger btn-block" href="../public/signed-out.html">{ic('logout')} Log out</a></div>
""", 'stack-lg')}
''', back='menu.html', title='Settings')

# ================================================================ B35 Help
mobile('citizen/help.html', 'B35', 'Help', f'''
<div class="card"><div class="card-body"><div class="chat">
  <div class="bubble in"><b>WelfareTrack assistant</b><br>Hello Siti! Ask me about payments, complaints or your documents.</div>
  <div class="bubble out">Where is my 200.00?</div>
  <div class="bubble in">Your case C-1042 is with the District officer. A re-credit of 200.00 is being prepared and is due today by 17:00. <a href="case-detail.html">Open my case</a></div>
</div>
<div class="input-affix mt-4"><input type="text" aria-label="Type your question" placeholder="Type your question…" style="min-height:44px;padding:0 var(--s3)"><a class="btn btn-primary btn-sm" style="border-radius:0;height:44px" href="#act-send-message" aria-label="Send">{ic('send')}</a></div></div></div>
{section_title('Common questions')}
{faq([('When will I be paid?', 'Household Aid is paid every month by the 20th. You get a message the moment money is credited.'), ('What if I received less than I should?', 'Tap <b>Report a problem</b> on the home screen, then <b>Received less</b>. A named officer is given a deadline, and your case moves up automatically if they are late.'), ('Can someone ask me for money?', 'Never. If someone does, use <b>Report bribe or threat</b>. Your name stays protected.'), ('How do I change my bank account?', 'Go to <b>Me → Bank details → Request change</b>. There is a 3-day safety wait.')])}
<div class="card card-info"><div class="card-body"><div class="row-between"><div><b>Helpline</b><div class="small muted">Free · every day 08:00–20:00</div></div><a class="btn btn-primary btn-sm" href="tel:+0000000000">{ic('phone')} Call</a></div></div></div>
<a class="btn btn-secondary btn-block" href="../public/area-map.html">{ic('map-pin')} Find a counter near me</a>
''', back='menu.html', title='Help & assistant')

# ================================================================ B36 Privacy
mobile('citizen/privacy.html', 'B36', 'Privacy & my data', f'''
<div class="alert success target-alert" id="corr" role="status">{ic('check-circle')}<div>Your correction request was sent.</div></div>
<div><h2 class="page-title">Privacy &amp; my data</h2><p class="page-sub">You are in control of what we know about you.</p></div>
{card('What we store', f'<div class="stack" style="gap:var(--s2)">' + ''.join(f'<div class="row">{ic("check-circle","ic-sm")}<span class="small">{x}</span></div>' for x in ['Name, ID number and date of birth', 'Household members', 'Bank account (hidden, last 4 digits shown)', 'Payments and your confirmations', 'Complaints and messages']) + '</div>')}
{card('Who looked at my record', table(['Date', 'Role', 'Reason'], [['19 Nov', 'Field officer', 'Verification visit'], ['19 Nov', 'Case officer', 'Case C-1042'], ['20 Nov', 'District officer', 'Case C-1042 escalated']]), flush=True, icon='eye')}
<div class="stack">
  <a class="btn btn-primary btn-block" href="#act-download-data">{ic('download')} Download my data</a>
  <a class="btn btn-secondary btn-block" href="#modal-correct">{ic('edit')} Request correction</a>
</div>
''', back='menu.html', title='Privacy & my data',
 modals=modal('modal-correct', 'Request a correction', form('privacy.html#corr', sel('What is wrong?', 'cw', ['Name', 'Address', 'Phone number', 'Household members', 'Other']) + txt('Details', 'cd', rows=3) + f'<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Send</button></div>')))
