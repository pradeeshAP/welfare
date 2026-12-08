from kit import *

NAV = 'public'
LOGIN = f'<a class="app-link" href="login.html">Log in</a>'

# ================================================================ P1 Language
langs = [('English', 'English', True), ('Language 2', 'Second language', False), ('Language 3', 'Third language', False), ('Language 4', 'Fourth language', False)]
mobile('public/language.html', 'P1', 'Language', f'''
<div class="center-block" style="padding-top:var(--s4)">
  <span class="logo-mark" style="width:64px;height:64px;background:var(--grad-brand)"></span>
  <div><h2 class="page-title">WelfareTrack</h2><p class="page-sub">Every amount reaches every person.</p></div>
</div>
{form('home.html', f"""
<h3 class="mb-3">Choose your language</h3>
<div class="option-list">
{''.join(f'<input type="radio" name="lang" id="lg{i}"{" checked" if on else ""}><label class="option-card" for="lg{i}"><span class="oc-main"><span class="oc-title">{n}</span><br><span class="oc-sub">{s}</span></span></label>' for i, (n, s, on) in enumerate(langs, 1))}
</div>
<div class="card mt-4"><div class="card-body">
  <div class="field mb-0"><label for="tsz">Text size</label><input class="slider" type="range" id="tsz" min="1" max="4" value="2"><div class="timer-label"><span>Small</span><span>Extra large</span></div></div>
  {setting_row('Read aloud', 'Hear each screen read to you', switch('Read aloud', False))}
</div></div>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">Continue {ic('arrow-right')}</button></div>
""")}
''', title='Welcome', plain=True)

# ================================================================ P2 Public home
mobile('public/home.html', 'P2', 'Public home', f'''
{form('schemes.html', f'<div class="input-affix" style="border-radius:14px"><span class="affix-ic">{ic("search")}</span><input type="search" name="q" placeholder="Search schemes, e.g. elderly" aria-label="Search schemes"></div>')}
<section class="hero"><span class="eyebrow">{ic('chart','ic-sm')} This year</span>
  <div class="row mt-2" style="align-items:flex-end;gap:var(--s5)"><div><div class="hero-amount">1.2B</div><p>paid out</p></div><div><div class="hero-amount">92%</div><p>confirmed received in full</p></div></div>
  <div class="row mt-3"><a class="btn btn-sm btn-light" href="transparency.html">{ic('chart')} See open data</a><a class="btn btn-sm btn-ghost-light" href="eligibility.html">{ic('search')} Find schemes for me</a></div></section>
{section_title('Featured schemes', 'All schemes', 'schemes.html')}
<div class="stack">
  <a class="card card-link" href="scheme-detail.html"><div class="card-body row">{avatar('HA')}<div class="spacer"><b>Household Aid</b><div class="small muted">For low-income families</div></div><div class="right"><b>500.00</b><div class="xs muted">monthly</div></div></div></a>
  <a class="card card-link" href="schemes.html"><div class="card-body row">{avatar('EA', 3)}<div class="spacer"><b>Elderly Allowance</b><div class="small muted">For people aged 60 and over</div></div><div class="right"><b>300.00</b><div class="xs muted">monthly</div></div></div></a>
  <a class="card card-link" href="schemes.html"><div class="card-body row">{avatar('ED', 2)}<div class="spacer"><b>Education Aid</b><div class="small muted">For school-age children</div></div><div class="right"><b>150.00</b><div class="xs muted">per term</div></div></div></a>
</div>
{section_title('Confirmed in full, by area', 'Open map', 'area-map.html')}
<a href="area-map.html" aria-label="Open area map" style="display:block">{branch_map('conf', targets={b: 'area-map.html' for b in 'ABCD'})}</a>
{section_title('Recent improvements')}
<div class="list">
  {list_item('clock', 'Complaints are solved in 4.1 days on average', 'Down from 6.3 days last year', tone='success')}
  {list_item('shield-check', '3.45M recovered from misused funds', '68% of confirmed misuse', tone='accent')}
</div>
<div class="row mt-2"><a class="btn btn-primary btn-block" href="../citizen/register.html">Register</a><a class="btn btn-secondary btn-block" href="track.html">Track a complaint</a></div>
''', nav=NAV, active='home.html', brand=True, right=LOGIN,
 fab=f'<a class="fab" href="report-concern.html">{ic("megaphone")} Report a concern</a>')

