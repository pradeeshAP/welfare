# WelfareTrack — client explainer

**Purpose:** every approved welfare amount reaches every person in full, and every complaint keeps rising until it is solved.

**Why it is needed:** between the top approval and the person's hands, money passes through many offices. At any step it can be delayed, reduced or diverted, and the person has no way to see where or to make anyone act. This app closes that gap.

**Three jobs**
1. **Track every amount** — each approval gets a Sanction ID. Every movement (release, transfer to the next office, payment to the bank) is recorded with amount, date and the named officer. The person sees it as a *money trail*.
2. **Easy complaints** — one tap after each payment (*Received full / Received less / Not received*), a guided form, or help from an agent, counter or call centre.
3. **Guaranteed fast solution** — every complaint has one named owner and a deadline. If it is missed, it moves up a level automatically and keeps moving until someone solves it.

## How the demo works
- **Start page:** choose **Mobile view** (every screen inside a phone) or **Desktop view** (full-size software and web portal). A **Mobile | Desktop** switch on every screen changes the view at any time.
- **Launcher:** then pick a role card. Each card says who the role is and opens that person's home screen. A "Switch role" link on every page brings you back.
- **Data:** all numbers and names are example data, the same everywhere (for example case C-1042, sanction S-2026-0441). The demo date is fixed at Thursday 20 November 2026. There is no server, so it is a click-through.

## Guided demo stories (start here when presenting)
1. **Money reached me — but not all of it** *(citizen)*
   Inbox shows "500.00 credited" → *Confirm payment* → taps *Received less* → complaint form (pre-filled) → proof → review → submit → receives Case C-1042 with owner and deadline → case page shows it escalated to the District officer because money was demanded.
2. **The officer's day** *(case officer)*
   Home with cases due today → case list → open case C-1051 (account closed) → *Acknowledge* sends a message to the person → *Propose solution* needs a payment reference as proof → sent to the citizen for review.
3. **Nobody can sit on a complaint** *(escalation chain)*
   Office head sees cases that Level 1 missed → directs an officer with a new deadline → the same case then appears at District, Region, HQ and finally the Minister, showing every level that missed.
4. **Follow the money** *(sanction trail)*
   HQ sanction page shows all 12 steps with names and dates → District fund pipeline shows Branch A held 2,100,000.00 for 9 days (limit 3) → the red flag it raised → what the citizen sees in their own money trail.
5. **From red flag to recovery** *(integrity)*
   Red flag at District → Integrity inbox → investigation file → outcome recorded → recovery tracked → totals appear on the HQ recovery screen and the Minister's Today screen.

## Citizens and public (3 roles, phone)
- **Public visitor** — no login. *Screens:* language choice, home, schemes list and detail, eligibility check (5 questions), open data and sanction pages (anonymised), area map, project page with photos, report a concern (anonymous, gets a tip number), track a complaint by number, help, login and registration.
- **Beneficiary (Siti Aminah)** — *Screens:* home (next payment, last confirmation, open case with timer), benefits and benefit detail, payments, money trail, confirm payment, payment problem (why it failed and how to fix), new complaint (12 types), case page with every escalation, review solution and rate, appeal, inbox, household, bank, documents, apply and application status, appointments, representatives, community list check, projects, settings, privacy (who viewed my record). Sees only their own data.
- **Community agent (Mary Joseph)** — for people without phones. *Flow:* find person → verify → record consent → file the complaint for them → receipt with case number. Also a follow-up list of people who have not confirmed their payment.

## Field and front line — Level 1 (3 roles)
- **Field officer (Zul Ismail, phone, offline)** — task list and map → task detail → verification checklist (identity, address, household, income, amount received, "was money asked?") → GPS-stamped photo → OTP sign-off → sync when online. Also project inspections.
- **Case officer (Aisyah Rahman)** — first owner of every complaint. *Screens:* home with KPIs, my cases (tabs by status), the **case file** (summary, money trail, beneficiary, payments, evidence, history, notes, timer and next escalation), action forms (acknowledge, request info, field visit, refer, propose solution with proof, request rejection), payment exceptions, red flags, messages, knowledge base, performance.
- **Call-centre agent (Ahmad Faizal)** — caller lookup, phone complaint with a script, random check-in calls ("did you get the full amount? did anyone ask for money?"), satisfaction calls.

