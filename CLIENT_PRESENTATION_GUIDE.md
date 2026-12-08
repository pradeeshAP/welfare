# WelfareTrack — detailed presentation guide

A complete explanation of the interactive demo, written so you can walk a client through it: what each role is for, what every screen shows, what the person does there, and where it leads.

---

## 1. The idea in one page

**Problem.** Government welfare money passes through many offices between the top approval and the person who should receive it. At every step it can be delayed, reduced, diverted or stopped, and the person usually cannot see where it is, or make anyone act quickly.

**Purpose of WelfareTrack.** Make sure every sanctioned amount reaches every person in full, and that every complaint keeps rising through the hierarchy until it is solved.

**Three jobs**
1. **Track every amount.** Each approval gets a Sanction ID. Every movement of money (release, transfer to the next office, payment to the bank) is recorded with the amount, date, the officer who did it and a digital approval. The person sees this as a **money trail**.
2. **Make complaints easy.** After every payment the person taps *Received full*, *Received less* or *Not received*. They can also file a guided complaint, or be helped by a community agent, a counter or the call centre.
3. **Guarantee a fast solution.** Every complaint has exactly one named owner and one deadline. If the deadline passes, the case moves up to the owner's boss with a shorter deadline, and this repeats through six levels up to top leadership.

**What makes it different**
- The person is the one who confirms that money arrived. Officers cannot close a case on their own.
- A case cannot be marked "paid" without proof (a payment reference).
- Problems are found by the system too, not only by complaints (red flags).
- Misused money is tracked until it is recovered and returned to people.

---

## 2. How the demo is organised

**Start page (`index.html`).** The client first chooses how to see the screens:
- **Mobile view:** every screen sits inside a phone frame with a status bar and a bottom menu. Staff screens are adapted for a phone (stacked cards, a "More" menu). On a real phone the frame disappears and the app fills the screen.
- **Desktop view:** every screen is full size with a side menu and top bar. Citizen and public screens appear as a web portal. The layout adapts to tablets and small windows.

A **Mobile | Desktop** switch on every screen changes the view without losing your place.

**Launcher page (role switcher).** It has these sections:
- **Guided demo stories:** five click paths that tell the whole story (see section 4).
- **Citizens and public:** Public visitor, Beneficiary, Community agent.
- **Field and front line:** Field officer, Case officer, Call-centre agent.
- **Management levels:** Office head, District officer, Regional director, HQ director, Top leadership.
- **Units and administration:** Finance officer, Integrity investigator, Auditor, System administrator.
- **The escalation ladder:** a diagram of the six levels and the time each gets.

Each role card shows the person's name, level, one-line purpose and an *Open view* button. The Beneficiary card also has *Start from registration*.

**Fixed demo facts.** All data is example data and is the same everywhere: beneficiary **Siti Aminah**, case **C-1042**, sanction **S-2026-0441** (Household Aid, November, District East, 8,400,000.00 for 16,800 households), demo date **Thursday 20 November 2026**. Nothing is sent anywhere; buttons only move you between screens.

**Colour and label legend** (also on the *About this demo* screen): New = blue, In progress = navy, Waiting for citizen = grey, Escalated = orange with an arrow and level, Overdue = red, Resolution proposed = teal, Closed = green. Priority tags P1 Critical to P4 Low. Every status also has an icon and text, so colour is never the only signal.

---

## 3. Core ideas to explain first

| Term | Meaning |
|---|---|
| **Scheme** | A welfare benefit, for example Household Aid 500.00 monthly. |
| **Sanction (S-ID)** | Official approval of an amount for a scheme, area and period. |
| **Hop / money trail** | One movement of money from one office to the next. The list of hops is the trail, shown to the person and to officers. |
| **Confirmation** | The person's answer after a credit: full, less or none. |
| **Case (C-ID)** | A complaint. Always has one owner, a level and a deadline. |
| **Level L1–L6** | Position in the hierarchy: Case officer, Office head, District, Region, HQ, Top leadership. |
| **Escalation** | A case moving up to a higher level, automatically or by request. |
| **Red flag** | An automatic warning that something looks wrong. |
| **Proof** | Evidence needed to propose a solution (payment reference, document, rule cited). |
| **Protected identity** | A person who reports a bribe or threat is hidden from everyone except the Integrity Unit. |

