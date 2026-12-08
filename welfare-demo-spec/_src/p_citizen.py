from kit import *

NAV = 'citizen'
TRAIL_ITEMS = [
    ('done', 'Sanction created', '30 Oct · S-2026-0441', '8,400,000.00 for 16,800 households in District East.'),
    ('done', 'Approved and signed', '02 Nov', 'Signed by the Minister (amount is above the approval limit).'),
    ('done', 'Released to Region North', '04 Nov · Release R-7781', None),
    ('done', 'Region → District East', '06 Nov', '8,400,000.00 passed on.'),
    ('done', 'District → Branch A', '07 Nov', '2,100,000.00 for 4,200 households.'),
    ('problem', 'Held at Branch A for 9 days', '08 – 17 Nov · limit is 3 days', 'The money waited too long at your local office. This was flagged automatically (RF02).', 'alert'),
    ('done', 'Paid to your bank', '17 Nov', '500.00 credited to account <span class="mask">****4521</span>.'),
    ('problem', 'You confirmed: 300.00 received', '17 Nov, 10:05', 'You told us 200.00 is missing. Case C-1042 was opened for you.', 'alert'),
]

# ================================================================ B1 Register
mobile('citizen/register.html', 'B1', 'Register', f'''
{stepper(1, 4, 'Your details')}
<div><h2 class="page-title">Create your account</h2><p class="page-sub">We use these details to find your benefits and to check it is really you. It takes about 5 minutes.</p></div>
{form('otp.html', f"""
<section class="card"><div class="card-body">
{fsec('Who you are', 'id-card', sel('Type of identity document', 'idt', ['Identity card', 'Residence permit', 'Other official ID'], req=True) + inp('ID number', 'idno', ph='e.g. 840515-10-5521', req=True, hint='Printed on your identity document')
   + inp('Full name (as on the ID)', 'fullname', ph='As shown on your ID card', req=True) + inp('Date of birth', 'dob', type='date', req=True) + sel('Gender', 'gen', ['Female', 'Male', 'Prefer not to say'], req=True) + sel('Marital status', 'ms', ['Single', 'Married', 'Widowed', 'Divorced', 'Separated']))}
{fsec('How to reach you', 'phone', inp('Mobile phone number', 'phone', type='tel', ph='012-345 6789', req=True, hint='We send a 6-digit code to this number') + inp('Another phone number (optional)', 'phone2', type='tel') + inp('Email (optional)', 'email', type='email')
   + sel('Preferred language', 'lang', ['English', 'Language 2', 'Language 3', 'Language 4']) + sel('How should we contact you?', 'cm', ['App and SMS', 'SMS only', 'Phone call', 'Letter']) + checkbox('I need messages read aloud or in large text', 'acc'))}
{fsec('Where you live', 'map-pin', inp('Address line 1', 'a1', ph='House number and street', req=True) + inp('Address line 2 (optional)', 'a2') + sel('Area', 'area', ['Branch A', 'Branch B', 'Branch C', 'Branch D'], req=True)
   + sel('District', 'dist', ['District East', 'District West', 'District Hill'], req=True) + inp('Postcode', 'pc', req=True) + inp('Years at this address', 'yrs', type='number', value='5') + sel('Home is', 'own', ['Owned', 'Rented', 'Family home', 'Provided by employer', 'Other']))}
{fsec('Your household and work', 'users', inp('People living in your home', 'hh', type='number', value='4', req=True) + sel('Work status', 'wk', ['Employed', 'Self-employed', 'Not working', 'Retired', 'Unable to work'], req=True) + sel('Monthly household income', 'inc', ['Below 1,000', '1,000 – 2,500', 'Above 2,500', 'No income'], req=True)
   + sel('Do you receive other welfare?', 'oth', ['No', 'Yes — one scheme', 'Yes — more than one']) + checkbox('Someone in my home is 60 or older', 'e1', True) + checkbox('Someone in my home has a disability', 'e2'))}
{fsec('Prove who you are', 'camera', wide(docgrid([docrow('Photo of your ID — front', 'Clear, all four corners visible', req=True), docrow('Photo of your ID — back', 'Clear, no glare', req=True), docrow('A photo of your face (selfie)', 'We match it with your ID', req=True, icon='camera')])))}
{wide(checkbox('I agree that you may verify my identity and check my details with official records.', 'agree'))}
</div></section>
<a class="btn btn-secondary btn-block" href="#act-scan-id">{ic('camera')} Scan ID card instead</a>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">Continue {ic('arrow-right')}</button></div>
""", 'stack-lg')}
''', back='../public/home.html', title='Register', sub='Step 1 of 4')

# ================================================================ B2 OTP
mobile('citizen/otp.html', 'B2', 'Verify phone', f'''
{stepper(2, 4, 'Check your phone')}
<div class="center-block" style="padding-top:var(--s2)"><span class="li-ic tone-accent" style="width:64px;height:64px;font-size:30px;border-radius:20px;display:grid;place-items:center;background:var(--c-accent-50);color:var(--c-accent)">{ic('smartphone')}</span>
<h2 class="page-title">Enter the 6-digit code</h2><p class="page-sub">We sent a code to <b class="mask">012-***-4410</b></p></div>
{form('set-pin.html', f"""
<div class="otp" role="group" aria-label="6-digit code">{''.join(f'<input type="text" inputmode="numeric" maxlength="1" aria-label="Digit {i}" value="{v}">' for i, v in enumerate("482915", 1))}</div>
<p class="center small muted mt-4">Resend code in 00:28</p>
<div class="row mt-2" style="justify-content:center"><a class="btn btn-ghost btn-sm" href="#act-resend">{ic('refresh')} Resend code</a><a class="btn btn-ghost btn-sm" href="register.html">Change number</a></div>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">Verify</button></div>
""")}
''', back='register.html', title='Verify phone', sub='Step 2 of 4')