# ================================================================ P3 Schemes
sch = [('HA', 1, 'Household Aid', 'Monthly help for low-income families', '500.00', 'monthly', 'Families with income below the household limit'),
       ('EA', 3, 'Elderly Allowance', 'Monthly allowance for older people', '300.00', 'monthly', 'People aged 60 and over'),
       ('DA', 4, 'Disability Allowance', 'Monthly support for people with disabilities', '350.00', 'monthly', 'People with a registered disability'),
       ('ED', 2, 'Education Aid', 'Help with school costs', '150.00', 'per term', 'Children in school from low-income homes'),
       ('ER', 5, 'Emergency Relief', 'One-time help after a disaster', '1,000.00', 'one-time', 'Households in an area hit by a disaster'),
       ('HG', 3, 'Housing Repair Grant', 'Paid in 3 stages: 3,000 · 3,000 · 2,000', '8,000.00', 'in 3 stages', 'Owners of homes in need of repair')]
mobile('public/schemes.html', 'P3', 'Schemes', f'''
<div><h2 class="page-title">Schemes</h2><p class="page-sub">Find help you may be entitled to.</p></div>
<div class="filterable">{filter_chips('sf', ['All', 'Families', 'Elderly', 'Disability', 'Education', 'Emergency', 'Housing'])}
<div class="stack">{''.join(f'<a class="card card-link fi k{kk}" href="scheme-detail.html"><div class="card-body"><div class="row">{avatar(i, n)}<div class="spacer"><b>{name}</b><div class="small muted">{line}</div></div></div><div class="row-between mt-3"><span class="small muted">{ic("users","ic-sm")} {who}</span><span class="right"><b>{amt}</b> <span class="xs muted">{per}</span></span></div></div></a>' for kk, (i, n, name, line, amt, per, who) in enumerate(sch, 2))}</div></div>
''', nav=NAV, active='schemes.html', title='Schemes', right=LOGIN)

# ================================================================ P4 Scheme detail
mobile('public/scheme-detail.html', 'P4', 'Scheme detail', f'''
<section class="hero teal"><span class="eyebrow">Scheme</span><h2 style="margin:2px 0">Household Aid</h2><div class="hero-amount">500.00</div><p>paid every month, by the 20th</p>
<div class="row mt-3"><a class="btn btn-sm btn-ghost-light" href="#act-listen">{ic('volume')} Listen</a><a class="btn btn-sm btn-ghost-light" href="#act-share">{ic('share')} Share</a></div></section>
{card('Who can apply', '<ul class="stack" style="gap:var(--s2)">' + ''.join(f'<li class="row" style="align-items:flex-start">{ic("check-circle")}<span class="small">{x}</span></li>' for x in ['Your household income is below the household limit', 'You live in the area covered by the scheme', 'At least one adult in the household has a valid ID', 'You do not already receive the same aid']) + '</ul>', icon='users')}
{card('Documents needed', '<div class="stack" style="gap:var(--s2)">' + ''.join(f'<span class="file-chip">{ic("file")} {x}</span>' for x in ['Identity card of the applicant', 'Proof of income (or a signed statement)', 'Bank account details']) + '</div>', icon='file')}
{card('How payment works', timeline([('done', 'Approved', 'Your application is approved', None), ('done', 'Money released', 'Moves from HQ to your local office', None), ('current', 'Paid to your bank', 'By the 20th each month', None), ('todo', 'You confirm', 'One tap: full, less or not received', None)], 'timeline-compact'), icon='route')}
{card('How to complain', '<ol class="stack" style="gap:var(--s3)">' + ''.join(f'<li class="row" style="align-items:flex-start"><span class="avatar" style="width:28px;height:28px">{n}</span><span class="small">{t}</span></li>' for n, t in [(1, 'Tap <b>Report a problem</b> in the app, call, SMS or visit a counter.'), (2, 'A named officer gets a deadline to solve it.'), (3, 'If they are late, your case moves up automatically.')]) + '</ol>', icon='flag')}
<div class="card card-info"><div class="card-body row-between"><div><b>Helpline</b><div class="small muted">Free · every day 08:00–20:00</div></div><a class="btn btn-sm btn-primary" href="tel:+0000000000">{ic('phone')} Call</a></div></div>
<div class="cta-bar"><a class="btn btn-primary btn-lg btn-block" href="eligibility.html">{ic('search')} Check eligibility</a><a class="btn btn-secondary btn-block" href="login.html">Apply (log in)</a></div>
''', back='schemes.html', title='Household Aid', sub='Scheme details')