**Priorities and time allowed (working days)**

| Priority | Examples | Acknowledge | L1 | L2 | L3 | L4 | L5 | L6 |
|---|---|---|---|---|---|---|---|---|
| P1 Critical | money demanded, threat, fraud, emergency | 2 hours | skip | skip | 1 day + Integrity | 1 | 1 | live alert, daily |
| P2 High | not received, received less, wrongly removed | 1 day | 3 | 2 | 2 | 1 | 1 | daily review |
| P3 Medium | delay, failed payment, project, service | 1 day | 5 | 3 | 3 | 2 | 2 | weekly review |
| P4 Low | wrong details, information | 2 days | 7 | 5 | 5 | stops | – | – |

**Timer bar on every case:** green 0–50% (on track), orange 50–75% (reminder sent), red 75–100% (at-risk alert to owner and boss), at 100% the case escalates automatically.

**Key escalation rules (shown in the app):**
- Reminder at 50%, at-risk alert at 75%, automatic escalation at 100%.
- A person who rejects a solution sends the case up a level, never back to the same officer.
- The person can press *Escalate now* only after the deadline has passed.
- A critical category (money demanded, threat, fraud) skips straight to District plus the Integrity Unit and notifies HQ and the Minister.
- 10 or more similar complaints in 7 days create an **incident** at District.
- A third complaint about the same issue raises priority by one and starts one level higher.
- The clock pauses only while waiting for the person (maximum 7 days). One extension per level, up to 50% of that level's time, with a reason that the person can see.
- A breach stays on the officer's record even if the case is solved later. A higher level cannot send a case back down to restart the clock.

---

## 4. The five guided stories

**Story 1 — "Money reached me, but not all of it" (citizen).**
Inbox shows "500.00 credited — please confirm" → *Confirm payment* shows the amount, masked bank account and date → the citizen taps *Received less* and enters 300.00 → complaint details are pre-filled with the payment (Household Aid, November, S-2026-0441) → evidence (receipt photo) → review (priority High, answer within 1 working day, contact preference, "protect my identity") → submit → **Case C-1042** with owner and deadline → the case page shows the full timeline: filed, acknowledged, reminder, at-risk alert, field visit, then *escalated automatically* to the District officer because the visit found an agent kept 200.00 (money demanded). *Message to show:* the person never had to chase anyone.

**Story 2 — "The officer's day" (case officer).**
Home shows what is due today → *My cases* → open case C-1051 (Rahman Ali, 500.00 not received, bank says account closed) → *Acknowledge* previews and sends a message to the person → *Propose solution* (action report) requires a payment reference such as RC-55131 and a proof document → submitted for the citizen to review. *Message to show:* the officer is guided, and cannot close a case without proof.

**Story 3 — "Nobody can sit on a complaint" (escalation chain).**
Office head sees three cases that Level 1 missed, with *breached by* shown → *Direct officer* sends a written instruction with a new deadline (the head stays accountable) → the same pattern repeats at District, Regional, HQ and finally the Minister, where the full chain shows who missed what. *Message to show:* every case always has an owner, and leaders see problems early.

**Story 4 — "Follow the money" (sanction trail).**
HQ sanction page for S-2026-0441 shows all 12 steps with names, dates and signatures → District **fund pipeline** shows Branch A held 2,100,000.00 for 9 days against a limit of 3 → **red flags** page shows F-301 (money held too long) → the citizen's own money trail shows the same delay in plain words. *Message to show:* the same truth is visible to the person and to every level.

**Story 5 — "From red flag to recovery" (integrity).**
District red flags (F-303, many withdrawals at one agent) → Integrity inbox → investigation INV-58 → record outcome (proven, agent terminated) → recovery (41,200.00 determined, 12,000.00 recovered, re-credited to 14 people) → HQ recovery tracker (3.45M of 5.10M, 68%) → the Minister's *Today* screen shows money recovered this month. *Message to show:* detection is not enough; the app follows money all the way back to people.

---

## 5. Citizens and public (phone screens)

