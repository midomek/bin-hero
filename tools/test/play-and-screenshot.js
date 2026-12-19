// Automated browser test for the Bin Hero HTML5 build: plays the game and takes screenshots.
// Usage: npm i puppeteer-core; serve dist/ on :8765; CHROME_PATH=... node play-and-screenshot.js <out-dir> [url]
const puppeteer = require('puppeteer-core');
const path = require('path');
const OUT = process.argv[2];
const URL = process.argv[3] || 'http://localhost:8765/index.html?debug';
// Path to a Chrome / chrome-headless-shell binary: set CHROME_PATH.
const CHROME = process.env.CHROME_PATH;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  const browser = await puppeteer.launch({
    executablePath: CHROME, headless: true,
    args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'],
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 600, height: 1000, deviceScaleFactor: 1 });
  const errors = [];
  page.on('console', (m) => { const t = m.text(); if (/error|ERROR|attempt|stack/i.test(t)) errors.push(t); });
  page.on('pageerror', (e) => errors.push('PAGEERROR ' + e.message));
  await page.goto(URL, { waitUntil: 'networkidle0' });
  await sleep(4000);
  const rect = await page.evaluate(() => { const r = document.querySelector('canvas').getBoundingClientRect(); return { l: r.left, t: r.top, w: r.width, h: r.height }; });
  const P = (x, y) => [rect.l + (x / 720) * rect.w, rect.t + ((1280 - y) / 1280) * rect.h];
  const click = async (x, y) => { const [a, b] = P(x, y); await page.mouse.move(a, b); await sleep(40); await page.mouse.down(); await sleep(70); await page.mouse.up(); await sleep(400); };
  const shot = async (name) => { await page.screenshot({ path: path.join(OUT, name), clip: { x: rect.l, y: rect.t, width: rect.w, height: rect.h } }); console.log('shot', name); };
  const state = async () => page.evaluate(() => { const s = window.bh || { items: [] }; s.items = Array.isArray(s.items) ? s.items : Object.values(s.items || {}); return s; });
  const binX = (bin) => 60 + 120 * ['paper', 'yellow', 'glass', 'bio', 'mixed', 'pszok'].indexOf(bin);
  const dragTo = async (it, tx, ty, steps = 8, frac = 1) => {
    const [a, b] = P(it.x, it.y); const [c, d] = P(tx, ty);
    await page.mouse.move(a, b); await sleep(40); await page.mouse.down(); await sleep(40);
    for (let i = 1; i <= steps; i++) { const f = frac * i / steps; await page.mouse.move(a + (c - a) * f, b + (d - b) * f); await sleep(20); }
    await sleep(30); await page.mouse.up();
  };

  await shot('01-menu.png');
  // English menu
  await click(664, 1226); await sleep(300); await shot('02-menu-en.png');
  await click(600, 1226);

  // play: sort correctly by dragging
  await click(360, 660); await sleep(1500);
  let st = await state(); console.log('state', JSON.stringify(st));
  await shot('03-play-start.png');
  let sorted = 0;
  for (let k = 0; k < 40 && sorted < 8; k++) {
    st = await state();
    const it = st.items.find((o) => o.state === 'fall' && o.y < 1000);
    if (it && !st.paused) {
      if (sorted === 3) {
        // flick instead of drag
        console.log('flick', it.id, it.x, it.y); await dragTo(it, binX(it.bin), 240, 4, 0.4); await sleep(800); console.log('after flick', JSON.stringify((await state()).lives)); await shot('04b-after-flick.png');
      } else {
        await dragTo(it, binX(it.bin), 240);
      }
      sorted++;
      await sleep(250);
      if (sorted === 5) await shot('04-play-mid.png');
    } else await sleep(300);
  }
  st = await state(); console.log('after correct', JSON.stringify({ score: st.score, lives: st.lives }));
  // wait for a trap and drag it to the bin it "looks" like (wrong)
  for (let k = 0; k < 60; k++) {
    st = await state();
    const trap = st.items.find((o) => o.state === 'fall' && o.y < 1000 && ['receipt', 'pizzabox', 'milkcarton', 'drinkglass', 'bulb', 'battery', 'mirror', 'mug', 'juicecarton', 'tissue'].includes(o.id));
    if (trap) { await dragTo(trap, trap.bin === 'mixed' ? binX('paper') : binX('glass'), 240); break; }
    const other = st.items.find((o) => o.state === 'fall' && o.y < 700);
    if (other && !st.paused) await dragTo(other, binX(other.bin), 240);
    await sleep(250);
  }
  await sleep(1300);
  await shot('05-trap-reason.png');
  st = await state(); console.log('after trap', JSON.stringify({ score: st.score, lives: st.lives, paused: st.paused }));
  await click(360, 640); await sleep(300);
  // lose remaining lives with key 6 on non-pszok items
  for (let k = 0; k < 80; k++) {
    st = await state();
    if (st.screen !== 'play') break;
    if (st.paused) { await sleep(800); await click(360, 640); continue; }
    const it = st.items.find((o) => o.state === 'fall');
    if (it) await page.keyboard.press(it.bin === 'pszok' ? '1' : '6');
    await sleep(300);
  }
  await sleep(800);
  await shot('06-game-over.png');
  // guide
  await click(360, 76); await sleep(400);
  await click(360, 446); await sleep(400); await shot('07-guide-paper.png');
  await click(610, 110); await click(610, 110); await sleep(300); await shot('08-guide-glass.png');
  await click(360, 110);
  // class
  await click(360, 344); await sleep(300);
  await click(360, 960); await page.keyboard.type('7b-sp12', {delay: 60}); await page.keyboard.press('Enter', {delay: 80}); await sleep(300);
  await page.keyboard.type('Ania', {delay: 60}); await page.keyboard.press('Enter', {delay: 80}); await sleep(300);
  await shot('09-class.png');
  await click(360, 110);
  // daily game, score something, then finish
  await click(360, 548); await sleep(1200);
  for (let k = 0; k < 30; k++) {
    st = await state();
    const it = st.items.find((o) => o.state === 'fall' && o.y < 1000);
    if (it && !st.paused) await dragTo(it, binX(it.bin), 240, 5);
    await sleep(200);
  }
  await shot('10-daily.png');
  for (let k = 0; k < 120; k++) {
    st = await state();
    if (st.screen !== 'play') break;
    if (st.paused) { await sleep(800); await click(360, 640); continue; }
    const it = st.items.find((o) => o.state === 'fall');
    if (it) await page.keyboard.press(it.bin === 'pszok' ? '1' : '6');
    await sleep(300);
  }
  await sleep(800);
  await shot('11-daily-over.png');
  await click(360, 76); await sleep(300);
  await click(360, 344); await sleep(300);
  await shot('12-class-board.png');
  console.log('ERRORS', errors.length, errors.slice(0, 20).join('\n'));
  await browser.close();
})();