# ================================================================ P5 Eligibility
mobile('public/eligibility.html', 'P5', 'Eligibility check', f'''
<div class="stepper-labeled"><div class="st current" data-n="1">Household</div><div class="st" data-n="2">Needs</div><div class="st" data-n="3">Results</div></div>
<div><h2 class="page-title">Find schemes for me</h2><p class="page-sub">5 short questions. We do not keep your answers.</p></div>
{form('eligibility-result.html', f"""
{sel('1 · How many people live in your household?', 'hh', ['1', '2', '3', '4', '5', '6 or more'], selected='4')}
<div class="field"><span class="label">2 · Monthly household income</span><div class="option-list">
<input type="radio" name="inc" id="i1" checked><label class="option-card" for="i1"><span class="oc-main"><span class="oc-title">Below 1,000</span></span></label>
<input type="radio" name="inc" id="i2"><label class="option-card" for="i2"><span class="oc-main"><span class="oc-title">1,000 – 2,500</span></span></label>
<input type="radio" name="inc" id="i3"><label class="option-card" for="i3"><span class="oc-main"><span class="oc-title">Above 2,500</span></span></label></div></div>
<div class="field"><span class="label">3 · Is anyone aged 60 or over?</span>{chips('age60', ['Yes', 'No'], 0)}</div>
<div class="field"><span class="label">4 · Does anyone have a disability?</span>{chips('dis', ['Yes', 'No'], 0)}</div>
{sel('5 · Which area do you live in?', 'area', ['Branch A · District East', 'Branch B · District East', 'Branch C · District East', 'Branch D · District East', 'Another area'])}
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">{ic('search')} See results</button></div>
""")}
''', back='scheme-detail.html', title='Eligibility check', sub='About 1 minute')

# ================================================================ P5b Result
mobile('public/eligibility-result.html', 'P5b', 'Eligibility result', f'''
<div class="center-block" style="padding-top:var(--s2)"><div class="big-check" style="width:72px;height:72px;font-size:34px">{ic('check')}</div><h2 class="page-title">You may qualify for 3 schemes</h2><p class="page-sub">This is a guide. An officer confirms your result.</p></div>
<div class="stack">
{''.join(f'<div class="card"><div class="card-body"><div class="row">{avatar(i, n)}<div class="spacer"><b>{name}</b><div class="small muted">{amt} · {per}</div></div>{bd("b-ok", "Likely eligible", "check")}</div><a class="btn btn-secondary btn-block btn-sm mt-3" href="login.html">Apply</a></div></div>' for i, n, name, amt, per in [('HA', 1, 'Household Aid', '500.00', 'monthly'), ('EA', 3, 'Elderly Allowance', '300.00', 'monthly'), ('ED', 2, 'Education Aid', '150.00', 'per term')])}
</div>
<a class="btn btn-ghost btn-block" href="eligibility.html">{ic('refresh')} Change my answers</a>
''', back='eligibility.html', title='Your results')

