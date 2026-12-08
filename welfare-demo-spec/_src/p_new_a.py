"""Added screens, part A: public, beneficiary, agent, leader, shared (found missing in the review)."""
from kit import *

LOGIN = '<a class="app-link" href="login.html">Log in</a>'

# ================================================================ PUBLIC
mobile('public/chat.html', 'P14', 'Chat assistant', f'''
<div class="card"><div class="card-body"><div class="chat">
  <div class="bubble in"><b>WelfareTrack assistant</b><br>Hello! I can answer questions about schemes, payments and complaints. I never ask for your PIN or bank number.<small>09:14</small></div>
  <div class="bubble out">How do I know if I can get Household Aid?<small>09:14</small></div>
  <div class="bubble in">Household Aid is for families whose income is below the household limit. The quickest way to check is the eligibility questions — it takes about a minute and nothing is stored. <a href="eligibility.html"><b>Check eligibility</b></a><small>09:14</small></div>
  <div class="bubble out">When is it paid?<small>09:15</small></div>
  <div class="bubble in">Every month by the 20th, straight to your bank account. You get a message the moment it is credited.<small>09:15</small></div>
</div></div></div>
<div class="chip-group" style="gap:var(--s2)"><a class="chip" href="track.html">{ic('search', 'ic-sm')} Track a complaint</a><a class="chip" href="schemes.html">{ic('gift', 'ic-sm')} See schemes</a><a class="chip" href="report-concern.html">{ic('megaphone', 'ic-sm')} Report a concern</a></div>
<div class="input-affix"><input type="text" aria-label="Type your question" placeholder="Type your question…" style="min-height:46px;padding:0 var(--s3)"><a class="btn btn-primary" style="border-radius:0;height:46px" href="#act-send-message" aria-label="Send">{ic('send')}</a></div>
<div class="card card-info"><div class="card-body row-between"><div><b>Prefer to talk to a person?</b><div class="small muted">Free · every day 08:00–20:00</div></div><a class="btn btn-primary btn-sm" href="tel:+0000000000">{ic('phone')} Call</a></div></div>
''', nav='public', active='help.html', back='help.html', title='Chat assistant', right=LOGIN)

mobile('public/counters.html', 'P15', 'Find a counter', f'''
{form('counters.html', f'<div class="input-affix" style="border-radius:14px"><span class="affix-ic">{ic("search")}</span><input type="search" name="q" placeholder="Search by area or street" aria-label="Search counters"></div>')}
<div class="filterable">{filter_chips('cf', ['All', 'Open now', 'Community centres', 'Branch offices'])}
<div class="stack">
{''.join(f'<div class="card fi k{kk}"><div class="card-body"><div class="row-between"><div class="row">{avatar(ini, n)}<div><b>{name}</b><div class="small muted">{hours}</div></div></div>{status}</div><div class="row-between mt-3"><span class="small muted">{ic("map-pin", "ic-sm")} {dist} · {svc}</span><span class="row"><a class="btn btn-sm btn-secondary" href="tel:+0000000000">{ic("phone")} Call</a><a class="btn btn-sm btn-primary" href="area-map.html">{ic("map-pin")} Directions</a></span></div></div></div>'
  for kk, (ini, n, name, hours, status, dist, svc) in enumerate([
    ('BA', 1, 'Branch A counter', 'Mon–Fri 08:00–17:00', bd('b-ok', 'Open now', 'check'), '1.2 km', 'All services'),
    ('C3', 3, 'Community Centre 3', 'Mon–Sat 09:00–16:00', bd('b-ok', 'Open now', 'check'), '0.6 km', 'Help with the app, complaints'),
    ('BB', 2, 'Branch B counter', 'Mon–Fri 08:00–17:00', bd('b-ok', 'Open now', 'check'), '4.8 km', 'All services'),
    ('C7', 4, 'Community Centre 7', 'Tue–Sat 09:00–15:00', bd('b-grey', 'Closed', 'clock'), '5.6 km', 'Help with the app'),
    ('DE', 5, 'District East office', 'Mon–Fri 08:00–16:30', bd('b-ok', 'Open now', 'check'), '9.0 km', 'Appeals, large cases')], 2) )}
</div></div>
<div class="note-box">{ic('info')}<span>Bring your ID card. Nobody at a counter may ask you for money.</span></div>
''', nav='public', active='help.html', back='help.html', title='Find a counter', right=LOGIN)