# ================================================================ B3 Set PIN
mobile('citizen/set-pin.html', 'B3', 'Set your PIN', f'''
{stepper(3, 4, 'Keep your account safe')}
<div><h2 class="page-title">Choose a 4-digit PIN</h2><p class="page-sub">You will use it to open the app. Do not share it with anyone — not even an officer.</p></div>
{form('consent.html', f"""
{inp('PIN', 'pin', type='password', ph='• • • •', req=True)}
{inp('Confirm PIN', 'pin2', type='password', ph='• • • •', req=True)}
<div class="card"><div class="card-body">{setting_row('Use fingerprint or face to open the app', 'Faster, and you do not need to type your PIN', switch('Use fingerprint or face'))}</div></div>
<div class="note-box mt-4">{ic('shield-check')}<span>Your PIN stays on your phone and is never shown to staff.</span></div>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">Save PIN</button></div>
""")}
''', back='otp.html', title='Set your PIN', sub='Step 3 of 4')

# ================================================================ B4 Consent
mobile('citizen/consent.html', 'B4', 'Your privacy', f'''
{stepper(4, 4, 'Your data, your choice')}
<div><h2 class="page-title">How we use your information</h2><p class="page-sub">In plain words. You can listen to it, and you can change your mind later.</p></div>
<a class="btn btn-secondary btn-block" href="#act-listen">{ic('volume')} Listen to this page</a>
<div class="list">
  {list_item('database', 'What we store', 'Your name, ID number, household, bank account (hidden), payments and complaints.', tone='accent')}
  {list_item('target', 'Why we store it', 'To pay you the right amount and to follow up when something goes wrong.', tone='success')}
  {list_item('eye', 'Who can see it', 'Only the staff who work on your case. Every time someone opens your record, it is written down and you can see it.', tone='warning')}
  {list_item('clock', 'How long we keep it', 'While you receive benefits, and for 7 years after that for audit.', tone='')}
</div>
<div class="faq"><details><summary>Read more details</summary><div class="faq-a">You can ask for a copy of your data, ask us to correct it, or ask who has looked at your record. Go to <b>Me → Privacy &amp; my data</b> at any time. Your identity is always hidden when you report a bribe or a threat.</div></details></div>
<div class="cta-bar"><a class="btn btn-primary btn-lg btn-block" href="home.html">{ic('check')} I agree</a></div>
''', back='set-pin.html', title='Your privacy', sub='Step 4 of 4')

# ================================================================ B6 Benefits
mobile('citizen/benefits.html', 'B6', 'My benefits', f'''
<div><h2 class="page-title">My benefits</h2><p class="page-sub">What your household receives, and when.</p></div>
<a class="card card-link" href="benefit-detail.html"><div class="card-body">
  <div class="row-between"><span class="row">{avatar('HA')}<b>Household Aid</b></span>{badge('active')}</div>
  <div class="row-between mt-3"><div><div class="amount-xl" style="font-size:var(--fs-2xl)">500.00</div><div class="small muted">every month · for Siti Aminah</div></div>
  <div class="right small muted">Next payment<br><b style="color:var(--c-text)">20 Dec 2026</b></div></div></div></a>
<a class="card card-link" href="benefit-detail.html"><div class="card-body">
  <div class="row-between"><span class="row">{avatar('EA', 3)}<b>Elderly Allowance</b></span>{badge('active')}</div>
  <div class="row-between mt-3"><div><div class="amount-xl" style="font-size:var(--fs-2xl)">300.00</div><div class="small muted">every month · for Fatimah Hassan</div></div>
  <div class="right small muted">Next payment<br><b style="color:var(--c-text)">20 Dec 2026</b></div></div>
  <p class="small mt-3" style="color:var(--c-accent-600)">{ic('user-check','ic-sm')} You are the representative for Fatimah.</p></div></a>
<a class="card card-link" href="benefit-detail.html"><div class="card-body">
  <div class="row-between"><span class="row">{avatar('ED', 2)}<b>Education Aid</b></span>{badge('active')}</div>
  <div class="row-between mt-3"><div><div class="amount-xl" style="font-size:var(--fs-2xl)">150.00</div><div class="small muted">every school term · for Adam</div></div>
  <div class="right small muted">Next payment<br><b style="color:var(--c-text)">05 Jan 2027</b></div></div></div></a>
{section_title('Applications')}
<a class="card card-info card-link" href="application-status.html"><div class="card-body">
  <div class="row-between"><b>Disability Allowance</b>{bd('b-resolved', 'In review', 'search')}</div>
  <p class="small muted mt-2">For Fatimah Hassan · field visit scheduled 24 Nov</p></div></a>
<a class="btn btn-secondary btn-block" href="apply.html">{ic('plus')} Apply for more</a>
''', nav=NAV, active='benefits.html', title='Benefits', right=bell('inbox.html', 3))