# ================================================================ P6 Transparency
rows6 = [[f'<a class="row-link" href="sanction.html">{i}</a>', s, a, f'<b>{amt}</b>', st] for i, s, a, amt, n, st, c in SANCTIONS[:4]]
mobile('public/transparency.html', 'P6', 'Open data', f'''
<div><h2 class="page-title">Open data</h2><p class="page-sub">Public numbers, updated every hour. No personal data.</p></div>
<div class="grid-2" style="gap:var(--s3)">{sel('Scheme', 'f1', ['All schemes', 'Household Aid', 'Elderly Allowance'])}{sel('Area', 'f2', ['All areas', 'Region North', 'Region South', 'Region Central'])}</div>
{sel('Period', 'f3', ['This year', 'This month', 'Last 12 months'])}
<div class="grid-2" style="gap:var(--s3)">{kpi('1.25B', 'Sanctioned', icon='file', compact=True)}{kpi('1.2B', 'Paid', icon='banknote', compact=True, tone='success')}{kpi('1,940', 'Complaints this month', icon='flag', compact=True, tone='warning')}{kpi('4.1', 'Avg days to resolve', icon='clock', compact=True)}</div>
{card('Confirmed received in full', f'<div class="row" style="gap:var(--s5)">{donut(92, "92%", "in full")}<div class="spacer small muted">Out of every 100 people paid, <b style="color:var(--c-text)">92</b> told us they received the full amount.</div></div>')}
{card('By region', bar_chart([('Region North', 89, '89%', 'warn'), ('Region South', 93, '93%', 'good'), ('Region Central', 94, '94%', 'good')]))}
{card('Recent sanctions', table(['Sanction', 'Scheme', 'Area', 'Amount', 'Status'], rows6, num=(3,)), flush=True)}
<a class="btn btn-secondary btn-block" href="#act-download">{ic('download')} Download data</a>
<a class="btn btn-primary btn-block" href="sanction.html">Open sanction S-2026-0441</a>
''', nav=NAV, active='transparency.html', title='Open data', right=LOGIN)

# ================================================================ P7 Sanction public
mobile('public/sanction.html', 'P7', 'Sanction page', f'''
<section class="hero"><span class="eyebrow">Sanction</span><h2 style="margin:2px 0">S-2026-0441</h2><p>Household Aid · November 2026 · District East</p>
<div class="row mt-3" style="gap:var(--s6)"><div><div class="hero-amount" style="font-size:var(--fs-xl)">8.4M</div><p>sanctioned</p></div><div><div class="hero-amount" style="font-size:var(--fs-xl)">16,800</div><p>households</p></div></div></section>
<div class="alert warning">{ic('alert')}<div><b>Held at a local office for 9 days (limit 3).</b> This is under review.</div></div>
{card('Where the money went', timeline([
 ('done', 'Sanction created', '30 Oct', '8,400,000.00 for 16,800 households'),
 ('done', 'Approved and signed', '02 Nov', 'Above the approval limit, so signed at the top level'),
 ('done', 'Released to the region', '04 Nov', None),
 ('done', 'Region → District East', '06 Nov', None),
 ('done', 'District → Branch A', '07 Nov', '2,100,000.00 for 4,200 households'),
 ('problem', 'Held at Branch A', '08 – 17 Nov', '9 days. The limit is 3 days.', 'alert'),
 ('done', 'Paid to banks', '17 Nov', '4,200 payees in one batch'),
 ('done', 'Credited', '17 Nov', '4,188 credited · 12 failed (being fixed)'),
 ('current', 'People confirm', 'To date', '3,620 full · 214 less · 41 none · 313 no answer yet'),
]))}
<a class="btn btn-danger btn-block" href="report-concern.html">{ic('megaphone')} Report a concern on this sanction</a>
''', back='transparency.html', title='Sanction S-2026-0441', sub='Public view · anonymised')

