from kit import *

# =============================================================== COMMUNITY AGENT
AN = 'agent'
def am(path, sid, name, body, active=None, nav=True, **kw):
    mobile(path, sid, name, body, nav=AN if nav else None, active=active, **kw)

am('agent/home.html', 'A1', 'Agent home', f'''
<div class="greeting">{avatar('MJ', 4, 'avatar-lg')}<div><p class="muted small">Community Centre 3 · Thursday 20 November</p><h2>Hello, Mary Joseph</h2></div></div>
<div class="grid-3" style="gap:var(--s2)">{kpi('9', 'Visitors today', compact=True, icon='users')}{kpi('3', 'Cases filed', compact=True, icon='flag', tone='success')}{kpi('5', 'Follow-ups due', compact=True, icon='phone', tone='warning')}</div>
<div class="stack"><a class="btn btn-primary btn-lg btn-block" href="find-person.html">{ic('plus')} New assisted complaint</a><a class="btn btn-secondary btn-lg btn-block" href="find-person.html">{ic('search')} Find person</a></div>
{section_title('Today’s visits')}
<div class="list">{list_item('user', 'Siti Aminah', '09:20 · assisted complaint · C-1055', tone='success', end=badge('closed', 'Filed'))}{list_item('user', 'R*** M***', '10:05 · asked about payment date', tone='accent', end=bd('b-grey', 'Info given'))}{list_item('user', 'T*** K***', '10:40 · check balance', tone='accent', end=bd('b-grey', 'Info given'))}</div>
<div id="me"></div>
{section_title('Me')}
<div class="list">{list_item('calendar', 'Visit log', '9 visits today', href='visit-log.html')}{list_item('graduation', 'Training', 'Consent and privacy · 2 modules left', href='training.html')}{list_item('sliders', 'Settings', '', href='../shared/settings.html')}{list_item('logout', 'Log out', '', href='../public/signed-out.html', tone='danger')}</div>
''', 'home.html', title='Community agent', brand=False, right=bell('follow-ups.html', 5))

am('agent/find-person.html', 'A2', 'Find person', f'''
<div><h2 class="page-title">Find the person</h2><p class="page-sub">Search by ID or phone, then check who they are.</p></div>
{form('find-person.html', f'<div class="input-affix" style="border-radius:14px"><span class="affix-ic">{ic("search")}</span><input type="search" name="q" value="840515-10-5521" aria-label="ID or phone"></div>')}
{card('', f'<div class="row">{avatar("SA", 1, "avatar-lg")}<div class="spacer"><b>Siti Aminah</b><div class="small muted"><span class="mask">******-**-5521</span> · Branch A</div></div>{bd("b-ok", "Match", "check")}</div>')}
<h3>Check identity</h3>
<div class="stack"><a class="btn btn-secondary btn-block" href="consent.html">{ic('smartphone')} Verify by OTP</a><a class="btn btn-secondary btn-block" href="consent.html">{ic('fingerprint')} Fingerprint</a><a class="btn btn-secondary btn-block" href="consent.html">{ic('id-card')} Scan ID card</a></div>
<div class="note-box">{ic('lock')}<span>You can only see this person after they agree. You never see their payments beyond what they ask you to help with.</span></div>
''', 'find-person.html', back='home.html', title='Find person')

am('agent/consent.html', 'A3', 'Consent', f'''
<div><h2 class="page-title">Consent</h2><p class="page-sub">Read this to the person, or tap Read aloud.</p></div>
<div class="card"><div class="card-body"><p>“I agree that <b>Mary Joseph</b> at Community Centre 3 may open my record and file a complaint on my behalf. I understand the case will be saved in my name and that I can see what was filed in my own app.”</p>
<a class="btn btn-secondary btn-block mt-4" href="#act-listen">{ic('volume')} Read aloud</a></div></div>
{form('complaint.html', f"""{checkbox('The person entered their OTP on their own phone', 'otp', True)}
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">{ic('check')} Capture consent</button></div>""")}
''', 'find-person.html', back='find-person.html', title='Consent', nav=False)