# ================================================================ B7 Benefit detail
mobile('citizen/benefit-detail.html', 'B7', 'Benefit detail', f'''
<section class="hero teal"><span class="eyebrow">Household Aid</span><div class="hero-amount">500.00</div><p>paid every month, by the 20th</p></section>
{card('Your entitlement', kv([('Amount', '<b>500.00</b> per month'), ('Paid to', 'Siti Aminah · <span class="mask">****4521</span>'), ('Why you qualify', 'Household of 4, income below the household limit, checked on 02 Jan 2026'), ('Your office', 'Branch A · District East'), ('Your case officer', 'Aisyah Rahman')]))}
{card('Documents on file', f'<div class="stack"><span class="file-chip">{ic("file")} Approval letter · 02 Jan 2026</span><span class="file-chip">{ic("file")} Household verification · 14 Jan 2026</span></div>')}
<div class="stack">
  <a class="btn btn-primary btn-block" href="payments.html">{ic('banknote')} Payment history</a>
  <a class="btn btn-secondary btn-block" href="money-trail.html">{ic('route')} Money trail</a>
  <a class="btn btn-outline-danger btn-block" href="complaint-type.html">{ic('flag')} Complain about this benefit</a>
</div>
''', back='benefits.html', title='Household Aid', sub='Benefit detail')

# ================================================================ B8 Payments
pay_rows = ''
for m, d in [('Nov', '17 Nov'), ('Oct', '20 Oct'), ('Sep', '20 Sep'), ('Aug', '20 Aug'), ('Jul', '20 Jul'), ('Jun', '20 Jun')]:
    if m == 'Nov':
        pay_rows += list_item('alert', f'November · credited 500.00', f'{d} · expected 500.00', href='money-trail.html', tone='warning', end=badge('less', 'Reported 300.00'))
    else:
        pay_rows += list_item('check', f'{ {"Oct":"October","Sep":"September","Aug":"August","Jul":"July","Jun":"June"}[m] } · credited 500.00', f'{d} · expected 500.00', href='money-trail.html', tone='success', end=badge('full', 'Confirmed full'))
mobile('citizen/payments.html', 'B8', 'Payments', f'''
<div class="field mb-0">{sel('Year', 'year', ['2026', '2025'])}</div>
<div class="list">{pay_rows}</div>
<a class="btn btn-secondary btn-block" href="#act-statement">{ic('download')} Download statement</a>
''', back='benefit-detail.html', title='Payments', sub='Household Aid')

# ================================================================ B9 Money trail
mobile('citizen/money-trail.html', 'B9', 'Money trail', f'''
<section class="hero"><span class="eyebrow">Household Aid · November</span><p style="margin-top:2px">Sanction S-2026-0441</p><div class="row-between mt-2"><div><div class="small" style="opacity:.8">Your amount</div><div class="hero-amount" style="font-size:var(--fs-2xl)">500.00</div></div>{bd('b-escalated', 'Case open', 'flag')}</div></section>
{card('Where your money went', timeline(TRAIL_ITEMS))}
<div class="alert info">{ic('info')}<div><b>We are checking why.</b> Your case C-1042 is with the District officer. You will get a message with every update.</div></div>
<div class="stack">
  <a class="btn btn-danger btn-block" href="complaint-details.html">{ic('flag')} Complain about this delay</a>
  <a class="btn btn-secondary btn-block" href="case-detail.html">View my case C-1042</a>
</div>
''', back='payments.html', title='Money trail', sub='Where is my money?')

# ================================================================ B10 Confirm payment
mobile('citizen/confirm-payment.html', 'B10', 'Confirm payment', f'''
<section class="card"><div class="card-body">
  <div class="row-between"><span class="eyebrow">{ic('check-circle','ic-sm')} Credited</span><span class="small muted">17 Nov</span></div>
  <div class="amount-xl mt-2">500.00</div>
  <p class="small muted mt-2">Household Aid · Bank <span class="mask">****4521</span></p>
</div></section>
<div><h2 class="page-title">Did you receive the full amount?</h2><p class="page-sub">One tap helps us make sure everyone is paid in full.</p></div>
<div class="stack">
  <a class="answer-btn green" href="confirm-thanks.html">{ic('check-circle')}<span>Yes, received full<small>I got all 500.00</small></span></a>
  <details class="answer-details"><summary class="answer-btn orange" style="list-style:none;cursor:pointer">{ic('alert')}<span>Received less<small>Tell us how much you got</small></span></summary>
    {form('complaint-details.html', f'''<div class="card mt-3"><div class="card-body">
      <div class="field"><label for="got">Amount you received</label><div class="input-affix"><span class="affix">Amount</span><input type="number" id="got" name="got" value="300.00" step="0.01"></div></div>
      <button class="btn btn-warning btn-block" type="submit">Continue</button></div></div>''')}
  </details>
  <a class="answer-btn red" href="complaint-details.html">{ic('x-circle')}<span>Not received<small>Nothing arrived in my account</small></span></a>
  <a class="answer-btn navy" href="report-protected.html">{ic('lock')}<span>Someone asked me for money<small>Your name will be protected</small></span></a>
</div>
''', back='inbox.html', title='Confirm payment')

# ================================================================ B10b Thanks
mobile('citizen/confirm-thanks.html', 'B10b', 'Thank you', f'''
<div class="center-block" style="padding-top:var(--s10)">
  <div class="big-check">{ic('check')}</div>
  <h2 class="page-title" style="margin-top:var(--s4)">Thank you. We recorded your answer.</h2>
  <p class="page-sub" style="max-width:30ch">Your answer helps make sure everyone gets their full amount.</p>
</div>
{card('', f'<p class="small center muted">Next payment: <b style="color:var(--c-text)">500.00</b> · Household Aid · 20 Dec 2026</p>')}
<a class="btn btn-primary btn-lg btn-block" href="home.html">{ic('home')} Back to home</a>
''', nav=NAV, active='home.html', title='Thank you')

