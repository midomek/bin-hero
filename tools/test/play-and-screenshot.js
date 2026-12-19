// Full browser test for the Bin Hero HTML5 build: plays every mode and takes the README screenshots.
// Usage: npm i puppeteer-core; serve dist/ on :8765 (python -m http.server 8765 --directory dist);
//        CHROME_PATH=<chrome or chrome-headless-shell> node play-and-screenshot.js <out-dir> [url]
// Menu grid (game coordinates, 720x1280, origin bottom-left):
//   PLAY 360,664 | ENDLESS 227,556 DAILY 493,556 | CHEAT SHEET 227,470 QUIZ 493,470
//   CLASS 227,384 TEACHER 493,384 | WHY 227,298 SETTINGS 493,298
const { open, sleep, binX } = require('./lib.js');
const OUT = process.argv[2];
const KEYS = ['1234567890', 'QWERTYUIOP', 'ASDFGHJKL-', 'ZXCVBNM'];
const keyPos = (ch) => { for (let r = 0; r < 4; r++) { const i = KEYS[r].indexOf(ch); if (i >= 0) return [45 + i * 70, 660 - r * 84]; } };

(async () => {
  const g = await open({ clear: true, url: process.argv[3] });
  const check = (cond, msg) => { if (!cond) { console.log('FAIL', msg); process.exitCode = 1; } else console.log('ok  ', msg); };

  // plays the current level/game until it ends; wrongAt = list of item counts at which to miss on purpose
  async function playOut(wrongAt = [], useKeys = false) {
    let n = 0;
    for (let k = 0; k < 600; k++) {
      const st = await g.state();
      if (st.screen !== 'play') return st;
      if (st.paused) { await sleep(700); await g.click(360, 640); continue; }
      const it = st.items.filter((o) => o.state === 'fall' && o.y < 1050).sort((p, q) => p.y - q.y)[0];
      if (!it) { await sleep(120); continue; }
      const wrong = wrongAt.includes(n) ? (it.bin === 'mixed' ? 'paper' : 'mixed') : null;
      if (useKeys && !wrong) await g.page.keyboard.press(String(['paper', 'yellow', 'glass', 'bio', 'mixed', 'pszok'].indexOf(it.bin) + 1), { delay: 60 });
      else await g.drag(it.x, it.y, binX(wrong || it.bin), 240);
      n++;
      await sleep(140);
    }
    return g.state();
  }

  await g.shot(OUT, '01-menu.png');
  await g.click(664, 1226); await sleep(300); await g.shot(OUT, '02-menu-en.png');
  await g.click(600, 1226); await sleep(300);

  // tutorial: drag, flick, trap (wrong once, then key 5)
  await g.click(360, 664); await sleep(1500);
  await g.shot(OUT, '16-tutorial-drag.png');
  let st = await g.state(); check(st.mode === 'tutorial', 'first PLAY starts the tutorial');
  await g.drag(st.items[0].x, st.items[0].y, binX('yellow'), 240); await sleep(1600);
  st = await g.state(); await g.flick(st.items[0].x, st.items[0].y, st.items[0].x + 20, st.items[0].y - 160); await sleep(1800);
  st = await g.state(); await g.drag(st.items[0].x, st.items[0].y, binX('paper'), 240); await sleep(1200);
  await g.shot(OUT, '05-trap-reason.png');
  await g.click(360, 640); await sleep(1500);
  await g.page.keyboard.press('5', { delay: 80 }); await sleep(2000);
  st = await g.state(); check(st.screen === 'ready', 'tutorial ends on the goal screen');
  await g.shot(OUT, '17-tutorial-goal.png');
  await g.click(360, 250); await sleep(400);

  // levels 1-4 and the boss
  for (let lv = 1; lv <= 5; lv++) {
    await g.shot(OUT, lv === 1 ? '13-levels.png' : '_levels.png');
    await g.click(360, 1010 - (lv - 1) * 165); await sleep(400);
    if (lv === 1) await g.shot(OUT, '14-level-intro.png');
    if (lv === 5) await g.shot(OUT, '32-boss-intro.png');
    await g.click(360, 180); await sleep(1200);
    if (lv === 2) await g.shot(OUT, '03-play-start.png');
    if (lv === 5) { await sleep(300); await g.shot(OUT, '33-boss-wave.png'); }
    st = await playOut(lv === 1 ? [3, 9] : []);
    check(st.screen === 'over' && st.levels && Object.keys(st.levels).length >= lv, 'level ' + lv + ' finished, stars saved');
    await sleep(2200);
    if (lv === 1) await g.shot(OUT, '15-level-stars.png');
    if (lv === 5) await g.shot(OUT, '34-boss-clear.png');
    await g.click(360, 76); await sleep(400); // back to levels
  }
  await g.shot(OUT, '35-levels-done.png');
  await g.click(360, 110); await sleep(300);

  // endless with keys, mistakes until game over
  await g.click(227, 556); await sleep(1200);
  st = await playOut([], true);
  for (let k = 0; k < 120 && st.screen === 'play'; k++) {
    if (st.paused) { await sleep(700); await g.click(360, 640); }
    else { const it = st.items.find((o) => o.state === 'fall'); if (it) await g.page.keyboard.press(it.bin === 'pszok' ? '1' : '6', { delay: 60 }); }
    await sleep(250); st = await g.state();
  }
  await sleep(1500);
  await g.shot(OUT, '06-game-over.png');
  check(st.screen === 'over', 'endless ends after three mistakes');
  await g.click(360, 76); await sleep(300);

  // cheat sheet
  await g.click(227, 470); await sleep(400); await g.shot(OUT, '07-guide-paper.png');
  await g.click(610, 110); await g.click(610, 110); await sleep(300); await g.shot(OUT, '08-guide-glass.png');
  await g.click(360, 110); await sleep(300);

  // class code on the keypad
  await g.click(227, 384); await sleep(300);
  await g.click(360, 960); await sleep(200);
  for (const ch of '7B-SP12') { const [x, y] = keyPos(ch); await g.click(x, y); }
  await g.click(675, 408); // OK -> nickname
  await g.page.keyboard.type('Ania', { delay: 60 }); await g.page.keyboard.press('Enter', { delay: 80 }); await sleep(300);
  await g.shot(OUT, '09-class.png');
  await g.click(360, 110); await sleep(300);

  // daily challenge with one mistake
  await g.click(493, 556); await sleep(1200);
  await sleep(2500); await g.shot(OUT, '10-daily.png');
  st = await playOut([5]);
  await sleep(1500); await g.shot(OUT, '11-daily-over.png');
  check(st.screen === 'over', 'daily challenge finishes');
  await g.click(360, 76); await sleep(300);
  await g.click(227, 384); await sleep(300); await g.shot(OUT, '12-class-board.png');
  await g.click(360, 110); await sleep(300);

  // teacher mode, quiz, why it matters, settings
  await g.click(493, 384); await sleep(300); await g.shot(OUT, '24-teacher-mode.png');
  await g.click(360, 110); await sleep(300);
  await g.click(493, 470); await sleep(400);
  for (let q = 0; q < 5; q++) { await g.click(360, 420); await sleep(300); if (q === 0) await g.shot(OUT, '20-quiz.png'); await g.click(360, 85); await sleep(300); }
  st = await g.state(); check(st.screen === 'quizdone', 'quiz has five questions');
  await g.shot(OUT, '21-quiz-result.png');
  await g.click(360, 90); await sleep(300);
  await g.click(227, 298); await sleep(300); await g.shot(OUT, '22-why-colours.png');
  await g.click(360, 150); await sleep(300);
  await g.click(493, 298); await sleep(300); await g.shot(OUT, '29-settings-accessibility.png');

  const errs = g.errors.filter((e) => !/ASTC Array support/.test(e));
  check(errs.length === 0, 'no script errors (' + errs.length + ')');
  if (errs.length) console.log(errs.slice(0, 10).join('\n'));
  await g.browser.close();
})();
