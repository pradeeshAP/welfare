# BUILD_SPEC.md — Welfare Fund Tracking & Grievance Escalation App
## Front-end demo specification (HTML + CSS only)

Version 1.0 · Demo date shown inside the app: **Thursday 20 November 2026, 10:00**

---

## Table of contents
1. Product summary
2. Technical rules and no-JavaScript interaction patterns
3. Folder and file structure
4. Design system (tokens, components, icons)
5. Page templates (mobile frame, desktop shell) with HTML skeletons
6. Demo data (single source of truth)
7. Roles, levels and role-based access
8. Navigation and menus per role
9. Workflows (business processes) mapped to screens
10. Escalation rules (what the UI must show)
11. Data flow and status codes
12. Action flows (button → result)
13. Screen specifications (every page)
14. Settings screens
15. Demo scripts (click paths for the client presentation)
16. Build phases (mirrors PROGRESS.md)
17. QA checklist

---

## 1. Product summary

**Purpose.** Make sure every sanctioned welfare amount reaches every person in full, and that every
complaint keeps rising through the hierarchy until it is solved — fast.

**Three jobs**
1. **Track every amount**: approval → release → each office → bank → person confirms.
2. **Easy complaints**: by app, phone line, SMS, counter or community agent.
3. **Guaranteed fast solution**: every complaint always has one named owner and a deadline.
   If the deadline is missed, it **automatically escalates** to the next level, and so on to the top.

**Key ideas the demo must make visible**
- Money trail timeline with dates and "days held" at each office.
- One-tap payment confirmation: *Received full / Received less / Not received*.
- Complaint timeline showing every escalation (L1 → L2 → L3 …) and the current owner + countdown.
- Timer bar on every case: green (0–50%), orange (50–75%, reminder), red (75–100%, at-risk), then escalate.
- Role-based views: each role has its own home, menu and data scope.
- Red flags (automatic warnings), investigation, money recovery.

---

## 2. Technical rules and no-JavaScript interaction patterns

### 2.1 Rules
- HTML5 + CSS3 only. **No JavaScript.** No frameworks, no CDN, no web fonts, no build step.
- Relative paths only. Each page works when opened from disk (`file://`).
- Font stack: `system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif`.
- Icons: inline SVG (simple strokes) or Unicode symbols (§4.6). No icon fonts.
- Amounts: show as `500.00` with **no currency symbol** (client will decide later). Large numbers: `8.4M`, `1.2B`.
- Dates: `20 Nov 2026`; times `17:00`.
- One CSS bundle per page, in this order:
  ```html
  <link rel="stylesheet" href="../css/tokens.css">
  <link rel="stylesheet" href="../css/base.css">
  <link rel="stylesheet" href="../css/components.css">
  <link rel="stylesheet" href="../css/mobile.css">   <!-- mobile-frame pages only -->
  <link rel="stylesheet" href="../css/desktop.css">  <!-- desktop-shell pages only -->
  ```

### 2.2 Interaction patterns (use exactly these)

| Need | Pattern |
|---|---|
| Go to another screen | `<a href="page.html" class="btn ...">` |
| Submit a form → next step | `<form action="next-page.html" method="get">` + `<button type="submit">` |
| Modal / confirm dialog | `<a href="#modal-ack">` opens; `<div id="modal-ack" class="modal">` styled with `.modal:target{display:flex}`; Close = `<a href="#">` |
| Tabs (in-page) | Radio inputs + labels; `#tab-2:checked ~ .tab-panels .panel-2{display:block}` (§4.5 snippet) |
| Dropdown menu (bell, profile, "More") | `<details class="dropdown"><summary>…</summary><div class="dropdown-menu">…</div></details>` |
| Side "More" menu on mobile | Separate page `menu.html` (list of links) |
| Toggle switch | `<label class="switch"><input type="checkbox" checked><span></span></label>` |
| Accordion / FAQ | `<details><summary>` |
| Chip / option select | Radio inputs styled as chips (`.chip-group`) |
| Filters | Static `<select>` / chips (visual only; do not need to filter) |
| Progress / timer | `<div class="timer"><span style="width:62%"></span></div>` + class `is-warn` / `is-risk` / `is-breach` |
| Charts | CSS bars (`.bar-chart`), donut using `conic-gradient` (`.donut`), sparkline as inline SVG polyline |
| Map | Inline SVG of simple polygons labelled Branch A–D, coloured by value; pins as circles |
| Toast after action | Destination page shows `.alert.success` at top (e.g. "Acknowledgement sent") |
| Empty state | `.empty` block with icon + one line + one button |

Tab snippet (copy exactly):
```html
<div class="tabs">
  <input type="radio" name="t" id="tab-1" checked>
  <input type="radio" name="t" id="tab-2">
  <input type="radio" name="t" id="tab-3">
  <div class="tab-labels">
    <label for="tab-1">Summary</label><label for="tab-2">Money trail</label><label for="tab-3">History</label>
  </div>
  <div class="tab-panels">
    <section class="panel panel-1">…</section>
    <section class="panel panel-2">…</section>
    <section class="panel panel-3">…</section>
  </div>
</div>
```
```css
.tabs>input{position:absolute;opacity:0;pointer-events:none}
.tab-panels .panel{display:none}
#tab-1:checked~.tab-panels .panel-1,#tab-2:checked~.tab-panels .panel-2,
#tab-3:checked~.tab-panels .panel-3,#tab-4:checked~.tab-panels .panel-4,
#tab-5:checked~.tab-panels .panel-5,#tab-6:checked~.tab-panels .panel-6{display:block}
#tab-1:checked~.tab-labels label[for=tab-1],#tab-2:checked~.tab-labels label[for=tab-2],
#tab-3:checked~.tab-labels label[for=tab-3],#tab-4:checked~.tab-labels label[for=tab-4],
#tab-5:checked~.tab-labels label[for=tab-5],#tab-6:checked~.tab-labels label[for=tab-6]{
  border-bottom:3px solid var(--c-primary);color:var(--c-primary);font-weight:600}
```

---

## 3. Folder and file structure

```
/ (project root)
├── CLAUDE.md  BUILD_SPEC.md  PROGRESS.md  HANDOFF.md
├── index.html                      ← Demo launcher / role switcher
├── css/  tokens.css  base.css  components.css  mobile.css  desktop.css
├── public/      (mobile)  language, home, schemes, scheme-detail, eligibility, eligibility-result,
│                          transparency, sanction, area-map, project, report-concern,
│                          report-concern-done, track, track-result, help, login, otp
├── citizen/     (mobile)  register, otp, set-pin, consent, home, benefits, benefit-detail, payments,
│                          money-trail, confirm-payment, confirm-thanks, payment-problem,
│                          complaint-type, complaint-details, complaint-evidence, complaint-review,
│                          complaint-submitted, complaints, case-detail, review-solution, appeal,
│                          rate, inbox, menu, household, bank, documents, apply, application-status,
│                          appointments, representatives, report-protected, community-list,
│                          projects, settings, help, privacy
├── agent/       (mobile)  home, find-person, consent, complaint, receipt, cases, follow-ups
├── field/       (mobile)  tasks, task-detail, verify, capture, signoff, sync, inspection, performance
├── leader/      (mobile, purple theme) today, alerts, my-level, case, approvals, regions, digest, trust
├── officer/     (desktop) home, cases, case-detail, field-visit, refer, action-report,
│                          request-rejection, exceptions, beneficiary, flags, messages, knowledge, performance
├── supervisor/  (desktop) home, cases, approvals, escalated, direct, lists, funds, scorecard, review-pack
├── district/    (desktop) overview, map, escalations, ranking, incidents, pipeline, flags,
│                          inspection, reports, review
├── regional/    (desktop) overview, escalations          (other regional links reuse district/ pages)
├── hq/          (desktop) dashboard, escalations, sanctions, sanction-new, sanction-detail, releases,
│                          scheme-requests, integrity, recovery, insights
├── finance/     (desktop) incoming, release-new, reconciliation, batches, returns
├── integrity/   (desktop) inbox, case, tasks, outcome, recovery
├── audit/       (desktop) plans, sample, trail, findings
├── callcentre/  (desktop) desk, phone-complaint, outbound, satisfaction
├── admin/       (desktop) users, hierarchy, schemes, sla, categories, templates, calendar,
│                          integrations, audit-log, health, content, rules
└── shared/      (desktop) notifications, settings, profile, about-demo
```
All files are `.html`. Total ≈ 150 pages.

---

## 4. Design system

### 4.1 `css/tokens.css`
```css
:root{
  /* brand */
  --c-primary:#17365D; --c-primary-600:#204A7A; --c-primary-50:#EEF2F7;
  --c-accent:#0F7C8C;  --c-accent-50:#DFF1F3;
  --c-leader:#5A3E8C;  --c-leader-50:#EEE8F7;
  /* status */
  --c-success:#2E7D5B; --c-success-50:#E3F2EA;
  --c-warning:#D9731A; --c-warning-50:#FBEBDD;
  --c-danger:#B83A3A;  --c-danger-50:#F8E1E1;
  --c-info:#2B6CB0;    --c-info-50:#E3EEF9;
  /* neutrals */
  --c-text:#1E2329; --c-muted:#5B6573; --c-border:#D5DCE5; --c-bg:#F4F6F9; --c-surface:#FFFFFF;
  /* priority */
  --p1:#B83A3A; --p2:#D9731A; --p3:#2B6CB0; --p4:#5B6573;
  /* type */
  --font: system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  --fs-xs:12px; --fs-sm:13px; --fs-md:15px; --fs-lg:18px; --fs-xl:22px; --fs-2xl:28px;
  /* spacing (4px scale) */
  --s1:4px; --s2:8px; --s3:12px; --s4:16px; --s5:20px; --s6:24px; --s8:32px;
  --r-sm:6px; --r-md:10px; --r-lg:16px; --r-pill:999px;
  --shadow-1:0 1px 2px rgba(16,24,40,.08); --shadow-2:0 4px 12px rgba(16,24,40,.12);
  --sidebar-w:240px; --topbar-h:56px; --phone-w:390px; --phone-h:800px;
}
```

### 4.2 `css/base.css`
Reset (box-sizing, margins), body font/colour/background `var(--c-bg)`, headings (h1 22px / h2 18px / h3 15px, weight 600),
links in `--c-primary`, `:focus-visible` outline 3px `--c-accent`, `.muted`, `.small`, `.right`, `.mt-*`/`.mb-*` (s2–s6),
`.grid-2`, `.grid-3`, `.grid-4` (CSS grid, gap s4, collapse to 1 column below 900px), `.stack` (flex column gap s3),
`.row` (flex, gap s2, align center), `.spacer` (flex:1), `.visually-hidden`.

