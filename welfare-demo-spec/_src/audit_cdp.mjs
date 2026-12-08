// Layout audit driven from the terminal (dev tool, not part of the demo).
//   node _src/audit_cdp.mjs [view=desktop|mobile] [width=1366] [height=800] [filter]
// Needs the folder served on http://localhost:5173 (python -m http.server 5173) and Chrome installed.
import { spawn } from 'node:child_process';
import { readdirSync, mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const [view = 'desktop', W = '1366', H = '800', only = ''] = process.argv.slice(2);
const CHROME = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const PORT = 9333;

const pages = [];
for (const fo of readdirSync(join(ROOT, view), { withFileTypes: true })) {
  if (!fo.isDirectory()) continue;
  for (const f of readdirSync(join(ROOT, view, fo.name))) if (f.endsWith('.html')) pages.push(`${view}/${fo.name}/${f}`);
}

const AUDIT = `(() => {
  const d = document, w = window, issues = [];
  const vis = e => e.offsetWidth > 0 && e.offsetHeight > 0;
  const nm = e => (typeof e.className === 'string' && e.className.trim() ? '.' + e.className.trim().split(/\\s+/).slice(0, 2).join('.') : e.tagName.toLowerCase());
  const txt = e => (e.textContent || '').replace(/\\s+/g, ' ').trim().slice(0, 26);
  d.querySelectorAll('body *').forEach(e => {
    if (!vis(e) || e.closest('.modal')) return;
    const cs = w.getComputedStyle(e);
    if ((cs.overflowX === 'auto' || cs.overflowX === 'scroll') && e.scrollWidth > e.clientWidth + 2) issues.push('HSCROLL ' + nm(e) + ' ' + e.scrollWidth + '>' + e.clientWidth);
  });
  if (d.documentElement.scrollWidth > w.innerWidth + 2) issues.push('PAGE-HSCROLL ' + d.documentElement.scrollWidth + '>' + w.innerWidth);
  const root = d.querySelector('.main, .screen');
  if (root) {
    const rr = root.getBoundingClientRect(); let n = 0;
    root.querySelectorAll('.card,.kpi-row,.toolbar,.table-wrap,.tabs,.alert,.btn,.field,.facts,.icon-act,.badge').forEach(e => {
      if (!vis(e) || n > 3 || e.closest('.modal') || e.closest('.table-wrap')) return;
      const b = e.getBoundingClientRect();
      if (b.right > rr.right + 2) { n++; issues.push('OVERFLOW-RIGHT ' + nm(e) + ' ' + txt(e) + ' +' + Math.round(b.right - rr.right)); }
    });
    root.querySelectorAll('.table-wrap td, .table-wrap th').forEach(e => {
      if (!vis(e)) return;
      if (e.scrollWidth > e.clientWidth + 2 && !e.closest('.phone')) issues.push('CELL-CUT ' + txt(e));
    });
  }
  d.querySelectorAll('.toolbar').forEach(t => {
    const kids = [...t.children].filter(vis); if (!kids.length) return;
    const tops = new Set(kids.map(k => Math.round(k.getBoundingClientRect().bottom / 24)));
    if (Math.max(...kids.map(k => k.getBoundingClientRect().height)) > 110) issues.push('TOOLBAR tall');
    if (tops.size > 1 && !d.querySelector('.phone')) issues.push('TOOLBAR wraps ' + tops.size + ' rows');
  });
  d.querySelectorAll('.card').forEach(c => {
    if (!vis(c) || c.closest('.modal')) return;
    const b = c.querySelector(':scope>.card-body'); if (!b || !b.children.length) return;
    const lc = [...b.children].filter(vis).pop(); if (!lc) return;
    const gap = Math.round(b.getBoundingClientRect().bottom - lc.getBoundingClientRect().bottom - parseFloat(w.getComputedStyle(b).paddingBottom));
    if (gap > 70) issues.push('CARD-GAP "' + txt(c.querySelector('h2,h3') || c) + '" ' + gap + 'px');
  });
  d.querySelectorAll('.grid-main,.grid-2,.grid-3').forEach(g => {
    if (!vis(g) || d.querySelector('.phone')) return;
    const ks = [...g.children].filter(vis).map(c => c.getBoundingClientRect().height); if (ks.length < 2) return;
    const mx = Math.max(...ks), mn = Math.min(...ks);
    if (mx - mn > 220 && mn / mx < 0.6) issues.push('COLUMNS ' + ks.map(Math.round).join('/'));
  });
  if (d.querySelector('.page-header .subtitle, .page-sub, .app-sub')) issues.push('SUBTITLE');
  const nk = d.querySelectorAll('.kpi').length; if (nk > 6) issues.push('KPI-COUNT ' + nk);
  const dead = [...d.querySelectorAll('a[href="#"]')].filter(a => !a.closest('.view-switch') && !a.closest('.pagination') && !a.closest('.modal') && !a.classList.contains('modal-x') && !/^(Cancel|Close)$/.test(a.textContent.trim()));
  if (dead.length) issues.push('DEAD ' + dead.length + ': ' + dead.slice(0, 5).map(a => txt(a)).join(' | '));
  d.querySelectorAll('.modal-box').forEach(mb => { const o = w.getComputedStyle(mb).overflowY; if (o === 'auto' || o === 'scroll') issues.push('MODAL-BOX scrolls itself'); });
  if (root) { const last = [...root.children].filter(e => e.offsetHeight && !e.classList.contains('visually-hidden')).pop(); if (last && last.getBoundingClientRect().bottom < 380 && !d.querySelector('.phone')) issues.push('SHORT-PAGE ends at ' + Math.round(last.getBoundingClientRect().bottom)); }
  return issues;
})()`;

const MODAL_AUDIT = `(() => {
  const out = [];
  for (const m of document.querySelectorAll('.modal[id]')) {
    location.hash = '#' + m.id;
    const box = m.querySelector('.modal-box'); if (!box) continue;
    const r = box.getBoundingClientRect(), sc = m.querySelector('.modal-scroll'), ac = m.querySelector('.modal-actions');
    const phone = document.querySelector('.phone'); const pr = phone ? phone.getBoundingClientRect() : { top: 0, bottom: innerHeight, left: 0, right: innerWidth };
    if (r.top < pr.top - 12 || r.bottom > pr.bottom + 12) out.push('MODAL ' + m.id + ' outside viewport');
    if (sc && sc.scrollWidth > sc.clientWidth + 2) out.push('MODAL ' + m.id + ' scrolls sideways');
    if (ac) { const a = ac.getBoundingClientRect(); if (a.bottom > r.bottom + 1) out.push('MODAL ' + m.id + ' actions clipped'); }
  }
  location.hash = '';
  return out;
})()`;

const chrome = spawn(CHROME, ['--headless=new', '--disable-gpu', '--hide-scrollbars', `--remote-debugging-port=${PORT}`,
  `--user-data-dir=${mkdtempSync(join(tmpdir(), 'wt-audit-'))}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let targets;
for (let i = 0; i < 50; i++) { try { targets = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json(); if (targets.length) break; } catch { } await sleep(200); }
const ws = new WebSocket(targets.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const waiting = new Map(); const events = [];
ws.addEventListener('message', ev => { const m = JSON.parse(ev.data); if (m.id && waiting.has(m.id)) { waiting.get(m.id)(m); waiting.delete(m.id); } else events.push(m); });
const send = (method, params = {}) => new Promise(res => { const i = ++id; waiting.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', { width: +W, height: +H, deviceScaleFactor: 1, mobile: false });
const ev = async expr => { const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true }); return r.result && r.result.result ? r.result.result.value : null; };

let bad = 0, total = 0; const lines = [];
for (const p of pages) {
  if (only && !p.includes(only)) continue;
  total++;
  events.length = 0;
  await send('Page.navigate', { url: `http://localhost:5173/${p}?r=${Math.random()}` });
  for (let i = 0; i < 100 && !events.some(e => e.method === 'Page.loadEventFired'); i++) await sleep(50);
  await sleep(120);
  const issues = [...(await ev(AUDIT) || []), ...(await ev(MODAL_AUDIT) || [])];
  if (issues.length) { bad++; lines.push(`${p.replace(view + '/', '')} :: ${issues.join(' | ')}`); }
}
console.log(lines.join('\n'));
console.log(`\n${bad} of ${total} ${view} pages have findings (${W}x${H})`);
const counts = {};
lines.forEach(l => l.split(' :: ')[1].split(' | ').forEach(i => { const k = i.split(' ')[0]; counts[k] = (counts[k] || 0) + 1; }));
console.log(JSON.stringify(counts));
ws.close(); chrome.kill(); process.exit(0);
