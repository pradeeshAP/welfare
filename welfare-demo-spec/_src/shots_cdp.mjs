// Screenshots of every page (dev tool).  node _src/shots_cdp.mjs <view> <outDir> [filter]
// desktop: 1366 wide, as tall as the page content (max 2600). mobile: the whole phone screen expanded to its full content height.
import { spawn } from 'node:child_process';
import { readdirSync, mkdtempSync, mkdirSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const [view = 'desktop', OUT = join(tmpdir(), 'wt-shots'), only = ''] = process.argv.slice(2);
const CHROME = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const PORT = 9334;
mkdirSync(OUT, { recursive: true });
const pages = [];
for (const fo of readdirSync(join(ROOT, view), { withFileTypes: true })) {
  if (!fo.isDirectory()) continue;
  for (const f of readdirSync(join(ROOT, view, fo.name))) if (f.endsWith('.html')) pages.push(`${view}/${fo.name}/${f}`);
}
const chrome = spawn(CHROME, ['--headless=new', '--disable-gpu', '--hide-scrollbars', `--remote-debugging-port=${PORT}`, `--user-data-dir=${mkdtempSync(join(tmpdir(), 'wt-shot-'))}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let targets;
for (let i = 0; i < 50; i++) { try { targets = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json(); if (targets.length) break; } catch { } await sleep(200); }
const ws = new WebSocket(targets.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const waiting = new Map(); const events = [];
ws.addEventListener('message', ev => { const m = JSON.parse(ev.data); if (m.id && waiting.has(m.id)) { waiting.get(m.id)(m); waiting.delete(m.id); } else events.push(m); });
const send = (method, params = {}) => new Promise(res => { const i = ++id; waiting.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async expr => { const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true }); return r.result && r.result.result ? r.result.result.value : null; };
await send('Page.enable');
const W = view === 'desktop' ? 1366 : 520;
for (const p of pages) {
  if (only && !p.includes(only)) continue;
  await send('Emulation.setDeviceMetricsOverride', { width: W, height: 900, deviceScaleFactor: 1, mobile: false });
  events.length = 0;
  await send('Page.navigate', { url: `http://localhost:5173/${p}?r=${Math.random()}` });
  for (let i = 0; i < 100 && !events.some(e => e.method === 'Page.loadEventFired'); i++) await sleep(50);
  await sleep(150);
  let clip;
  if (view === 'desktop') {
    const h = await ev(`(document.querySelector('.main')||document.body).scrollHeight + 70`);
    const H = Math.min(Math.max(h || 800, 600), 2600);
    await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
    await sleep(120);
    clip = { x: 0, y: 0, width: W, height: H, scale: 1 };
  } else {
    await ev(`(() => { const s = document.createElement('style'); s.textContent = '.phone{height:auto!important;min-height:0!important}.screen{overflow:visible!important;flex:none!important}body{min-height:0!important}'; document.head.appendChild(s); })()`);
    await sleep(120);
    const b = await ev(`(() => { const r = document.body.getBoundingClientRect(); return {h: Math.ceil(document.documentElement.scrollHeight)}; })()`);
    const H = Math.min(Math.max(b.h, 900), 3200);
    await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
    await sleep(120);
    clip = { x: 0, y: 0, width: W, height: H, scale: 1 };
  }
  const r = await send('Page.captureScreenshot', { format: 'png', clip, captureBeyondViewport: true });
  writeFileSync(join(OUT, p.replace(view + '/', '').replace('/', '__').replace('.html', '.png')), Buffer.from(r.result.data, 'base64'));
}
ws.close(); chrome.kill(); process.exit(0);