### 4.3 Components (`css/components.css`) — class names to use

| Component | Classes | Notes |
|---|---|---|
| Button | `.btn` + `.btn-primary` / `.btn-secondary` / `.btn-danger` / `.btn-success` / `.btn-ghost` / `.btn-warning`; sizes `.btn-sm`, `.btn-lg`, `.btn-block` | Height 40px (lg 48px); radius `--r-md` |
| Icon button | `.icon-btn` | 36px square |
| Card | `.card`, `.card-header`, `.card-body`, `.card-footer`; tints `.card-success`, `.card-warning`, `.card-danger`, `.card-info` | White, radius `--r-lg`, shadow-1 |
| KPI tile | `.kpi` > `.kpi-value`, `.kpi-label`, `.kpi-trend.up/.down` | |
| Badge / status | `.badge` + `.b-new` `.b-progress` `.b-waiting` `.b-escalated` `.b-resolved` `.b-closed` `.b-rejected` `.b-overdue` `.b-risk` | colours in §11.3 |
| Priority tag | `.prio.p1`…`.p4` | text "P1 Critical" etc. |
| Level tag | `.lvl` | e.g. "L3 District" (navy outline) |
| Timer bar | `.timer` > `span` (width = % used); state classes `.is-ok` `.is-warn` `.is-risk` `.is-breach`; caption `.timer-label` | ok=green, warn=orange, risk=red, breach=red striped |
| Timeline (vertical) | `.timeline` > `li.done` / `li.current` / `li.problem` / `li.todo` with `.tl-title`, `.tl-meta` | used for money trail & case history |
| Stepper (horizontal) | `.stepper` > `.step.done/.current` | multi-step forms |
| Table | `.table` (zebra, sticky header), `.table-compact`, cell helpers `.num` (right-aligned) | |
| List | `.list` > `.list-item` (with `.li-title`, `.li-meta`, right slot) | mobile lists |
| Form | `.field` > `label` + `input/select/textarea`; `.hint`; `.field-row`; `.checkbox`, `.radio` | inputs 44px tall |
| Chips | `.chip-group` (radio based), `.chip` | complaint types, filters |
| Alert | `.alert` + `.success` `.warning` `.danger` `.info` | top-of-page messages |
| Modal | `.modal` (overlay, hidden), `.modal-box`, `.modal-actions` | `.modal:target{display:flex}` |
| Dropdown | `details.dropdown`, `.dropdown-menu` | bell, profile, more |
| Tabs | `.tabs` (§2.2) | |
| Avatar | `.avatar` (initials circle) | |
| Bar chart | `.bar-chart` > `.bar-row` > `.bar-label`, `.bar-track` > `.bar-fill` (inline width) | |
| Donut | `.donut` with inline `--p:91` and `background:conic-gradient(var(--c-success) calc(var(--p)*1%), var(--c-border) 0)` | centre label `.donut-label` |
| Empty state | `.empty` | |
| Breadcrumb | `.breadcrumb` | desktop |
| Pagination | `.pagination` (visual only) | |
| Tile grid | `.tiles` > `a.tile` (icon + label) | mobile home & complaint type |
| Switch | `.switch` | settings |
| Map | `.map` wrapper for inline SVG; `.legend` | |
| Masked text | `.mask` (monospace) e.g. `****4521` | |
| Protected banner | `.protected` (lock icon + text) | identity hidden |

### 4.4 Layout CSS
- `css/mobile.css`: centres a phone frame (`.phone` width `--phone-w`, height `--phone-h`, radius 36px, dark bezel 10px),
  inside: `.app-bar` (56px, primary bg, white title, optional back link left and icon right), `.screen` (scrollable,
  padding s4), `.bottom-nav` (64px, 4–5 items with icon + label, active item primary colour).
  Outside the phone, on the page background, show a small caption `.frame-caption` with the screen ID & name
  (e.g. "B5 · Beneficiary home") and a link "Switch role" → `../index.html`.
  Theme modifier on `<body class="theme-leader">` turns app bar & active nav purple.
- `css/desktop.css`: `.shell` grid: `.topbar` (full width, 56px) + `.sidebar` (240px) + `.main` (padding s6).
  Topbar: logo text "WelfareTrack", search input, "Due today" counter chip (officers only), bell dropdown, profile dropdown,
  role name chip. Sidebar: grouped nav links with icons, active link highlighted, footer link "Switch role (demo)".
  `.page-header` (h1 + subtitle + right-side actions). Responsive: below 900px hide sidebar labels (icons only).

### 4.5 Visual rules
- Generous white space, cards on grey background, max 3 font sizes per screen.
- Red is only for problems / critical / escalation; green only for success / full receipt.
- Every case row shows: Case ID, category, person, priority tag, level tag, status badge, timer bar, owner.
- Mobile tap targets ≥ 44px. Contrast AA.

### 4.6 Icons (Unicode fallback if SVG not drawn)
Home ⌂ · Benefits ◈ · Complaints ⚑ · Inbox ✉ · Me ☰ · Bell 🔔 · Search ⌕ · Money trail ⇣ · Alert ⚠ · Lock 🔒 ·
Check ✓ · Cross ✕ · Phone ☎ · Camera 📷 · Map ⌖ · Clock ⏱ · Up-escalate ⇧ · Flag ⚐ · Chart ▤ · Settings ⚙ · Help ?

---

## 5. Page templates

### 5.1 Mobile frame template
```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Home · WelfareTrack</title>
<link rel="stylesheet" href="../css/tokens.css"><link rel="stylesheet" href="../css/base.css">
<link rel="stylesheet" href="../css/components.css"><link rel="stylesheet" href="../css/mobile.css">
</head>
<body>
<p class="frame-caption">B5 · Beneficiary home — <a href="../index.html">Switch role</a></p>
<div class="phone">
  <header class="app-bar">
    <a class="app-back" href="…" aria-label="Back">‹</a>
    <h1>Home</h1>
    <a class="icon-btn" href="inbox.html" aria-label="Notifications">🔔<span class="dot">3</span></a>
  </header>
  <main class="screen"> … </main>
  <nav class="bottom-nav">
    <a href="home.html" class="active">⌂<span>Home</span></a>
    <a href="benefits.html">◈<span>Benefits</span></a>
    <a href="complaints.html">⚑<span>Complaints</span></a>
    <a href="inbox.html">✉<span>Inbox</span></a>
    <a href="menu.html">☰<span>Me</span></a>
  </nav>
</div>
</body></html>
```
Multi-step / form pages hide `.bottom-nav` and show a back arrow.

### 5.2 Desktop shell template
```html
<body>
<div class="shell">
  <header class="topbar">
    <a class="brand" href="home.html">WelfareTrack</a>
    <form class="search" action="cases.html"><input type="search" placeholder="Search case ID, name, ID number" aria-label="Search"></form>
    <span class="chip-due">Due today: 4</span>
    <details class="dropdown"><summary aria-label="Notifications">🔔<span class="dot">5</span></summary>
      <div class="dropdown-menu">…5 latest notifications… <a href="../shared/notifications.html">See all</a></div></details>
    <details class="dropdown"><summary><span class="avatar">AR</span> Aisyah Rahman ▾</summary>
      <div class="dropdown-menu"><a href="../shared/profile.html">Profile</a><a href="../shared/settings.html">Settings</a>
      <a href="../index.html">Switch role (demo)</a><a href="../public/home.html">Log out</a></div></details>
    <span class="role-chip">Case officer · L1 · Branch A</span>
  </header>
  <aside class="sidebar"> …role menu from §8… <a class="sidebar-foot" href="../index.html">Switch role (demo)</a></aside>
  <main class="main">
    <nav class="breadcrumb">…</nav>
    <div class="page-header"><h1>…</h1><div class="actions">…</div></div>
    …
  </main>
</div>
</body>
```

### 5.3 `index.html` — Demo launcher (role switcher)
Full-width page (no phone frame). Header: "WelfareTrack — Interactive demo", subtitle "Choose a role to see its view.
Demo date: Thu 20 Nov 2026". Grid of role cards (icon, role name, level, one-line purpose, button "Open view"):

| Card | Opens |
|---|---|
| Public visitor | public/language.html |
| Beneficiary (Siti Aminah) | citizen/home.html (link "Start from registration" → citizen/register.html) |
| Community agent (Mary Joseph) | agent/home.html |
| Field officer (Zul Ismail) · L1 | field/tasks.html |
| Case officer (Aisyah Rahman) · L1 | officer/home.html |
| Local office head (Lee Mei Ling) · L2 | supervisor/home.html |
| District officer (Kumar Raj) · L3 | district/overview.html |
| Regional director (Dr Farid Hassan) · L4 | regional/overview.html |
| HQ programme director (Nora Aziz) · L5 | hq/dashboard.html |
| Top leadership (Minister) · L6 | leader/today.html |
| Finance officer (Wong Kar Seng) | finance/incoming.html |
| Integrity investigator (Rahim Yusof) | integrity/inbox.html |
| Auditor (Grace Lim) | audit/plans.html |
| Call-centre agent (Ahmad Faizal) | callcentre/desk.html |
| System administrator (Kevin Ong) | admin/users.html |

Below the grid: "Guided demo stories" (§15) as 5 numbered links to the starting page of each story, plus a small
diagram (pure CSS) of the escalation ladder L1→L6.

---

## 6. Demo data (single source of truth — use exactly)

### 6.1 Organisation
| Level | Unit | Head / user | Role |
|---|---|---|---|
| L6 | Leadership Office | The Minister (display "Minister") | Top leadership |
| L5 | Welfare HQ | Nora Aziz | Programme director |
| L4 | Region North (also Region South, Region Central) | Dr Farid Hassan | Regional director |
| L3 | District East (also District West, District Hill) | Kumar Raj | District officer |
| L2 | Branch A (head) | Lee Mei Ling | Local office head |
| L2 | Branch B / C / D heads | Tan Wei Jie / Rosnah Ali / David Chong | Local office heads |
| L1 | Branch A case officers | Aisyah Rahman (logged-in), Daniel Tan, Priya Nair, Hafiz Omar | Case officers |
| L1 | Branch A field officer | Zul Ismail | Field officer |
| Unit | Finance & Payments | Wong Kar Seng | Finance officer |
| Unit | Integrity Unit | Rahim Yusof | Investigator |
| Unit | Audit Unit | Grace Lim | Auditor |
| Unit | Call Centre | Ahmad Faizal | Call-centre agent |
| Unit | System | Kevin Ong | Administrator |
| Community | Community Centre 3 | Mary Joseph | Community agent |