### 5.1 Public visitor — no login
Purpose: let anyone understand the programme, check if they may qualify, see public numbers, and report problems safely.
- **Language** — choose one of four languages, text size slider, read-aloud switch. First screen so that low-literacy users are included.
- **Public home** — search, "this year: 1.2B paid, 92% confirmed received in full", featured schemes, a small area map, recent improvements, and a red *Report a concern* button always visible.
- **Schemes and scheme detail** — six schemes with amount and who can apply; detail shows eligibility, documents, how payment works, how to complain, helpline, *Check eligibility*, *Apply*, *Listen*, *Share*.
- **Eligibility check and result** — five short questions (household size, income band, anyone 60+, disability, area) → matching schemes marked "Likely eligible". Answers are not stored.
- **Open data** — sanctioned, paid, confirmed in full (92%), complaints this month, average days to resolve, bar chart by region, recent sanctions.
- **Sanction page** — an anonymised money trail of one sanction, including "held at a local office for 9 days (limit 3) — under review".
- **Area map** — Branch A–D coloured by confirmation rate, complaints or held days, plus project pins.
- **Project page** — budget, stage photos with date and GPS, progress percentage.
- **Report a concern** — type, place, description, photo or voice, optional phone. Can be anonymous. Returns a tip number (T-88213).
- **Track** — enter a case or tip number and phone code → public status and timeline without names.
- **Help** — FAQ, helpline, nearest counters, chat assistant.
- **Log in / Register** — ID or phone plus a one-time code.

### 5.2 Beneficiary (Siti Aminah)
Purpose: see what I should receive, confirm what I received, and get a problem solved without chasing.
- **Registration (4 steps)** — identity details, address, household, work and income, ID photos and selfie; phone code; PIN with optional fingerprint; plain-language privacy consent (what we store, why, who sees it, how long).
- **Home** — next payment (500.00 on 20 Dec), the November result ("you reported 300.00 of 500.00"), an open complaint card with timer and level, quick tiles, announcements, and an always-visible red *Report a problem*.
- **My benefits and benefit detail** — Household Aid 500.00, Elderly Allowance 300.00 (for her mother, Siti is the representative), Education Aid 150.00; applications in progress; entitlement, office, officer and documents.
- **Payments** — month-by-month list with expected, credited and her confirmation.
- **Money trail** — a timeline from sanction to her bank: approved, released, region, district, branch (held 9 days, limit 3 — shown as a problem), paid, and "you confirmed 300.00".
- **Confirm payment** — four big buttons: *Received full*, *Received less*, *Not received*, *Someone asked me for money*.
- **Payment problem** — plain-language reason for a failed payment and three steps to fix it, with nearest help points.
- **New complaint (4 screens)** — 12 icon tiles → details (pre-filled payment, expected vs received, where, who) → evidence (photo, document, voice) → review. Money-demanded and threat tiles go to the protected report.
- **Submitted** — case number, owner, answer-by time, and what happens next, including that the case moves up automatically if not solved in time.
- **My complaints and case page** — tabs Open, Waiting for me, Closed. The case page shows who owns it now, the escalation ladder, every event with times, messages, documents, and buttons to add information, message the officer, or *Escalate now* (available only after the deadline).
- **Review solution and rate** — see what was done with proof (for example 200.00 re-credited, reference RC-55120), accept or reject; rating with quick tags.
- **Appeal** — once, within 30 days, reviewed independently.
- **Inbox** — payments, case updates, news.
- **Me menu** — household, bank details (changes have a 3-day safety wait with an SMS to the old number), documents, apply for a scheme and track the application (checks, field visit, decision), appointments, representatives (family members who act for them, with consent and a log), community list check, projects near me, report bribe or threat, settings (language, text size, read aloud, high contrast, notifications, quiet hours, security), help assistant, privacy (what is stored, who viewed my record).
- **Sees only:** their own household, benefits, payments, trail and cases. Never other people's data or officer notes.

### 5.3 Community agent (Mary Joseph)
Purpose: include people without phones. *Home* shows visitors today, cases filed, follow-ups due. *Find person* → verify by OTP, fingerprint or ID scan → *Consent* read aloud and confirmed by the person's own OTP → *Assisted complaint* → *Receipt* with case number and SMS to the person. *My cases* and *Follow-ups* list people who have not confirmed their payment, with *Call*, *Mark visited* and *Record answer*.

