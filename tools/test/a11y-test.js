// Accessibility test: renders the game through deuteranopia and protanopia colour filters
// (SVG feColorMatrix on the canvas) and checks the large-text setting on a reason card.
// Usage: serve dist/ on :8765; CHROME_PATH=... node a11y-test.js <out-dir>
const { open, sleep, binX } = require('./lib.js');
const OUT = process.argv[2];
(async () => {
  const g = await open({ clear: true });
  await g.shot(OUT, 'a0-menu.png');
  // deuteranopia simulation (Machado et al. 2009 matrix, severity 1.0)
  await g.page.evaluate(() => {
    const svg = '<svg xmlns="http://www.w3.org/2000/svg" style="position:absolute;width:0;height:0"><filter id="deut"><feColorMatrix type="matrix" values="0.367 0.861 -0.228 0 0  0.280 0.673 0.047 0 0  -0.012 0.043 0.969 0 0  0 0 0 1 0"/></filter><filter id="prot"><feColorMatrix type="matrix" values="0.152 1.053 -0.205 0 0  0.115 0.786 0.099 0 0  -0.004 -0.048 1.052 0 0  0 0 0 1 0"/></filter></svg>';
    document.body.insertAdjacentHTML('beforeend', svg);
  });
  await g.page.evaluate(() => { document.querySelector('canvas').style.filter = 'url(#deut)'; });
  await sleep(300); await g.shot(OUT, 'a1-deut-menu.png');
  await g.page.evaluate(() => { document.querySelector('canvas').style.filter = ''; });
  // settings: large text
  await g.click(493, 298); await sleep(300); await g.shot(OUT, "a2-settings.png");
  await g.click(360, 790); await sleep(300); await g.shot(OUT, 'a3-settings-on.png');
  await g.click(360, 110); await sleep(300);
  // endless, make a mistake to see the reason card with large text
  await g.click(227, 556); await sleep(1200);
  for (let k = 0; k < 60; k++) {
    const st = await g.state();
    const it = st.items.filter((o) => o.state === 'fall' && o.y < 1050).sort((p, q) => p.y - q.y)[0];
    if (it && !st.paused) { await g.drag(it.x, it.y, binX(it.bin === 'glass' ? 'paper' : 'glass'), 240); break; }
    await sleep(200);
  }
  await sleep(1200); await g.shot(OUT, 'a4-reason-large.png');
  await g.page.evaluate(() => { document.querySelector('canvas').style.filter = 'url(#prot)'; });
  await sleep(200); await g.shot(OUT, 'a5-prot-reason.png');
  console.log('ERRORS', g.errors.join('\n'));
  await g.browser.close();
})();