### 6.2 Schemes
| Code | Scheme | Amount | Schedule |
|---|---|---|---|
| HHA | Household Aid | 500.00 | Monthly, paid by the 20th |
| ELD | Elderly Allowance | 300.00 | Monthly |
| DIS | Disability Allowance | 350.00 | Monthly |
| EDU | Education Aid | 150.00 | Per school term |
| EMR | Emergency Relief | 1,000.00 | One-time (disaster) |
| HSG | Housing Repair Grant | 8,000.00 | 3 stage payments: 3,000 / 3,000 / 2,000 |

### 6.3 Main beneficiary: **Siti Aminah**
- ID `******-**-5521`, phone `012-***-4410`, Bank `****4521`, Language English, Branch A, District East, Region North.
- Household (4): Siti Aminah (42, head), Fatimah Hassan (mother, 74), Adam (son, 12), Nur Aisyah (daughter, 9).
- Benefits: **Household Aid 500.00** (Siti) · **Elderly Allowance 300.00** (for mother Fatimah, Siti is representative) ·
  **Education Aid 150.00** (Adam).
- Next payment: Household Aid 500.00 due 20 Dec 2026.
- November Household Aid: sanction **S-2026-0441**; bank credited 500.00 on 17 Nov; Siti confirmed **"Received less — 300.00"**
  (200.00 taken by an agent at the cash-out point) → case **C-1042**.
- Payment history (Household Aid): Jun–Oct 500.00 confirmed full; Nov 500.00 credited, reported 300.00.
- Closed past case **C-1035** (Elderly Allowance October delayed, solved in 2 days, rated 5★).
- Application in progress: **Disability Allowance** for Fatimah — status "Field visit scheduled 24 Nov".

### 6.4 Sanction S-2026-0441 (Household Aid · November 2026 · District East)
| Step | Date | Detail | State |
|---|---|---|---|
| Sanction created | 30 Oct | 8,400,000.00 for 16,800 households · by Nora Aziz | done |
| Approved / e-signed | 02 Nov | by Minister (above approval limit) | done |
| Released to Region North | 04 Nov | Release R-7781 · by Wong Kar Seng | done |
| Region → District East | 06 Nov | 8,400,000.00 | done |
| District → Branch A | 07 Nov | 2,100,000.00 for 4,200 households | done |
| Held at Branch A | 08–17 Nov | **9 days (limit 3)** → red flag RF02 | problem |
| Paid to banks | 17 Nov | Batch B-3302, 4,200 payees | done |
| Credited | 17 Nov | 4,188 credited, 12 failed | done |
| Confirmations | to date | 3,620 full · 214 less · 41 none · 313 no answer yet | current |

### 6.5 Cases (use these IDs everywhere)
| Case | Person | Category | Prio | Scheme / amount | Level & owner | Status | Timer / due |
|---|---|---|---|---|---|---|---|
| **C-1042** | Siti Aminah | Received less (300 of 500) → suspected deduction | P2→P1 | HHA Nov | **L3 Kumar Raj** + Integrity (Rahim Yusof) | Escalated | due 21 Nov 17:00 (risk 78%) |
| **C-1051** | Rahman Ali | Not received (500.00) — bank: account closed | P2 | HHA Nov | L1 Aisyah Rahman | In progress | due today 17:00 (risk 85%) |
| C-1049 | Tan Ah Kow | Received less (350 of 500) | P2 | HHA Nov | L1 Aisyah Rahman | In progress | due 21 Nov (warn 55%) |
| C-1047 | Kavitha Subramaniam | Payment failed (name mismatch) | P3 | ELD Nov | L1 Aisyah Rahman | Waiting citizen | paused |
| C-1044 | Lim Siew Ling | Payment delayed | P3 | EDU | L1 Aisyah Rahman | In progress | due today 16:00 (risk 90%) |
| C-1040 | Ahmad Zaki | Wrong details (address) | P4 | HHA | L1 Aisyah Rahman | Acknowledged | due 25 Nov (ok 20%) |
| C-1053 | Mohd Faiz | Not received | P2 | HHA Nov | L1 Aisyah Rahman | New | ack due today 18:00 |
| C-1038 | **Protected** (identity hidden) | Money demanded by agent | P1 | HHA | L3 Kumar Raj + Integrity | Investigating | due 21 Nov |
| C-1033 | Ong Bee Hoon | Received less | P2 | HHA | **L2 Lee Mei Ling** (L1 Priya Nair breached) | Escalated | due 21 Nov (warn 60%) |
| C-1029 | Ravi Kumar | Wrongly removed from list | P2 | DIS | **L5 Nora Aziz** (breached L1–L4) | Escalated | due 21 Nov |
| C-1021 | Community group (14 cases) | Cluster: received less, Branch A | P1 | HHA | **L6 Minister** (incident INC-07) | Escalated | daily review |
| C-1035 | Siti Aminah | Payment delayed (Oct) | P3 | ELD Oct | — | Closed – accepted ★5 | — |
| C-1018 | Halim Rosli | Project not done (house repair) | P3 | HSG | L3 Kumar Raj | Escalated | due 22 Nov |

C-1042 history (show on every C-1042 timeline):
1. 17 Nov 10:05 — Filed by Siti in app ("Received less: 300.00 of 500.00"). Auto-routed to L1 Aisyah Rahman, Branch A. Due 20 Nov 17:00.
2. 17 Nov 15:30 — Acknowledged by Aisyah Rahman. Trail shows 500.00 credited by bank on 17 Nov.
3. 18 Nov 17:00 — Reminder (50%). Field visit requested (task T-221, Zul Ismail).
4. 19 Nov 10:00 — At-risk alert (75%) sent to Aisyah Rahman and Lee Mei Ling.
5. 19 Nov 14:20 — Field visit done: Siti says cash-out agent kept 200.00. Category changed to "Money demanded", priority P1.
6. 19 Nov 14:21 — **Auto-escalated (critical rule E7)** to L3 Kumar Raj + Integrity Unit. L5 and L6 notified. Due 21 Nov 17:00.
7. 20 Nov 09:10 — Kumar Raj directed Branch A to stop the agent and prepare re-credit of 200.00 (due 20 Nov 17:00).

### 6.6 KPI numbers
**Branch A (L2)** — open cases 38 · due today 7 · at risk 6 · overdue 2 · escalated in 3 · confirmed full 62% · avg resolve 3.4 days ·
satisfaction 3.6/5 · officer load: Aisyah 12, Daniel 7, Priya 15 (2 breaches), Hafiz 4.

**District East (L3)** — sanctioned 8.4M · released 8.4M · credited 8.05M · confirmed full 7.9M · gap 0.5M · open cases 126 ·
overdue 14 · at my level 9 · red flags 14 · incident INC-07 (14 "received less", Branch A).
Branch confirmed-full rates: A 62% · B 88% · C 81% · D 93%. Branch held-days (Nov): A 9 · B 2 · C 3 · D 1.

**Region North (L4)** — 3 districts · sanctioned 24.6M · confirmed full 89% · open 402 · at my level 6 · overdue 38.
District East 86% · District West 91% · District Hill 90%.

**HQ national (L5)** — paid this year 1.2B · confirmed full 92% · open cases 4,210 · on-time 88% · at L5 level 11 ·
open investigations 23 · recovered this year 3.45M of 5.10M confirmed misused (68%).
Regions: North 89% · South 93% · Central 94%.

**Leader (L6)** — Paid on time 96% · Confirmed full 91% · Overdue at L5+ 4 · Critical open 3 · Recovered this month 1.2M.
Top 3 issues: (1) Cash-out deductions, Branch A — INC-07; (2) Region North late cases 38; (3) Housing grant stage 2 delays.

### 6.7 Red flags (codes used in UI)
| ID | Rule | Unit | Amount | Owner | Status |
|---|---|---|---|---|---|
| F-301 | RF02 Money held too long (9 days, limit 3) | Branch A | 2,100,000 | Kumar Raj | Assigned |
| F-302 | RF04 Low confirmation (62% vs 85% avg) | Branch A | — | Kumar Raj | Assigned |
| F-303 | RF09 Many withdrawals at one agent in minutes | Agent AG-77, Branch A | 41,200 | Rahim Yusof | Investigating |
| F-304 | RF05 One bank account used by 6 beneficiaries | Branch C | 3,000 | Rahim Yusof | New |
| F-305 | RF06 Beneficiary matches death record | Branch D | 1,500 | David Chong | New |
| F-306 | RF08 Same photo used for 3 inspections | District West | 24,000 (HSG) | Rahim Yusof | New |

Investigation **INV-58** (Agent AG-77 deductions): linked C-1042, C-1038, INC-07, F-303 · suspected 41,200 · recovered 12,000 so far.

---

## 7. Roles, levels and role-based access

### 7.1 Roles
| Code | Role | Level | Device in demo | Folder | Landing page |
|---|---|---|---|---|---|
| R01 | Public visitor | — | Mobile | public/ | language.html |
| R02 | Beneficiary | — | Mobile | citizen/ | home.html |
| R03 | Representative | — | Mobile (same as R02, banner "Acting for Fatimah Hassan") | citizen/ | — |
| R04 | Community agent | — | Mobile | agent/ | home.html |
| R05 | Field officer | L1 | Mobile | field/ | tasks.html |
| R06 | Case officer | L1 | Desktop | officer/ | home.html |
| R07 | Local office head | L2 | Desktop | supervisor/ | home.html |
| R08 | District officer | L3 | Desktop | district/ | overview.html |
| R09 | Regional director | L4 | Desktop | regional/ | overview.html |
| R10 | HQ programme director | L5 | Desktop | hq/ | dashboard.html |
| R11 | Top leadership | L6 | Mobile (purple) | leader/ | today.html |
| R12 | Finance officer | Unit | Desktop | finance/ | incoming.html |
| R13 | Integrity investigator | Unit | Desktop | integrity/ | inbox.html |
| R14 | Auditor | Unit | Desktop | audit/ | plans.html |
| R15 | Call-centre agent | Unit | Desktop | callcentre/ | desk.html |
| R16 | System administrator | Unit | Desktop | admin/ | users.html |