am('agent/complaint.html', 'A4', 'Assisted complaint', f'''
<div class="card card-info"><div class="card-body row"><span class="li-ic" style="width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:var(--c-info-50);color:var(--c-info)">{ic('link')}</span><div><div class="small muted">For</div><b>Siti Aminah · Household Aid · Nov · S-2026-0441</b></div></div></div>
{form('receipt.html', f"""
<section class="card"><div class="card-body">
{fsec('The problem', 'flag', f'<div class="field span-all"><span class="label">Problem</span>{chips("atype", ["Received less", "Not received", "Delayed", "Failed", "Money demanded"], 0)}</div>' + inp('Expected', 'e', value='500.00') + inp('Received', 'r', value='300.00') + inp('Date it happened', 'dt', type='date', value='2026-11-17')
     + sel('Where?', 'wh', ['Bank', 'Cash-out agent', 'Office', 'Other']) + inp('Agent or office name or number', 'ag') + wide(txt('What happened', 'd', value='Agent at cash-out kept 200.00 as a fee.', rows=3)))}
{fsec('The person', 'user', inp('Phone to reach them', 'ph', type='tel', value='012-***-4410') + sel('Best way to tell them the result', 'ct', ['SMS', 'Phone call', 'Visit to the centre']) + sel('Language', 'lg', ['English', 'Language 2', 'Language 3', 'Language 4']) + checkbox('Person has no phone — use my centre phone', 'np') + checkbox('Protect their identity', 'pi'))}
{fsec('Proof', 'paperclip', wide(docgrid([docrow('Photo', 'Receipt or slip', icon='camera'), docrow('Voice', 'Optional', icon='mic')])))}
</div></section>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">{ic('send')} Submit</button></div>""", 'stack-lg')}
''', 'find-person.html', back='consent.html', title='Assisted complaint', nav=False)

am('agent/receipt.html', 'A5', 'Receipt', f'''
<div class="center-block" style="padding-top:var(--s5)"><div class="big-check">{ic('check')}</div><p class="page-sub">Complaint filed for Siti Aminah</p><div class="case-id">Case C-1055</div></div>
{card('', kv_list([('Filed by', 'Mary Joseph (agent) with consent'), ('Owner', 'Case officer, Branch A'), ('Answer by', '<b>21 Nov, 17:00</b>'), ('Priority', prio(2))]))}
<div class="stack"><a class="btn btn-primary btn-block" href="#act-sms-person">{ic('send')} Send SMS to the person</a><a class="btn btn-secondary btn-block" href="#act-print">{ic('printer')} Print</a><a class="btn btn-ghost btn-block" href="home.html">Home</a></div>
''', 'home.html', title='Receipt')

am('agent/cases.html', 'A6', 'My filed cases', f'''
<div><h2 class="page-title">Cases I filed</h2><p class="page-sub">Cases filed with the person’s consent.</p></div>
<div class="list">{list_item('flag', 'C-1055 · Siti Aminah', 'Received less · filed today', tone='warning', end=badge('new'))}{list_item('flag', 'C-1048 · Chong Mei Yin', 'Not received · filed 18 Nov', tone='warning', end=badge('progress'))}{list_item('flag', 'C-1046 · Salmah Daud', 'Payment delayed · filed 17 Nov', tone='', end=badge('progress'))}</div>
<a class="btn btn-secondary btn-block" href="follow-ups.html">{ic('phone')} Follow-up call</a>
''', 'cases.html', title='My filed cases')

