"""Shared action modals. Any page can link to  href="#act-<key>"  and the build adds the matching dialog (a short form that ends on the
same page with a green confirmation, no JavaScript) plus the confirmation message. Links to  href="#act-<key>"  of a *direct* action
skip the dialog and go straight to the confirmation.

  A(key, title, body, ok, done, ...)          dialog with fields
  D(key, done, icon)                            direct confirmation only
"""
import re
from kit import *

ACTIONS = {}

def A(key, title, body, ok='Save', done='Done.', *, icon='check', btn='btn-primary', ghost='Cancel', desc='', wide=0, done_icon='check-circle', tone='success'):
    ACTIONS[key] = dict(kind='dialog', title=title, body=body, ok=ok, done=done, icon=icon, btn=btn, ghost=ghost, desc=desc, wide=wide, done_icon=done_icon, tone=tone)

def D(key, done, icon='check-circle', tone='success'):
    ACTIONS[key] = dict(kind='direct', done=done, done_icon=icon, tone=tone)

PERIODS = ['This month', 'Last 3 months', 'This year', 'Custom dates']

# ------------------------------------------------------------------ files and reports
A('export', 'Export data', sel('Period', 'x-p', PERIODS) + '<div class="field"><span class="label">File type</span>' + chips('x-fmt', ['Excel', 'CSV', 'PDF']) + '</div>'
  + checkbox('Apply the filters I chose on this page', 'x-f', True) + checkbox('Mask personal details (recommended)', 'x-m', True)
  + '<div class="callout mt-3">' + ic('lock') + '<div>Protected identities are never exported. This export is written to the audit log.</div></div>',
  'Export', 'Export ready. The file was saved to your downloads and the export was written to the audit log.', icon='download')
A('download', 'Download', '<div class="field"><span class="label">File type</span>' + chips('d-fmt', ['PDF', 'Image']) + '</div>' + sel('Period', 'd-p', ['Latest', 'Last 3 months', 'This year']),
  'Download', 'Download started. Check your downloads folder.', icon='download')
A('download-data', 'Download my data', '<p class="small mb-3">A copy of what we store about you and your household, in plain language.</p>'
  + checkbox('My profile and household', 'dd1', True) + checkbox('My payments and confirmations', 'dd2', True) + checkbox('My cases and messages', 'dd3', True) + checkbox('Who viewed my record', 'dd4', True)
  + '<div class="field mt-3"><span class="label">File type</span>' + chips('dd-fmt', ['PDF', 'Spreadsheet']) + '</div>',
  'Download my data', 'Your data file is ready and was saved to your downloads. We also sent a notice to your inbox.', icon='download')
A('statement', 'Download statement', sel('Year', 'st-y', ['2026', '2025']) + sel('Months', 'st-m', ['Jan – Nov 2026', 'Last 6 months', 'Last 3 months']) + '<div class="field"><span class="label">File type</span>' + chips('st-fmt', ['PDF', 'Image']) + '</div>',
  'Download statement', 'Statement downloaded. It shows every payment and your confirmation for each one.', icon='download')
A('print', 'Print', '<div class="field"><span class="label">Layout</span>' + chips('pr-l', ['Portrait', 'Landscape']) + '</div>' + inp('Copies', 'pr-c', type='number', value='1') + checkbox('Include the case history', 'pr-h', True),
  'Print', 'Sent to the printer.', icon='printer')
A('share', 'Share', sel('Share by', 'sh-b', ['Copy link', 'SMS', 'Email']) + inp('Send to (phone or email)', 'sh-to', ph='Leave empty to only copy the link') + '<div class="callout mt-3">' + ic('info') + '<div>Only public information is shared. No personal data is included.</div></div>',
  'Share', 'Link ready to share.', icon='share')
A('save-image', 'Save as image', '<p class="small">Your receipt (case number, owner and answer-by date) is saved as a picture in your gallery. You can show it at any office.</p>', 'Save image', 'Receipt saved to your photos.', icon='download')
A('generate', 'Generate report', sel('Report', 'g-r', ['Sanction to confirmation', 'Fund pipeline', 'SLA performance', 'Escalations', 'Satisfaction', 'Exclusion']) + sel('Period', 'g-p', PERIODS)
  + sel('Area', 'g-a', ['District East (all)', 'Branch A', 'Branch B', 'Branch C', 'Branch D']) + '<div class="field"><span class="label">File type</span>' + chips('g-fmt', ['PDF', 'Excel', 'CSV']) + '</div>',
  'Generate', 'Report generated. It is in your downloads and in “Ready to download” on this page.', icon='file')