# ================================================================ B11 Payment problem
mobile('citizen/payment-problem.html', 'B11', 'Payment problem', f'''
<div class="alert danger">{ic('alert-circle')}<div><b>Payment for Elderly Allowance could not be credited.</b><br>For Fatimah Hassan · 300.00 · 17 Nov</div></div>
{card('Why it failed', f'<p><b>The name on the bank account does not match.</b></p><p class="small muted mt-2">The bank checks that the account holder and the person we pay are the same. Your mother’s account shows a shorter name.</p>')}
{card('How to fix it', timeline([('current', 'Check the name on the bank account', 'It must match Fatimah Hassan exactly', None, 'search'), ('todo', 'Update the bank details in the app', 'Or bring a bank letter to the office', None, 'edit'), ('todo', 'We pay again', 'You will get a message when 300.00 is credited', None, 'banknote')], 'timeline-compact'))}
{card('Nearest places that can help', f'<div class="list" style="box-shadow:none;border:0">{list_item("building", "Branch A counter", "Mon–Fri 08:00–17:00 · 1.2 km")}{list_item("handshake", "Community Centre 3", "Mon–Sat 09:00–16:00 · 0.6 km")}</div>')}
<div class="stack">
  <a class="btn btn-primary btn-block" href="bank.html">{ic('landmark' if False else 'bank')} Fix bank details</a>
  <a class="btn btn-secondary btn-block" href="appointments.html">{ic('calendar')} Book appointment</a>
  <a class="btn btn-ghost btn-block" href="complaint-type.html">{ic('help')} Ask for help</a>
</div>
''', back='inbox.html', title='Payment problem')

# ================================================================ B12 Complaint type
mobile('citizen/complaint-type.html', 'B12', 'What is the problem?', f'''
<div><h2 class="page-title">What is the problem?</h2><p class="page-sub">Tap the one that fits best. You can add details on the next screen.</p></div>
<div class="tiles">
  {tile('complaint-details.html', 'banknote', 'Money not received', 'danger')}
  {tile('complaint-details.html', 'coins', 'Received less', 'warning')}
  {tile('complaint-details.html', 'clock', 'Payment delayed', '')}
  {tile('complaint-details.html', 'x-circle', 'Payment failed', '')}
  {tile('report-protected.html', 'alert', 'Money demanded (bribe)', 'danger', 'Identity protected')}
  {tile('report-protected.html', 'shield', 'Threat or harassment', 'danger', 'Identity protected')}
  {tile('complaint-details.html', 'user-x', 'Name removed / rejected', 'warning')}
  {tile('complaint-details.html', 'edit', 'Wrong details', '')}
  {tile('complaint-details.html', 'wrench', 'Project not done', '')}
  {tile('complaint-details.html', 'users', 'Staff / service', '')}
  {tile('complaint-details.html', 'cloud-rain', 'Emergency aid', 'accent')}
  {tile('complaint-details.html', 'help', 'Something else', '')}
</div>
<a class="btn btn-ghost btn-block" href="#act-three-questions">{ic('help')} Not sure? Answer 3 questions</a>
''', back='home.html', title='New complaint')

# ================================================================ B13 Complaint details
mobile('citizen/complaint-details.html', 'B13', 'Complaint details', f'''
{stepper(1, 3, 'What happened')}
<div class="card card-info"><div class="card-body row"><span class="li-ic tone-accent" style="width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:var(--c-info-50);color:var(--c-info)">{ic('link')}</span><div><div class="small muted">Linked payment (filled in for you)</div><b>Household Aid · November · S-2026-0441</b></div></div></div>
{form('complaint-evidence.html', f"""
<section class="card"><div class="card-body">
<div class="field"><span class="label">Type of problem</span>{chips('ctype', ['Received less', 'Not received', 'Delayed'], 0)}</div>
{fsec('The money', 'banknote', inp('Expected amount', 'exp', value='500.00', readonly=True) + inp('Received amount', 'rec', value='300.00') + inp('Date of payment', 'pdate', value='2026-11-17', type='date') + inp('About what time?', 'ptime', type='time', value='10:30'))}
{fsec('Where it happened', 'map-pin', sel('Where did it happen?', 'where', ['Bank', 'Cash-out agent', 'Office', 'Other'], selected='Cash-out agent') + sel('How did you collect the money?', 'chan', ['Cash-out at an agent', 'Bank counter', 'Cash machine', 'Bank transfer to another account'])
   + inp('Agent or office name or number (optional)', 'agent', ph='If you know it') + inp('Who was involved? (optional)', 'who', ph='Name or description of the person') + sel('Has this happened before?', 'before', ['First time', 'Second time', 'Several times']) + checkbox('Someone was with me and saw it', 'wit'))}
{fsec('In your words', 'message', wide(txt('Tell us what happened', 'desc', value='I went to the cash-out point on 17 Nov. The agent gave me 300.00 and said 200.00 was a fee.', rows=4, hint='Say it in your own words. Short is fine.')) + wide('<a class="btn btn-secondary btn-block" href="#act-speak">' + ic('mic') + ' Speak instead of typing</a>'))}
</div></section>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">Next {ic('arrow-right')}</button><a class="btn btn-ghost btn-block" href="home.html">Cancel</a></div>
""", 'stack-lg')}
''', back='complaint-type.html', title='Your complaint', sub='Step 1 of 3')