fu = [('S*** K***', 'Street 4', 'Credited 17 Nov · day 3'), ('R*** B***', 'Street 6', 'Credited 17 Nov · day 3'), ('A*** N***', 'Street 7', 'Credited 17 Nov · day 3'), ('M*** Y***', 'Street 4', 'Credited 17 Nov · day 3'), ('L*** C***', 'Street 9', 'Credited 17 Nov · day 3')]
am('agent/follow-ups.html', 'A7', 'Follow-ups', f'''
<div id="visited" class="alert success target-alert" role="status">{ic('check-circle')}<div>Visit marked.</div></div>
<div id="answered" class="alert success target-alert" role="status">{ic('check-circle')}<div>Answer recorded. Thank you.</div></div>
<div><h2 class="page-title">Follow-ups</h2><p class="page-sub">5 people have not confirmed their November payment.</p></div>
<div class="stack">{''.join(f'<div class="card"><div class="card-body"><div class="row-between"><div class="row">{avatar(n[:2].replace("*", "X"), (i % 5) + 1)}<div><b>{n}</b><div class="xs muted">{s} · {w}</div></div></div>{badge("await")}</div><div class="row mt-3"><a class="btn btn-sm btn-secondary" href="tel:+0000000000">{ic("phone")} Call</a><a class="btn btn-sm btn-secondary" href="follow-ups.html#visited">Mark visited</a><a class="btn btn-sm btn-primary" href="#modal-answer">Record answer</a></div></div></div>' for i, (n, s, w) in enumerate(fu))}</div>
''', 'follow-ups.html', title='Follow-ups', right=bell('follow-ups.html', 5),
 modals=modal('modal-answer', 'Record their answer', form('follow-ups.html#answered', '<div class="field"><span class="label">Did they receive the full amount?</span>' + chips('fa', ['Full', 'Less', 'None'], 0) + '</div><div class="field"><span class="label">Did anyone ask for money?</span>' + chips('fm', ['No', 'Yes'], 0) + '</div><div class="modal-actions"><a href="#" class="btn btn-ghost">Cancel</a><button class="btn btn-primary" type="submit">Save answer</button></div>')))

# =============================================================== FIELD OFFICER
FN = 'field'
def fm(path, sid, name, body, active=None, nav=True, **kw):
    mobile(path, sid, name, body, nav=FN if nav else None, active=active, **kw)

def task(tid, title, when, place, badge_html, link, case=None):
    c = f'<span class="tag">{case}</span>' if case else ''
    return (f'<div class="card"><div class="card-body"><div class="row-between"><span class="eyebrow">{tid}</span>{badge_html}</div><p class="mt-2"><b>{title}</b></p><p class="small muted">{ic("calendar","ic-sm")} {when} · {ic("map-pin","ic-sm")} {place}</p><div class="row-wrap mt-2">{c}</div>'
            f'<div class="row mt-3">{link}</div></div></div>')
t_today = task('T-226', 'House repair stage 2 inspection', 'Today, 14:00', 'Village 12', bd('b-warn', 'Due today', 'clock'), f'<a class="btn btn-sm btn-primary" href="inspection.html">Start</a><a class="btn btn-sm btn-secondary" href="task-detail.html">Details</a>', 'Project')
t_up = task('T-224', 'Fatimah Hassan · disability visit', '24 Nov, 10:00', 'Street 4, Branch A', bd('b-new', 'Upcoming', 'calendar'), f'<a class="btn btn-sm btn-primary" href="task-detail.html">Start</a><a class="btn btn-sm btn-secondary" href="#act-reschedule">Reschedule</a>', 'Application')
t_done = task('T-221', 'Siti Aminah · verification', '19 Nov, 14:00', 'Street 4, Branch A', badge('closed', 'Done'), f'<a class="btn btn-sm btn-secondary" href="task-detail.html">View</a>', 'C-1042')
map_svg = ('<div class="map" id="map"><svg viewBox="0 0 400 220" role="img" aria-label="Task map"><rect width="400" height="220" fill="none"/>'
           '<path d="M0 150 Q100 110 200 140 T400 120" fill="none" stroke="#C9D6E6" stroke-width="10"/><path d="M60 0 Q90 100 140 220" fill="none" stroke="#D5DFEC" stroke-width="7"/>'
           '<a href="task-detail.html" aria-label="T-221"><circle cx="150" cy="110" r="11" fill="#2E7D5B" stroke="#fff" stroke-width="3"/></a>'
           '<a href="task-detail.html" aria-label="T-224"><circle cx="260" cy="80" r="11" fill="#2B6CB0" stroke="#fff" stroke-width="3"/></a>'
           '<a href="inspection.html" aria-label="T-226"><circle cx="320" cy="150" r="11" fill="#D9731A" stroke="#fff" stroke-width="3"/></a></svg></div>')