A('schedule', 'Schedule this report', sel('Report', 'sc-r', ['Sanction to confirmation', 'Fund pipeline', 'SLA performance', 'Escalations', 'Satisfaction', 'Exclusion'])
  + '<div class="field"><span class="label">How often</span>' + chips('sc-f', ['Weekly', 'Monthly', 'Quarterly'], 1) + '</div>' + sel('Send on', 'sc-d', ['Monday 07:30', 'First working day', 'Last working day'])
  + inp('Send to', 'sc-to', value='kumar.raj@welfare.example', hint='Separate several addresses with commas'), 'Schedule', 'Report scheduled. The first copy arrives on the next date shown.', icon='calendar')
A('bulk-ack', 'Acknowledge selected cases', '<p class="small mb-3"><b>1 case selected:</b> C-1053 · Mohd Faiz</p><div class="field"><label>Message to each person (preview)</label><div class="callout">Hello, we received your complaint. Your case officer is checking it and will update you by the date shown in the app.</div></div>'
  + checkbox('Send in the person’s language', 'ba-l', True), 'Acknowledge', 'Acknowledged. A message was sent to 1 person and the acknowledgement time was recorded.', icon='check')

A('send-batch', 'Send this batch to the bank', '<div class="callout">' + ic('info') + '<div>Batch <b>B-3306</b> · Education Aid · Term 4 · 1,200 people · 180,000.00. Once sent it cannot be changed.</div></div>' + inp('Enter your PIN to confirm', 'sb-p', type='password', ph='• • • •', req=True),
  'Send batch', 'Batch B-3306 sent to the bank. Results are awaited and will appear in Returns and Reconciliation.', icon='send')

# ------------------------------------------------------------------ messages and notices
A('sms', 'Send an SMS', sel('Template', 'sm-t', ['Case received', 'We need more information', 'Payment re-credited', 'Please call us', 'Write my own']) + sel('Language', 'sm-l', ['English', 'Language 2', 'Language 3', 'Language 4'])
  + txt('Message', 'sm-m', value='Hello, we are working on your case. We will update you within 1 working day. Never give money to anyone for your aid.', rows=3),
  'Send SMS', 'SMS sent. It is saved in the case history.', icon='send')
A('notify', 'Notify the holder', sel('Send to', 'nh-t', ['Lee Mei Ling · Branch A head', 'Branch A finance clerk', 'Both']) + txt('Message', 'nh-m', value='Funds for S-2026-0441 have been held for 9 days (limit 3). Please release them or explain the delay today.', rows=4)
  + checkbox('Copy the next level up', 'nh-c', True), 'Send notice', 'The holder and their supervisor were notified. The notice is on the money trail.', icon='send')
A('assign', 'Assign this red flag', sel('Assign to', 'as-t', ['Lee Mei Ling · Branch A head', 'Kumar Raj · District officer', 'Rahim Yusof · Integrity Unit', 'Wong Kar Seng · Finance']) + inp('Due', 'as-d', type='date', value='2026-11-24')
  + txt('Note', 'as-n', rows=2, ph='What should they check?'), 'Assign', 'Flag assigned. The owner was told and the due date was set.', icon='user-check')
A('contact', 'Contact the person', '<div class="grid-2 mb-4"><a class="btn btn-secondary btn-block" href="tel:+0000000000">' + ic('phone') + ' Call</a><a class="btn btn-secondary btn-block" href="#act-sms">' + ic('message') + ' SMS</a></div>'
  + sel('Result', 'ct-r', ['Spoke to the person', 'No answer', 'Wrong number', 'Will call back']) + txt('Note', 'ct-n', rows=2), 'Save contact', 'Contact saved in the case history.', icon='phone', desc='The full number stays hidden. Calls are made through the system and logged.')
A('ask-changes', 'Ask for changes', txt('What should change?', 'ac-m', rows=4, req=True, ph='Explain what is missing or unclear'), 'Send comment', 'Comment sent. The request is back with its author.', icon='send')
A('assign-followup', 'Assign a follow-up', inp('Action', 'af-a', ph='What must be done?', req=True) + sel('Owner', 'af-o', ['Lee Mei Ling', 'Rahim Yusof', 'Wong Kar Seng', 'Kumar Raj']) + inp('Due', 'af-d', type='date', value='2026-11-24'),
  'Assign', 'Follow-up assigned. It appears on the next weekly review.', icon='plus')
