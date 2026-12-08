# CLAUDE.md — Instructions for Claude Code

You are building a **clickable front-end demo** (HTML + CSS only) of a government
**Welfare Fund Tracking & Grievance Escalation App**. It will be shown to a client.
There is no backend. All data is hard-coded demo data defined in `BUILD_SPEC.md` §6.

## Read these files first — every session, in this order
1. `HANDOFF.md`  — where the last session stopped (may be from another account).
2. `PROGRESS.md` — the checklist of every page and its status.
3. `BUILD_SPEC.md` — the full specification. Only read the sections you need for
   the current task (use the table of contents); do not re-read the whole file every time.

## Hard rules
- **HTML5 + CSS3 only. No JavaScript at all** — no `<script>`, no `onclick`, no JS libraries,
  no frameworks, no build tools, no npm. Pages must open by double-clicking the `.html` file.
- All interaction uses the no-JS patterns in `BUILD_SPEC.md` §2.2
  (links, `<form action="next.html">`, `:target` modals, radio-button tabs,
  `<details>` dropdowns, checkbox toggles).
- Use **relative links only** (e.g. `../css/base.css`, `case-detail.html`). No absolute paths.
- No external CDNs or images. Typography is **Poppins** (bundled in `/fonts`, declared in `css/tokens.css`; works offline). Icons are CSS-mask icons from `css/icons.css`. Everything else works offline.
- Pages are generated: edit `_src/*.py` and run `python _src/build.py`, then `python _src/qa.py` and `python _src/verify_spec.py`.
- Use only the CSS files and class names defined in `BUILD_SPEC.md` §4. Add new classes to
  `css/components.css` only if truly needed, and record them in `HANDOFF.md` → "Decisions".
- Use **only** the demo data in §6 so numbers, names and case IDs match across all pages.
- Every page must link back to the role's home and to `index.html` (role switcher in the footer).
- No country names, no laws, no real organisations in any text.

## How to work
1. Pick the **first unchecked item** in `PROGRESS.md` (phases are in priority order).
2. Build it to the spec in `BUILD_SPEC.md` §13 (screen specs) using the templates in §5.
3. Open-check: every link on the page points to a file that exists, or to a page still listed
   in PROGRESS.md (then also add it to "Broken links to fix" in HANDOFF.md).
4. Tick the item in `PROGRESS.md` (`- [x]`) and write one line in `HANDOFF.md` → "Session log".
5. Move to the next item. Build shared CSS (Phase 0) before any page.

## Handoff protocol (IMPORTANT — usage limits can stop you at any time)
You cannot know exactly when the usage limit will hit, so **keep HANDOFF.md always current**:
- **After every finished page**, update `HANDOFF.md`: "Last completed", "Next up", and the log.
- **Before starting a large page**, write in "In progress" which file you are on and your plan.
- If the user says **"handoff"**, **"wrap up"**, or **"limit is near"**: stop new work, finish or
  cleanly close the current file (no half-written HTML — close all tags), then fully update
  `HANDOFF.md` (every section) and `PROGRESS.md`, and reply with a 3-line summary.
- Never leave a page half-built without noting exactly what is missing in "In progress".
- If git is available, commit after each page: `git add -A && git commit -m "page: <file>"`.

## Starting in a new account / new session
Say to Claude Code: *"Read CLAUDE.md, then HANDOFF.md and PROGRESS.md, and continue."*
Then: confirm in one line what was last completed and what you will build next, and continue.

## Definition of done for a page
- Matches its spec in §13 (all sections, all buttons, correct link targets).
- Uses the correct template (mobile frame or desktop shell) and shared CSS.
- Demo data matches §6. Text is in plain English.
- Looks right at 1366×768 (desktop) and the phone frame renders centred.
- Valid HTML (all tags closed), `<title>` set, `lang="en"`, one `<h1>`, labels on form fields.