# ================================================================ P8 Area map
pins = [(150, 76, 'House repair project', 'project.html'), (306, 168, 'Community centre roof', 'project.html')]
mobile('public/area-map.html', 'P8', 'Area map', f'''
<div><h2 class="page-title">Area map</h2><p class="page-sub">How each branch area is doing. Tap an area or a pin.</p></div>
{tabs('lay', [
  ('Confirmation', None, branch_map('conf', targets={'A': 'sanction.html', 'B': 'sanction.html', 'C': 'sanction.html', 'D': 'sanction.html'}) + map_legend('conf') + '<p class="small muted mt-3">Share of people who confirmed they received the <b>full</b> amount.</p>'),
  ('Complaints', None, branch_map('cmp', vals={'A': 38, 'B': 12, 'C': 17, 'D': 6}, targets={'A': 'sanction.html', 'B': 'sanction.html', 'C': 'sanction.html', 'D': 'sanction.html'}) + map_legend('cmp') + '<p class="small muted mt-3">Open complaints this month.</p>'),
  ('Projects', None, branch_map('proj', pins=pins, href='project.html') + map_legend('proj') + '<p class="small muted mt-3">Tap a pin to see photos and progress.</p>')], pill=True)}
{card('Nearest counters', f'<div class="list" style="box-shadow:none;border:0">{list_item("building", "Branch A counter", "Mon–Fri 08:00–17:00", href="help.html")}{list_item("handshake", "Community Centre 3", "Mon–Sat 09:00–16:00", href="help.html")}</div>', flush=True)}
''', nav=NAV, active='transparency.html', back='home.html', title='Area map')

# ================================================================ P9 Project
mobile('public/project.html', 'P9', 'Project', f'''
<section class="hero teal"><span class="eyebrow">Project</span><h2 style="margin:2px 0">House repair grants — Village 12</h2><p>Budget <b>240,000.00</b> · Branch A</p>
<div class="mt-3"><div class="timer" style="background:rgba(255,255,255,.25)"><span style="width:66%;background:#fff"></span></div><div class="timer-label" style="color:rgba(255,255,255,.85)"><span>Overall progress</span><b style="color:#fff">66%</b></div></div></section>
{card('Stages', timeline([('done', 'Stage 1 — Materials delivered', '14 Sep · 3,000 per house', None), ('current', 'Stage 2 — Repairs under way', 'Inspection due 22 Nov', None), ('todo', 'Stage 3 — Final check', 'Planned Dec', None)], 'timeline-compact'))}
<div><h3 class="mb-3">Photos with date and place</h3><div class="grid-3" style="gap:var(--s2)">{ph('14 Sep · GPS ✓', 'image', '1/1')}{ph('02 Oct · GPS ✓', 'image', '1/1')}{ph('19 Nov · GPS ✓', 'image', '1/1')}</div></div>
<div class="stack"><a class="btn btn-primary btn-block" href="login.html">{ic('camera')} Upload my photo</a><a class="btn btn-outline-danger btn-block" href="report-concern.html">{ic('megaphone')} Report a concern</a></div>
''', back='area-map.html', title='Project', sub='Village 12')

# ================================================================ P10 Report concern
mobile('public/report-concern.html', 'P10', 'Report a concern', f'''
<div><h2 class="page-title">Report a concern</h2><p class="page-sub">See something wrong with welfare money or services? Tell us. <b>You can stay anonymous.</b></p></div>
{form('report-concern-done.html', f"""
<section class="card"><div class="card-body">
{fsec('What is it about', 'megaphone', f'<div class="field span-all"><span class="label">Type of concern</span>{chips("cat", ["Money asked for", "Fake names on list", "Project not done", "Staff behaviour", "Other"], 0)}</div>'
     + sel('Scheme or service', 'sch', ['Household Aid', 'Elderly Allowance', 'Disability Allowance', 'Education Aid', 'Emergency Relief', 'Housing Repair Grant', 'Not sure']) + sel('Who is it about?', 'role', ['Cash-out agent', 'Branch officer', 'Field officer', 'Community agent', 'Contractor', 'Someone else'])
     + inp('Name or office (optional)', 'who', ph='If you know it') + sel('How do you know?', 'know', ['It happened to me', 'I saw it', 'Someone told me', 'I read or heard about it']))}
{fsec('Where and when', 'map-pin', sel('Area', 'loc', ['Branch A · District East', 'Branch B · District East', 'Branch C · District East', 'Branch D · District East', 'Another area']) + inp('Place or address', 'place', ph='Street, village or office') + inp('Date it happened', 'date', type='date') + inp('Amount involved (if any)', 'amt', type='number'))}
{fsec('What did you see', 'message', wide(txt('Describe what happened', 'what', ph='Describe what happened', rows=4, req=True)) + wide(docgrid([docrow('Add photo', 'Optional', icon='camera'), docrow('Record voice', 'Up to 2 minutes', icon='mic')])))}
{fsec('Staying in touch', 'phone', inp('Phone number (optional)', 'cph', type='tel', hint='Only if you want us to contact you', ph='012-345 6789') + sel('May we contact you for more detail?', 'cc', ['No — stay anonymous', 'Yes — by SMS', 'Yes — by phone']))}
</div></section>
<div class="note-box">{ic('lock')}<span>You can stay anonymous. We never share your name with the people you report.</span></div>
<div class="cta-bar"><button class="btn btn-danger btn-lg btn-block" type="submit">{ic('send')} Submit</button></div>
""", 'stack-lg')}
''', back='home.html', title='Report a concern')