A('explain', 'Explain this red flag', sel('Reason', 'ex-r', ['Legitimate reason', 'Data error', 'Waiting for a document', 'Other']) + txt('Explanation (saved for audit)', 'ex-m', rows=4, req=True), 'Send explanation', 'Explanation sent to your office head and saved for audit.', icon='send')
A('escalate-flag', 'Escalate this red flag', txt('Why does this need a higher level?', 'ef-m', rows=3, req=True) + '<div class="callout warn mt-3">' + ic('arrow-up') + '<div>It goes to the Office head (L2) with the evidence you attached.</div></div>', 'Escalate', 'Flag escalated to Level 2.', icon='arrow-up', btn='btn-warning')
A('attach-case', 'Attach a case', sel('Case', 'at-c', ['C-1051 · Rahman Ali', 'C-1049 · Tan Ah Kow', 'C-1047 · Kavitha Subramaniam', 'C-1044 · Lim Siew Ling']), 'Attach', 'Case C-1051 attached to your message.', icon='paperclip')
A('return-funds', 'Return funds', inp('Amount to return', 'rf-a', value='500.00', req=True) + sel('Return to', 'rf-t', ['Sanction S-2026-0441 balance', 'District account', 'Treasury']) + sel('Reason', 'rf-r', ['Account closed — no fix possible', 'Person not found', 'Duplicate payment', 'Other'])
  + inp('Reference', 'rf-x', ph='Bank return reference'), 'Return funds', 'Funds returned. The trail and the sanction balance were updated.', icon='refresh')
A('reopen', 'Reopen this case', sel('Reason', 'ro-r', ['Person is not satisfied', 'Money still missing', 'No improvement', 'Other']) + txt('What did the person say?', 'ro-m', rows=3, req=True)
  + '<div class="callout warn mt-3">' + ic('arrow-up') + '<div>The case goes to the next level up, never back to the same officer.</div></div>', 'Reopen', 'Case reopened at the next level up. The new owner was told.', icon='refresh', btn='btn-warning')
A('update-case', 'Update this case', sel('Status', 'uc-s', ['In progress', 'Waiting for the person', 'Referred', 'Resolution proposed']) + txt('Note (visible to staff)', 'uc-n', rows=3, req=True), 'Save update', 'Case updated. The owner was told.', icon='check')
A('sms-person', 'Send SMS to the person', sel('Template', 'sp-t', ['Receipt for your complaint', 'We need more information']) + txt('Message', 'sp-m', value='Your complaint was received. Keep this case number to follow up. Never give money to anyone for your aid.', rows=3),
  'Send SMS', 'SMS sent to the person.', icon='send')

# ------------------------------------------------------------------ uploads, camera, voice
A('upload', 'Upload a document', sel('Document type', 'u-t', ['ID card', 'Bank letter', 'Proof of address', 'Income letter', 'Medical letter', 'Other']) + pick('File', 'u-f') + inp('Valid until (if any)', 'u-v', type='date')
  + txt('Note', 'u-n', rows=2, ph='Optional'), 'Upload', 'Document uploaded. It will be checked within 1 working day.', icon='upload', desc='Photos of documents must be sharp and show all four corners.')
A('add-evidence', 'Add evidence', sel('Type', 'ae-t', ['Document', 'Photo', 'Bank record', 'Interview note']) + pick('File', 'ae-f') + txt('Note', 'ae-n', rows=2), 'Add evidence', 'Evidence added to the file and hashed for the audit trail.', icon='paperclip')
A('photo', 'Add a photo', pick('Choose a photo', 'ph-f', 'JPG or PNG · the date and place are saved with it', 'camera', 'image/*') + '<div class="callout">' + ic('info') + '<div>Do not include faces of people who have not agreed.</div></div>', 'Add photo', 'Photo added to your report.', icon='camera')
A('voice', 'Record a voice note', '<div class="center-block" style="padding:var(--s2) 0"><span class="big-check" style="width:84px;height:84px;font-size:38px;background:linear-gradient(135deg,#9B2C2C,#C0463F)">' + ic('mic') + '</span><b class="amount-xl">0:00</b><span class="small muted">Up to 2 minutes · tap Save when you finish</span></div>',
  'Save note', 'Voice note saved.', icon='check')