fm('field/tasks.html', 'F1', 'Tasks', f'''
<div class="alert warning" role="status">{ic('wifi-off')}<div><b>Offline.</b> 2 items are waiting to sync. <a href="sync.html"><b>Open sync</b></a></div></div>
{tabs('ft', [('Today', 1, t_today), ('Upcoming', 1, t_up), ('Done', 1, t_done)], pill=True)}
<div id="map"></div>
{section_title('Map')}
{map_svg.replace(' id="map"', '')}
<div class="legend"><span><i style="background:#2E7D5B"></i>Done</span><span><i style="background:#D9731A"></i>Today</span><span><i style="background:#2B6CB0"></i>Upcoming</span></div>
''', 'tasks.html', title='Tasks', sub='Zul Ismail · Branch A', right=bell('sync.html', 2))

fm('field/task-detail.html', 'F2', 'Task detail', f'''
<section class="card"><div class="card-body"><div class="row-between"><span class="eyebrow">T-221</span>{bd('b-new', 'Verification', 'search')}</div><h2 class="mt-2">Siti Aminah</h2><p class="small muted">Street 4 · Branch A · household of 4</p></div></section>
{card('Why this visit', '<p class="small">Case <a href="../officer/case-detail.html"><b>C-1042</b></a> · received less (300.00 of 500.00). Ask how much cash was received and whether anyone asked for money.</p>', icon='info')}
{card('Checklist', '<div class="stack" style="gap:var(--s2)">' + ''.join(f'<div class="row">{ic("check-circle", "ic-sm")}<span class="small">{x}</span></div>' for x in ['Confirm the household lives here', 'Household size', 'Amount actually received', 'Did anyone ask for money?', 'Photo with GPS']) + '</div>')}
<div class="grid-2" style="gap:var(--s3)"><a class="btn btn-secondary btn-block" href="tel:+0000000000">{ic('phone')} Call</a><a class="btn btn-secondary btn-block" href="#act-navigate">{ic('map-pin')} Navigate</a></div>
<div class="cta-bar"><a class="btn btn-primary btn-lg btn-block" href="verify.html">{ic('play')} Start visit</a></div>
''', 'tasks.html', back='tasks.html', title='Task T-221', nav=False)

fm('field/verify.html', 'F3', 'Verification', f'''
<div class="stepper-labeled"><div class="st done" data-n="1">Start</div><div class="st current" data-n="2">Verify</div><div class="st" data-n="3">Photo</div><div class="st" data-n="4">Sign-off</div></div>
{form('capture.html', f"""
<section class="card"><div class="card-body">
{fsec('Identity', 'id-card', sel('ID card sighted?', 'ids', ['Yes — original seen', 'Yes — copy only', 'No'], req=True) + sel('Name matches the record?', 'nm', ['Yes', 'No — differs'], req=True) + sel('Photo on ID matches the person?', 'ph', ['Yes', 'No', 'Not possible to check']) + inp('ID number seen (last 4)', 'idl', value='5521'))}
{fsec('Address and household', 'home', checkbox('The household lives at this address', 'c1', True) + sel('Address matches the record?', 'am', ['Yes', 'No — different']) + inp('Years at address', 'yr', type='number', value='5') + inp('Household size', 'hs', type='number', value='4') + inp('Members present at the visit', 'mp', type='number', value='3')
     + sel('Children in school?', 'sc', ['Yes', 'No', 'Not applicable']) + sel('Neighbour confirmed?', 'nb', ['Yes', 'No', 'Not asked']) + inp('Neighbour name (optional)', 'nn'))}
{fsec('Living conditions and income', 'wallet', sel('Work of the main earner', 'wk', ['Employed', 'Self-employed', 'Not working', 'Retired']) + inp('Monthly income stated', 'inc', value='1,450.00') + sel('Condition of the home', 'cond', ['Poor', 'Modest', 'Good']) + sel('Matches the income stated?', 'mi', ['Yes', 'Mostly', 'No']) + checkbox('Large assets seen (vehicle, appliances)', 'as'))}
{fsec('Payment check', 'banknote', inp('Amount expected', 'ae', value='500.00', readonly=True) + inp('Amount received (cash)', 'ar', value='300.00') + sel('Did anyone ask for money?', 'ask', ['No', 'Yes'], selected='Yes') + inp('Agent name or number', 'ag', value='AG-77') + wide(txt('Notes', 'nt', value='Cash-out agent kept 200.00 as a “fee”.', rows=3)))}
{fsec('Outcome of the visit', 'check-circle', sel('Result', 'res', ['Verified', 'Not verified', 'Person could not be found', 'Needs follow-up'], req=True) + sel('Follow-up needed', 'fu', ['None', 'Integrity Unit', 'Case officer', 'Finance']) + wide(txt('Remarks for the case officer', 'rm', rows=2)))}
</div></section>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">Next {ic('arrow-right')}</button></div>""", 'stack-lg')}
''', 'tasks.html', back='task-detail.html', title='Verification', sub='T-221 · Siti Aminah', nav=False)