mobile('public/staff-login.html', 'P16', 'Staff sign in', f'''
<div class="center-block" style="padding-top:var(--s4)"><span class="logo-mark" style="width:56px;height:56px;background:var(--grad-brand)"></span><h2 class="page-title">Staff sign in</h2></div>
{form('../index.html', f"""
{inp('Employee ID', 'eid', ph='e.g. WF-10231', req=True)}
{inp('Password', 'epw', type='password', ph='Your password', req=True)}
{inp('Two-step code', 'etp', ph='6 digits from your authenticator', req=True, hint='Sent to your registered phone if you use SMS')}
{checkbox('Keep me signed in on this device for 8 hours', 'keep')}
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">{ic('key')} Sign in</button><a class="btn btn-ghost btn-block" href="forgot-pin.html">Forgot password</a></div>
""")}
<div class="note-box">{ic('lock')}<span>Every sign-in is written to the audit log. Never share your password or code.</span></div>
''', back='login.html', title='Staff sign in')

mobile('public/forgot-pin.html', 'P17', 'Forgot PIN or password', f'''
{stepper(1, 2, 'Check it is you')}
{form('login.html#reset', f"""
{card('Who are you?', f'<div class="mb-4">{chips("fp-t", ["I am a beneficiary", "I am staff"], 0)}</div>' + inp('ID number or employee ID', 'fid', ph='e.g. 840515-10-5521', req=True) + inp('Last 4 digits of your registered phone', 'fph', ph='e.g. 4410', req=True, hint='We send a 6-digit code to this phone'))}
{card('Choose a new PIN or password', inp('New PIN or password', 'fn1', type='password', ph='4-digit PIN, or 10+ characters for staff', req=True) + inp('Confirm', 'fn2', type='password', ph='Enter it again', req=True) + checkbox('Sign me out of all other devices', 'fso', True))}
<div class="note-box">{ic('shield-check')}<span>For your safety we also send an SMS to your phone when a PIN is reset.</span></div>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">{ic('send')} Send code and reset</button></div>
""")}
''', back='login.html', title='Forgot PIN or password')

mobile('public/signed-out.html', 'P18', 'Signed out', f'''
<div class="center-block" style="padding-top:var(--s8)"><div class="big-check">{ic('logout')}</div><h2 class="page-title">You are signed out</h2><p class="page-sub">Your session ended safely. Nothing was kept on this device.</p></div>
<div class="stack"><a class="btn btn-primary btn-lg btn-block" href="login.html">{ic('key')} Log in again</a><a class="btn btn-secondary btn-block" href="home.html">Go to the public home</a><a class="btn btn-ghost btn-block" href="../index.html">Switch role (demo)</a></div>
''', nav='public', active='home.html', title='Signed out', right=LOGIN)

# ================================================================ BENEFICIARY
mobile('citizen/profile.html', 'B37', 'My profile', f'''
<div class="alert success target-alert" id="saved" role="status">{ic('check-circle')}<div>Your details were updated.</div></div>
<section class="hero"><div class="greeting">{avatar('SA', 1, 'avatar-lg')}<div><h2>Siti Aminah</h2><p>ID <span class="mask">******-**-5521</span> · Branch A</p></div></div></section>
{form('profile.html#saved', f"""
{card('Contact', fsec('How we reach you', 'phone', inp('Mobile phone', 'pph', type='tel', value='012-***-4410', readonly=True, hint='To change your number we send a code to the new one') + inp('Email (optional)', 'pem', type='email', ph='name@example.org')
     + sel('Preferred contact', 'pc', ['App and SMS', 'SMS only', 'Phone call', 'App only']) + sel('Language', 'pl', ['English', 'Language 2', 'Language 3', 'Language 4']) + sel('Best time to call', 'pb', ['Morning', 'Afternoon', 'Evening', 'Any time'])))}
{card('Home address', fsec('Where you live', 'home', inp('Street', 'ps', value='Street 4, No. 18') + inp('Village or area', 'pv', value='Village 12') + sel('Branch', 'pbr', ['Branch A · District East'], selected='Branch A · District East') + inp('Postcode', 'ppc', value='40100')
     + wide(checkbox('Someone else collects my post for me', 'pcol'))))}
<div class="alert info">{ic('info')}<div>Your name, ID number and date of birth are checked against official records. To correct them use <a href="privacy.html"><b>Privacy &amp; my data → Request correction</b></a>.</div></div>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">{ic('check')} Save changes</button><a class="btn btn-secondary btn-block" href="#modal-phone">{ic('smartphone')} Change my phone number</a></div>
""")}
''', back='menu.html', title='My profile',
 modals=modal('modal-phone', 'Change phone number', form('profile.html#saved', inp('New mobile number', 'np', type='tel', ph='e.g. 012-345-6789', req=True) + inp('6-digit code', 'nc', ph='Sent to the new number', req=True) + inp('Enter your PIN', 'npin', type='password', ph='• • • •', req=True)
   + f'<div class="alert warning">{ic("clock")}<div><b>3-day safety wait.</b> We send an SMS to your old number so you can stop the change if it was not you.</div></div><div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Request change</button></div>')))

