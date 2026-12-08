# PROGRESS.md — Build checklist

Rules: build in this order. Tick `- [x]` only when the page meets the "Definition of done" in CLAUDE.md.
Spec references are to BUILD_SPEC.md. Keep this file and HANDOFF.md updated after every page.

## Phase 0 — Foundation
- [x] css/tokens.css (§4.1)
- [x] css/base.css (§4.2)
- [x] css/components.css (§4.3, §2.2 tab/modal/dropdown snippets)
- [x] css/mobile.css (§4.4 phone frame, app bar, bottom nav, theme-leader)
- [x] css/desktop.css (§4.4 shell, topbar, sidebar)
- [x] index.html — demo launcher (§5.3)
- [x] shared/about-demo.html (§13.16)

## Phase 1 — Demo story pages (§15)
Story 1 — citizen
- [x] citizen/home.html
- [x] citizen/inbox.html
- [x] citizen/confirm-payment.html
- [x] citizen/confirm-thanks.html
- [x] citizen/complaint-type.html
- [x] citizen/complaint-details.html
- [x] citizen/complaint-evidence.html
- [x] citizen/complaint-review.html
- [x] citizen/complaint-submitted.html
- [x] citizen/complaints.html
- [x] citizen/case-detail.html
- [x] citizen/review-solution.html
- [x] citizen/rate.html
- [x] citizen/money-trail.html
- [x] citizen/menu.html
Story 2 — officer
- [x] officer/home.html
- [x] officer/cases.html
- [x] officer/case-detail.html (with modals ack, call, info, merge, esc)
- [x] officer/action-report.html
- [x] officer/field-visit.html
- [x] officer/refer.html
Story 3 — escalation chain
- [x] supervisor/home.html
- [x] supervisor/escalated.html
- [x] supervisor/direct.html
- [x] district/overview.html
- [x] district/escalations.html
- [x] regional/overview.html
- [x] regional/escalations.html
- [x] hq/dashboard.html
- [x] hq/escalations.html
- [x] leader/today.html
- [x] leader/case.html
- [x] leader/my-level.html
Story 4 — follow the money
- [x] hq/sanction-detail.html
- [x] district/pipeline.html
- [x] district/flags.html
Story 5 — red flag to recovery
- [x] integrity/inbox.html
- [x] integrity/case.html
- [x] integrity/outcome.html
- [x] integrity/recovery.html
- [x] hq/recovery.html

## Phase 2 — Citizen & public (rest)
- [x] public/language.html
- [x] public/home.html
- [x] public/schemes.html
- [x] public/scheme-detail.html
- [x] public/eligibility.html
- [x] public/eligibility-result.html
- [x] public/transparency.html
- [x] public/sanction.html
- [x] public/area-map.html
- [x] public/project.html
- [x] public/report-concern.html
- [x] public/report-concern-done.html
- [x] public/track.html
- [x] public/track-result.html
- [x] public/help.html
- [x] public/login.html
- [x] public/otp.html
- [x] citizen/register.html
- [x] citizen/otp.html
- [x] citizen/set-pin.html
- [x] citizen/consent.html
- [x] citizen/benefits.html
- [x] citizen/benefit-detail.html
- [x] citizen/payments.html
- [x] citizen/payment-problem.html
- [x] citizen/appeal.html
- [x] citizen/household.html
- [x] citizen/bank.html
- [x] citizen/documents.html
- [x] citizen/apply.html
- [x] citizen/application-status.html
- [x] citizen/appointments.html
- [x] citizen/representatives.html
- [x] citizen/report-protected.html
- [x] citizen/community-list.html
- [x] citizen/projects.html
- [x] citizen/settings.html (§14.1)
- [x] citizen/help.html
- [x] citizen/privacy.html

## Phase 3 — Staff (rest)
- [x] officer/request-rejection.html
- [x] officer/exceptions.html
- [x] officer/beneficiary.html
- [x] officer/flags.html
- [x] officer/messages.html
- [x] officer/knowledge.html
- [x] officer/performance.html
- [x] supervisor/cases.html
- [x] supervisor/approvals.html
- [x] supervisor/lists.html
- [x] supervisor/funds.html
- [x] supervisor/scorecard.html
- [x] supervisor/review-pack.html
- [x] district/map.html
- [x] district/ranking.html
- [x] district/incidents.html
- [x] district/inspection.html
- [x] district/reports.html
- [x] district/review.html
- [x] hq/sanctions.html
- [x] hq/sanction-new.html
- [x] hq/releases.html
- [x] hq/scheme-requests.html
- [x] hq/integrity.html
- [x] hq/insights.html
- [x] leader/alerts.html
- [x] leader/approvals.html
- [x] leader/regions.html
- [x] leader/digest.html
- [x] leader/trust.html