fm('field/capture.html', 'F4', 'Photo evidence', f'''
<div class="stepper-labeled"><div class="st done" data-n="1">Start</div><div class="st done" data-n="2">Verify</div><div class="st current" data-n="3">Photo</div><div class="st" data-n="4">Sign-off</div></div>
<div class="cam" style="position:relative;border-radius:var(--r-lg);overflow:hidden;background:linear-gradient(135deg,#1E2A3C,#34475F);aspect-ratio:4/5;display:grid;place-items:center;color:#8CA0BC">{ic('camera', 'ic-xl')}
<div style="position:absolute;left:0;right:0;bottom:0;padding:10px 12px;background:rgba(0,0,0,.6);color:#fff;font-size:11px">{ic('map-pin', 'ic-sm')} GPS 3.1412, 101.6865 · 19 Nov 14:12</div></div>
<div class="grid-2" style="gap:var(--s3)"><a class="btn btn-primary btn-lg btn-block" href="#act-capture">{ic('camera')} Capture</a><a class="btn btn-secondary btn-lg btn-block" href="#act-retake">{ic('refresh')} Retake</a></div>
{form('signoff.html', sel('Stage', 'st', ['Household verification', 'Stage 1', 'Stage 2']) + txt('Note', 'n', rows=2, ph='Add a note to the photo') + '<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">Next ' + ic('arrow-right') + '</button></div>')}
''', 'capture.html', back='verify.html', title='Photo evidence', sub='GPS and time are saved with the photo', nav=False)

fm('field/signoff.html', 'F5', 'Sign-off', f'''
<div class="stepper-labeled"><div class="st done" data-n="1">Start</div><div class="st done" data-n="2">Verify</div><div class="st done" data-n="3">Photo</div><div class="st current" data-n="4">Sign-off</div></div>
{card('Summary for the person', kv_list([('Household', 'Siti Aminah · 4 people'), ('Cash received', '300.00 of 500.00'), ('Asked for money', 'Yes — agent kept 200.00'), ('Photo', '1 · GPS ✓')]))}
<div class="note-box">{ic('info')}<span>Show this screen to the person and ask them to confirm.</span></div>
{form('sync.html', f"""<div class="stack"><button class="btn btn-primary btn-lg btn-block" type="submit">{ic('smartphone')} OTP sign-off</button><a class="btn btn-secondary btn-block" href="sync.html">{ic('edit')} Signature</a><a class="btn btn-outline-danger btn-block" href="sync.html">{ic('x-circle')} Person refused</a></div>
<p class="hint center mt-3">Saved on this phone first. It uploads when you are back online.</p>""")}
''', 'tasks.html', back='capture.html', title='Sign-off', nav=False)

fm('field/sync.html', 'F6', 'Sync', f'''
<div id="synced" class="alert success target-alert" role="status">{ic('check-circle')}<div><b>All synced.</b> The case owner can see your visit now.</div></div>
<div class="alert warning">{ic('wifi-off')}<div><b>Offline.</b> 2 items are waiting. They are saved safely on this phone.</div></div>
<div class="list">{list_item('clipboard', 'T-221 · Verification visit', 'Siti Aminah · with photo · 1.4 MB', tone='warning', end=bd('b-warn', 'Waiting', 'clock'))}{list_item('camera', 'T-221 · Photo evidence', 'GPS ✓ · 19 Nov 14:12', tone='warning', end=bd('b-warn', 'Waiting', 'clock'))}</div>
<a class="btn btn-primary btn-lg btn-block" href="sync.html#synced">{ic('refresh')} Sync now</a>
<div class="note-box">{ic('info')}<span>Items are kept for up to 7 days offline. Nothing is lost if the phone restarts.</span></div>
''', 'sync.html', title='Sync', sub='2 items waiting', right=bell('sync.html', 2))