## Management levels (5 roles)
- **Office head, L2 (Lee Mei Ling)** — team workload, cases escalated to her and who breached, approvals (rejections, extensions, list and bank changes), direct an officer, funds held at the office, beneficiary lists, scorecard, weekly review pack.
- **District officer, L3 (Kumar Raj)** — overview (sanctioned vs confirmed, gap), map, escalations with actions (solve, direct, reassign, order inspection, escalate), incidents, red flags, fund pipeline, branch ranking, reports, weekly review.
- **Regional director, L4 (Dr Farid Hassan)** — compares districts and handles cases escalated to Level 4.
- **HQ programme director, L5 (Nora Aziz)** — national dashboard, escalations at L5, create and approve sanctions, sanction trail, releases, integrity summary, recovery tracker, policy insights, scheme change requests.
- **Top leadership, L6 (The Minister, phone)** — Today (five headline numbers, top 3 issues), alerts, cases at the top with the full chain of who missed what, approvals with a PIN signature, regions compared, daily digest, trust index.

## Units and administration (4 roles)
- **Finance officer (Wong Kar Seng)** — incoming funds, new release with e-signature, payment batches, bank returns and re-credit, reconciliation (list vs sent vs credited vs confirmed).
- **Integrity investigator (Rahim Yusof)** — inbox of critical reports and flags, investigation file, tasks, outcome, recovery. The only role that can see a protected reporter's identity.
- **Auditor (Grace Lim)** — read-only. Audit plans, sample selection, money trail viewer with an "all records verified" check, findings.
- **Administrator (Kevin Ong)** — users and roles, permission table, hierarchy, schemes (full scheme editor), timers and escalation rules, complaint categories, message templates, holidays, integrations, audit log, system health, red-flag rules. Everything is changed without code.

## Escalation ladder (example: High priority, working days)
L1 Case officer 3 → L2 Office head 2 → L3 District officer 2 → L4 Regional director 1 → L5 HQ director 1 → L6 Leadership (daily review).
- **Timer bar:** green 0–50%, orange at 50% (reminder), red at 75% (at-risk alert to owner and boss), at 100% the case moves up automatically with a new, shorter deadline.
- **Serious cases** (money demanded, threats, fraud, emergency aid) skip straight to District plus the Integrity Unit and alert HQ and the Minister.
- **Only the citizen can close a case.** If they reject the solution it goes up a level, never back to the same officer.
- **Proof, not words:** a case cannot be marked paid without a payment reference.
- A breach stays on the officer's record even if the case is solved later.

## Flows
- **Money flow:** sanction created (HQ) → approved and signed (Minister if above the limit) → released (Finance) → Region → District → Branch (each level may hold it 3 working days at most) → beneficiary list frozen → payment batch to banks → bank credit or failure → person notified → person confirms. Answering "less" or "none" opens a case automatically; silence triggers reminders on day 3 and 7 and a field or call check on day 14.
- **Complaint flow:** filed → duplicate check, owner and deadline set → acknowledged → investigated (money trail, bank status, field visit, referral) → solution with proof → citizen accepts and rates, or rejects (goes up) → one appeal allowed within 30 days.
- **Screen flow (citizen):** Inbox → Confirm payment → Details → Evidence → Review → Case number → Case timeline → Review solution → Rate.
- **Data flow:** sources (beneficiary registry, treasury, banks, identity check, other records, citizen channels) → integration layer → core platform (schemes, money ledger, payments, cases, escalation engine, red-flag rules, notifications, evidence) → staff apps, citizen app and messages, audit and integrity, and anonymised public open data. Every record is chained to the previous one by a fingerprint, so history cannot be edited silently.
- **Red flags:** the system raises warnings automatically (money held too long, low confirmation rate, many withdrawals at one agent, one bank account used by many people, and more). Each flag has an owner, a deadline and a next action, and can lead to an investigation and money recovery.

## Privacy and access
- Each role sees only its own area: a branch sees its branch, a district sees its district, HQ and leadership see everything.
- A person who reports a bribe or threat is protected: only the Integrity Unit can see who they are.
- Every time someone opens a person's record it is logged, and the person can see who looked.