A('speak', 'Speak instead of typing', '<div class="center-block" style="padding:var(--s2) 0"><span class="big-check" style="width:84px;height:84px;font-size:38px">' + ic('mic') + '</span><span class="small muted">Say what happened. We write it for you and you can change it.</span></div>', 'Use my words', 'Your words were added to the description. Please check them.', icon='check')
A('scan-id', 'Scan your ID card', '<div class="ph" style="aspect-ratio:16/10">' + ic('id-card') + '<span class="ph-cap">Place the card inside the frame · good light · no glare</span></div>', 'Capture', 'ID card read. Please check the details below.', icon='camera')
A('view-doc', 'Document', '<div class="ph" style="aspect-ratio:3/4">' + ic('file') + '<span class="ph-cap">Document preview</span></div>', 'Download', 'Document downloaded.', icon='download', ghost='Close')
A('bulk-import', 'Bulk import users', pick('Spreadsheet (CSV or Excel)', 'bi-f', 'Columns: name, role, unit, deputy, phone', 'file') + checkbox('Send each person a sign-in message', 'bi-m', True) + checkbox('Skip rows that fail (list them after)', 'bi-s', True)
  + '<div class="callout mt-3">' + ic('info') + '<div>Every row is checked for duplicates and for a valid role and unit before anything is created.</div></div>', 'Check file', 'File checked: 14 users are ready to import and 1 row needs a fix (shown in the import report).', icon='check')

# ------------------------------------------------------------------ people / schedule
A('reschedule', 'Reschedule', inp('New date', 'rs-d', type='date', value='2026-11-26') + '<div class="field"><span class="label">Time slot</span>' + chips('rs-s', ['09:00', '10:30', '14:00', '15:30'], 1) + '</div>' + txt('Reason', 'rs-r', rows=2, ph='Optional'),
  'Reschedule', 'Rescheduled. The person and the field officer were told.', icon='calendar')
A('cancel-visit', 'Cancel this visit?', '<p class="small">You can book another time later. The officer will be told.</p>' + sel('Reason', 'cv-r', ['I cannot be at home', 'I no longer need the visit', 'Other']), 'Cancel visit', 'Visit cancelled.', icon='x', btn='btn-danger', ghost='Keep it')
A('sign-out-device', 'Sign out this device?', '<p class="small">The device will need your PIN or password to sign in again.</p>', 'Sign out', 'Device signed out.', icon='logout', btn='btn-danger')
A('actions-log', 'Actions by representative', table(['When', 'Who', 'What'], [['19 Nov 09:40', 'You (for Fatimah)', 'Viewed payments'], ['12 Nov 15:02', 'You (for Fatimah)', 'Booked field visit'], ['10 Nov 11:20', 'You (for Fatimah)', 'Submitted application']]),
  'Download log', 'Log downloaded.', icon='download', ghost='Close', wide=560)
A('three-questions', 'Not sure? Answer 3 questions', '<div class="field"><span class="label">1. Did money arrive in your account?</span>' + chips('q1', ['Yes, part', 'No', 'Yes, all']) + '</div>'
  + '<div class="field"><span class="label">2. Did anyone ask you for money?</span>' + chips('q2', ['No', 'Yes']) + '</div><div class="field"><span class="label">3. Were you told a reason?</span>' + chips('q3', ['No', 'Yes']) + '</div>',
  'Suggest a type', 'We suggest: Money not received. You can change it on the next screen.', icon='check')
A('listen', 'Read aloud', '<div class="center-block" style="padding:var(--s2) 0"><span class="big-check" style="width:84px;height:84px;font-size:38px">' + ic('volume') + '</span><div class="timer is-ok" style="width:100%"><span style="width:12%"></span></div></div>'
  + '<div class="field"><span class="label">Speed</span>' + chips('ls-s', ['Slow', 'Normal', 'Fast'], 1) + '</div>', 'Start', 'Reading aloud. Tap the page again to stop.', icon='play')
A('preview', 'Preview', '<div class="callout good">' + ic('eye') + '<div>Your case C-1042 has moved up to L3 District. Kumar Raj now owns it. You will hear back by 21 Nov 17:00.</div></div><p class="small muted mt-3">Placeholders are filled with sample data.</p>', 'Close', 'Preview closed.', icon='eye', ghost='Back')
A('compare', 'Compare', sel('Compare Branch A with', 'cm-w', ['District average', 'Branch B', 'Branch C', 'Branch D', 'Same period last year']) + sel('Measure', 'cm-m', ['All measures', 'Confirmed full', 'On time', 'Satisfaction']),
  'Compare', 'Showing Branch A next to the district average.', icon='scale')
A('sort', 'Sort and group', '<div class="field"><span class="label">Sort by</span>' + chips('so-b', ['Score', 'Name', 'Confirmed', 'Held days']) + '</div><div class="field"><span class="label">Order</span>' + chips('so-o', ['Best first', 'Worst first'], 1) + '</div>',
  'Apply', 'Sorted, worst first.', icon='sort')
