// Shared helpers for the Bin Hero browser tests (puppeteer-core + chrome-headless-shell).
// Game coordinates are the 720x1280 Defold GUI space (origin bottom-left).
const puppeteer = require('puppeteer-core');
const path = require('path');

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const BINS = ['paper', 'yellow', 'glass', 'bio', 'mixed', 'pszok'];
const binX = (bin) => 60 + 120 * BINS.indexOf(bin);

async function open(opts = {}) {
  const url = opts.url || process.env.URL || 'http://localhost:8765/BinHero/index.html?debug';
  const browser = await puppeteer.launch({
    executablePath: process.env.CHROME_PATH, headless: true,
    args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'],
  });
  const page = await browser.newPage();
  const mobile = !!opts.mobile;
  if (mobile) {
    await page.emulate({
      viewport: { width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true, isLandscape: false },
      userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1',
    });
  } else {
    await page.setViewport({ width: 600, height: 1000, deviceScaleFactor: 1 });
  }
  const errors = [];
  page.on('console', (m) => { const t = m.text(); if (/error|ERROR|attempt|stack/i.test(t)) errors.push(t); });
  page.on('pageerror', (e) => errors.push('PAGEERROR ' + e.message));
  if (opts.clear) {
    // start from an empty save: Defold keeps it in IndexedDB on HTML5
    await page.goto(url.replace(/\?.*$/, '') + '?blank', { waitUntil: 'domcontentloaded' });
    await page.evaluate(() => new Promise((res) => {
      if (!indexedDB.databases) return res();
      indexedDB.databases().then((dbs) => Promise.all(dbs.map((d) => new Promise((r) => { const q = indexedDB.deleteDatabase(d.name); q.onsuccess = q.onerror = q.onblocked = r; })))).then(res);
    }));
    try { await page.evaluate(() => localStorage.clear()); } catch (e) { /* ignore */ }
  }
  await page.goto(url, { waitUntil: 'networkidle0' });
  await page.waitForFunction(() => window.bh && window.bh.screen, { timeout: 30000 }).catch(() => {});
  await sleep(800);
  const rect = await page.evaluate(() => { const r = document.querySelector('canvas').getBoundingClientRect(); return { l: r.left, t: r.top, w: r.width, h: r.height }; });
  const P = (x, y) => [rect.l + (x / 720) * rect.w, rect.t + ((1280 - y) / 1280) * rect.h];
  const cdp = mobile ? await page.target().createCDPSession() : null;
  const touch = async (type, pts) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: pts.map(([x, y]) => ({ x, y })) });

  const api = {
    browser, page, errors, rect, P, sleep, binX, mobile,
    async click(x, y) {
      const [a, b] = P(x, y);
      if (mobile) { await touch('touchStart', [[a, b]]); await sleep(80); await touch('touchEnd', []); }
      else { await page.mouse.move(a, b); await sleep(40); await page.mouse.down(); await sleep(70); await page.mouse.up(); }
      await sleep(400);
    },
    async drag(x0, y0, x1, y1, steps = 8, frac = 1) {
      const [a, b] = P(x0, y0); const [c, d] = P(x1, y1);
      if (mobile) {
        await touch('touchStart', [[a, b]]); await sleep(50);
        for (let i = 1; i <= steps; i++) { const f = frac * i / steps; await touch('touchMove', [[a + (c - a) * f, b + (d - b) * f]]); await sleep(20); }
        await sleep(30); await touch('touchEnd', []);
      } else {
        await page.mouse.move(a, b); await sleep(40); await page.mouse.down(); await sleep(40);
        for (let i = 1; i <= steps; i++) { const f = frac * i / steps; await page.mouse.move(a + (c - a) * f, b + (d - b) * f); await sleep(20); }
        await sleep(30); await page.mouse.up();
      }
    },
    // a quick swipe: few steps, no pause before letting go
    async flick(x0, y0, x1, y1) {
      const [a, b] = P(x0, y0); const [c, d] = P(x1, y1);
      if (mobile) {
        await touch('touchStart', [[a, b]]); await sleep(30);
        for (let i = 1; i <= 3; i++) { const f = i / 3; await touch('touchMove', [[a + (c - a) * f, b + (d - b) * f]]); await sleep(8); }
        await touch('touchEnd', []);
      } else {
        await page.mouse.move(a, b); await sleep(30); await page.mouse.down(); await sleep(30);
        for (let i = 1; i <= 3; i++) { const f = i / 3; await page.mouse.move(a + (c - a) * f, b + (d - b) * f); await sleep(8); }
        await page.mouse.up();
      }
    },
    async state() {
      return page.evaluate(() => {
        const s = JSON.parse(JSON.stringify(window.bh || { items: [] }));
        s.items = Array.isArray(s.items) ? s.items : Object.values(s.items || {});
        return s;
      });
    },
    async shot(dir, name) {
      await page.screenshot({ path: path.join(dir, name), clip: { x: rect.l, y: rect.t, width: rect.w, height: rect.h } });
      console.log('shot', name);
    },
    async shotFull(dir, name) { await page.screenshot({ path: path.join(dir, name) }); console.log('shot', name); },
    // sorts the lowest falling item into its right bin (or the given wrong bin)
    async sortOne(wrong) {
      const st = await api.state();
      if (st.paused) return false;
      const it = st.items.filter((o) => o.state === 'fall' && o.y < 1050).sort((p, q) => p.y - q.y)[0];
      if (!it) return false;
      await api.drag(it.x, it.y, binX(wrong || it.bin), 240);
      return it;
    },
  };
  return api;
}

module.exports = { open, sleep, binX, BINS };