mobile('citizen/change-pin.html', 'B38', 'Change PIN', f'''
{form('settings.html#saved', f"""
{card('Change your PIN', inp('Current PIN', 'cp0', type='password', ph='• • • •', req=True) + inp('New 4-digit PIN', 'cp1', type='password', ph='• • • •', req=True, hint='Not your birth year, and not 1234') + inp('Confirm new PIN', 'cp2', type='password', ph='• • • •', req=True))}
{card('', setting_row('Use fingerprint or face to open the app', 'Your PIN is still needed after a phone restart', switch('Fingerprint login', True)) + setting_row('Sign me out of other devices', 'Recommended if you think someone saw your PIN', switch('Sign out others', False)))}
<div class="alert warning">{ic('lock')}<div>Staff will <b>never</b> ask for your PIN. If someone does, report it.</div></div>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">{ic('check')} Save new PIN</button><a class="btn btn-ghost btn-block" href="../public/forgot-pin.html">I forgot my PIN</a></div>
""")}
''', back='settings.html', title='Change PIN')

mobile('citizen/acting-for.html', 'B39', 'Acting for Fatimah Hassan', f'''
<div class="alert info" role="status" style="background:linear-gradient(135deg,#0B6573,#2A9DAD);color:#fff;border:0">{ic('user-check')}<div><b>You are acting for Fatimah Hassan.</b><br><span style="opacity:.9">Valid to 31 Dec 2027 · every action is saved as “by representative”.</span></div></div>
<section class="hero teal"><span class="eyebrow">{ic('wallet', 'ic-sm')} Elderly Allowance · next payment</span><div class="hero-amount">300.00</div><p>Due 20 Dec · paid to bank <span class="mask">****0912</span></p></section>
{card('Fatimah’s benefits', '<div class="list" style="box-shadow:none;border:0">' + list_item('wallet', 'Elderly Allowance', '300.00 / month · Active', href='benefit-detail.html', tone='success', end=badge('active')) + list_item('clipboard', 'Disability Allowance', 'Application · field visit 24 Nov', href='application-status.html', tone='warning', end=bd('b-warn', 'In review', 'clock')) + '</div>', flush=True)}
<div class="tiles">{tile('confirm-payment.html', 'check-circle', 'Confirm a payment for her', 'success')}{tile('complaint-type.html', 'flag', 'Report a problem for her', 'danger')}{tile('documents.html', 'file', 'Her documents')}{tile('appointments.html', 'calendar', 'Her appointments')}</div>
<div class="note-box">{ic('eye')}<span>Fatimah can see everything you do for her in <b>Privacy &amp; my data</b>.</span></div>
<div class="cta-bar"><a class="btn btn-primary btn-lg btn-block" href="home.html">{ic('repeat')} Back to my own account</a><a class="btn btn-ghost btn-block" href="representatives.html">Manage representatives</a></div>
''', back='menu.html', title='Acting for Fatimah')

# ================================================================ AGENT
def am(path, sid, name, body, active=None, nav=True, **kw):
    mobile(path, sid, name, body, nav='agent' if nav else None, active=active, **kw)