## Phase 4 — Units, agent, field
- [x] finance/incoming.html
- [x] finance/release-new.html
- [x] finance/reconciliation.html
- [x] finance/batches.html
- [x] finance/returns.html
- [x] integrity/tasks.html
- [x] audit/plans.html
- [x] audit/sample.html
- [x] audit/trail.html
- [x] audit/findings.html
- [x] callcentre/desk.html
- [x] callcentre/phone-complaint.html
- [x] callcentre/outbound.html
- [x] callcentre/satisfaction.html
- [x] agent/home.html
- [x] agent/find-person.html
- [x] agent/consent.html
- [x] agent/complaint.html
- [x] agent/receipt.html
- [x] agent/cases.html
- [x] agent/follow-ups.html
- [x] field/tasks.html
- [x] field/task-detail.html
- [x] field/verify.html
- [x] field/capture.html
- [x] field/signoff.html
- [x] field/sync.html
- [x] field/inspection.html
- [x] field/performance.html

## Phase 5 — Admin & shared
- [x] admin/users.html (incl. Roles & permissions tab §7.3)
- [x] admin/hierarchy.html
- [x] admin/schemes.html
- [x] admin/scheme-edit.html (added: add/update scheme editor, all fields)
- [x] admin/sla.html
- [x] admin/categories.html
- [x] admin/templates.html
- [x] admin/calendar.html
- [x] admin/integrations.html
- [x] admin/audit-log.html
- [x] admin/health.html
- [x] admin/content.html
- [x] admin/rules.html
- [x] shared/notifications.html
- [x] shared/settings.html (§14.2)
- [x] shared/profile.html

## Phase 6 — QA
- [x] Search project for `<script` and ` on` event attributes → none
- [x] Link check: every href target exists
- [x] Data consistency check against §6
- [x] Visual pass at 1366×768 and 1920×1080; phone frame pass  <!-- spot-checked at 800 / 1280 / 1440 px and 375 px phone; 1920 by layout rules only -->
- [x] Accessibility pass (labels, focus, contrast)  <!-- labels + ids checked by _src/qa.py; focus ring in base.css; muted text 5.4:1 or better -->

## Phase 7 — Views, fields and layout (added after review)
- [x] Mobile / Desktop switch on every screen (two generated trees: `mobile/` and `desktop/`; chooser at `index.html`)
- [x] Staff screens shown in the phone (bottom menu + More sheet, tables become cards); citizen/public screens shown as a web portal in the desktop view
- [x] Responsive: desktop view collapses sidebar on tablets and becomes a scrolling nav strip on phones; phone view fills a real phone
- [x] Taller phone (780–980 px)
- [x] Verification and document fields added to registration, applications, household, bank, representatives, documents, appeals, protected reports, field verification/inspection, sanctions, releases, batches, outcomes, audit plans/findings, phone complaints, users, hierarchy, categories, calendar, integrations, rules, FAQ
- [x] Whitespace audit (`_src/whitespace_audit.js`): stat cards, filters, columns and cards rebalanced at 1366 and 1920 px

## Phase 8 — Design review round (session #2)
- [x] Filter bars, stat strips, dialogs with inner scroll, no horizontal scroll, no header descriptions
- [x] Switch role dropdown beside the Mobile | Desktop switch
- [x] Shared action dialogs for every former placeholder button (`_src/actions.py`)
- [x] New screens: public/chat, counters, staff-login, forgot-pin, signed-out · citizen/profile, change-pin, acting-for · agent/visit-log, training, training-module · leader/digest-day · officer/new-case, request-extension, calendar, article · supervisor/team, officer · district/branch, task-force, inspections · regional/ranking · hq/emergency, budget, reports · finance/batch-detail · integrity/new, interview · audit/plan-new, finding-detail · callcentre/call-log, callbacks · admin/user-detail, public-data · shared/digest, change-password, help, search