### 7.2 Data scope (what each role can see)
| Role | Sees | Never sees |
|---|---|---|
| Public | Schemes, anonymised totals, sanction pages, area map, projects | Personal data |
| Beneficiary | Own household, benefits, payments, money trail, own cases | Others' data, officer notes |
| Agent | People they serve (after consent), cases they filed | Payments beyond person served |
| Field officer | Assigned tasks/households/projects | Other cases |
| Case officer L1 | Own cases + Branch A beneficiaries | Protected identities, other branches |
| Office head L2 | All Branch A cases, officers, funds | Other branches |
| District L3 | All branches in District East | Other districts |
| Regional L4 | All districts in Region North | Other regions |
| HQ L5 | Everything except protected identity | Protected identity |
| Leader L6 | Headline KPIs, critical alerts, cases at L6, anything on demand | Protected identity |
| Integrity | Investigations incl. protected identity | Unrelated cases |
| Auditor | Read-only everything in audit sample | Edit anything |
| Admin | Configuration, users, logs | Case content (only metadata) |

**UI rule:** wherever a protected identity appears for non-integrity roles, show `.protected` banner:
"🔒 Reporter identity protected — visible only to the Integrity Unit".

### 7.3 Permission matrix (show as a table on `admin/users.html` → "Roles" tab)
✓ allowed · O own scope · A needs approval · V view only · – no

| Action | Ben | Agent | Field | L1 | L2 | L3 | L4 | L5 | L6 | Fin | Int | Aud | CC | Adm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| File complaint | ✓ | ✓ | ✓ | ✓ | ✓ | – | – | – | – | – | – | – | ✓ | – |
| View case details | O | O | O | O | O | O | O | ✓ | ✓ | – | O | V | O | – |
| Acknowledge / work case | – | – | O | O | O | O | O | O | – | – | O | – | – | – |
| Resolve (with proof) | – | – | – | O | O | O | O | O | – | – | O | – | – | – |
| Reject as invalid | – | – | – | A | O | O | O | O | – | – | O | – | – | – |
| Reassign | – | – | – | – | O | O | O | O | – | – | O | – | – | – |
| Escalate manually | ✓ | – | – | ✓ | ✓ | ✓ | ✓ | ✓ | – | – | – | – | ✓ | – |
| Direct lower level + deadline | – | – | – | – | O | O | O | O | ✓ | – | – | – | – | – |
| Accept / reject solution | ✓ | ✓ | – | – | – | – | – | – | – | – | – | – | – | – |
| Create sanction | – | – | – | – | – | – | – | ✓ | – | – | – | – | – | – |
| Approve sanction | – | – | – | – | – | – | A | ✓ | ✓ | – | – | – | – | – |
| Record release / split | – | – | – | – | O | O | O | ✓ | – | ✓ | – | – | – | – |
| Freeze beneficiary list | – | – | – | – | O | O | A | A | – | – | – | – | – | – |
| Capture field evidence | – | ✓ | ✓ | O | O | – | – | – | – | – | O | – | – | – |
| See red flags | – | – | – | O | O | O | O | ✓ | ✓ | V | ✓ | V | – | – |
| Open investigation | – | – | – | – | – | O | O | ✓ | ✓ | – | ✓ | – | – | – |
| See protected identity | – | – | – | – | – | – | – | – | – | – | ✓ | – | – | – |
| Record recovery | – | – | – | – | – | – | – | ✓ | – | ✓ | ✓ | – | – | – |
| Export data | – | – | – | O | O | O | O | ✓ | ✓ | O | O | ✓ | – | – |
| Configure system | – | – | – | – | – | – | – | A | – | – | – | – | – | ✓ |

---

## 8. Navigation and menus per role

### 8.1 Public (mobile bottom nav)
`Home` (home.html) · `Schemes` (schemes.html) · `Open data` (transparency.html) · `Track` (track.html) · `Help` (help.html)
App-bar right: `Log in` link → login.html. Floating button on home: `Report a concern` → report-concern.html.

### 8.2 Beneficiary (mobile bottom nav)
`Home` · `Benefits` (benefits.html) · `Complaints` (complaints.html) · `Inbox` (inbox.html, badge 3) · `Me` (menu.html)
**Me / menu.html** list (each → page): My household · Bank details · Documents · Apply for a scheme · My applications ·
Appointments · Representatives · Community list check · Projects near me · Report bribe or threat (protected) ·
Settings · Help & assistant · Privacy & my data · Switch to "Acting for Fatimah Hassan" (→ home.html with representative banner — optional) · Log out (→ ../public/home.html).
Always-visible on home: red button `Report a problem` → complaint-type.html.

### 8.3 Community agent (mobile)
`Home` · `Find person` · `Cases` · `Follow-ups` · `Me` (menu inline on home: Visit log, Training, Settings → ../shared/settings.html, Log out)

### 8.4 Field officer (mobile)
`Tasks` · `Map` (task map on tasks.html anchor `#map`) · `Capture` (capture.html) · `Sync` (sync.html, badge 2) · `Me` (performance.html)

### 8.5 Case officer L1 (desktop sidebar)
**Work**: Home · My cases (badge 7) · Payment exceptions (badge 2) · Red flags · Field visits (→ field-visit.html)
**People**: Beneficiary search (→ beneficiary.html)
**Tools**: Messages · Knowledge base & templates · My performance
**Account**: Notifications (../shared/notifications.html) · Settings (../shared/settings.html)

### 8.6 Local office head L2 (desktop sidebar)
**Office**: Home · All office cases · Escalated to me (badge 3) · Approvals (badge 4)
**Money**: Funds at my office · Beneficiary lists
**Performance**: Office scorecard · Review meeting pack
**Account**: Notifications · Settings

### 8.7 District officer L3 (desktop sidebar)
**Overview**: Overview · Map
**Action**: Escalations (badge 9) · Incidents (badge 1) · Red flags (badge 14) · Order inspection
**Money**: Fund pipeline
**Performance**: Branch ranking · Reports · Weekly review
**Account**: Notifications · Settings

### 8.8 Regional director L4
Same as L3 but labels say "Districts". Pages built: `regional/overview.html`, `regional/escalations.html`.
Other sidebar links point to the district pages (`../district/…`) with a small note chip "Showing District East example".

### 8.9 HQ director L5 (desktop sidebar)
**Overview**: Programme dashboard · Policy insights
**Action**: Escalations at L5 (badge 11) · Integrity summary · Recovery tracker
**Money**: Sanctions · Releases
**Schemes**: Scheme change requests
**Account**: Notifications · Settings

### 8.10 Top leadership L6 (mobile, purple)
Bottom nav: `Today` · `Alerts` (badge 3) · `My level` (badge 2) · `Approve` (badge 2)
App-bar right: `☰` → links: Regions compare (regions.html), Daily digest (digest.html), Trust index (trust.html), Switch role.

### 8.11 Finance (desktop sidebar)
Incoming funds · New release / split · Payment batches · Returns & re-credit · Reconciliation · Settings

### 8.12 Integrity (desktop sidebar)
Inbox (badge 4) · Investigation INV-58 (case.html) · Tasks · Outcomes · Recoveries · Settings

### 8.13 Auditor (desktop sidebar)
Audit plans · Sample selection · Trail viewer · Findings · Settings

### 8.14 Call centre (desktop sidebar)
Call desk · Phone complaint · Outbound check-ins · Satisfaction calls · Settings

### 8.15 Admin (desktop sidebar)
**People**: Users & roles · Hierarchy
**Rules**: Schemes · SLA & escalation · Complaint categories · Red-flag rules
**Messages**: Notification templates · Content & languages
**System**: Calendar & holidays · Integrations · Audit log · System health

### 8.16 Common desktop topbar
Search · "Due today" chip (L1/L2 only) · Bell dropdown (5 latest + "See all") · Profile dropdown (Profile, Settings, Switch role, Log out) · Role chip.

---

## 9. Workflows mapped to screens

### 9.1 Fund flow (sanction → person)
| # | Step | Actor | Screen(s) |
|---|---|---|---|
| 1 | Create sanction | HQ director | hq/sanction-new.html |
| 2 | Approve / e-sign | HQ / Minister (above limit) | hq/sanction-detail.html, leader/approvals.html |
| 3 | Release to region | Finance | finance/release-new.html |
| 4 | Receive & split (region → district → branch) | L4/L3/L2 | supervisor/funds.html, district/pipeline.html |
| 5 | Freeze & publish beneficiary list | L2 (L3 approves) | supervisor/lists.html |
| 6 | Payment batch to bank | Finance | finance/batches.html |
| 7 | Bank credit / failure | System | finance/returns.html, officer/exceptions.html |
| 8 | Notify person | System | citizen/inbox.html |
| 9 | Person confirms | Beneficiary | citizen/confirm-payment.html |
| 10 | Close trail or auto-open case | System | citizen/confirm-thanks.html / complaint-submitted.html |
Visible everywhere as **money trail**: citizen/money-trail.html, officer case "Money trail" tab, hq/sanction-detail.html, public/sanction.html (anonymised), audit/trail.html.

### 9.2 Enrolment
Apply (citizen/apply.html or agent) → automatic checks → exceptions (officer/exceptions.html) → field visit (field/verify.html) →
decision (citizen/application-status.html) → onboarding message (citizen/inbox.html).

### 9.3 Payment confirmation
Credited → inbox notification → confirm-payment.html → (Full) confirm-thanks.html · (Less / None) complaint-details.html prefilled →
case auto-created → complaint-submitted.html. No answer: reminder day 3 & 7, then field/agent follow-up (agent/follow-ups.html).
Failed payment → payment-problem.html (reason + fix steps).

### 9.4 Complaint lifecycle (statuses)
Submitted → Acknowledged → In progress → (Waiting citizen ⏸ | Referred) → Resolution proposed → Closed-accepted
· Escalated (any open state, level changes) · Reopened (citizen rejects → next level) · Closed-no response · Rejected-invalid (supervisor approved)
· Merged duplicate · Appealed → Appeal decided.

### 9.5 Complaint handling (L1)
officer/cases.html → case-detail.html → `Acknowledge` (modal) → investigate tabs → one of: `Request info` (modal, pauses clock) ·
`Field visit` (field-visit.html) · `Refer` (refer.html) → `Propose solution` (action-report.html) → citizen review
(citizen/review-solution.html) → accept → citizen/rate.html → closed.
Reject request: request-rejection.html → supervisor/approvals.html.

### 9.6 Escalation
Timer reaches 100% → case moves to next level: supervisor/escalated.html (L2) → district/escalations.html (L3) →
regional/escalations.html (L4) → hq/escalations.html (L5) → leader/my-level.html (L6).
At each higher level the owner can: Solve myself (→ ../officer/action-report.html), Direct lower officer (supervisor/direct.html),
Reassign (modal), Order inspection (district/inspection.html), Escalate (modal).