# ================================================================ B14 Evidence
mobile('citizen/complaint-evidence.html', 'B14', 'Add evidence', f'''
{stepper(2, 3, 'Proof helps us act faster')}
<div><h2 class="page-title">Add proof (optional)</h2><p class="page-sub">A photo of your receipt or a voice note can help. You can also skip this.</p></div>
<div class="grid-2" style="gap:var(--s3)">
  <a class="upload" href="#act-photo">{ic('camera')}<b>Add photo</b></a>
  <a class="upload" href="#act-upload">{ic('upload')}<b>Upload document</b></a>
</div>
<a class="upload" href="#act-voice">{ic('mic')}<b>Record a voice note</b><span class="hint">Up to 2 minutes</span></a>
{section_title('Added')}
<div class="card"><div class="card-body row"><div style="width:64px">{ph('', 'image', '1/1')}</div><div class="spacer"><div class="li-title">receipt.jpg</div><div class="li-meta">Photo · 1.2 MB · added now</div></div><a class="icon-btn" style="color:var(--c-muted)" href="#act-remove" aria-label="Remove">{ic('trash')}</a></div></div>
<div class="note-box">{ic('info')}<span><b>Tip:</b> Photos of bank messages, receipts or the cash-out slip are the most useful.</span></div>
<div class="cta-bar"><a class="btn btn-primary btn-lg btn-block" href="complaint-review.html">Next {ic('arrow-right')}</a><a class="btn btn-ghost btn-block" href="complaint-review.html">Skip this step</a></div>
''', back='complaint-details.html', title='Your complaint', sub='Step 2 of 3')

# ================================================================ B15 Review
mobile('citizen/complaint-review.html', 'B15', 'Review complaint', f'''
{stepper(3, 3, 'Check and send')}
<div><h2 class="page-title">Check your complaint</h2></div>
{card('Summary', kv([('Problem', 'Received less'), ('Payment', 'Household Aid · Nov · S-2026-0441'), ('Expected', '500.00'), ('Received', '300.00'), ('Where', 'Cash-out agent'), ('Proof', 'receipt.jpg')]), actions=f'<a class="btn btn-ghost btn-sm" href="complaint-details.html">{ic("edit")} Edit</a>')}
<div class="alert warning">{ic('clock')}<div><b>Priority: High.</b> You will get an answer within 1 working day.</div></div>
{form('complaint-submitted.html', f"""
<div class="field"><span class="label">How should we contact you?</span>{chips('contact', ['App', 'SMS', 'Call'], 0)}</div>
<div class="card"><div class="card-body">{setting_row('Protect my identity', 'Hide my name from the people I am complaining about', switch('Protect my identity', False))}</div></div>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">{ic('send')} Submit complaint</button><a class="btn btn-ghost btn-block" href="complaint-details.html">Edit</a></div>
""")}
''', back='complaint-evidence.html', title='Your complaint', sub='Step 3 of 3')

# ================================================================ B16 Submitted
mobile('citizen/complaint-submitted.html', 'B16', 'Complaint submitted', f'''
<span id="protected"></span>
<div class="center-block" style="padding-top:var(--s5)">
  <div class="big-check">{ic('check')}</div>
  <p class="page-sub only-normal">Your complaint has been received</p>
  <p class="page-sub only-protected">Sent to the Integrity Unit — P1 Critical</p>
  <div class="case-id">Case C-1042</div>
</div>
{card('', kv_list([('Owner', 'Case officer, Branch A'), ('Answer by', '<b>20 Nov, 17:00</b>'), ('Priority', prio(2) )]))}
{card('What happens next', timeline([('done', 'We got your complaint', 'Now', None), ('current', 'An officer is assigned', 'Within 1 working day', None, 'user'), ('todo', 'They look into it and tell you', 'You get a message for each step', None, 'message'), ('todo', 'If not solved in time, your case moves up automatically', 'To the next level, all the way to the top', None, 'arrow-up')], 'timeline-compact'))}
<div class="stack">
  <a class="btn btn-primary btn-lg btn-block" href="case-detail.html">{ic('search')} Track my case</a>
  <a class="btn btn-secondary btn-block" href="#act-save-image">{ic('image')} Save as image</a>
  <a class="btn btn-ghost btn-block" href="home.html">Home</a>
</div>
''', title='Submitted')
# ================================================================ B17 My complaints
open_case = f'''<a class="card card-link" href="case-detail.html"><div class="card-body">
  <div class="row-between"><b>C-1042</b>{badge('esc', level=3)}</div>
  <p class="mt-2">Received less (300.00 of 500.00)</p>
  <div class="row mt-2">{lvl(3)}{prio(1)}</div>
  <div class="mt-3">{timer(78, 'Due 21 Nov 17:00', 'At risk')}</div></div></a>'''
closed_case = f'''<a class="card card-link" href="case-detail.html"><div class="card-body">
  <div class="row-between"><b>C-1035</b>{badge('closed')}</div>
  <p class="mt-2">Elderly Allowance October delayed</p>
  <p class="small muted mt-2">Solved in 2 days · you rated <span class="stars-static">★★★★★</span></p></div></a>'''
mobile('citizen/complaints.html', 'B17', 'My complaints', f'''
<span class="target-alert alert success" id="rated" role="status">{ic('check-circle')}<div>Thanks for your rating.</div></span>
{tabs('ct', [('Open', 1, open_case), ('Waiting for me', 0, empty('check-circle', 'Nothing is waiting for you. We will tell you if we need more information.')), ('Closed', 1, closed_case)], pill=True)}
<a class="btn btn-primary btn-block" href="complaint-type.html">{ic('plus')} New complaint</a>
''', nav=NAV, active='complaints.html', title='Complaints', right=bell('inbox.html', 3))