mobile('public/report-concern-done.html', 'P10b', 'Concern received', f'''
<div class="center-block" style="padding-top:var(--s8)"><div class="big-check">{ic('check')}</div><h2 class="page-title">Thank you. We got your report.</h2><div class="case-id">Tip T-88213</div><p class="page-sub">Keep this number to follow up.</p></div>
{card('', kv_list([('Sent to', 'Integrity Unit and District officer'), ('Your name', 'Not collected'), ('First look within', '1 working day')]))}
<div class="stack"><a class="btn btn-primary btn-lg btn-block" href="track.html">{ic('search')} Track</a><a class="btn btn-ghost btn-block" href="home.html">Home</a></div>
''', nav=NAV, active='home.html', title='Report sent')

# ================================================================ P11 Track
mobile('public/track.html', 'P11', 'Track', f'''
<div><h2 class="page-title">Track a complaint</h2><p class="page-sub">Use the number we gave you. We check your phone with a one-time code.</p></div>
{form('track-result.html', f"""
{inp('Case or tip number', 'cid', value='C-1042', ph='e.g. C-1042 or T-88213', req=True)}
{inp('Phone number', 'tph', type='tel', value='012-***-4410', req=True, hint='We send a 6-digit code (OTP) to this number')}
<a class="btn btn-secondary btn-block" href="#act-get-otp">{ic('smartphone')} Get OTP</a>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">{ic('search')} Track</button></div>
""")}
{faq([('I lost my case number', 'Open the app and go to <b>Complaints</b>, or call the helpline with your ID number.'), ('Can I track a tip I sent anonymously?', 'Yes. Use the tip number (starts with T). You do not need to give a phone number.')])}
''', nav=NAV, active='track.html', title='Track', right=LOGIN)

mobile('public/track-result.html', 'P11b', 'Case status', f'''
<section class="card card-warning"><div class="card-body"><div class="row-between"><span class="case-id" style="font-size:var(--fs-xl)">C-1042</span>{badge('esc', level=3)}</div>
<div class="row mt-2">{lvl(3)}{prio(1)}</div><p class="small muted mt-2">Public status · personal details are hidden</p>
<div class="mt-3">{timer(78, 'Due 21 Nov, 17:00', 'At risk')}</div></div></section>
{card('Timeline', timeline([('done', 'Complaint received', '17 Nov', None), ('done', 'Acknowledged by the case officer', '17 Nov', None), ('done', 'Field visit requested and done', '18 – 19 Nov', None), ('problem', 'Escalated automatically — serious case', '19 Nov', 'Moved to District level (Level 3) and the Integrity Unit.', 'arrow-up'), ('current', 'Officer ordered action', '20 Nov', 'Waiting for the solution.'), ('todo', 'Solution for the person to review', 'Next', None)]))}
<a class="btn btn-secondary btn-block" href="track.html">{ic('search')} Track another</a>
''', nav=NAV, active='track.html', back='track.html', title='Case C-1042')

