// Mobile test: iPhone-sized portrait viewport (390x844) with real touch events (CDP).
// Types a class code and nickname on the in-game keypad, then drags and flicks with a finger.
// Usage: serve dist/ on :8765; CHROME_PATH=... node mobile-test.js <out-dir>
const { open, sleep, binX } = require('./lib.js');
const OUT = process.argv[2];
const KEYS = ['1234567890', 'QWERTYUIOP', 'ASDFGHJKL-', 'ZXCVBNM'];
(async () => {
  const g = await open({ clear: true, mobile: true });
  const keyPos = (ch) => { for (let r = 0; r < 4; r++) { const i = KEYS[r].indexOf(ch); if (i >= 0) return [360 - (10 * 70 - 6) / 2 + 32 + i * 70, 660 - r * 84]; } };
  await g.click(227, 384); await sleep(300); // class
  await g.click(360, 960); await sleep(300);
  for (const ch of '7B-SP12') { const [x, y] = keyPos(ch); await g.click(x, y); }
  await g.shotFull(OUT, 'm2-keypad.png');
  await g.click(360 - 347 + 32 + 9 * 70, 660 - 3 * 84); // OK -> nick
  for (const ch of 'ANIA') { const [x, y] = keyPos(ch); await g.click(x, y); }
  await g.click(360 - 347 + 32 + 9 * 70, 660 - 3 * 84); // OK
  await sleep(300);
  await g.shotFull(OUT, 'm3-class-done.png');
  console.log(JSON.stringify(await g.page.evaluate(() => window.bh.screen)));
  await g.click(360, 110); await sleep(300);
  await g.shotFull(OUT, 'm4-menu.png');
  // play tutorial with touch
  await g.click(360, 664); await sleep(1500);
  let st = await g.state(); let it = st.items[0];
  await g.drag(it.x, it.y, binX('yellow'), 240); await sleep(1500);
  st = await g.state(); it = st.items[0];
  await g.flick(it.x, it.y, it.x + 20, it.y - 160); await sleep(1500);
  st = await g.state(); console.log('after flick', JSON.stringify(st.items), st.score);
  await g.shotFull(OUT, 'm5-tutorial.png');
  console.log('ERRORS', g.errors.join('\n'));
  await g.browser.close();
})();