# ================================================================ B18 Case detail
mobile('citizen/case-detail.html', 'B18', 'Case detail', f'''
<div id="esc" class="alert warning target-alert">{ic('arrow-up')}<div><b>Escalation requested.</b> Your case is moving up one level.</div></div>
<div id="rejected" class="alert warning target-alert">{ic('arrow-up')}<div><b>Sent to the next level.</b> The Regional director (Level 4) now owns your case.</div></div>
<section class="card card-warning"><div class="card-body">
  <div class="row-between"><span class="case-id" style="font-size:var(--fs-xl)">C-1042</span>{badge('esc', level=3)}</div>
  <p class="mt-2"><span class="small muted">Now with</span><br><b>District officer (Level 3) — Kumar Raj</b></p>
  <p class="small mt-2" style="color:var(--c-warning-700)">{ic('arrow-up','ic-sm')} Escalated — your case is serious (money demanded), so it moved up automatically.</p>
  <div class="mt-3">{timer(78, 'Due 21 Nov, 17:00', 'At risk')}</div>
  {ladder([('L1', 'done'), ('L2', 'skip'), ('L3', 'current'), ('L4', ''), ('L5', ''), ('L6', '')])}
  <p class="xs muted">L2 was skipped for serious cases. Higher levels are told about your case.</p>
</div></section>
{card('What happened so far', timeline([
 ('done', 'Filed by you in the app', '17 Nov, 10:05', 'Received less: 300.00 of 500.00. Sent to Aisyah Rahman, Branch A. Due 20 Nov, 17:00.'),
 ('done', 'Acknowledged by Aisyah Rahman', '17 Nov, 15:30', 'The trail shows 500.00 was credited by the bank on 17 Nov.'),
 ('done', 'Reminder (50% of time used)', '18 Nov, 17:00', 'A field visit was requested (task T-221, Zul Ismail).'),
 ('warn', 'At-risk alert (75% of time used)', '19 Nov, 10:00', 'Sent to Aisyah Rahman and Lee Mei Ling.'),
 ('problem', 'Field visit done', '19 Nov, 14:20', 'You said the cash-out agent kept 200.00. Category changed to “Money demanded”, priority P1.', 'alert'),
 ('problem', 'Escalated automatically (critical rule E7)', '19 Nov, 14:21', 'To District officer Kumar Raj and the Integrity Unit. Levels 5 and 6 were told. New deadline: 21 Nov, 17:00.', 'arrow-up'),
 ('current', 'District officer gave an order', '20 Nov, 09:10', 'Kumar Raj told Branch A to stop the agent and prepare to return your 200.00 (due 20 Nov, 17:00).', 'clock'),
 ('todo', 'Solution for you to review', 'Next', None, 'check-circle'),
]), icon='clock')}
{card('Messages', f'<div class="chat"><div class="bubble in"><b>Kumar Raj · District officer</b><br>Hello Siti, I am sorry this happened. I have asked the branch to stop the agent and to return your 200.00. I will update you by 17:00 today.<small>20 Nov, 09:15</small></div></div>', icon='message')}
{card('Documents', f'<span class="file-chip">{ic("image")} receipt.jpg · added 17 Nov</span>', icon='paperclip')}
<div class="stack">
  <a class="btn btn-primary btn-block" href="complaint-evidence.html">{ic('plus')} Add information</a>
  <a class="btn btn-secondary btn-block" href="#modal-msg">{ic('message')} Message officer</a>
  <span class="btn btn-secondary btn-block is-disabled" aria-disabled="true">{ic('arrow-up')} Escalate now</span>
  <p class="hint center" style="margin-top:-6px">Available after the deadline has passed.</p>
  <a class="btn btn-ghost btn-block" style="color:var(--c-danger)" href="#modal-withdraw">{ic('x')} Withdraw complaint</a>
</div>
<a class="note-box" href="review-solution.html">{ic('play')}<span><b>Demo:</b> see what happens when a solution is proposed →</span></a>
''', back='complaints.html', title='Case C-1042', sub='Received less · Household Aid',
 modals=modal('modal-msg', 'Message the officer', form('case-detail.html', txt('Your message', 'msg', ph='Write here…', rows=4) + f'<div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">{ic("send")} Send</button></div>'))
 + modal('modal-withdraw', 'Withdraw this complaint?', '', f'<a href="#" class="btn btn-ghost">Keep it open</a><a href="complaints.html" class="btn btn-danger">Yes, withdraw</a>', 'Withdrawing closes your case. An investigation into the agent may continue separately.'))

# ================================================================ B19 Review solution
mobile('citizen/review-solution.html', 'B19', 'Review solution', f'''
<div><h2 class="page-title">Please review the solution</h2><p class="page-sub">Only you can close this case. If you are not happy, it goes up a level.</p></div>
{card('Proposed by Kumar Raj, District officer', f'<p><b>200.00 re-credited to your bank <span class="mask">****4521</span> on 20 Nov</b> (ref RC-55120).</p><p class="mt-2 small">The cash-out agent has been suspended.</p>', tone='success', icon='check-circle')}
{card('Proof', kv([('Payment reference', '<b>RC-55120</b>'), ('Amount', '200.00'), ('Date', '20 Nov 2026'), ('To account', '<span class="mask">****4521</span>')]) + f'<span class="file-chip mt-3">{ic("file")} Re-credit slip RC-55120.pdf</span>')}
<div class="note-box warn">{ic('clock')}<span>Please answer within 7 days. We will remind you on day 3 and day 6.</span></div>
<div class="cta-bar"><a class="btn btn-success btn-lg btn-block" href="rate.html">{ic('check')} Accept &amp; close</a><a class="btn btn-outline-danger btn-block" href="#modal-reject">Reject solution</a></div>
''', back='case-detail.html', title='Review solution', sub='Case C-1042',
 modals=modal('modal-reject', 'Why are you not happy?', form('case-detail.html#rejected', txt('Tell us why', 'why', ph='For example: I only got part of the money', rows=3) + f'<div class="alert info mt-3">{ic("arrow-up")}<div>Your case will go to the <b>Regional director (Level 4)</b>. It will never go back to the same officer.</div></div><div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-danger" type="submit">Send to Regional director</button></div>')))