### 9.7 Investigation & recovery
Red flag / critical case → integrity/inbox.html → `Investigate` → integrity/case.html (INV-58) → tasks.html → outcome.html → recovery.html →
hq/recovery.html shows totals → leader/today.html shows "Recovered this month".

---

## 10. Escalation rules (the UI must display these)

### 10.1 Levels
L1 Case officer → L2 Local office head → L3 District officer → L4 Regional director → L5 HQ director → L6 Top leadership.

### 10.2 Timers (working days unless stated)
| Priority | Acknowledge | L1 | L2 | L3 | L4 | L5 | L6 | Max total |
|---|---|---|---|---|---|---|---|---|
| P1 Critical (money demanded, threat, fraud, emergency) | 2 hours | skip | skip | 1 day + Integrity | 1 day | 1 day | live alert; daily | 3–5 days |
| P2 High (not received, received less, wrongly removed) | 1 day | 3 | 2 | 2 | 1 | 1 | daily review | 10 days |
| P3 Medium (delay, failed, project, service) | 1 day | 5 | 3 | 3 | 2 | 2 | weekly review | 15 days |
| P4 Low (wrong details, information) | 2 days | 7 | 5 | 5 | stops | – | – | 17 days |

### 10.3 Triggers (show these names in timelines and notifications)
E1 Acknowledgement late · E2 Reminder at 50% · E3 At-risk at 75% (owner + supervisor) · E4 Auto-escalate at 100% ·
E5 Citizen rejected solution → next level · E6 Citizen pressed "Escalate now" (only after deadline) ·
E7 Critical category → skip to L3 + Integrity, notify L5 & L6 · E8 Cluster (10+ similar in 7 days) → incident at L3 ·
E9 3rd complaint same issue → priority +1 · E10 Functional referral (finance/bank) · E11 Officer on leave → deputy · E12 Red flag → system case.

### 10.4 Clock rules (show as help text on case pages & admin/sla.html)
Pauses only while waiting for citizen (max 7 days). One extension per level (≤50%, reason required, visible to citizen).
Breach is permanent on officer record. Higher level cannot send a case back down to reset the clock.

### 10.5 Timer bar mapping
0–49% `.is-ok` green · 50–74% `.is-warn` orange "Reminder sent" · 75–99% `.is-risk` red "At risk" · ≥100% `.is-breach` "Escalated".

---

## 11. Data flow and status codes

### 11.1 Data flow (draw on `shared/about-demo.html` as an HTML/CSS box diagram)
Sources: Beneficiary registry · Finance/treasury · Banks · Identity check · Other records (deaths, payroll, income) · Citizen channels
→ **Integration layer** → **Core platform** (schemes, sanction & trail ledger, beneficiaries, payments, cases, escalation engine,
red-flag rules, notifications, evidence) → Outputs: Officer & leadership apps · Citizen app & messages · Audit & integrity ·
Analytics (anonymised) → Public dashboards & open data.