# ================================================================ P12 Help
mobile('public/help.html', 'P12', 'Help', f'''
<div><h2 class="page-title">How can we help?</h2></div>
{faq([('How do I know if I qualify?', 'Use <b>Find schemes for me</b> on the home screen. It takes about a minute and does not store your answers.'), ('When is Household Aid paid?', 'By the 20th of every month, straight to your bank account.'), ('What if I received less than I should?', 'Open the app and tap <b>Report a problem</b>. A named officer is given a deadline, and your case moves up automatically if they are late.'), ('Can I complain without giving my name?', 'Yes. Use <b>Report a concern</b>. You get a tip number to follow up.'), ('Does an officer or agent ever charge a fee?', 'Never. Welfare aid is free. Report anyone who asks for money.'), ('I do not have a smartphone', 'Visit a counter or a community agent. They can file a complaint for you with your consent.')])}
<div class="card card-info"><div class="card-body"><div class="row-between"><div><b>Helpline</b><div class="small muted">Free · every day 08:00–20:00</div></div><a class="btn btn-primary btn-sm" href="tel:+0000000000">{ic('phone')} Call</a></div></div></div>
{card('Nearest counters', f'<div class="list" style="box-shadow:none;border:0">{list_item("building", "Branch A counter", "Mon–Fri 08:00–17:00 · 1.2 km", href="counters.html")}{list_item("handshake", "Community Centre 3", "Mon–Sat 09:00–16:00 · 0.6 km", href="counters.html")}</div><a class="btn btn-secondary btn-block mt-3" href="area-map.html">{ic("map-pin")} Find counter</a>', flush=False)}
<div class="card"><div class="card-body row">{avatar('AI', 2)}<div class="spacer"><b>Chat assistant</b><div class="small muted">Ask a question any time</div></div><a class="btn btn-sm btn-primary" href="chat.html">{ic('message')} Chat</a></div></div>
''', nav=NAV, active='help.html', title='Help', right=LOGIN)

# ================================================================ P13 Login
mobile('public/login.html', 'P13', 'Log in', f'''
{alert('success', '<b>PIN changed.</b> Log in with your new PIN.', id='reset')}
<div class="center-block" style="padding-top:var(--s4)"><span class="logo-mark" style="width:56px;height:56px;background:var(--grad-brand)"></span><h2 class="page-title">Welcome back</h2><p class="page-sub">Log in to see your benefits and payments.</p></div>
{form('otp.html', f"""
{inp('ID number or phone number', 'lid', ph='e.g. 840515-10-5521', req=True)}
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">Get OTP</button></div>
""")}
<a class="btn btn-ghost btn-block" href="forgot-pin.html">Forgot PIN?</a>
<div class="divider-label">New here?</div>
<a class="btn btn-secondary btn-block" href="../citizen/register.html">Register</a>
<a class="btn btn-ghost btn-block" href="staff-login.html">{ic('briefcase')} Staff sign in</a>
''', back='home.html', title='Log in')

mobile('public/otp.html', 'P13b', 'Enter code', f'''
<div class="center-block" style="padding-top:var(--s4)"><span style="width:64px;height:64px;font-size:30px;border-radius:20px;display:grid;place-items:center;background:var(--c-accent-50);color:var(--c-accent)">{ic('smartphone')}</span><h2 class="page-title">Enter the 6-digit code</h2><p class="page-sub">We sent it to <b class="mask">012-***-4410</b></p></div>
{form('../citizen/home.html', f"""
<div class="otp" role="group" aria-label="6-digit code">{''.join(f'<input type="text" inputmode="numeric" maxlength="1" aria-label="Digit {i}" value="{v}">' for i, v in enumerate("604218", 1))}</div>
<p class="center small muted mt-4">Resend code in 00:24</p>
<div class="cta-bar"><button class="btn btn-primary btn-lg btn-block" type="submit">Verify</button></div>
""")}
''', back='login.html', title='Verify')
