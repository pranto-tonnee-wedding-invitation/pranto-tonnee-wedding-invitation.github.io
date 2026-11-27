// Render the gate SVGs to WebP-ready PNGs with headless Chrome.
// Usage: node render_gate.mjs   (then run: python3 to_webp.py)
import { spawn } from 'node:child_process';
import { writeFileSync, rmSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const here = path.dirname(fileURLToPath(import.meta.url));
const jobs = [
  { file: 'palace.svg', w: 2400, h: 1560, transparent: false },
  { file: 'door-l.svg', w: 288, h: 1232, transparent: true },
  { file: 'door-r.svg', w: 288, h: 1232, transparent: true },
];
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const port = 9600 + Math.floor(Math.random() * 200);
const prof = path.join(here, '.chrome-prof');
const chrome = spawn('google-chrome-stable', ['--headless=new', '--disable-gpu', `--remote-debugging-port=${port}`, '--no-first-run', `--user-data-dir=${prof}`, '--hide-scrollbars', 'about:blank'], { stdio: 'ignore' });
let page;
for (let i = 0; i < 80 && !page; i++) { try { page = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find((t) => t.type === 'page'); } catch {} if (!page) await sleep(250); }
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise((r) => ws.addEventListener('open', r, { once: true }));
let id = 0; const pend = new Map();
ws.addEventListener('message', (e) => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } });
const send = (method, params = {}) => new Promise((r) => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
await send('Page.enable');
for (const j of jobs) {
  await send('Emulation.setDeviceMetricsOverride', { width: j.w, height: j.h, deviceScaleFactor: 1, mobile: false });
  await send('Emulation.setDefaultBackgroundColorOverride', j.transparent ? { color: { r: 0, g: 0, b: 0, a: 0 } } : {});
  await send('Page.navigate', { url: 'file://' + path.join(here, j.file) });
  await sleep(2500);
  const r = await send('Page.captureScreenshot', { format: 'png', clip: { x: 0, y: 0, width: j.w, height: j.h, scale: 1 } });
  const out = path.join(here, j.file.replace('.svg', '.png'));
  writeFileSync(out, Buffer.from(r.result.data, 'base64'));
  console.log('rendered', out);
}
ws.close(); chrome.kill(); await sleep(300);
rmSync(prof, { recursive: true, force: true });
process.exit(0);