VISITS = [('09:20', 'Siti Aminah', 'Assisted complaint · C-1055', 'closed', 'Filed'), ('10:05', 'R*** M***', 'Asked about payment date', 'grey', 'Info given'), ('10:40', 'T*** K***', 'Balance check', 'grey', 'Info given'),
          ('11:15', 'N*** H***', 'Payment follow-up · full amount', 'ok', 'Confirmed full'), ('13:30', 'A*** B***', 'Payment follow-up · received less', 'warn', 'Case needed'), ('14:10', 'L*** C***', 'Document help · bank letter', 'grey', 'Info given'),
          ('15:00', 'S*** D***', 'Assisted complaint · C-1056', 'closed', 'Filed'), ('15:40', 'M*** Y***', 'Payment follow-up · not received', 'bad', 'Case needed'), ('16:20', 'K*** P***', 'Eligibility help', 'grey', 'Info given')]
def vbadge(k, t):
    return {'closed': badge('closed', t), 'grey': bd('b-grey', t), 'ok': bd('b-ok', t, 'check'), 'warn': bd('b-warn', t, 'alert'), 'bad': bd('b-bad', t, 'x')}[k]
am('agent/visit-log.html', 'A8', 'Visit log', f'''
<div class="grid-3" style="gap:var(--s2)">{kpi('9', 'Visitors today', icon='users')}{kpi('3', 'Cases filed', icon='flag', tone='success')}{kpi('2', 'Need a case', icon='alert', tone='warning')}</div>
{section_title('Thursday 20 November')}
<div class="list">{''.join(list_item('user', n, f'{t} · {m}', tone='accent', end=vbadge(k, b)) for t, n, m, k, b in VISITS)}</div>
<a class="btn btn-secondary btn-block" href="#act-export">{ic('download')} Export my visit log</a>
''', 'home.html', back='home.html', title='Visit log', nav=False)

MODS = [('Consent and privacy', '4 modules · 2 left', 50, 'warn'), ('Filing an assisted complaint', '3 modules · done', 100, 'ok'), ('Spotting money demands and threats', '3 modules · 1 left', 66, 'warn'), ('Using the app without internet', '2 modules · done', 100, 'ok'), ('Helping people with disabilities', '3 modules · not started', 0, 'grey')]
am('agent/training.html', 'A9', 'Training', f'''
{alert('success', '<b>Module complete.</b> Your progress was saved.', id='module-done')}
<section class="hero teal"><span class="eyebrow">{ic('graduation', 'ic-sm')} Your progress</span><div class="hero-amount">3 of 5 courses done</div><p>Finish all five to keep your agent badge for 12 months.</p></section>
<div class="stack">{''.join(f'<a class="card card-link" href="training-module.html"><div class="card-body"><div class="row-between"><b>{n}</b>{bd("b-ok", "Done", "check") if p == 100 else bd("b-grey", "Not started") if p == 0 else bd("b-warn", "In progress", "clock")}</div><div class="small muted mt-1">{s}</div><div class="timer is-{"ok" if p == 100 else "warn"} mt-3"><span style="width:{p}%"></span></div></div></a>' for n, s, p, k in MODS)}</div>
<div class="card card-info"><div class="card-body row">{ic('shield-check')}<div class="spacer"><b>Your certificate</b><div class="small muted">Valid to 14 Dec 2026 · renew in the next 3 weeks</div></div><a class="btn btn-sm btn-secondary" href="#act-download">{ic('download')}</a></div></div>
''', 'home.html', back='home.html', title='Training', nav=False)

am('agent/training-module.html', 'A10', 'Training module', f'''
{stepper(2, 4, 'Consent and privacy')}
{card('Why consent matters', '<p class="small">You may only open a person’s record after they agree. Ask in their language, let them enter the code on their <b>own</b> phone, and never keep their PIN or OTP.</p>', icon='shield-check')}
{card('Check what you learned', '<div class="field"><span class="label">Who enters the one-time code?</span><div class="stack" style="gap:0">' + radio('The person, on their own phone', 'q1', 'q1a', True) + radio('You, to save time', 'q1', 'q1b') + radio('Nobody — consent is not needed', 'q1', 'q1c') + '</div></div>', icon='help')}
<div class="cta-bar"><a class="btn btn-primary btn-lg btn-block" href="training.html#module-done">{ic('check')} Mark module complete</a><a class="btn btn-ghost btn-block" href="training.html">Back to courses</a></div>
''', 'home.html', back='training.html', title='Consent and privacy', nav=False)

