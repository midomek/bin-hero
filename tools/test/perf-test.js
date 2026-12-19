// Performance test: screenshots the loading screen on a throttled connection, then plays a busy
// endless game for 20 s and reports the browser frame rate (requestAnimationFrame) and the
// engine's own smoothed fps. Usage: serve dist/ on :8765; CHROME_PATH=... node perf-test.js <out-dir>
const puppeteer = require('puppeteer-core');
const { open, sleep, binX } = require('./lib.js');
const OUT = process.argv[2];
const URL = process.env.URL || 'http://localhost:8765/BinHero/index.html?debug';
(async () => {
  // 1) loading screen on a throttled connection
  const b = await puppeteer.launch({ executablePath: process.env.CHROME_PATH, headless: true, args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage(); await p.setViewport({ width: 600, height: 1000 });
  const c = await p.target().createCDPSession();
  await c.send('Network.enable'); await c.send('Network.setCacheDisabled', { cacheDisabled: true });
  await c.send('Network.emulateNetworkConditions', { offline: false, latency: 40, downloadThroughput: 400 * 1024, uploadThroughput: 100 * 1024 });
  p.goto(URL); await sleep(3500);
  await p.screenshot({ path: OUT + '/p0-loading.png' }); console.log('title', await p.title());
  await b.close();
  // 2) frame rate
  const g = await open({ clear: true });
  await g.click(227, 556); await sleep(1000);
  const samples = [];
  const t0 = Date.now();
  await g.page.evaluate(() => { window.__frames = 0; (function f() { window.__frames++; requestAnimationFrame(f); })(); });
  let k = 0;
  while (Date.now() - t0 < 20000) {
    const st = await g.state();
    if (st.screen !== 'play') break;
    if (st.paused) { await sleep(400); await g.click(360, 640); continue; }
    await g.sortOne(); k++;
    samples.push(st.fps);
    await sleep(120);
  }
  const frames = await g.page.evaluate(() => window.__frames);
  const secs = (Date.now() - t0) / 1000;
  const avg = samples.reduce((a, x) => a + x, 0) / samples.length;
  console.log(JSON.stringify({ rafFps: +(frames / secs).toFixed(1), engineFpsAvg: +avg.toFixed(1), engineFpsMin: +Math.min(...samples).toFixed(1), sorted: k, secs }));
  console.log('ERRORS', g.errors.join('\n'));
  await g.browser.close();
})();