---

## 6. Field and front line — Level 1

### 6.1 Field officer (Zul Ismail, phone, works offline)
- **Tasks and map** — Today, Upcoming, Done; each task shows the person or project and reason.
- **Task detail** — household, why the visit, linked case, checklist preview, *Call*, *Navigate*, *Start visit*.
- **Verification** — identity sighted, address and household, living conditions and income, how much cash was received, whether anyone asked for money, outcome.
- **Photo evidence** — camera with GPS and time stamp, stage and note.
- **Sign-off** — summary shown to the person; OTP, signature, or "person refused".
- **Sync** — items saved on the phone and uploaded when back online (kept for up to 7 days).
- **Project inspection** — stage checklist, quality score, issues, photos, recommended action.
- **Performance** — visits done, on-time rate, issues found.

### 6.2 Case officer (Aisyah Rahman)
Purpose: first owner of every complaint; solve it with proof before the timer ends.
- **Home** — due today, at risk, overdue, new, waiting; cases due soon with timers; payment exceptions; red flags on her branch; notices.
- **My cases** — tabs: New, In progress, Due soon, Overdue, Waiting, Referred, Escalated away; filters; acknowledge several at once.
- **Case file** — header with priority, level, status and a timer; action bar (*Acknowledge*, *Call*, *Request info*, *Field visit*, *Refer*, *Propose solution*, and a *More* menu with mark duplicate, request rejection, escalate). Tabs: Summary, Money trail, Beneficiary, Payments, Evidence, History, Notes. A side box shows the SLA and who the case escalates to next, and when.
- **Action screens** — field-visit request, referral to Finance or a bank team (with its own timer), action report with payment reference and proof, request for rejection (needs the office head's approval).
- **Payment exceptions** — failed payments and reasons (account closed, name mismatch) with *Fix record*, *Contact*, *Re-credit request*.
- **Beneficiary record, red flags, messages, knowledge base, performance** — access to a person's full record (every view is logged), flags with *Explain / Correct / Escalate*, internal chat, reply templates, personal on-time rate and breaches.
- **Cannot see:** protected identities or other branches.

### 6.3 Call-centre agent (Ahmad Faizal)
*Call desk* finds the caller and shows open cases. *Phone complaint* has a script beside the form (verify identity with a code, listen, ask the key questions, read out the case number). *Check-in calls* are a random sample of paid people asked "did you receive the full amount? did anyone ask for money?" — answers can create cases. *Satisfaction calls* sample closed cases and can reopen them.

---

## 7. Management levels

### 7.1 Office head, Level 2 (Lee Mei Ling, Branch A)
- **Home** — open cases, due today, at risk, overdue, escalated in; confirmed-full rate and average resolve time; team workload bar chart; at-risk list; approvals waiting.
- **All office cases** — every case in the branch with owner; *Reassign* with officer load shown.
- **Approvals** — four tabs: rejections, extensions, beneficiary-list changes, bank changes; *Approve* or *Return with comment*.
- **Escalated to me** — cases Level 1 missed, with *breached by*. Actions: *Solve myself*, *Direct officer*, *Reassign*, *Escalate*. A banner explains she now owns them and has a deadline.
- **Direct officer** — written instruction, new deadline, tick "I stay accountable".
- **Beneficiary lists** — upload, validate, freeze, publish; validation results (4,188 passed, 12 exceptions).
- **Funds at my office** — received, split, spent, held days per sanction; red when over the limit.
- **Scorecard and review pack** — on-time, breaches, reopen, satisfaction, confirmation versus district average; an automatic agenda for the weekly meeting.

### 7.2 District officer, Level 3 (Kumar Raj, District East)
- **Overview** — sanctioned 8.4M, credited, confirmed in full 7.9M, the 0.5M gap, open cases, escalations at his level, red flags, incident INC-07, held funds.
- **Map** — branches coloured by confirmation, complaints or held days.
- **Escalations (9)** — each row has *Actions* opening a drawer showing who missed what and the choices: solve, direct, reassign, order inspection, escalate.
- **Incidents** — INC-07: 14 "received less" cases in Branch A, suspected agent deductions; *Message all affected* sends one SMS to everyone linked.
- **Red flags** — six example flags; *Assign*, *Open investigation*, *Dismiss* with a recorded reason.
- **Fund pipeline** — where each sanction's money is right now and days held.
- **Order inspection** — create field tasks with target, sample, team and deadline.
- **Branch ranking, reports, weekly review** — composite scores, standard reports, auto-built agenda with decisions.

### 7.3 Regional director, Level 4 (Dr Farid Hassan)
*Overview* compares districts (East 86%, West 91%, Hill 90%) and shows late cases. *Escalations* lists cases at Level 4, including a reference row for C-1029, which breached every level and now sits at HQ. Other links reuse the District screens as a worked example.

### 7.4 HQ programme director, Level 5 (Nora Aziz)
- **Dashboard** — paid this year 1.2B, confirmed in full 92%, open cases, on-time 88%, regions, schemes table, alerts.
- **Escalations at L5** — 11 cases including C-1029 with its chain of breaches; option to escalate to the Minister.
- **Sanctions, new sanction, sanction detail** — list and status; a full form (scheme, period, amount, area split, funding, controls, documents, approval route: above 5M needs the Minister); the 12-step trail with names, signatures and linked flags and cases.
- **Releases** — releases against sanctions with days held at the next level.
- **Scheme requests** — proposed changes with *Approve* or *Reject*.
- **Integrity summary and recovery tracker** — 23 open investigations; recovery 3.45M of 5.10M (68%).
- **Policy insights** — top complaint causes, root-cause tags, *Create improvement action*.

### 7.5 Top leadership, Level 6 (The Minister, phone, purple theme)
- **Today** — five numbers (paid on time 96%, confirmed in full 91%, overdue at L5 and above, critical open, recovered this month 1.2M), top three issues, approvals.
- **Alerts** — critical items (bribery, fraud, emergency delays) with *Open*, *Direct*, *Call*.
- **My level** and **Case** — cases that rose to the top, the full chain of who missed what, and actions: direct a named official with a deadline, assign an investigation, call the responsible officer; closing needs proof.
- **Approve** — sanctions above the limit with *Review* and *Approve and sign* using a PIN.
- **Regions, digest, trust index** — ranking, a morning summary, and a 0–100 index built from satisfaction, reopen rate and confirmation rate.

---

## 8. Units and administration

### 8.1 Finance officer (Wong Kar Seng)
*Incoming funds* (confirm receipt, which starts the holding clock) → *New release / split* (sanction, amount, destination, account, documents, e-signature) → *Payment batches* built only from frozen lists with matching totals → *Returns and re-credit* for failed payments with bank reason codes → *Reconciliation*: list total = sent = credited, and credited versus confirmed (for example 2,094,000.00 credited, 1,810,000.00 confirmed full, 568 people not yet confirmed).

### 8.2 Integrity investigator (Rahim Yusof)
*Inbox* (critical cases and flags to triage: investigate, dismiss, refer) → *Investigation file INV-58* (shows the protected reporter's identity — only here — plus evidence, linked cases and flags, timeline, notes) → *Tasks* → *Outcome* (finding, action, notify affected people) → *Recovery* (amount determined, received, re-credited, receipts).

### 8.3 Auditor (Grace Lim) — read-only
*Audit plans* → *Sample selection* (random or risk-based) → *Trail viewer* with an integrity badge ("all 9 records verified": every record is fingerprint-linked to the previous one) → *Findings* with owner and due date.

### 8.4 System administrator (Kevin Ong) — no code needed
- **People:** users and roles, with the permission table showing who may do what; the hierarchy tree.
- **Rules:** schemes and a full scheme editor (basics, benefit and schedule, eligibility, application and documents, verification, payment controls, review and publish); SLA and escalation timers with a *Simulate* button and version history; complaint categories; red-flag rules with *Backtest*.
- **Messages:** notification templates in four languages with placeholders; FAQ and announcements.
- **System:** calendar and holidays with emergency mode per area; integrations (bank feed, finance system, identity check, SMS, records); audit log of every user action; system health.

---

## 9. Flows in detail

### 9.1 Money flow (12 steps)
1 Sanction created (HQ) → 2 Approved and e-signed (HQ, or the Minister above the limit) → 3 Released (Finance) → 4 Region receives and splits → 5 District receives and splits → 6 Local office receives → 7 Beneficiary list frozen and published → 8 Payment batch to bank → 9 Bank credit or failure → 10 Person notified (push and SMS) → 11 Person confirms full, less or none → 12 Trail closed, or a case opens.
Automatic checks: balance at each level (received = forwarded + spent with documents + held), holding time (default 3 working days), count (sanctioned = paid = confirmed), confirmation rate close to average, and tamper evidence.

### 9.2 Payment confirmation
Credited → person notified → *Full:* trail closed. *Less or none:* case created at Level 1, High priority. *No answer:* reminders on day 3 and 7, field or call check on day 14. *Failed at bank:* person told the reason and how to fix it; officer fixes and re-credits; person confirms again.

### 9.3 Complaint lifecycle
Submitted → Acknowledged → In progress → (Waiting for citizen, clock paused | Referred) → Resolution proposed → Closed accepted. Side paths: Escalated (any open state), Reopened (person rejects, goes up), Closed no response, Rejected as invalid (supervisor approved), Merged duplicate, Appealed.

### 9.4 Enrolment
Apply (app, agent or counter) → automatic checks (identity, duplicates, bank ownership, death and other records) → failed checks go to a case officer → field verification if required or sampled → decision (approved, rejected with the rule cited, or more information; appeal possible) → onboarding message with entitlement, dates and how to complain.

### 9.5 Investigation and recovery
Red flag or critical case → triage within 1 day → investigation tasks → outcome recorded → recovery and re-credit to people → visible to HQ and leadership until 100% recovered.

### 9.6 Data flow
Sources (beneficiary registry daily, finance system real time, banks, identity check, other records, citizen channels) → integration layer → core platform (schemes, sanction and trail ledger, beneficiaries, payments, cases, escalation engine, red-flag rules, notifications, evidence) → outputs: officer and leadership apps, citizen app and messages, audit and integrity, and anonymised analytics that feed public dashboards and open data. Bank results flow back into the trail, so everyone sees the real status.

### 9.7 Notifications
Payment credited or failed (person, push and SMS) · case submitted (receipt to person, owner told; P1 also tells HQ and Minister) · acknowledged · reminder at 50% (owner) · at-risk at 75% (owner and boss) · escalated (person, new owner, old owner, higher levels) · solution proposed (person) · closed (person and owner, with rating) · reopened or appealed · incident (affected people by bulk SMS) · red flag (owner and rule recipients) · daily digest (L2–L6). Quiet hours apply to non-urgent messages; SMS is the fallback if push is not delivered in 15 minutes.

---

## 10. Access, privacy and trust

- Each role sees only its own area; HQ and leadership see everything except protected identity.
- Protected identity is visible only to the Integrity Unit, always.
- Every view of a person's record is logged and the person can see who looked.
- Records are chained by fingerprints, so history cannot be changed silently, even by administrators.
- Inclusion: four languages, text size, read-aloud, high contrast, offline field work, agents and call centre for people without phones.

---

## 11. Suggested 20-minute walkthrough

1. **(2 min)** Start page: choose Mobile view; explain purpose and the three jobs.
2. **(4 min)** Story 1 as the citizen: confirm payment → complaint → case page.
3. **(3 min)** Story 2 as the case officer: case file, acknowledge, proof.
4. **(3 min)** Story 3: switch to Desktop view and walk Office head → District → Region → HQ → Minister.
5. **(3 min)** Story 4: sanction trail, fund pipeline, red flag.
6. **(2 min)** Story 5: investigation to recovery, back to the Minister's *Today*.
7. **(2 min)** Administrator: show the scheme editor and timers, to prove everything is configurable.
8. **(1 min)** Close on privacy (protected identity) and the audit trail.

**Likely client questions**
- *Can timers and levels change?* Yes: the SLA and hierarchy screens are administrator-editable without code.
- *What if someone has no smartphone?* Community agents, the call centre and counters file on their behalf, with consent.
- *Can an officer hide a complaint?* No: every case has an owner and deadline, breaches are permanent, and only the person can close it.
- *Is whistleblower identity safe?* Yes: only the Integrity Unit can see it, and every view is logged.
- *Is this the real system?* No: it is a front-end demo with example data, built to agree screens and flows before development.