# ================================================================ OFFICER knowledge article
desktop('officer/article.html', 'officer', 'O14', 'Knowledge article', f'''
<div class="grid-main"><div class="card"><div class="card-body">
<div class="row-wrap mb-3">{bd('b-progress', 'Payments')}<span class="small muted">Updated 12 Nov 2026 · by Finance &amp; Payments</span></div>
<p class="mb-4">A bank returns a payment as <b>account closed</b> (code AC01) when the account no longer exists. The person has not been paid, and the case clock keeps running. Follow these steps in order.</p>
<ol class="stack-lg" style="counter-reset:s">
{''.join(f'<li class="row" style="align-items:flex-start;gap:var(--s4)"><span class="avatar" style="flex:none">{i}</span><div><b>{t}</b><div class="small muted">{d}</div></div></li>' for i, (t, d) in enumerate([('Confirm the bank result', 'Open the case, tab Payments, and check the bank code and date.'), ('Ask the person for new bank details', 'Use “Request information”. The clock pauses for up to 7 days.'), ('Correct the record', 'Go to Payment exceptions → Fix record. A bank letter or statement is needed.'), ('Request a re-credit', 'Send the request to Finance with the payment reference. It has its own timer.'), ('Propose the solution with proof', 'Add the new payment reference to the action report.')], 1))}
</ol></div></div>
<div class="stack-lg">{card('Was this helpful?', f'<div class="chip-group">{chips("kb", ["Yes", "Partly", "No"], 0)}</div><a class="btn btn-secondary btn-block mt-3" href="#act-save">Send feedback</a>')}
{card('Related articles', '<div class="list" style="box-shadow:none;border:0">' + list_item('file', 'When a case becomes critical (rule E7)', 'Escalation', href='article.html') + list_item('file', 'Proof you need before proposing a solution', 'Case handling', href='article.html') + '</div>', flush=True)}
{card('Use in a case', f'<a class="btn btn-primary btn-block" href="exceptions.html">{ic("alert")} Open payment exceptions</a><a class="btn btn-secondary btn-block mt-2" href="knowledge.html">{ic("arrow-left")} Back to the knowledge base</a>')}</div></div>
''', title='How to handle “account closed” bank failures', crumbs=[('Home', 'home.html'), ('Knowledge base', 'knowledge.html'), ('Article', None)], active='knowledge.html')

# ================================================================ SHARED: digest for staff, change password, help, search
desktop('shared/digest.html', 'shared', 'SH5', 'Daily digest', f'''
<div class="kpi-row">{kpi('7', 'Due today', tone='warning', icon='clock')}{kpi('6', 'At risk', tone='danger', icon='alert')}{kpi('3', 'Escalated in', tone='warning', icon='chevrons-up')}{kpi('4', 'Approvals waiting', icon='check-circle')}</div>
{side_by_side(card('Cases', '<p class="small">38 open. 7 due today, 2 overdue. Priya Nair carries 15 cases and 2 breaches.</p>', icon='flag'), card('Money', '<p class="small">Funds for S-2026-0441 are held 9 days at Branch A (limit 3). Education Aid S-2026-0443 arrives at day 2 of 3.</p>', icon='banknote'), card('Red flags', '<p class="small">F-301 money held too long and F-302 low confirmation are open on Branch A.</p>', icon='zap'))}
<div class="row"><a class="btn btn-secondary" href="notifications.html">{ic('bell')} All notifications</a><a class="btn btn-ghost" href="settings.html">{ic('sliders')} Change digest time</a></div>
''', title='Daily digest · 19 Nov', crumbs=[('Account', None), ('Daily digest', None)], active='notifications.html')

desktop('shared/change-password.html', 'shared', 'SH6', 'Change password', f'''
{fform('settings.html#saved',
  fsec('New password', 'key', inp('Current password', 'op', type='password', req=True) + inp('New password', 'np1', type='password', req=True, hint='At least 12 characters. Use words and numbers you can remember.') + inp('Confirm new password', 'np2', type='password', req=True)
       + wide('<div class="field"><span class="label">Strength</span><div class="timer is-ok"><span style="width:70%"></span></div><span class="hint">Good — add one more word to make it strong</span></div>'))
  + fsec('Safety', 'shield-check', checkbox('Sign me out of all other devices', 'so', True) + checkbox('Send me an email when my password changes', 'em', True) + wide(f'<div class="callout">{ic("info")}<div>You cannot reuse your last 5 passwords. Your two-step login stays on.</div></div>')),
  f'<button class="btn btn-primary" type="submit">{ic("check")} Change password</button><a class="btn btn-ghost" href="settings.html">Cancel</a>')}
''', title='Change password', crumbs=[('Account', None), ('Settings', 'settings.html'), ('Change password', None)], active='settings.html')