fm('field/inspection.html', 'F7', 'Project inspection', f'''
<section class="card"><div class="card-body"><span class="eyebrow">T-226</span><h2 class="mt-2">House repair grants — Village 12</h2><p class="small muted">Stage 2 inspection · budget 240,000.00</p></div></section>
{form('tasks.html', f"""
<section class="card"><div class="card-body">
{fsec('The work', 'wrench', inp('Beneficiary', 'bn', value='Halim Rosli', readonly=True) + inp('Contractor or supplier', 'ct', ph='Name', req=True) + sel('Stage inspected', 'st', ['Stage 1 — Materials', 'Stage 2 — Repairs', 'Stage 3 — Completion'], selected='Stage 2 — Repairs') + inp('Work completed (%)', 'pc', type='number', value='60', req=True)
     + sel('Work matches the plan?', 'mp', ['Yes', 'Partly', 'No'], req=True) + sel('Quality of materials', 'qm', ['Good', 'Acceptable', 'Poor']) + inp('Money spent so far', 'sp', value='3,000.00') + inp('Quantity checked (e.g. roof area m²)', 'qt', ph='e.g. 24 m²'))}
{fsec('Checklist', 'clipboard', checkbox('Materials on site', 'k1', True) + checkbox('Roof repair under way', 'k2', True) + checkbox('Work matches the plan', 'k3', True) + checkbox('Beneficiary present', 'k4') + checkbox('Safety measures in place', 'k5', True) + checkbox('Beneficiary says no money was asked', 'k6', True))}
{fsec('Issues', 'alert', checkbox('Delay', 'i1') + checkbox('Poor quality', 'i2') + checkbox('Money asked from beneficiary', 'i3') + checkbox('Work not started', 'i4') + checkbox('Wrong materials', 'i5') + sel('Recommended action', 'ra', ['Approve stage payment', 'Approve after fixes', 'Hold payment', 'Refer to Integrity Unit']) + wide(txt('Inspector remarks', 'rm', rows=2)))}
{fsec('Score and photos', 'camera', f'<div class="field span-all"><span class="label">Quality score</span>{chips("qs", ["1", "2", "3", "4", "5"], 3)}</div>' + wide(docgrid([docrow('Photo — exterior', 'GPS and time saved', icon='camera', done='stage2-a.jpg'), docrow('Photo — repair work', 'GPS and time saved', icon='camera', done='stage2-b.jpg'), docrow('Photo — with beneficiary', 'Optional', icon='camera')])))}
</div></section>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">Submit inspection</button></div>""", 'stack-lg')}
''', 'tasks.html', back='tasks.html', title='Inspection', sub='T-226', nav=False)

fm('field/performance.html', 'F8', 'Performance', f'''
<section class="hero"><div class="greeting">{avatar('ZI', 1, 'avatar-lg')}<div><h2>Zul Ismail</h2><p>Field officer · Branch A</p></div></div></section>
<div class="grid-3" style="gap:var(--s2)">{kpi('46', 'Visits done', compact=True, icon='check-circle', tone='success')}{kpi('94%', 'On time', compact=True, icon='clock', tone='success')}{kpi('7', 'Issues found', compact=True, icon='alert', tone='warning')}</div>
{card('Visits by week', col_chart([('W1', '9', 60), ('W2', '12', 80), ('W3', '11', 74), ('W4', '14', 94)]))}
<div class="list">{list_item('sliders', 'Settings', '', href='../shared/settings.html')}{list_item('logout', 'Log out', '', href='../public/signed-out.html', tone='danger')}</div>
''', 'performance.html', title='Performance', sub='This month')