### 11.2 Where each data item appears
| Data | Created on | Shown on |
|---|---|---|
| Sanction S-2026-0441 | hq/sanction-new | hq/sanctions, sanction-detail, citizen/money-trail, public/sanction, district/pipeline, audit/trail |
| Trail steps & held days | finance/release-new, supervisor/funds | money trail views, district/pipeline, flags |
| Payment & bank result | finance/batches | citizen/payments, officer/exceptions, finance/returns |
| Confirmation | citizen/confirm-payment | officer case tabs, district/overview (confirmed %), leader/today |
| Case | citizen/complaint-*, agent/complaint, callcentre/phone-complaint | all case lists by level |
| Case events | officer/supervisor/district actions | citizen/case-detail timeline, officer case History tab |
| Red flag | system | officer/flags, district/flags, hq/integrity |
| Investigation & recovery | integrity/* | hq/recovery, leader/today |

### 11.3 Status badges
| Status | Class | Colour |
|---|---|---|
| New | `.b-new` | info blue |
| Acknowledged / In progress | `.b-progress` | primary navy |
| Waiting for citizen | `.b-waiting` | grey, ⏸ |
| Referred | `.b-waiting` | grey |
| Escalated (L2–L6) | `.b-escalated` | orange with ⇧ and level |
| At risk | `.b-risk` | red outline |
| Overdue | `.b-overdue` | red solid |
| Resolution proposed | `.b-resolved` | teal |
| Closed – accepted | `.b-closed` | green ✓ |
| Rejected / Merged | `.b-rejected` | grey strike |
Payment: Credited (green) · Failed (red) · Confirmed full (green ✓) · Reported less (orange) · Not received (red) · Awaiting confirmation (grey).
Sanction: Draft · Pending approval · Approved · Released · Distributed · Closed.
Flag: New · Assigned · Investigating · Confirmed · Dismissed.

---

## 12. Action flows (button → result)

| From page | Button | Goes to | Result shown |
|---|---|---|---|
| citizen/home | Report a problem | complaint-type | — |
| citizen/home | Confirm payment | confirm-payment | — |
| citizen/confirm-payment | Received full | confirm-thanks | "Thank you — recorded" |
| citizen/confirm-payment | Received less / Not received | complaint-details (pre-filled) | — |
| citizen/confirm-payment | Someone asked me for money | report-protected | — |
| citizen/complaint-type | any tile | complaint-details | chosen type shown |
| citizen/complaint-details | Next | complaint-evidence | — |
| citizen/complaint-evidence | Next / Skip | complaint-review | — |
| citizen/complaint-review | Submit | complaint-submitted | Case C-1042 receipt |
| citizen/complaint-submitted | Track | case-detail | — |
| citizen/case-detail | Escalate now | modal → case-detail?esc | alert "Escalation requested" (static variant section) |
| citizen/case-detail | Review solution (visible on proposed) | review-solution | — |
| citizen/review-solution | Accept & close | rate | — |
| citizen/review-solution | Reject | modal reason → case-detail | alert "Sent to next level" |
| citizen/rate | Submit | complaints | alert "Thanks for your rating" |
| citizen/money-trail | Complain about this delay | complaint-details | — |
| officer/cases | case row | case-detail | — |
| officer/case-detail | Acknowledge | #modal-ack → Send → case-detail | alert "Acknowledgement sent to citizen" |
| officer/case-detail | Request info | #modal-info → Send | alert "Clock paused – waiting for citizen" |
| officer/case-detail | Field visit | field-visit | task form |
| officer/case-detail | Refer | refer | — |
| officer/case-detail | Propose solution | action-report | — |
| officer/action-report | Submit for citizen review | case-detail | alert "Sent to citizen for review", status Resolution proposed |
| officer/case-detail | Request rejection | request-rejection → supervisor/approvals | — |
| supervisor/escalated | Direct officer | direct | — |
| supervisor/direct | Send direction | escalated | alert "Direction sent – due 21 Nov 12:00" |
| supervisor/escalated | Reassign | #modal-reassign | alert "Reassigned to Daniel Tan" |
| supervisor/approvals | Approve / Return | approvals | alert |
| district/escalations | Solve myself | ../officer/action-report | — |
| district/escalations | Order inspection | inspection | — |
| district/flags | Open investigation | ../integrity/case | — |
| district/incidents | Message all affected | #modal-bulk | alert "14 people notified" |
| hq/sanctions | New sanction | sanction-new | — |
| hq/sanction-new | Submit for approval | sanction-detail | alert "Sent for Minister approval" |
| leader/today | top issue card | case | — |
| leader/case | Direct with deadline | #modal-direct → case | alert "Direction sent to Regional director" |
| leader/approvals | Approve & sign | approvals | alert "Signed" |
| integrity/inbox | Investigate | case | — |
| integrity/outcome | Record outcome | recovery | — |
| admin/sla | Simulate | #modal-sim | shows example timeline |
| admin/sla | Publish | sla | alert "Version 4 published" |
| any form | Cancel | previous page | — |

For "alert after action" use a **separate state page only if necessary**; otherwise link to the same page with a hash
(e.g. `case-detail.html#ack-done`) and show `.alert` via `:target` (`#ack-done:target{display:block}` on a hidden alert element).

---

## 13. Screen specifications

Format: **ID · Title — file** · Template · Nav tab
Sections in order · **Buttons** (label → target). "Back" goes to the previous logical page.

### 13.1 Public (mobile)

**P1 · Language — public/language.html** · Mobile, no nav
Logo, "Choose your language": 4 large radio cards (English, Language 2, Language 3, Language 4) · Text size slider (visual) ·
Read aloud switch. **Buttons:** Continue → home.html.

**P2 · Public home — public/home.html** · nav Home
Search input (form → schemes.html) · KPI card "This year: 1.2B paid · 92% confirmed received in full" · 3 featured scheme cards ·
Area-map teaser (small SVG) · "Recent improvements" list (2 items). **Buttons:** Find schemes for me → eligibility.html ·
See open data → transparency.html · Track a complaint → track.html · Report a concern (red) → report-concern.html ·
Log in → login.html · Register → ../citizen/register.html.

**P3 · Schemes — public/schemes.html** · nav Schemes
Filter chips (All, Families, Elderly, Disability, Education, Emergency, Housing) · list of 6 scheme cards (name, 1-line, amount, who).
**Buttons:** card → scheme-detail.html (all go to Household Aid detail).

**P4 · Scheme detail — public/scheme-detail.html**
Title Household Aid · amount 500.00 monthly · Who can apply (4 bullets) · Documents needed · How payment works (mini timeline) ·
How to complain (3 steps) · Helpline. **Buttons:** Check eligibility → eligibility.html · Apply (login) → login.html · Listen (visual) · Share (visual).

**P5 · Eligibility — public/eligibility.html** · form steps (stepper 1/3 shown with all questions on one page):
Household size (select), Monthly household income band (radio), Anyone aged 60+ (yes/no), Anyone with disability (yes/no), Area (select).
**Buttons:** See results → eligibility-result.html.
**P5b · Eligibility result — public/eligibility-result.html**: 3 matching schemes with "Likely eligible" badges. Apply → login.html.

**P6 · Transparency — public/transparency.html** · nav Open data
Selectors (Scheme, Area, Period) · KPIs: Sanctioned · Paid · Confirmed full % (donut 92%) · Complaints this month 1,940 ·
Avg days to resolve 4.1 · bar chart by region · table of recent sanctions (S-2026-0441 etc.). **Buttons:** Open sanction → sanction.html · Download data (visual).

**P7 · Sanction public page — public/sanction.html**
S-2026-0441, Household Aid Nov, District East, 8.4M, 16,800 households · anonymised trail timeline (§6.4 without names) ·
"Held at a local office for 9 days (limit 3) — under review". **Buttons:** Report concern on this sanction → report-concern.html.

**P8 · Area map — public/area-map.html**
SVG map of Branch A–D coloured by confirmed-full % with legend; project pins. Layer chips (Confirmation, Complaints, Projects).
**Buttons:** Branch A region → sanction.html · pin → project.html.

**P9 · Project — public/project.html**
"House repair grants — Village 12" budget 240,000 · stages with 3 photo placeholders (grey boxes with date/GPS captions) · progress 66%.
**Buttons:** Upload my photo → login.html · Report concern → report-concern.html.

**P10 · Report a concern — public/report-concern.html**
Category chips · Location select · Description textarea · Add photo / record voice (visual buttons) · Optional contact (phone) ·
note "You can stay anonymous". **Buttons:** Submit → report-concern-done.html.
**P10b · Done — public/report-concern-done.html**: Tip reference T-88213 · "Keep this number to follow up" · Track → track.html.

**P11 · Track — public/track.html**: Case/Tip ID input · Phone input · Get OTP. **Buttons:** Track → track-result.html.
**P11b · Track result — public/track-result.html**: shows C-1042 public status (status, level L3, due date, timeline titles without names).

**P12 · Help — public/help.html**: FAQ accordion (6 Q&As) · Helpline card · Nearest counter list · Chat assistant card.
**Buttons:** Call (tel: link) · Find counter (→ area-map.html) · Chat (visual).

**P13 · Log in — public/login.html**: ID number or phone · Get OTP. **Buttons:** Get OTP → otp.html · Register → ../citizen/register.html.
**P13b · OTP — public/otp.html**: 6 boxes · resend timer text. **Buttons:** Verify → ../citizen/home.html.

### 13.2 Beneficiary (mobile)

**B1 · Register — citizen/register.html** · no nav · stepper 1/4
ID number · Full name · Date of birth · Phone · checkbox "I agree you may verify my identity". **Buttons:** Scan ID card (visual) · Continue → otp.html.

**B2 · OTP — citizen/otp.html** · stepper 2/4. **Buttons:** Verify → set-pin.html · Resend · Change number → register.html.

**B3 · Set PIN — citizen/set-pin.html** · stepper 3/4 · PIN + confirm · switch "Use fingerprint / face". **Buttons:** Save → consent.html.

**B4 · Consent — citizen/consent.html** · stepper 4/4 · plain-language list: what we store, why, who sees it, how long ·
Listen button. **Buttons:** I agree → home.html · Read more (details accordion).

**B5 · Home — citizen/home.html** · nav Home
Greeting "Hello, Siti Aminah" + Branch A · Card success: "Next payment 500.00 · Household Aid · due 20 Dec" ·
Card danger: "November: you reported 300.00 of 500.00" with link Confirmations · Card warning: "1 open complaint C-1042 —
now with District officer (Level 3) · due 21 Nov 17:00" + timer bar 78% risk · Quick tiles (My benefits, Money trail, Payments, Help) ·
Announcement card. **Buttons:** Report a problem (red, block) → complaint-type.html · Open case → case-detail.html ·
Money trail → money-trail.html · Listen (visual).

**B6 · My benefits — citizen/benefits.html** · nav Benefits
3 cards: Household Aid 500.00 (Active, next 20 Dec) · Elderly Allowance 300.00 for Fatimah (Active, you are representative) ·
Education Aid 150.00 for Adam (Active, next 05 Jan). Application card: Disability Allowance — In review.
**Buttons:** card → benefit-detail.html · Apply for more → apply.html · Application → application-status.html.

**B7 · Benefit detail — citizen/benefit-detail.html**
Household Aid · entitlement 500.00 monthly · eligibility basis · office Branch A · officer Aisyah Rahman · documents ·
**Buttons:** Payment history → payments.html · Money trail → money-trail.html · Complain about this benefit → complaint-type.html.

**B8 · Payments — citizen/payments.html**
Year select · list Jun–Nov: date, expected, credited, my confirmation badge (Nov: "Reported 300.00" orange).
**Buttons:** row → money-trail.html · Download statement (visual).

**B9 · Money trail — citizen/money-trail.html**
Header: Household Aid · November · Sanction S-2026-0441 · Your amount 500.00 · vertical `.timeline` with §6.4 steps
(Approved 02 Nov · Released 04 Nov · Region 06 Nov · District 07 Nov · **Branch A held 9 days — limit 3 (problem)** ·
Paid to your bank 17 Nov · **You confirmed: 300.00 received (problem)**). Info card "We are checking why".
**Buttons:** Complain about this delay → complaint-details.html · View my case C-1042 → case-detail.html.

**B10 · Confirm payment — citizen/confirm-payment.html**
Card: "500.00 credited · Bank ****4521 · 17 Nov · Household Aid" · question "Did you receive the full amount?" ·
**Buttons:** Yes, received full (green) → confirm-thanks.html · Received less (orange; shows amount input inside `<details>`) → complaint-details.html ·
Not received (red) → complaint-details.html · Someone asked me for money (navy) → report-protected.html.

**B10b · Thanks — citizen/confirm-thanks.html**: big check ✓ "Thank you. Your answer helps make sure everyone gets their full amount." → Home.

**B11 · Payment problem — citizen/payment-problem.html**
Alert danger "Payment for Elderly Allowance could not be credited" · Reason in plain words "The name on the bank account does not match" ·
Steps 1-2-3 to fix · nearest place list. **Buttons:** Fix bank details → bank.html · Book appointment → appointments.html · Ask for help → complaint-type.html.

**B12 · Complaint type — citizen/complaint-type.html** · no nav, back arrow
Title "What is the problem?" · tile grid (icon + label): Money not received · Received less · Payment delayed · Payment failed ·
Money demanded (bribe) · Threat or harassment · Name removed / rejected · Wrong details · Project not done · Staff / service · Emergency aid · Something else.
Link "Not sure? Answer 3 questions" (visual). **Buttons:** every tile → complaint-details.html (Money demanded and Threat → report-protected.html).

**B13 · Complaint details — citizen/complaint-details.html** · stepper 1/3
Pre-filled card "Household Aid · November · S-2026-0441" · Expected amount 500.00 · Received amount 300.00 · Date 17 Nov ·
Where it happened (select: Bank / Cash-out agent / Office / Other) · Who was involved (optional) · Description textarea ·
Speak button (visual). **Buttons:** Next → complaint-evidence.html · Cancel → home.html.

**B14 · Evidence — citizen/complaint-evidence.html** · stepper 2/3
Add photo · Upload document · Record voice note (all visual; show 1 sample thumbnail "receipt.jpg") · tip text.
**Buttons:** Next → complaint-review.html · Skip → complaint-review.html.

**B15 · Review — citizen/complaint-review.html** · stepper 3/3
Summary list · Priority "High — answer within 1 working day" · Contact by (App / SMS / Call) chips · switch "Protect my identity" ·
**Buttons:** Edit → complaint-details.html · Submit → complaint-submitted.html.

**B16 · Submitted — citizen/complaint-submitted.html**
Success icon · "Case C-1042" big · "Owner: Case officer, Branch A" · "Answer by: 20 Nov 17:00" · What happens next (4-step list incl.
"If not solved in time, your case moves up automatically") · **Buttons:** Track my case → case-detail.html · Save as image (visual) · Home → home.html.

**B17 · My complaints — citizen/complaints.html** · nav Complaints
Tabs: Open (1) · Waiting for me (0) · Closed (1). Open: C-1042 row (category, level tag "L3 District", badge Escalated, timer 78%).
Closed: C-1035 (Closed ✓, ★5). **Buttons:** row → case-detail.html · New complaint → complaint-type.html.

**B18 · Case detail — citizen/case-detail.html** (C-1042)
Status card: "Now with: District officer (Level 3) — Kumar Raj" · "Escalated — previous deadline missed / critical" · Due 21 Nov 17:00 · timer 78% ·
escalation ladder mini-graphic L1✓→L2 (skipped)→**L3** · Timeline (§6.5 history, 7 items) · Messages (1 from officer) · Documents (receipt.jpg).
**Buttons:** Add information (→ complaint-evidence.html) · Message officer (modal with textarea) · Escalate now (disabled style + hint
"Available after the deadline") · Withdraw (modal confirm). Also a demo link at bottom: "See what happens when a solution is proposed" → review-solution.html.

**B19 · Review solution — citizen/review-solution.html**
Card "Proposed solution by Kumar Raj, District officer": "200.00 re-credited to your bank ****4521 on 20 Nov (ref RC-55120). Agent suspended." ·
proof row. **Buttons:** Accept & close → rate.html · Reject → modal (reason textarea + "Send to Regional director") → case-detail.html#rejected.

**B20 · Appeal — citizen/appeal.html**: reason textarea, new evidence upload, note "One appeal within 30 days, reviewed independently". Submit → complaints.html.

**B21 · Rate — citizen/rate.html**: 5 stars (radio), tags (Fast, Polite, Money paid, Clear updates), comment. Submit → complaints.html · Skip.

**B22 · Inbox — citizen/inbox.html** · nav Inbox
Tabs All / Payments / Cases / News. Items: "500.00 credited — please confirm" (→ confirm-payment.html) · "Case C-1042 escalated to District officer" (→ case-detail) ·
"Field visit 24 Nov for Disability Allowance application" · "Elderly Allowance payment failed — action needed" (→ payment-problem.html) · announcement.

**B23 · Me menu — citizen/menu.html** · nav Me — list from §8.2 with icons + avatar header (Siti Aminah, ID masked).

**B24 · Household — citizen/household.html**: members table (name, relation, age, special needs). Request change (modal).
**B25 · Bank — citizen/bank.html**: masked account, status Verified, history. Request change → form in modal with warning "3-day safety wait; SMS to your old number".
**B26 · Documents — citizen/documents.html**: list (Approval letter, Payment statement Oct, Case C-1035 decision). View / Download (visual) / Upload.
**B27 · Apply — citizen/apply.html**: stepper (Person → Situation → Documents → Review) all on one page; Save draft; Submit → application-status.html.
**B28 · Application status — citizen/application-status.html**: Disability Allowance for Fatimah: timeline Submitted 10 Nov ✓ · Checks ✓ · Field visit 24 Nov (current) · Decision · Buttons: Provide info, Reschedule visit → appointments.html.
**B29 · Appointments — citizen/appointments.html**: upcoming (24 Nov 10:00 field visit) + book form (office, date, slot chips). Book → appointments.html#booked.
**B30 · Representatives — citizen/representatives.html**: "You act for: Fatimah Hassan (valid to Dec 2027)" · "Acting for you: none" · Add / Remove (modals) · View actions log.
**B31 · Report protected — citizen/report-protected.html**: `.protected` banner explaining who sees identity · what happened (chips: asked for money, threatened, took part of my money, other) · who (optional) · where · when · amount · evidence. Submit → complaint-submitted.html (variant text "Sent to Integrity Unit — P1 Critical").
**B32 · Community list — citizen/community-list.html**: Household Aid beneficiaries in your community (masked names e.g. "S*** A***, Street 4"), button "I don't know this person" per row (→ modal confirm).
**B33 · Projects — citizen/projects.html**: 3 project cards with progress; Upload photo (visual).
**B34 · Settings — citizen/settings.html**: see §14.1.
**B35 · Help — citizen/help.html**: chat-style assistant mock (3 bubbles), FAQ accordion, helpline, counters.
**B36 · Privacy — citizen/privacy.html**: what we store (list), who accessed my record (table: date, role, reason — e.g. "19 Nov, Field officer, verification visit"), Download my data, Request correction.

### 13.3 Community agent (mobile) — agent/
**A1 home.html**: KPIs (Visitors today 9 · Cases filed 3 · Follow-ups due 5) · big buttons New assisted complaint → find-person.html · Find person → find-person.html · list of today's visits.
**A2 find-person.html**: search by ID/phone → result card Siti Aminah (masked) · verify by OTP / fingerprint / ID scan (buttons, visual) → consent.html.
**A3 consent.html**: statement text, Read aloud, "Person entered OTP" checkbox. Capture consent → complaint.html.
**A4 complaint.html**: compact version of B12–B15 on one page (type chips, amounts, description, evidence). Submit → receipt.html.
**A5 receipt.html**: Case C-1055, due date; Send SMS to person · Print (visual) · Home.
**A6 cases.html**: list of 3 filed cases with status. **A7 follow-ups.html**: people with unconfirmed payments (5 rows): Call · Mark visited · Record answer (modal: full/less/none).

### 13.4 Field officer (mobile) — field/
**F1 tasks.html**: tabs Today/Upcoming/Done · task cards (T-221 Siti Aminah verification — Done; T-224 Fatimah disability visit 24 Nov; T-226 House repair stage 2 inspection) · section `#map` with SVG pins. Start → task-detail.html.
**F2 task-detail.html**: household, reason, linked case, checklist preview, Call, Navigate (visual). Start visit → verify.html.
**F3 verify.html**: checklist (lives here, household size, amount received, asked for money? yes/no, notes). Next → capture.html.
**F4 capture.html**: camera placeholder with overlay "GPS 3.1412, 101.6865 · 19 Nov 14:12" (generic coordinates fine), stage select, note. Capture / Retake. Next → signoff.html.
**F5 signoff.html**: summary, buttons OTP sign-off / Signature / Person refused (reason). Submit → sync.html.
**F6 sync.html**: "2 items waiting — offline", list, Sync now → sync.html#synced (alert).
**F7 inspection.html**: project stage checklist, quality score radios, photos. Submit → tasks.html.
**F8 performance.html**: visits done 46, on-time 94%, issues found 7.

### 13.5 Case officer L1 (desktop) — officer/
**O1 home.html**: page header "Good morning, Aisyah" · KPI tiles: Due today 4 · At risk 3 · Overdue 0 · New 1 · Waiting citizen 1 ·
Card "My cases due soon" (5 rows from §6.5 with timer bars) · Card "Payment exceptions (2)" · Card "Red flags on my branch (2)" ·
Card "Notices" (E3 at-risk alert for C-1051). **Buttons:** Open my cases → cases.html · Open exceptions → exceptions.html.

**O2 cases.html**: tabs New(1) / In progress(4) / Due soon(3) / Overdue(0) / Waiting(1) / Referred(0) / Escalated away(2: C-1042, C-1033 history) ·
filters row (scheme, category, priority, area selects) · table columns: ☐ · Case · Person · Category · Prio · Level · Status · Timer · Due · Owner ·
row links → case-detail.html. Bulk: Acknowledge selected (visual). Pagination.

**O3 case-detail.html** (C-1051 Rahman Ali — Not received 500.00):
Header: Case C-1051 · badges P2 High, L1, In progress · timer bar 85% "At risk — due today 17:00" ·
Action bar: Acknowledge (#modal-ack) · Call (#modal-call) · Request info (#modal-info) · Field visit (field-visit.html) · Refer (refer.html) ·
Propose solution (action-report.html, primary) · More ▾ (details: Mark duplicate #modal-merge, Request rejection → request-rejection.html, Escalate #modal-esc).
Tabs: **Summary** (complaint text, channel App, filed 18 Nov) · **Money trail** (timeline S-2026-0441 for this person: credited failed "account closed") ·
**Beneficiary** (profile, household, bank masked, other cases) · **Payments** (table) · **Evidence** (2 thumbnails) ·
**History** (events) · **Notes** (internal notes + add). Right panel: SLA box (acknowledge ✓, resolve due, escalation path "Next: Lee Mei Ling (L2) at 17:00"),
Related cases (C-1049 same scheme).
Modals: ack (template message preview, Send → case-detail.html#ack-done), call (masked call button, outcome select, Save), info (what is needed, by date, note "clock pauses"), merge, esc (reason, "Escalate to L2").

**O4 field-visit.html**: assign field officer (select Zul Ismail), reason, checklist items, due date. Create task → case-detail.html#task-done.
**O5 refer.html**: team select (Finance & Payments / Bank liaison / Other department), question, due. Refer → case-detail.html#ref-done.
**O6 action-report.html**: outcome type radios (Paid / Corrected / Explained / Other) · Payment reference (required, e.g. RC-55131) · amount · attach proof ·
message to citizen (template) · preview card. Submit for citizen review → case-detail.html#proposed. Note "You cannot close without proof".
**O7 request-rejection.html**: reason, rule cited (select), evidence. Send to supervisor → ../supervisor/approvals.html.
**O8 exceptions.html**: table of failed payments/validation issues (C-1051 account closed; Kavitha name mismatch; 10 others) with Fix record / Contact / Re-credit request.
**O9 beneficiary.html**: Siti Aminah profile tabs (Profile, Household, Benefits, Payments, Cases, Access log).
**O10 flags.html**: F-301, F-302 explanation cards; Explain / Correct / Escalate.
**O11 messages.html**: 2-pane chat list + thread (Lee Mei Ling, Zul Ismail, Finance).
**O12 knowledge.html**: search, articles list, reply templates with "Insert" (visual).
**O13 performance.html**: cases handled 64 · on-time 91% · breaches 1 · reopen 4% · rating 4.4 · bar chart by month.

### 13.6 Local office head L2 (desktop) — supervisor/
**S1 home.html**: KPIs (§6.6 Branch A) · Team workload bar chart (Aisyah 12, Daniel 7, Priya 15 red, Hafiz 4) · At-risk list (6) ·
Escalated to me (3: C-1033, C-1056, C-1058) · Approvals waiting (4) · Office scorecard mini.
**S2 cases.html**: like officer/cases for whole branch + Owner column; Reassign (#modal-reassign with officer list & load).
**S3 approvals.html**: tabs Rejections(1)/Extensions(1)/List changes(1)/Bank changes(1); each with Approve / Return with comment.
**S4 escalated.html**: table of 3 escalated cases with "Breached by" column (Priya Nair) · actions per row: Solve myself (→ ../officer/action-report.html) ·
Direct officer (→ direct.html) · Reassign (#modal) · Escalate (#modal). Banner explaining "You now own these cases. Your deadline: …".
**S5 direct.html**: case C-1033 summary, officer select, instruction textarea, new deadline (date+time), checkbox "I stay accountable". Send → escalated.html#sent.
**S6 lists.html**: Household Aid Nov list for Branch A: 4,200 people · validation results (4,188 ok, 12 exceptions) · status Frozen 08 Nov · Published ·
Upload / Validate / Freeze / Publish buttons (visual, some disabled).
**S7 funds.html**: table per sanction: received, split, spent, held days (S-2026-0441 9 days red), actions Confirm receipt / Record spend / Attach docs.
**S8 scorecard.html**: on-time %, breaches, reopen, satisfaction, confirmation %, held days; compare to district average (bars).
**S9 review-pack.html**: auto agenda list: breaches (Priya Nair 2), flags F-301/F-302, INC-07, actions with owner & date; Download (visual).

### 13.7 District officer L3 (desktop) — district/
**R1 overview.html**: KPI row (§6.6 District East) · donut "Amount confirmed full: 94%" (7.9M of 8.4M; branch % in the bar chart are % of people) · gap card 0.5M red ·
Branch confirmed-full bar chart · Escalations at my level (9) preview · Incident INC-07 card · Red flags (14) preview · Held funds card (Branch A 9 days).
**R2 map.html**: SVG map Branch A–D coloured, KPI selector chips, legend; click branch → overview.html.
**R3 escalations.html**: table 9 cases incl. C-1042 (P1, from L1, Integrity linked, due 21 Nov 17:00), C-1038, C-1018 … Actions: Solve myself · Direct · Reassign ·
Order inspection · Escalate. Case drawer: link "Open" → ../officer/case-detail.html (note chip "opens case view").
**R4 ranking.html**: table Branch A–D: confirmed %, on-time %, breaches, held days, satisfaction, composite score, trend arrows.
**R5 incidents.html**: INC-07 card: 14 linked cases list, map pin, root cause "Agent AG-77 deductions (suspected)", task force, Message all affected (#modal-bulk).
**R6 pipeline.html**: stacked flow table: per sanction amount at Region / District / Branch / Paid / Confirmed with days held; S-2026-0441 highlighted.
**R7 flags.html**: §6.7 table with filters; actions Assign · Open investigation (→ ../integrity/case.html) · Dismiss (#modal reason).
**R8 inspection.html**: target (Branch A / households sample), reason, due date, assign field team. Create → overview.html#insp.
**R9 reports.html**: list of standard reports with Generate / Schedule (visual): Sanction-to-confirmation, Fund pipeline, SLA performance, Escalations, Satisfaction, Exclusion.
**R10 review.html**: weekly review agenda auto-built; decisions text area per item; Assign follow-up.

### 13.8 Regional director L4 — regional/
**overview.html**: Region North KPIs (§6.6) · district comparison bars · escalations at L4 (6) · late cases 38 card. Sidebar other links → ../district/*.
**escalations.html**: 6 cases at L4 (include C-1029 history which later went to L5) with same actions as R3.

### 13.9 HQ director L5 — hq/
**H1 dashboard.html**: national KPIs (§6.6) · regions bars · schemes table (paid, confirmed %, complaints, avg days) · alerts.
**H2 escalations.html**: 11 cases at L5 incl. C-1029 (breached L1–L4, shows chain of breaches) · actions incl. "Escalate to Minister".
**H3 sanctions.html**: table of sanctions with status; New sanction button.
**H4 sanction-new.html**: scheme select, period, amount, area split table (District East 8,400,000 …), target count, order document upload, approval route note
("Above 5M → Minister signature"). Submit for approval → sanction-detail.html#sent.
**H5 sanction-detail.html**: S-2026-0441 full trail (§6.4 with names), approvals, releases, list stats, confirmations, linked flags & cases.
**H6 releases.html**: releases vs sanctions table; held-days column.
**H7 scheme-requests.html**: 2 proposed rule changes with Approve / Reject.
**H8 integrity.html**: investigations summary (23 open), INV-58 card, outcomes chart.
**H9 recovery.html**: table: case/investigation, amount determined, recovered, re-credited to people, status; totals 3.45M of 5.10M (68%).
**H10 insights.html**: top complaint causes bar chart, root-cause tags, "Create improvement action" (#modal).

### 13.10 Top leadership L6 (mobile, `body.theme-leader`) — leader/
**T1 today.html** · nav Today: 5 KPI tiles (§6.6 leader) · "Top 3 issues" cards (each → case.html) · Listen to summary (visual) · Approvals (2) button → approvals.html.
**T2 alerts.html** · nav Alerts: 3 critical cards: INC-07 cash-out deductions (Integrity day 2) · C-1038 money demanded · Flood area emergency relief delays (Region South). Open → case.html.
**T3 my-level.html** · nav My level: 2 cases at L6: C-1021 (INC-07 cluster), C-1060 housing stage delays. Open → case.html.
**T4 case.html**: C-1021 summary · full escalation chain L1→L6 with who breached · current status · actions: **Direct with deadline** (#modal-direct: choose official (Regional director / HQ director), instruction, deadline) ·
Assign investigation · Call responsible officer (tel) · Close with proof (disabled until proof).
**T5 approvals.html** · nav Approve: 2 sanctions above limit (Emergency Relief Region South 12M; Housing Grant 6.5M) with Review / Approve & sign (#modal sign with PIN) / Return.
**T6 regions.html**: ranking North 89 · South 93 · Central 94 with trend.
**T7 digest.html**: today's digest text sections (Money, Complaints, Escalations, Integrity) + archive list.
**T8 trust.html**: trust index 78/100, satisfaction 4.1, reopen 7%, confirmation 71%.

### 13.11 Finance — finance/
**FN1 incoming.html**: funds received table · Confirm receipt buttons.
**FN2 release-new.html**: sanction select (S-2026-0441), amount, destination (Region North), documents, approver; Save · Submit for approval · e-sign (#modal).
**FN3 reconciliation.html**: batch B-3302: list total 2,100,000 = sent 2,100,000; credited 2,094,000; failed 6,000 (12); confirmed full 1,810,000; mismatch rows.
**FN4 batches.html**: batches table (B-3302 Sent ✓), Generate batch, Send (visual).
**FN5 returns.html**: 12 failed payments with reason codes, Re-credit / Return funds.

### 13.12 Integrity — integrity/
**IN1 inbox.html**: 4 new items (C-1042, C-1038, F-303, F-306) with Triage buttons: Investigate (→ case.html) / Dismiss (#modal) / Refer.
**IN2 case.html**: INV-58: `.protected` shows **reporter identity visible** (only here: "Reporter of C-1038: Nor Hidayah, phone 013-***-2290") ·
evidence list, linked cases/flags, timeline, notes, suspected 41,200.
**IN3 tasks.html**: plan tasks (interview agent AG-77, bank withdrawal logs, 10 household calls) with due dates & status.
**IN4 outcome.html**: finding (Proven), action (agent contract terminated; referred for enforcement), notify affected people checkbox. Record → recovery.html.
**IN5 recovery.html**: amount 41,200 determined · received 12,000 · re-credited to 14 people 2,800 · Add receipt (#modal).

### 13.13 Audit — audit/
**AU1 plans.html**: plans list (Household Aid Q4 sample) · New plan.
**AU2 sample.html**: sample settings (random/risk), generated list of 25 sanctions/cases.
**AU3 trail.html**: read-only S-2026-0441 trail with "Integrity check: ✓ all 9 records verified" badge; Export pack (visual).
**AU4 findings.html**: findings table (A-12 Holding beyond limit Branch A — owner Kumar Raj — due 30 Nov) · New finding (#modal).

### 13.14 Call centre — callcentre/
**CC1 desk.html**: caller lookup by phone/ID → result Siti Aminah with open case C-1042 and quick actions.
**CC2 phone-complaint.html**: script panel (left) + form (right) like B12–B15. Submit → desk.html#filed (SMS receipt sent).
**CC3 outbound.html**: random check-in list (10 people), script, answer radios (full/less/none, asked for money?), Create case.
**CC4 satisfaction.html**: closed cases sample with rating input, Reopen button.

### 13.15 Admin — admin/
**AD1 users.html**: tabs Users / Roles & permissions (§7.3 matrix) · users table (name, role, unit, level, deputy, status) · Add user (#modal), Bulk import.
**AD2 hierarchy.html**: tree (nested `<details>`): Leadership Office › Welfare HQ › Region North › District East › Branch A–D; Add level / unit (#modal).
**AD3 schemes.html**: schemes table; detail panel for Household Aid: amount, schedule, rules, holding limit per level (3 days), documents; New version.
**AD4 sla.html**: §10.2 matrix as editable inputs per priority × level; reminder % (50), at-risk % (75); skip rules; cluster threshold (10 in 7 days);
pause max (7 days); extension rule. Buttons Simulate (#modal shows example timeline) · Publish (→ sla.html#published) · version history list.
**AD5 categories.html**: §11.1 categories with default priority, start level, keywords.
**AD6 templates.html**: events list; editor for "Case escalated" in 4 languages with placeholders {case_id} {level} {owner} {due}; Preview; Test send.
**AD7 calendar.html**: working hours, holiday list by area, emergency mode switch per area.
**AD8 integrations.html**: cards: Bank feed (Connected), Finance system (Connected), Identity check (Connected), SMS (Degraded), Records (Connected); Test.
**AD9 audit-log.html**: searchable table (time, user, action, object, device) incl. "Kumar Raj viewed C-1042".
**AD10 health.html**: uptime 99.97%, queue backlog, failed messages 12 (Retry).
**AD11 content.html**: FAQ & announcements editor; languages list.
**AD12 rules.html**: red-flag rules RF01–RF12 with thresholds, destination, enable switch, Backtest (#modal result).

### 13.16 Shared — shared/
**notifications.html**: full list with filters (All, Escalations, Approvals, Flags, System), mark read.
**settings.html**: §14.2. **profile.html**: name, role, unit, level, deputy, contact, MFA status, sessions.
**about-demo.html**: what this demo is, data-flow diagram (§11.1, CSS boxes), escalation ladder, legend of colours/badges, link to index.

---

## 14. Settings screens

### 14.1 Citizen settings (citizen/settings.html)
- **Language**: radio (English / Language 2 / Language 3 / Language 4)
- **Text size**: Small / Normal / Large / Extra large (chips)
- **Read aloud**: switch · **High contrast**: switch · **Dark mode**: switch
- **Notifications**: Payment alerts (App ✓ SMS ✓ Call ☐) · Case updates (App ✓ SMS ✓) · News (App ☐)
- **Quiet hours**: 22:00–07:00
- **Security**: Change PIN · Fingerprint/face login switch · Logged-in devices (list with "Sign out")
- **Representatives**: link · **Privacy & my data**: link
- Buttons: Save → settings.html#saved · Log out → ../public/home.html

### 14.2 Officer/staff settings (shared/settings.html)
- Profile language & time zone · Theme (Light/Dark) · Density (Comfortable/Compact)
- **Notifications** matrix: rows (New case, Reminder 50%, At risk 75%, Escalated to me, Direction received, Approval needed, Red flag, Daily digest) ×
  columns (In-app, Push, Email, SMS) as checkboxes
- **Out of office / leave**: dates + deputy select ("Cases will route to Daniel Tan")
- **Security**: MFA status, registered devices, change password
- **Digest time**: 07:30
- Buttons: Save · Cancel. Sidebar: "Back to my home" with links to each role home.

---

## 15. Demo scripts (link these from index.html)

1. **"Money reached me — but not all of it"** (citizen): citizen/inbox → confirm-payment → Received less → complaint-details → evidence → review → submitted → case-detail (escalated to L3).
2. **"The officer's day"**: officer/home → cases → case-detail C-1051 → Acknowledge modal → Propose solution → action-report → back with "Sent to citizen".
3. **"Nobody can sit on a complaint"**: supervisor/escalated → direct → district/escalations → regional/escalations → hq/escalations → leader/case (full chain).
4. **"Follow the money"**: hq/sanction-detail S-2026-0441 → district/pipeline (Branch A held 9 days) → district/flags F-301 → citizen/money-trail.
5. **"From red flag to recovery"**: district/flags F-303 → integrity/inbox → integrity/case INV-58 → outcome → recovery → hq/recovery → leader/today.

---

## 16. Build phases (same order as PROGRESS.md)
- **Phase 0** – CSS foundation + index.html + shared/about-demo.html.
- **Phase 1** – Demo story pages (stories 1–5): the core ~45 pages.
- **Phase 2** – Remaining citizen & public pages.
- **Phase 3** – Remaining staff pages (officer, supervisor, district, regional, HQ, leader).
- **Phase 4** – Units (finance, integrity, audit, call centre), agent, field.
- **Phase 5** – Admin & shared settings/notifications/profile.
- **Phase 6** – QA pass (§17) and link check.

## 17. QA checklist
- [ ] No `<script>` or `on*=` attributes anywhere (search the project).
- [ ] Every `href` resolves to an existing file (or `#id` that exists on the page).
- [ ] Every page has caption/role chip and a "Switch role" link to `../index.html`.
- [ ] Same names, IDs, amounts and dates as §6 everywhere (C-1042 = Siti, 300 of 500, L3 Kumar Raj, due 21 Nov 17:00).
- [ ] Timer bars use correct state class for the % shown.
- [ ] Tabs, modals and dropdowns work without JS in Chrome, Edge, Firefox, Safari.
- [ ] Phone frame centred; desktop shell usable at 1366×768 and 1920×1080.
- [ ] Focus outline visible; form fields have labels; images/icons have aria-labels.
- [ ] No country names, laws, or real organisations in any text.