desktop('shared/help.html', 'shared', 'SH7', 'Help & support', f'''
<div class="grid-main"><div class="stack-lg">
{card('Guides', '<div class="list" style="box-shadow:none;border:0">' + ''.join(list_item(i, t, m, href='../officer/article.html') for i, t, m in [('flag', 'Working a complaint from start to finish', '6 min read'), ('chevrons-up', 'How escalation works', '4 min read'), ('banknote', 'Reading the money trail', '5 min read'), ('lock', 'Protected identities — what you can see', '3 min read'), ('download', 'Exporting data safely', '3 min read')]) + '</div>', flush=True)}
{card('Raise a ticket', form('help.html#sent', f'<div class="form-grid">{sel("Topic", "tp", ["I cannot sign in", "A screen shows wrong data", "A button does not work", "I need access to something", "Other"])}{sel("How urgent?", "ur", ["Normal", "Blocks my work", "Affects many people"])}</div>{txt("What happened?", "wh", rows=3, req=True)}{docrow("Screenshot", "Optional")}<div class="mt-4"><button class="btn btn-primary" type="submit">{ic("send")} Send ticket</button></div>'))}</div>
<div class="stack-lg">{alert('success', '<b>Ticket sent.</b> Reference HD-20418. The service desk answers within 1 working day.', id='sent')}
{card('Service desk', kv_list([('Phone', '0000 000 000'), ('Hours', 'Mon–Fri 07:30–18:00'), ('Urgent (outside hours)', 'On-call line'), ('Average reply', '3 hours')]) + f'<a class="btn btn-secondary btn-block mt-3" href="tel:+0000000000">{ic("phone")} Call the service desk</a>', icon='help')}
{card('My open tickets', '<div class="list" style="box-shadow:none;border:0">' + list_item('mail', 'HD-20391 · Report export is slow', 'Opened 17 Nov · with IT', tone='warning', end=bd('b-warn', 'Open')) + list_item('check', 'HD-20355 · Access to Branch B list', 'Closed 11 Nov', tone='success', end=bd('b-ok', 'Closed')) + '</div>', flush=True)}</div></div>
''', title='Help & support', crumbs=[('Account', None), ('Help & support', None)], active='help.html')

desktop('shared/search.html', 'shared', 'SH8', 'Search results', f'''
<form class="toolbar-card" action="search.html"><div class="toolbar"><div class="input-affix"><span class="affix-ic">{ic('search')}</span><input type="search" name="q" value="C-1042" aria-label="Search"></div><button class="btn btn-primary" type="submit">{ic('search')} Search</button></div></form>
<div class="card card-flush"><div class="card-body" style="padding:var(--s4) var(--s5)">{tabs('sr', [
 ('Cases', 2, table(['Case', 'Person', 'Category', 'Priority', 'Level', 'Status', 'Owner'], [case_row('C-1042')[:6] + ['Kumar Raj'], case_row('C-1051')[:6] + ['Aisyah Rahman']], wrap=(2,))),
 ('People', 1, table(['Name', 'ID', 'Branch', 'Open cases', ''], [['<b>Siti Aminah</b>', '<span class="mask">******-**-5521</span>', 'Branch A', '1', acts([('eye', 'Open record', '../officer/beneficiary.html')])]])),
 ('Sanctions', 1, table(['Sanction', 'Scheme', 'Area', 'Amount', 'Status'], [['<a class="row-link" href="../hq/sanction-detail.html">S-2026-0441</a>', 'Household Aid · Nov 2026', 'District East', '8,400,000.00', badge('credited', 'Distributed')]], num=(3,))),
 ('Articles', 1, '<div class="list" style="box-shadow:none;border:0">' + list_item('file', 'When a case becomes critical (rule E7)', 'Escalation', href='../officer/article.html') + '</div>')])}</div></div>
''', title='Search results', crumbs=[('Account', None), ('Search', None)], active='notifications.html')