# ================================================================ B20 Appeal
mobile('citizen/appeal.html', 'B20', 'Appeal', f'''
<div><h2 class="page-title">Appeal a decision</h2><p class="page-sub">Use this if you disagree with how your case was closed or your application was decided.</p></div>
{form('complaints.html', f"""
<section class="card"><div class="card-body">
{fsec('What you are appealing', 'scale', sel('Appeal about', 'ab', ['A closed complaint (C-1035)', 'A rejected application', 'The amount I was paid', 'A removal from a list'], req=True) + inp('Case or application number', 'ref', value='C-1035', req=True) + inp('Date of the decision', 'dd', type='date', value='2026-10-22')
   + sel('What went wrong?', 'ww', ['The facts were wrong', 'A rule was applied wrongly', 'I was not heard', 'New evidence', 'Other'], req=True))}
{fsec('Your appeal', 'edit', wide(txt('Reason for your appeal — why do you disagree?', 'areason', ph='Explain in your own words', rows=5, req=True)) + wide(txt('What outcome do you want?', 'want', rows=2, ph='For example: I want my payment re-checked'))
   + sel('How should we contact you?', 'cm', ['App and SMS', 'SMS only', 'Phone call']) + checkbox('I would like to speak to the reviewer', 'spk'))}
{fsec('New evidence', 'paperclip', wide(docgrid([docrow('Add new evidence', 'Photo or document (optional)'), docrow('Another document', 'Optional')])) + wide(checkbox('I confirm what I have written is true', 'decl', True)))}
</div></section>
<div class="note-box">{ic('scale')}<span><b>One appeal within 30 days, reviewed independently.</b> A person who did not work on your case will decide within 10 days.</span></div>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">Submit appeal</button></div>
""", 'stack-lg')}
''', back='complaints.html', title='Appeal')

# ================================================================ B21 Rate
mobile('citizen/rate.html', 'B21', 'Rate our service', f'''
<div class="center-block"><div class="big-check">{ic('check')}</div><h2 class="page-title">Your case is closed</h2><p class="page-sub">Case C-1042 · solved. How did we do?</p></div>
{form('complaints.html#rated', f"""
<div class="stars" role="radiogroup" aria-label="Rating">
  <input type="radio" name="stars" id="s5" checked><label for="s5" title="5 stars">★</label>
  <input type="radio" name="stars" id="s4"><label for="s4" title="4 stars">★</label>
  <input type="radio" name="stars" id="s3"><label for="s3" title="3 stars">★</label>
  <input type="radio" name="stars" id="s2"><label for="s2" title="2 stars">★</label>
  <input type="radio" name="stars" id="s1"><label for="s1" title="1 star">★</label>
</div>
<div class="field mt-5"><span class="label">What went well?</span>{chips('tags', ['Fast', 'Polite', 'Money paid', 'Clear updates'], 0)}</div>
{txt('Comment (optional)', 'comment', ph='Tell us more', rows=3)}
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">Submit</button><a class="btn btn-ghost btn-block" href="complaints.html">Skip</a></div>
""")}
''', title='Rate', sub='Case C-1042')

# ================================================================ B22 Inbox
def inbox_items(which):
    items = {
     'pay': list_item('banknote', '500.00 credited — please confirm', 'Household Aid · 17 Nov, 09:40', href='confirm-payment.html', tone='success', unread=True, end='<span>17 Nov</span>'),
     'case': list_item('arrow-up', 'Case C-1042 escalated to District officer', 'Money demanded rule applied · 19 Nov', href='case-detail.html', tone='warning', unread=True, end='<span>19 Nov</span>'),
     'visit': list_item('calendar', 'Field visit 24 Nov for Disability Allowance application', 'Fatimah Hassan · 10:00', href='appointments.html', tone='accent', end='<span>18 Nov</span>'),
     'fail': list_item('alert', 'Elderly Allowance payment failed — action needed', 'Name on bank account does not match', href='payment-problem.html', tone='danger', unread=True, end='<span>17 Nov</span>'),
     'news': list_item('megaphone', 'Payment day is the 20th of every month', 'Announcement · Nobody may ask you for money', tone='', end='<span>10 Nov</span>'),
    }
    return '<div class="list">%s</div>' % ''.join(items[k] for k in which)
mobile('citizen/inbox.html', 'B22', 'Inbox', f'''
{tabs('inb', [('All', 3, inbox_items(['pay', 'case', 'visit', 'fail', 'news'])), ('Payments', 2, inbox_items(['pay', 'fail'])), ('Cases', 1, inbox_items(['case'])), ('News', None, inbox_items(['news']))])}
<a class="btn btn-ghost btn-block" href="#act-mark-read">{ic('check')} Mark all as read</a>
''', nav=NAV, active='inbox.html', title='Inbox')

