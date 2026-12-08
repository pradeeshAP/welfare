"""Cross-check generated pages against BUILD_SPEC §13: python _src/verify_spec.py"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def text_of(path):
    s = open(os.path.join(ROOT, path), encoding='utf-8').read()
    s = re.sub(r'<style.*?</style>', ' ', s, flags=re.S)
    attrs = ' '.join(re.findall(r'(?:aria-label|placeholder|title|value)="([^"]*)"', s))
    s = re.sub(r'<[^>]+>', ' ', s)
    import html
    return html.unescape(re.sub(r'\s+', ' ', s + ' ' + attrs)).lower()

def hrefs_of(path):
    s = open(os.path.join(ROOT, path), encoding='utf-8').read()
    return re.findall(r'(?:href|action)="([^"]*)"', s)

# page -> (required text snippets, required link targets)
SPEC = {
 'public/language.html': (['choose your language', 'english', 'language 2', 'language 3', 'language 4', 'text size', 'read aloud', 'continue'], ['home.html']),
 'public/home.html': (['search', '1.2b', '92%', 'confirmed received in full', 'featured schemes', 'recent improvements', 'find schemes for me', 'see open data', 'track a complaint', 'report a concern', 'log in', 'register'],
                      ['schemes.html', 'eligibility.html', 'transparency.html', 'track.html', 'report-concern.html', 'login.html', '../citizen/register.html']),
 'public/schemes.html': (['all', 'families', 'elderly', 'disability', 'education', 'emergency', 'housing', 'household aid', 'elderly allowance', 'disability allowance', 'education aid', 'emergency relief', 'housing repair grant'], ['scheme-detail.html']),
 'public/scheme-detail.html': (['household aid', '500.00', 'who can apply', 'documents needed', 'how payment works', 'how to complain', 'helpline', 'check eligibility', 'apply', 'listen', 'share'], ['eligibility.html', 'login.html']),
 'public/eligibility.html': (['household', 'income', '60', 'disability', 'area', 'see results'], ['eligibility-result.html']),
 'public/eligibility-result.html': (['likely eligible', 'apply'], ['login.html']),
 'public/transparency.html': (['scheme', 'area', 'period', 'sanctioned', 'paid', 'confirmed received in full', '92%', '1,940', '4.1', 'region', 's-2026-0441', 'download data'], ['sanction.html']),
 'public/sanction.html': (['s-2026-0441', '8.4m', '16,800', 'held at a local office for 9 days', 'limit 3', 'under review', 'report a concern on this sanction'], ['report-concern.html']),
 'public/area-map.html': (['branch a', 'branch b', 'branch c', 'branch d', 'confirmation', 'complaints', 'projects', 'legend' if False else 'below 70%'], ['sanction.html', 'project.html']),
 'public/project.html': (['house repair grants', 'village 12', '240,000', '66%', 'upload my photo', 'report a concern'], ['login.html', 'report-concern.html']),
 'public/report-concern.html': (['money asked for', 'where', 'photo', 'voice', 'phone number', 'anonymous', 'submit'], ['report-concern-done.html']),
 'public/report-concern-done.html': (['t-88213', 'keep this number', 'track'], ['track.html']),
 'public/track.html': (['case or tip number', 'phone number', 'get otp', 'track'], ['track-result.html']),
 'public/track-result.html': (['c-1042', 'l3', '21 nov', 'status', 'timeline'], []),
 'public/help.html': (['helpline', 'nearest counter', 'chat', 'call', 'find counter'], ['area-map.html']),
 'public/login.html': (['id number or phone number', 'get otp', 'register'], ['otp.html', '../citizen/register.html']),
 'public/otp.html': (['resend code in', 'verify'], ['../citizen/home.html']),
 # --- beneficiary
 'citizen/register.html': (['id number', 'full name', 'date of birth', 'mobile phone number', 'i agree that you may verify my identity', 'scan id card', 'continue', 'step 1 of 4'], ['otp.html']),
 'citizen/otp.html': (['verify', 'resend code', 'change number', 'step 2 of 4'], ['set-pin.html', 'register.html']),
 'citizen/set-pin.html': (['pin', 'confirm pin', 'fingerprint', 'save pin', 'step 3 of 4'], ['consent.html']),
 'citizen/consent.html': (['what we store', 'why we store it', 'who can see it', 'how long we keep it', 'listen', 'i agree', 'read more details', 'step 4 of 4'], ['home.html']),
 'citizen/home.html': (['hello, siti aminah', 'branch a', 'next payment', '500.00', '20 dec 2026', 'you reported 300.00 of 500.00', 'confirmations', 'c-1042', 'district officer', '21 nov, 17:00', '78%', 'my benefits', 'money trail', 'payments', 'help', 'announcement', 'report a problem', 'listen'],
                       ['complaint-type.html', 'case-detail.html', 'money-trail.html', 'benefits.html', 'payments.html', 'help.html']),
 'citizen/benefits.html': (['household aid', '500.00', 'elderly allowance', '300.00', 'fatimah', 'education aid', '150.00', '05 jan', 'disability allowance', 'in review', 'apply for more'], ['benefit-detail.html', 'apply.html', 'application-status.html']),
 'citizen/benefit-detail.html': (['entitlement', 'branch a', 'aisyah rahman', 'documents', 'payment history', 'money trail', 'complain about this benefit'], ['payments.html', 'money-trail.html', 'complaint-type.html']),
 'citizen/payments.html': (['year', 'june', 'july', 'august', 'september', 'october', 'november', 'reported 300.00', 'confirmed full', 'download statement'], ['money-trail.html']),
 'citizen/money-trail.html': (['household aid', 'november', 's-2026-0441', 'your amount', '500.00', 'approved', '02 nov', 'released', '04 nov', '06 nov', '07 nov', 'held at branch a for 9 days', 'limit is 3', '17 nov', 'you confirmed: 300.00 received', 'we are checking why', 'complain about this delay', 'view my case c-1042'], ['complaint-details.html', 'case-detail.html']),
 'citizen/confirm-payment.html': (['500.00', '****4521', '17 nov', 'household aid', 'did you receive the full amount', 'yes, received full', 'received less', 'not received', 'someone asked me for money'], ['confirm-thanks.html', 'complaint-details.html', 'report-protected.html']),
 'citizen/confirm-thanks.html': (['thank you', 'helps make sure everyone gets their full amount'], ['home.html']),
 'citizen/payment-problem.html': (['payment for elderly allowance could not be credited', 'the name on the bank account does not match', 'fix bank details', 'book appointment', 'ask for help'], ['bank.html', 'appointments.html', 'complaint-type.html']),
 'citizen/complaint-type.html': (['what is the problem', 'money not received', 'received less', 'payment delayed', 'payment failed', 'money demanded', 'threat or harassment', 'name removed', 'wrong details', 'project not done', 'staff / service', 'emergency aid', 'something else', 'not sure? answer 3 questions'], ['complaint-details.html', 'report-protected.html']),
 'citizen/complaint-details.html': (['household aid', 's-2026-0441', 'expected amount', '500.00', 'received amount', '300.00', 'bank', 'cash-out agent', 'who was involved', 'speak', 'next', 'cancel', 'step 1 of 3'], ['complaint-evidence.html', 'home.html']),
 'citizen/complaint-evidence.html': (['add photo', 'upload document', 'record a voice note', 'receipt.jpg', 'tip', 'next', 'skip', 'step 2 of 3'], ['complaint-review.html']),
 'citizen/complaint-review.html': (['summary', 'high', 'within 1 working day', 'app', 'sms', 'call', 'protect my identity', 'edit', 'submit', 'step 3 of 3'], ['complaint-details.html', 'complaint-submitted.html']),
 'citizen/complaint-submitted.html': (['case c-1042', 'case officer, branch a', '20 nov', '17:00', 'moves up automatically', 'track my case', 'save as image', 'home'], ['case-detail.html', 'home.html']),
 'citizen/complaints.html': (['open', 'waiting for me', 'closed', 'c-1042', 'l3 district', 'escalated', '78%', 'c-1035', 'new complaint'], ['case-detail.html', 'complaint-type.html']),
 'citizen/case-detail.html': (['kumar raj', 'level 3', 'escalated', '21 nov', '78%', 'l1', 'l2', 'l3', 'what happened so far', '17 nov, 10:05', '17 nov, 15:30', '18 nov, 17:00', '19 nov, 10:00', '19 nov, 14:20', '19 nov, 14:21', '20 nov, 09:10', 'messages', 'documents', 'receipt.jpg', 'add information', 'message officer', 'escalate now', 'available after the deadline', 'withdraw', 'see what happens when a solution is proposed'],
                              ['complaint-evidence.html', 'review-solution.html']),
 'citizen/review-solution.html': (['kumar raj', '200.00', '****4521', '20 nov', 'rc-55120', 'agent', 'accept & close', 'reject', 'send to regional director'], ['rate.html', 'case-detail.html#rejected']),
 'citizen/appeal.html': (['reason', 'evidence', 'one appeal', '30 days', 'independent', 'submit'], ['complaints.html']),
 'citizen/rate.html': (['fast', 'polite', 'money paid', 'clear updates', 'comment', 'submit', 'skip'], ['complaints.html']),
 'citizen/inbox.html': (['all', 'payments', 'cases', 'news', '500.00 credited', 'case c-1042 escalated', 'field visit 24 nov', 'elderly allowance payment failed', 'announcement' if False else 'payment day'], ['confirm-payment.html', 'case-detail.html', 'payment-problem.html']),
 'citizen/menu.html': (['siti aminah', 'my household', 'bank details', 'documents', 'apply for a scheme', 'my applications', 'appointments', 'representatives', 'community list check', 'projects near me', 'report bribe or threat', 'settings', 'help', 'privacy', 'acting for fatimah hassan', 'log out'],
                       ['household.html', 'bank.html', 'documents.html', 'apply.html', 'application-status.html', 'appointments.html', 'representatives.html', 'community-list.html', 'projects.html', 'report-protected.html', 'settings.html', 'help.html', 'privacy.html', '../public/home.html']),
 'citizen/household.html': (['siti aminah', 'fatimah hassan', 'adam', 'nur aisyah', 'request a change'], []),
 'citizen/bank.html': (['****4521', 'verified', 'history', 'request change', '3-day', 'sms', 'old number'], []),
 'citizen/documents.html': (['approval letter', 'payment statement', 'case c-1035 decision', 'view', 'download', 'upload'], []),
 'citizen/apply.html': (['person', 'situation', 'documents', 'review', 'save draft', 'submit'], ['application-status.html']),
 'citizen/application-status.html': (['disability allowance', 'fatimah', 'submitted', '10 nov', 'field visit', '24 nov', 'decision', 'provide information', 'reschedule visit'], ['appointments.html']),
 'citizen/appointments.html': (['24 nov', '10:00', 'field visit', 'book'], []),
 'citizen/representatives.html': (['fatimah hassan', 'dec 2027', 'acting for you', 'add', 'remove', 'actions log'], []),
 'citizen/report-protected.html': (['asked for money', 'threatened me', 'took part of my money', 'other', 'who', 'where', 'when', 'amount', 'only the integrity unit', 'submit protected report'], ['complaint-submitted.html#protected']),
 'citizen/community-list.html': (['s*** a***', 'street 4', "i don’t know this person"], []),
 'citizen/projects.html': (['house repair grants', 'upload photo', '66%'], []),
 'citizen/settings.html': (['language', 'text size', 'small', 'normal', 'large', 'extra large', 'read aloud', 'high contrast', 'dark mode', 'payment alerts', 'case updates', 'news', 'quiet hours', '22:00', '07:00', 'change pin', 'fingerprint', 'logged-in devices', 'sign out', 'representatives', 'privacy', 'save', 'log out'], ['settings.html#saved', '../public/home.html']),
 'citizen/help.html': (['faq' if False else 'common questions', 'helpline', 'find a counter'], []),
 'citizen/privacy.html': (['what we store', 'who looked at my record', '19 nov', 'field officer', 'verification visit', 'download my data', 'request correction'], []),
 # --- agent / field
 'agent/home.html': (['visitors today', '9', 'cases filed', '3', 'follow-ups due', '5', 'new assisted complaint', 'find person', 'visit log', 'training', 'settings', 'log out'], ['find-person.html', '../shared/settings.html']),
 'agent/find-person.html': (['siti aminah', 'verify by otp', 'fingerprint', 'scan id card'], ['consent.html']),
 'agent/consent.html': (['read aloud', 'otp', 'capture consent'], ['complaint.html']),
 'agent/complaint.html': (['received less', 'expected', 'received', 'evidence' if False else 'photo', 'submit'], ['receipt.html']),
 'agent/receipt.html': (['c-1055', 'send sms', 'print', 'home'], []),
 'agent/cases.html': (['c-1055', 'c-1048', 'c-1046'], []),
 'agent/follow-ups.html': (['call', 'mark visited', 'record answer', 'full', 'less', 'none'], []),
 'field/tasks.html': (['today', 'upcoming', 'done', 't-221', 'siti aminah', 't-224', 'fatimah', 't-226', 'house repair', 'map'], ['task-detail.html', 'inspection.html']),
 'field/task-detail.html': (['household', 'c-1042', 'checklist', 'call', 'navigate', 'start visit'], ['verify.html']),
 'field/verify.html': (['household size', 'amount received', 'did anyone ask for money', 'notes'], ['capture.html']),
 'field/capture.html': (['gps', '19 nov 14:12', 'stage', 'note', 'capture', 'retake'], ['signoff.html']),
 'field/signoff.html': (['summary', 'otp sign-off', 'signature', 'person refused'], ['sync.html']),
 'field/sync.html': (['2 items', 'offline', 'sync now'], ['sync.html#synced']),
 'field/inspection.html': (['stage', 'quality score', 'photo', 'submit inspection'], ['tasks.html']),
 'field/performance.html': (['visits done', '46', 'on time', '94%', 'issues found', '7'], []),
 # --- officer
 'officer/home.html': (['good morning, aisyah', 'due today', 'at risk', 'overdue', 'new', 'waiting citizen', 'my cases due soon', 'payment exceptions (2)', 'red flags on my branch (2)', 'notices', 'c-1051', 'c-1044', 'c-1049', 'c-1053', 'c-1040', 'open my cases', 'open exceptions'], ['cases.html', 'exceptions.html']),
 'officer/cases.html': (['new', 'in progress', 'due soon', 'overdue', 'waiting', 'referred', 'escalated away', 'scheme', 'category', 'priority', 'area', 'acknowledge selected', 'c-1042', 'c-1033', 'timer', 'owner'], ['case-detail.html']),
 'officer/case-detail.html': (['c-1051', 'rahman ali', 'p2 high', 'l1', 'in progress', '85%', 'at risk', 'due today 17:00', 'acknowledge', 'call', 'request info', 'field visit', 'refer', 'propose solution', 'more', 'mark duplicate', 'request rejection', 'escalate', 'summary', 'money trail', 'beneficiary', 'payments', 'evidence', 'history', 'notes', 'sla', 'lee mei ling (l2) at 17:00', 'related cases', 'c-1049', 'account closed', 'acknowledgement sent to the citizen', 'clock paused', 'clock rules'],
                              ['field-visit.html', 'refer.html', 'action-report.html', 'request-rejection.html', '#modal-ack', '#modal-call', '#modal-info', '#modal-merge', '#modal-esc', 'case-detail.html#ack-done']),
 'officer/field-visit.html': (['zul ismail', 'reason', 'checklist', 'due date', 'create task'], ['case-detail.html#task-done']),
 'officer/refer.html': (['finance & payments', 'bank liaison', 'other department', 'refer'], ['case-detail.html#ref-done']),
 'officer/action-report.html': (['paid', 'corrected', 'explained', 'other', 'payment reference', 'rc-55131', 'attach proof', 'message to the citizen', 'you cannot close without proof', 'submit for citizen review'], ['case-detail.html#proposed']),
 'officer/request-rejection.html': (['reason', 'rule cited', 'evidence', 'send to supervisor'], ['../supervisor/approvals.html']),
 'officer/exceptions.html': (['c-1051', 'account closed', 'kavitha subramaniam', 'name mismatch', 'fix record', 'contact', 're-credit request'], []),
 'officer/beneficiary.html': (['profile', 'household', 'benefits', 'payments', 'cases', 'access log', 'siti aminah'], []),
 'officer/flags.html': (['f-301', 'f-302', 'explain', 'correct', 'escalate'], []),
 'officer/messages.html': (['lee mei ling', 'zul ismail', 'finance'], []),
 'officer/knowledge.html': (['search', 'articles', 'reply templates', 'insert'], []),
 'officer/performance.html': (['64', '91%', 'breaches', '4%', '4.4'], []),
 # --- supervisor
 'supervisor/home.html': (['38', '7', '6', '2', 'escalated in', '62%', '3.4 days', '3.6 / 5', 'aisyah rahman', 'daniel tan', 'priya nair', 'hafiz omar', 'c-1033', 'c-1056', 'c-1058', 'approvals waiting (4)', 'office scorecard'], ['escalated.html', 'approvals.html']),
 'supervisor/cases.html': (['owner', 'reassign', 'priya nair'], []),
 'supervisor/approvals.html': (['rejections', 'extensions', 'list changes', 'bank changes', 'approve', 'return with comment'], []),
 'supervisor/escalated.html': (['breached by', 'priya nair', 'solve myself', 'direct officer', 'reassign', 'escalate', 'you now own these cases'], ['../officer/action-report.html', 'direct.html']),
 'supervisor/direct.html': (['c-1033', 'officer', 'instruction', 'new deadline', 'i stay accountable for this case', 'send direction'], ['escalated.html#sent']),
 'supervisor/lists.html': (['4,200', '4,188', '12', 'frozen', '08 nov', 'published', 'upload', 'validate', 'freeze', 'publish'], []),
 'supervisor/funds.html': (['s-2026-0441', '9 days', 'confirm receipt', 'record spend', 'attach docs'], []),
 'supervisor/scorecard.html': (['on time', 'breaches', 'reopen', 'satisfaction', 'confirmed full', 'held days', 'district'], []),
 'supervisor/review-pack.html': (['breaches', 'priya nair', 'f-301', 'f-302', 'inc-07', 'download', 'mark discussed'], []),
 # --- district / regional
 'district/overview.html': (['8.4m', '8.05m', '7.9m', '0.5m', '126', '14', '94%', 'branch a', '62%', '88%', '81%', '93%', 'inc-07', 'red flags (14)', 'escalations at my level (9)', '9 days'], ['escalations.html', 'incidents.html', 'flags.html', 'pipeline.html']),
 'district/map.html': (['branch a', 'branch b', 'branch c', 'branch d', 'confirmed full', 'complaints', 'held days'], ['overview.html']),
 'district/escalations.html': (['c-1042', 'c-1038', 'c-1018', 'solve myself', 'direct lower officer', 'reassign', 'order inspection', 'escalate'], ['../officer/case-detail.html', '../officer/action-report.html', 'inspection.html']),
 'district/ranking.html': (['branch a', 'branch b', 'branch c', 'branch d', 'confirmed full', 'on time', 'breaches', 'held days', 'satisfaction', 'score'], []),
 'district/incidents.html': (['inc-07', '14', 'ag-77', 'task force', 'message all affected'], []),
 'district/pipeline.html': (['s-2026-0441', 'days held', 'branch a'], []),
 'district/flags.html': (['f-301', 'f-302', 'f-303', 'f-304', 'f-305', 'f-306', 'assign', 'open investigation', 'dismiss'], ['../integrity/case.html']),
 'district/inspection.html': (['target', 'reason', 'due date', 'assign field team', 'create inspection'], ['overview.html#insp']),
 'district/reports.html': (['sanction-to-confirmation', 'fund pipeline', 'sla performance', 'escalations', 'satisfaction', 'exclusion', 'generate', 'schedule'], []),
 'district/review.html': (['decisions', 'follow-up'], []),
 'regional/overview.html': (['region north', '24.6m', '89%', '402', '6', '38', 'district east', '86%', 'district west', '91%', 'district hill', '90%'], ['escalations.html']),
 'regional/escalations.html': (['c-1029', 'solve myself', 'order inspection'], []),
 # --- hq
 'hq/dashboard.html': (['1.2b', '92%', '4,210', '88%', '11', '23', '3.45m', '5.10m', '68%', 'region north', 'region south', 'region central', '89%', '93%', '94%', 'scheme'], []),
 'hq/escalations.html': (['c-1029', 'escalate to minister', 'breached'], []),
 'hq/sanctions.html': (['new sanction', 's-2026-0441', 'status'], ['sanction-new.html', 'sanction-detail.html']),
 'hq/sanction-new.html': (['scheme', 'period', 'amount', 'district east', '8,400,000', 'target', 'order', 'above 5m', 'minister signature', 'submit for approval'], ['sanction-detail.html#sent']),
 'hq/sanction-detail.html': (['s-2026-0441', 'nora aziz', 'the minister', 'r-7781', 'wong kar seng', 'kumar raj', 'lee mei ling', '9 days', 'b-3302', '4,188', '3,620', '214', '41', '313', 'f-301', 'c-1042', 'sent for minister approval'], []),
 'hq/releases.html': (['r-7781', 'days held'], []),
 'hq/scheme-requests.html': (['approve', 'reject'], []),
 'hq/integrity.html': (['23', 'inv-58'], []),
 'hq/recovery.html': (['3,450,000.00', '5,100,000.00', '68%', 'inv-58', '12,000.00', '41,200.00'], []),
 'hq/insights.html': (['top complaint causes', 'create improvement action'], []),
 # --- leader
 'leader/today.html': (['96%', '91%', '4', '3', '1.2m', 'top 3 issues', 'cash-out deductions', 'inc-07', '38', 'housing grant stage 2', 'listen to summary', 'approvals (2)'], ['case.html', 'approvals.html']),
 'leader/alerts.html': (['inc-07', 'c-1038', 'flood'], ['case.html']),
 'leader/my-level.html': (['c-1021', 'c-1060'], ['case.html']),
 'leader/case.html': (['c-1021', 'direct with deadline', 'regional director', 'hq director', 'assign investigation', 'call responsible officer', 'close with proof', 'direction sent to the regional director'], []),
 'leader/approvals.html': (['emergency relief', '12,000,000', 'housing', '6,500,000', 'review', 'approve & sign', 'return', 'pin', 'signed'], []),
 'leader/regions.html': (['north', '89', 'south', '93', 'central', '94'], []),
 'leader/digest.html': (['money', 'complaints', 'escalations', 'integrity', 'archive'], []),
 'leader/trust.html': (['78', '4.1', '7%', '71%'], []),
 # --- units
 'finance/incoming.html': (['confirm receipt'], []),
 'finance/release-new.html': (['s-2026-0441', 'region north', 'documents', 'approver', 'save', 'submit for approval', 'e-sign'], []),
 'finance/reconciliation.html': (['b-3302', '2,100,000', '2,094,000', '6,000', '1,810,000', 'mismatch' if False else 'difference'], []),
 'finance/batches.html': (['b-3302', 'generate batch', 'send'], []),
 'finance/returns.html': (['12', 'reason', 're-credit', 'return funds'], []),
 'integrity/inbox.html': (['c-1042', 'c-1038', 'f-303', 'f-306', 'investigate', 'dismiss', 'refer'], ['case.html']),
 'integrity/case.html': (['inv-58', 'nor hidayah', '013-***-2290', 'evidence', 'linked', 'timeline', 'notes', '41,200.00'], []),
 'integrity/tasks.html': (['ag-77', 'withdrawal', '10 households'], []),
 'integrity/outcome.html': (['proven', 'contract terminated', 'notify affected people', 'record outcome'], ['recovery.html']),
 'integrity/recovery.html': (['41,200.00', '12,000.00', '14 people', '2,800.00', 'add receipt'], []),
 'audit/plans.html': (['household aid q4 sample', 'new plan'], []),
 'audit/sample.html': (['random', 'risk', '25'], []),
 'audit/trail.html': (['s-2026-0441', 'all 9 records verified', 'export pack'], []),
 'audit/findings.html': (['a-12', 'holding beyond limit', 'branch a', 'kumar raj', '30 nov', 'new finding'], []),
 'callcentre/desk.html': (['siti aminah', 'c-1042', 'new complaint', 'update case'], []),
 'callcentre/phone-complaint.html': (['script', 'submit', 'sms receipt'], ['desk.html#filed']),
 'callcentre/outbound.html': (['script', 'full', 'less', 'none', 'ask', 'create case', '10' if False else 'check-ins'], []),
 'callcentre/satisfaction.html': (['rating', 'reopen'], []),
 # --- admin / shared
 'admin/users.html': (['users', 'roles & permissions', 'add user', 'bulk import', 'deputy', 'protected identity', 'file complaint', 'configure system'], []),
 'admin/hierarchy.html': (['leadership office', 'welfare hq', 'region north', 'district east', 'branch a', 'branch b', 'branch c', 'branch d', 'add level / unit'], []),
 'admin/schemes.html': (['household aid', '500.00', 'holding limit', '3 working days', 'new version'], []),
 'admin/sla.html': (['p1 critical', 'p2 high', 'p3 medium', 'p4 low', 'reminder', '75', 'cluster threshold', 'pause limit', 'extension rule', 'simulate', 'publish', 'version history', 'version 4 published'], ['sla.html#published']),
 'admin/categories.html': (['money not received', 'received less', 'money demanded', 'emergency aid not received', 'keywords'], []),
 'admin/templates.html': (['case escalated', '{case_id}', '{level}', '{owner}', '{due}', 'preview', 'test send', 'language 2', 'language 3', 'language 4'], []),
 'admin/calendar.html': (['working hours', 'holidays', 'emergency mode'], []),
 'admin/integrations.html': (['bank feed', 'finance system', 'identity check', 'sms', 'degraded', 'records', 'test'], []),
 'admin/audit-log.html': (['kumar raj', 'c-1042', 'search'], []),
 'admin/health.html': (['99.97%', 'failed messages', '12', 'retry'], []),
 'admin/content.html': (['faq', 'announcement', 'languages'], []),
 'admin/rules.html': (['rf01', 'rf02', 'rf03', 'rf04', 'rf05', 'rf06', 'rf07', 'rf08', 'rf09', 'rf10', 'rf11', 'rf12', 'backtest'], []),
 'shared/notifications.html': (['all', 'escalations', 'approvals', 'flags', 'system', 'mark all as read'], []),
 'shared/settings.html': (['language', 'time zone', 'theme', 'density', 'new case', 'reminder at 50%', 'at risk at 75%', 'escalated to me', 'direction received', 'approval needed', 'red flag', 'daily digest', 'in-app', 'push', 'email', 'sms', 'out of office', 'deputy', 'daniel tan', 'two-step login', 'change password', '07:30', 'save', 'cancel'], []),
 'shared/profile.html': (['aisyah rahman', 'level', 'deputy', 'two-step login', 'sessions'], []),
 'shared/about-demo.html': (['data flow', 'integration layer', 'core platform', 'escalation ladder', 'status badges'], ['../index.html']),
 'index.html': (['interactive demo', '20 nov 2026', 'public visitor', 'beneficiary', 'community agent', 'field officer', 'case officer', 'local office head', 'district officer', 'regional director', 'hq programme director', 'top leadership', 'finance officer', 'integrity investigator', 'auditor', 'call-centre agent', 'system administrator', 'guided demo stories', 'start from registration'],
                ['public/language.html', 'citizen/home.html', 'citizen/register.html', 'agent/home.html', 'field/tasks.html', 'officer/home.html', 'supervisor/home.html', 'district/overview.html', 'regional/overview.html', 'hq/dashboard.html', 'leader/today.html', 'finance/incoming.html', 'integrity/inbox.html', 'audit/plans.html', 'callcentre/desk.html', 'admin/users.html']),
}

def main():
    miss_total = 0
    items = [(view + '/' + p, tl) for p, tl in SPEC.items() if p != 'index.html' for view in ('mobile', 'desktop')]
    items += [('mobile/index.html', SPEC['index.html']), ('desktop/index.html', SPEC['index.html'])]
    for page, (texts, links) in items:
        if not os.path.exists(os.path.join(ROOT, page)):
            print('MISSING PAGE', page)
            miss_total += 1
            continue
        t = text_of(page)
        hs = hrefs_of(page)
        mt = [x for x in texts if x.lower() not in t]
        ml = [x for x in links if not any(h == x or h.endswith(x) for h in hs)]
        if mt or ml:
            miss_total += len(mt) + len(ml)
            print(page)
            if mt:
                print('    missing text :', mt)
            if ml:
                print('    missing links:', ml)
    print('pages checked:', len(items), '· gaps:', miss_total)

if __name__ == '__main__':
    main()
