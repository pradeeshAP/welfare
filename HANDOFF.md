# HANDOFF.md — Session handoff (keep this current after EVERY page)

> Any Claude Code session (any account) must read this file first, then PROGRESS.md,
> then only the BUILD_SPEC.md sections needed for the next task.

## Status at a glance
- **Last updated:** 26 Oct 2026 — session #2 (design review: layout fixes, dialogs, 38 new screens)
- **Current phase:** Phase 6 — QA done; project complete and verified
- **Last completed file:** all 156 pages (see PROGRESS.md — every box ticked)
- **Next up:** optional polish only (see "Known issues")
- **Pages done:** 194 screens (156 original + 38 added in session #2), each generated in two views = 391 files

## In progress
- File: —
- Plan / sections done so far: —
- What is still missing: —



## Session #2 review round (26 Oct 2026) — read this
Everything lives in `welfare-demo-spec/` (the generator is `welfare-demo-spec/_src`). What changed:
- **Filter bars / toolbars:** the tall blank fields were a nested `.field` flex-basis bug (`desktop-ui.css`). Labels now sit above, buttons line up with the input bottoms, no inline `flex` styles.
- **Stat cards:** `kpi()` no longer draws sparklines or big icons. A `.kpi-row` is ONE strip card (max 6 stats). Extra numbers moved into cards (see supervisor home, district overview, HQ dashboard).
- **Dialogs:** `modal()` splits title / scroll area / action bar; only `.modal-scroll` scrolls, with its thin scrollbar inside the box. Drawers use `side_drawer()`.
- **No horizontal scroll:** tables wrap, row actions are icon buttons (`acts()`), `case_row` merges Timer + Due, tabs and chips wrap, phone matrices are shrunk. Check with `node _src/audit_cdp.mjs desktop 1366 800` (also 1280, 1920, `mobile 500 1000`).
- **No descriptions under headings:** `subtitle=`/`sub=` kwargs are ignored by `render.py`; `strip_desc()` removes `.page-sub` under `.page-title`; `dedupe_heading()` drops body headings that only repeat the page title.
- **Switch role:** dropdown (`role_switch()` in `kit.py`) beside the Mobile | Desktop switch on every screen (top bar and phone caption).
- **Dead buttons:** every former `href="#"` now opens a dialog or confirmation. Shared registry in `_src/actions.py` (`href="#act-<key>"`, build adds dialog + `#done-<key>` message; forms that post to their own page get an automatic confirmation).
- **New screens (38):** `_src/p_new_a.py` (public chat, counters, staff sign-in, forgot PIN, signed-out; citizen profile, change PIN, acting-for; agent visit log, training x2; leader digest-day; officer article; shared digest, change password, help, search), `p_new_b.py` (officer new case, request extension, schedule; office head team, officer detail; district branch, task force, inspections; regional ranking; HQ emergency, budget, reports; finance batch detail), `p_new_c.py` (integrity new investigation, interview; audit new plan, finding detail; call centre call log, callbacks; admin user detail, public data & retention).
- **Working UI without JS:** scheme filter chips (`filter_chips`, `.filterable`), side tabs (`tabs(side=True)`: notification templates, officer messages), real file choosers (`pick()`).
- **Tools:** `_src/audit_cdp.mjs` (layout audit through headless Chrome; serve the folder on port 5173 first) and `_src/shots_cdp.mjs` (screenshots of every page).

## Two views (added after review) — read this first
- Every screen exists twice: `mobile/<role>/<page>.html` (phone frame) and `desktop/<role>/<page>.html` (full layout). `index.html` lets you choose; `mobile/index.html` and `desktop/index.html` are the role launchers. Every page has a **Mobile | Desktop** switch (phone: caption pill above the phone; desktop: top bar) that opens the same screen in the other view.
- Source is still one definition per screen (`mobile(...)` or `desktop(...)` in `_src/p_*.py`). `_src/render.py` renders it natively and cross-renders it: phone-style screens become a web portal in the desktop view (`.web-col` + role sidebar), and staff screens become phone screens (bottom menu of the first 4 items + a “More” sheet, KPI grid in 2 columns, tables turn into stacked cards; wide matrices keep `class="keep"` and scroll).
- CSS is split: shared `mobile-ui.css` + `desktop-ui.css` (components used in both views), `mobile.css` (phone frame, `.from-desktop` adaptations), `desktop.css` (shell, `.web-col`, responsive rules). Desktop view is responsive (rail sidebar below 900 px, scrolling nav strip below 640 px); the phone frame fills a real phone below 480 px. Phone height is 780–980 px.
- **Whitespace rules:** stat cards (`kpi`) use the width (icon + scaling figures + small trend line on wide cards); toolbars flex to fill; forms use `fsec()` / `form-grid` so fields flow across the card; cards that share a row spread their content. Check with `_src/whitespace_audit.js` (instructions inside; run at 1366 and 1920). Last run: clean.
- **Fields:** government-grade verification/document fields were added to registration, applications, household/bank/representative changes, documents, appeals, protected reports, field verification and inspection, officer forms, sanctions, releases, batches, outcomes, audit plans/findings, phone complaints, users, hierarchy, categories, calendar, integrations, rules, FAQ, and a full **scheme editor** (`admin/scheme-edit.html`, 7 tabs).
- Helpers added in `kit.py`: `fsec`, `wide`, `facts`, `docrow`, `docgrid`, `fform`, `side_by_side`, `kpi_spark`.

## How the project is built (IMPORTANT — different from the original CLAUDE.md plan)
Pages are **generated** from Python templates so every screen shares the same markup and styling.
- Source: `_src/` — `actions.py` (shared dialogs), `p_new_a/b/c.py` (screens added in session #2), `kit.py` (templates + components + shared demo data), `icons.py` (icon set), one `p_*.py` per role, `build.py`.
- Rebuild everything: `python _src/build.py` (writes `css/icons.css` and all 156 `.html` files).
- Check everything: `python _src/qa.py` (tags, ids, labels, links, no JS) and `python _src/verify_spec.py` (every screen against BUILD_SPEC §13).
- **Edit the generator, not the HTML**, otherwise the next rebuild overwrites your change.
- Output is plain HTML + CSS. There is no JavaScript anywhere. Open `index.html` by double-clicking (it links into `mobile/` and `desktop/`).

## Decisions made (anything not in BUILD_SPEC.md)
- **Typography is Poppins** (user's explicit request, overrides the "no web fonts" rule). The five weights (300–700, latin subset, ~8 KB each) are bundled in `/fonts` and declared with `@font-face` in `css/tokens.css`, so the demo works fully offline.
- **Icons:** `css/icons.css` (generated) — CSS-mask icons from inline data URIs, class `.ic .ic-<name>`. Works from `file://`, inherits text colour. Replaces the Unicode icon fallback in §4.6.
- **New stylesheet:** `css/launcher.css` for `index.html`.
- **Phone frame** has a status bar and notch; below 480 px width the frame disappears and the app fills the screen. Multi-step mobile pages without a bottom nav get a Home icon in the app bar.
- **Modals** use `:target`; on phones they become bottom sheets, on desktop centred (or a right-hand drawer, `.modal.side`, for escalation "Actions").
- **State swaps without JS** use `:target` + `:has()` (`body:has(#proposed:target)`, `body:has(#protected:target)`). Older browsers show the default state.
- **Tabs** are generic (`nth-of-type`), so any number of tab groups per page works (up to 8 tabs each).
- Added components/classes (all in `components.css`, `mobile.css`, `desktop.css`): `.ic`, `.hero`, `.ladder`, `.chain`, `.option-card/.option-list`, `.answer-btn`, `.stepper-labeled`, `.cta-bar`, `.action-bar`, `.sla-box`, `.kpi-row`, `.split`, `.callout`, `.modal.side`, `.input-affix`, `.tabs-pill`, `.legend`, `.map` helpers.
- Extra demo IDs introduced where the spec mentions a record without data: cases C-1056, C-1058 (escalated to L2), C-1046/48/50/52 (Branch A), C-1027/31/34/37/39 (District East at L3), C-1011/13/16/19/24 (Region North at L4), C-1002…C-1015 (L5), C-1055 (agent receipt), C-1060 (L6 housing); sanctions S-2026-0440/42/43/52/53; batches B-3303/3305/3306; tip T-88213; investigations INV-44/49/52. Names for these are masked (e.g. `N*** B***`).
- Where the spec numbers differ slightly (leader "confirmed full 91%" vs HQ 92%) the spec values are kept as written.

## Broken / placeholder links to fix later
- None. `qa.py` reports 0 broken links, 0 missing anchors.

## Known issues
- Visual QA was done by spot-checking in a browser at ~800, 1280, 1440 px and a 375 px phone; 1920 px was checked by layout rules only.
- Dropdowns (bell, profile, "More") do not close on outside click (no JS) — click the summary again.

## Session log (newest first)
- 26 Oct 2026 session #2 — fixed toolbar/stat-card/modal/scroll/whitespace flaws, removed header descriptions, added desktop Switch role, replaced every dead button with a working dialog or message, added 38 screens. qa.py: 0 problems, 0 broken links; verify_spec: 0 gaps; audit_cdp: clean at 1280/1366/1920 and in the phone frame.
- 24 Oct 2026 session #1 — Read all docs (CLAUDE.md, BUILD_SPEC.md, both PDFs), researched benefit-app UX patterns, built design system (Poppins, tokens, components, icons), generator, and all 156 pages. QA scripts: 0 structural problems, 0 broken links, 0 spec gaps.

## How to resume (for the next session)
1. Read CLAUDE.md (rules), this file, and PROGRESS.md.
2. Edit `_src/*.py`, then run `python _src/build.py`, `python _src/qa.py`, `python _src/verify_spec.py`.
3. Preview: open `index.html`, or serve the folder (`python -m http.server`) for best fidelity.