# ================================================================ B23 Me menu
mobile('citizen/menu.html', 'B23', 'Me', f'''
<section class="hero"><div class="greeting">{avatar('SA', 1, 'avatar-lg')}<div><h2>Siti Aminah</h2><p>ID <span class="mask">******-**-5521</span></p></div></div></section>
<div class="list">
  {list_item('user', 'My profile', 'Phone, address, language', href='profile.html', tone='accent')}
  {list_item('users', 'My household', '4 people', href='household.html', tone='accent')}
  {list_item('bank', 'Bank details', 'Verified · ****4521', href='bank.html', tone='success')}
  {list_item('file', 'Documents', 'Letters and statements', href='documents.html', tone='')}
  {list_item('plus', 'Apply for a scheme', '', href='apply.html', tone='')}
  {list_item('clipboard', 'My applications', '1 in review', href='application-status.html', tone='warning')}
  {list_item('calendar', 'Appointments', 'Next: 24 Nov', href='appointments.html', tone='')}
  {list_item('user-check', 'Representatives', 'Acting for Fatimah Hassan', href='representatives.html', tone='accent')}
  {list_item('shield-check', 'Community list check', 'Help keep the list honest', href='community-list.html', tone='')}
  {list_item('map-pin', 'Projects near me', '3 projects', href='projects.html', tone='')}
</div>
<a class="list-item card" href="report-protected.html" style="border-color:#EBBDBD;background:var(--c-danger-50)"><span class="li-ic tone-danger">{ic('lock')}</span><div class="li-main"><div class="li-title">Report bribe or threat</div><div class="li-meta">Your name is protected</div></div>{ic('chevron-right','chev')}</a>
<div class="list">
  {list_item('sliders', 'Settings', '', href='settings.html')}
  {list_item('help', 'Help &amp; assistant', '', href='help.html')}
  {list_item('lock', 'Privacy &amp; my data', '', href='privacy.html')}
  {list_item('repeat', 'Switch to “Acting for Fatimah Hassan”', 'Optional', href='acting-for.html')}
  {list_item('logout', 'Log out', '', href='../public/signed-out.html', tone='danger')}
</div>
''', nav=NAV, active='menu.html', title='Me')

# ================================================================ B5 Home
mobile('citizen/home.html', 'B5', 'Beneficiary home', f'''
<div id="acting" class="alert info target-alert">{ic('user-check')}<div><b>Acting for Fatimah Hassan.</b> Everything you do now is recorded as “by representative”. <a href="home.html#">Switch back</a></div></div>
<div class="greeting">{avatar('SA', 1, 'avatar-lg')}<div><p class="muted small">Thursday 20 November</p><h2>Hello, Siti Aminah</h2><p class="small muted">{ic('map-pin','ic-sm')} Branch A · District East</p></div></div>

<section class="hero success" aria-label="Next payment">
  <span class="eyebrow">{ic('calendar','ic-sm')} Next payment</span>
  <div class="hero-amount">500.00</div>
  <p>Household Aid · due <b>20 Dec 2026</b></p>
  <div class="row mt-3"><a class="btn btn-sm btn-light" href="benefit-detail.html">{ic('eye')} See details</a><a class="btn btn-sm btn-ghost-light" href="#listen">{ic('volume')} Listen</a></div>
</section>

<section class="card card-danger" aria-label="November payment">
  <div class="card-body">
    <div class="row-between"><span class="eyebrow" style="color:var(--c-danger)">{ic('alert','ic-sm')} November payment</span>{badge('less')}</div>
    <p class="mt-2"><b>You reported 300.00 of 500.00</b></p>
    <p class="small muted">500.00 was credited to your bank on 17 Nov. We are checking where the other 200.00 went.</p>
  </div>
  <div class="card-footer"><a class="btn btn-sm btn-secondary" href="payments.html">Confirmations</a><a class="btn btn-sm btn-ghost" href="confirm-payment.html">Change my answer</a></div>
</section>

<a class="card card-warning card-link" href="case-detail.html" aria-label="Open case C-1042">
  <div class="card-body">
    <div class="row-between"><span class="eyebrow" style="color:var(--c-warning-700)">{ic('flag','ic-sm')} 1 open complaint</span><span class="small strong" style="color:var(--c-primary)">Open case {ic('chevron-right','ic-sm')}</span></div>
    <p class="mt-2"><b>Case C-1042</b> · now with District officer {lvl(3, False)}</p>
    <p class="small muted mb-3">Money taken at a cash-out point. It moved up automatically because it is serious.</p>
    {timer(78, 'Due 21 Nov, 17:00', 'At risk')}
  </div>
</a>

<a class="report-btn" href="complaint-type.html">{ic('flag')} Report a problem</a>

<div class="tiles" aria-label="Quick links">
  {tile('benefits.html','wallet','My benefits','', '3 active')}
  {tile('money-trail.html','route','Money trail','accent', 'Where is my money?')}
  {tile('payments.html','banknote','Payments','success','Jun – Nov')}
  {tile('help.html','help','Help','warning','Ask or call')}
</div>

<section class="card" id="listen">
  <div class="card-body">
    <span class="eyebrow">{ic('megaphone','ic-sm')} Announcement</span>
    <p class="mt-2"><b>Payment day is the 20th of every month.</b></p>
    <p class="small muted">Nobody may ask you for money to receive your aid. If someone does, tell us in the app — your name stays protected.</p>
  </div>
</section>
''', nav=NAV, active='home.html', brand=True, right=bell('inbox.html', 3))