A('validate', 'Validate this list', '<p class="small mb-3">We check identity, bank ownership, duplicates, death records and eligibility limits.</p>' + checkbox('Compare with last month', 'vl-c', True), 'Run checks', 'Validation finished: 4,188 passed and 12 exceptions need a fix.', icon='shield-check')

# ------------------------------------------------------------------ direct confirmations (no dialog)
D('resend', 'A new code was sent. It is valid for 5 minutes.', 'send')
D('mark-read', 'All notifications marked as read.')
D('insert', 'Template inserted into your reply. Check the details before you send.')
D('navigate', 'Opening directions in your maps app…', 'map-pin')
D('capture', 'Photo captured · GPS 3.1412, 101.6865 · 19 Nov 14:12.', 'camera')
D('retake', 'Camera reopened. Take the photo again.', 'camera')
D('mark-discussed', 'Marked as discussed. Decisions were saved to the review log.')
D('save-draft', 'Draft saved. Nobody else can see it yet.')
D('save', 'Saved.')
D('get-otp', 'Code sent to your phone. Enter it on the next screen.', 'smartphone')
D('send-message', 'Message sent.', 'send')
D('page', 'Next page loaded. The demo shows the same example rows.', 'list')
D('remove', 'File removed from your complaint.', 'trash')


def build_actions(path, spec):
    """Add the dialogs and confirmations a page links to. Called once per screen by the renderer."""
    page = path.split('/')[-1]
    kw = spec['kw']
    slots = ('modals', 'actions', 'fab', 'right')
    text = spec['body'] + ''.join(kw.get(f, '') for f in slots)
    keys, mods, alerts = [], '', ''
    while True:
        new = [k for k in dict.fromkeys(re.findall(r'href="#act-([a-z0-9-]+)"', text)) if k not in keys]
        if not new:
            break
        text = ''
        for k in new:
            keys.append(k)
            a = ACTIONS[k]
            alerts += alert(a['tone'], a['done'], id='done-' + k, icon=a['done_icon'])
            if a['kind'] == 'dialog':
                acts = '<a href="#" class="btn btn-ghost">%s</a><button class="btn %s" type="submit">%s %s</button>' % (a['ghost'], a['btn'], ic(a['icon']), a['ok'])
                m = modal('act-' + k, a['title'], form(page + '#done-' + k, a['body'] + '<div class="modal-actions">%s</div>' % acts), desc=a['desc'], wide=a['wide'])
                mods += m
                text += m
    for k in keys:
        if ACTIONS[k]['kind'] == 'direct':
            spec['body'] = spec['body'].replace('href="#act-%s"' % k, 'href="#done-%s"' % k)
            for f in slots:
                if f in kw:
                    kw[f] = kw[f].replace('href="#act-%s"' % k, 'href="#done-%s"' % k)
    if keys:
        spec['body'] = alerts + spec['body']
        kw['modals'] = kw.get('modals', '') + mods
    # any other form that posts back to its own page: say what was saved
    pend = []
    form_pat = re.compile(r'<form([^>]*?)action="%s"([^>]*)>(.*?)</form>' % re.escape(page), re.S)
    def _form(m):
        attrs = m.group(1) + m.group(2)
        if 'toolbar' in attrs or 'search' in attrs:
            return m.group(0)
        btn = re.findall(r'<button[^>]*type="submit"[^>]*>(.*?)</button>', m.group(3), re.S)
        if not btn:
            return m.group(0)
        label = re.sub(r'<[^>]+>', '', btn[-1]).strip()
        fid = 'saved-%d' % (len(pend) + 1)
        pend.append(alert('success', '<b>Done.</b> “%s” was saved and recorded in the history.' % label, id=fid))
        return '<form%saction="%s#%s"%s>%s</form>' % (m.group(1), page, fid, m.group(2), m.group(3))
    for slot in ('modals',):
        if slot in kw:
            kw[slot] = form_pat.sub(_form, kw[slot])
    spec['body'] = form_pat.sub(_form, spec['body'])
    if pend:
        spec['body'] = ''.join(pend) + spec['body']
    # filter forms that reload the same page: say what happened
    pat = re.compile(r'<form class="toolbar" action="%s">' % re.escape(page))
    if pat.search(spec['body']):
        spec['body'] = pat.sub('<form class="toolbar" action="%s#filtered">' % page, spec['body'])
        spec['body'] = alert('info', 'Filters applied. The list now shows the matching results.', id='filtered', icon='filter') + spec['body']
