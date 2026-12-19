# Bin Hero

**A fast arcade game that teaches the Polish waste-sorting rules, including the traps that almost everyone gets wrong.**
Made with [Defold](https://defold.com) for **Cosmo Hacks 2026**, theme "Tech for Student & Community Life".
Division: **Middle/High School**.

![menu](screenshots/01-menu.png)

## The problem

In Poland every home has to sort rubbish. The bins are set by law: blue PAPER, green GLASS, yellow METAL & PLASTIC, brown BIO, and the rest goes to mixed waste (usually a black bin).
Most people know the colours. They fail on the **traps**:

- a shop **receipt** looks like paper, but it is thermal paper and goes to mixed;
- a **greasy pizza box** looks like cardboard, but the grease ruins recycled paper;
- a **milk carton** looks like paper, but it is a multi-material carton and the regulation puts it in the yellow bin;
- a **drinking glass**, a **mirror** or a **ceramic mug** look like glass, but they melt differently and spoil a whole batch of bottle glass;
- an **LED bulb**, a **battery**, a **charger cable** or **old medicine** do not go in any home bin at all: they go to a shop box, a pharmacy or the municipal drop-off point (PSZOK).

One wrong item can spoil a whole load of recycling, and Polish municipalities have legal recycling targets to meet (see "Why it matters" below). Schools teach this with worksheets that nobody remembers.
Bin Hero turns the rules into short game rounds that a class can play together in a lesson, explains every mistake, and gives the teacher a summary of what the class still gets wrong.

## How to play

1. Items fall from the top. Each one lands in the bin below it, so **you must move it**.
2. **Drag** the item into the right bin, or **flick** it towards the bin. On a computer you can also press **1-6** to send the lowest item to bin 1-6.
3. Right bin: points, particles and a wobbling bin. Every 5 in a row raises the multiplier (x2, x3...). Avoiding a **trap** gives 25 points instead of 10.
4. Wrong bin: you lose a heart and the game stops to show **why** in one line ("A receipt is thermal paper with chemicals. It spoils recycled paper."). Three hearts and the round is over.
5. The goal: clear the **four rooms** and survive the **trap wave**. No mistakes = 3 stars.

The first time you press PLAY, a **tutorial** walks you through three items: drag a bottle, flick a banana peel, and spot a trap (a receipt). A ghost hand shows each move.

## Features

| | |
|---|---|
| **Levels** | Kitchen, School, Bathroom, Garage & Garden, then a boss **Trap Wave** made only of traps. Each level lists its traps (and their right bins) before you play, deals the room's items like a shuffled deck, and gives 1-3 stars. One star unlocks the next level. |
| **Learning loop** | After every round, **"What you learned"** lists the items you missed with the rule. A **mastery %** per bin is saved on the device. The **mistake quiz** asks 5 questions drawn from this round's mistakes, then your most frequent past mistakes; a right answer "fixes" that mistake so it stops coming back. |
| **Why it matters** | Seven facts from Polish law, each with the act and article (see below). No invented statistics. |
| **Teacher mode** | Enter a class code once; every game on that device adds to a class summary: games, students, accuracy, the class's **five most common mistakes** and class mastery per bin, plus a 15-minute lesson idea. **Copy** it as text, **print / save as PDF**, or **download a .txt**. |
| **Daily challenge** | 30 items from a seed made from today's date. Everybody who plays on the same day gets the same items in the same order, so a class can compare fairly. |
| **Endless** | The original arcade mode: faster with every correct item. |
| **Class board** | Class code + nickname, typed on an **in-game keypad** (works on phones without the browser keyboard). Scores go on that class's board (stored on the device). |
| **Cheat sheet** | One page per bin: what goes in, and the traps that only look like they belong. Shows your mastery for that bin. |
| **Look** | A picture for every room (kitchen, school, bathroom, garage & garden, a dramatic trap wave), sticker-style item art with outlines and shading, chunky 3D buttons, rounded cards with soft shadows, a title screen with bouncing letters and bins, Titan One headings, screens that fade in. |
| **Juice** | Particle bursts in the bin's colours, elastic bin wobble, screen shake and a heart pop on mistakes, combo popups and confetti, a smooth score counter, cards that lean while dragged, a glow behind the bin you aim at and a ring of light when it swallows an item, 10 synthesised sounds. |
| **Accessibility** | Every bin has its own **shape** (square, diamond, circle, leaf, cross, "!") as well as its colour, name and number, so nothing depends on telling colours apart. **Large text**, **sound on/off** and **reduced motion** (no shake, confetti or flying text; follows the system setting on first run). Atkinson Hyperlegible for reading text. PL / EN. |
| **Web** | Runs in any modern browser, phone or computer, no install. Custom loading screen, favicon, version number. |

## Screenshots

| Tutorial | Level map | Level intro |
|---|---|---|
| ![](screenshots/16-tutorial-drag.png) | ![](screenshots/13-levels.png) | ![](screenshots/14-level-intro.png) |

| Trap explained | Stars + what you learned | Mistake quiz |
|---|---|---|
| ![](screenshots/05-trap-reason.png) | ![](screenshots/19-what-you-learned.png) | ![](screenshots/20-quiz.png) |

| Teacher mode | Printable summary | Why it matters |
|---|---|---|
| ![](screenshots/24-teacher-mode.png) | ![](screenshots/25-teacher-printable.png) | ![](screenshots/22-why-colours.png) |

| Combo juice | Phone (390x844, touch) | Keypad for the class code |
|---|---|---|
| ![](screenshots/18-juice-combo.png) | ![](screenshots/27-mobile-play.png) | ![](screenshots/26-mobile-keypad.png) |

| Colour-blind check (deuteranopia filter) | Settings | Boss trap wave |
|---|---|---|
| ![](screenshots/28-colourblind-deuteranopia.png) | ![](screenshots/29-settings-accessibility.png) | ![](screenshots/33-boss-wave.png) |

## Why it matters: sources

Every fact on the "Why it matters" screen comes from a Polish legal act. Texts: [isap.sejm.gov.pl](https://isap.sejm.gov.pl) or the Sejm ELI API (`api.sejm.gov.pl/eli/acts/DU/<year>/<position>`). I checked each one against the current consolidated text.

1. **Bin colours and labels**: blue "Papier", green "Szkło", yellow "Metale i tworzywa sztuczne", brown "Bio". *Rozporządzenie Ministra Klimatu i Środowiska z dnia 10 maja 2021 r. w sprawie sposobu selektywnego zbierania wybranych frakcji odpadów*, Dz.U. 2021 poz. 906, § 2. (It replaced the 2016 regulation, Dz.U. 2017 poz. 19, on 1 July 2021.)
2. **Drink cartons go to yellow**: multi-material packaging is collected with metals and plastics. Same regulation, § 2 ust. 4.
3. **Sorting is compulsory, not sorting costs 2-4x more**: *Ustawa z dnia 13 września 1996 r. o utrzymaniu czystości i porządku w gminach* (consolidated text Dz.U. 2025 poz. 733), art. 5 ust. 1 pkt 3 (owners must collect waste selectively) and art. 6k ust. 3 (the higher fee is at least twice and at most four times the normal rate).
4. **Recycling levels**: municipalities must reach at least 56% (by weight) preparation for reuse and recycling of municipal waste for 2026, rising each year to 65% for 2035. Same act, art. 3b ust. 1.
5. **Batteries**: used batteries must not be put in the same container as other waste. *Ustawa z dnia 24 kwietnia 2009 r. o bateriach i akumulatorach* (Dz.U. 2025 poz. 809), art. 12.
6. **E-waste**: it must not be put with other waste (art. 34), and a shop with at least 400 m² of sales area for household electronics must take back small devices (no side over 25 cm) for free without a purchase (art. 37 ust. 3). *Ustawa z dnia 11 września 2015 r. o zużytym sprzęcie elektrycznym i elektronicznym* (Dz.U. 2024 poz. 573).
7. **PSZOK**: every municipality must run a drop-off point that takes, among others, hazardous waste, expired medicine and chemicals, e-waste and batteries. Act on cleanliness in municipalities, art. 3 ust. 2 pkt 6.

Which item goes in which bin **in detail** (receipts, mugs, toothbrushes...) is not listed in the regulation; it comes from municipal rules (regulamin) and public municipal guides. The game uses the most common rule and tells players to check their local guide. See "Limits".

## The rules data

`main/data.lua` holds **56 items, 30 of them traps**, each with the right bin, the bin people wrongly pick (`looks`), a room (kitchen, school, bathroom, garage) and a one-line reason in Polish and English.

## How it was built

- **Engine:** Defold 1.14.2, built from the command line with the official `bob.jar` and Java 25. Target: HTML5 (WebAssembly), so judges and classes can play in a browser with no install. The same project also builds for Android, iOS and desktop.
- **Code:** Lua, about 3,100 lines in `main/`, plus the Python art generator:
  - `game.gui_script`: all screens (menu, tutorial, levels, play, results, quiz, teacher mode, facts, cheat sheet, class, settings), the game loop, drag/flick/keyboard input, scoring, the learning stats and the teacher export;
  - `data.lua`: bins, items, rooms, levels and the star rule;
  - `facts.lua`: the "Why it matters" facts with their sources;
  - `fx.lua`: particles, confetti, punch text, wobble and flash, all built from GUI nodes, with a live-particle cap and a reduced-motion mode;
  - `icons.lua`: describes all 56 item pictures as lists of simple shapes (boxes, ellipses, arcs) and shows the rendered sticker;
  - `rng.lua`: a small deterministic random generator (Park-Miller) for the daily seed;
  - `store.lua`: the save file (stars, best scores, mastery, class boards, class totals, settings);
  - `i18n.lua`: Polish and English text.
- **Art drawn by code.** `tools/make_art.py` (Python + Pillow) draws every picture in the game: it turns the shape lists in `icons.lua` into sticker sprites (rounded corners, light-to-dark shading, a dark outline and a soft shadow), draws the six wheelie bins, the UI kit (rounded slice-9 shapes, blurred shadows, stars, hearts, the six bin symbols, a pointing hand) and the six room scenes as flat vector illustrations. It writes three texture atlases (`assets/ui.atlas`, `items.atlas`, `bg.atlas`). Nothing is downloaded or AI-generated. All screens are still built from code as Defold GUI nodes; the buttons, cards and panels use the rounded images with slice-9 scaling, so one small image fits every size.
- **Page template:** `web/engine_template.html` and `web/binhero.css` (based on Defold's built-in template) give the loading screen, which is hooked into Defold's `ProgressView`, plus the favicon and title.
- **Fonts:** Atkinson Hyperlegible Bold (Braille Institute, SIL Open Font License, see `assets/fonts/OFL.txt`) for all reading text, chosen because it is easy to read for younger players and players with low vision; Titan One (Rodrigo Fuenzalida, SIL Open Font License, see `assets/fonts/OFL-TitanOne.txt`) for headings and buttons. Both include all Polish letters.
- **Sounds:** generated by `tools/make_sounds.py` (pure Python: synthesised tones and a filtered-noise whoosh).
- **Flick aim assist:** a downward flick follows the straight line of the swipe into the bin it points at. Input arrives once per frame, so a swipe that fits inside one frame is measured over at least one frame instead of being dropped.
- **Teacher export:** the summary is built in Lua and handed to a few lines of JavaScript (`html5.run`) that copy it, open a printable page or download a file. Nothing is sent anywhere.

### Testing

Automated headless-Chrome tests in `tools/test/` play the real HTML5 build (the `?debug` URL switch exposes item positions and state as `window.bh`):

- `play-and-screenshot.js`: the full run. Tutorial (drag, flick, a deliberate trap mistake, a key press), all five levels including the boss, endless until game over, cheat sheet, class code on the keypad, daily challenge, class board, teacher mode, the quiz, facts and settings. It checks each step and takes the screenshots.
- `mobile-test.js`: an iPhone-sized portrait viewport (390x844) with real touch events: keypad entry, finger drag and flick.
- `a11y-test.js`: renders the game through deuteranopia and protanopia colour matrices and checks the large-text setting.
- `perf-test.js`: the loading screen on a throttled connection, then 20 s of a busy endless game. On my laptop (headless Chrome with SwiftShader software rendering) it measured 59.4 fps from `requestAnimationFrame`, engine average 60.3, minimum 52.6 (after the visual update, with the browser running at the lowest process priority).

### Build it yourself

```bash
# Java 21+ and bob.jar (not committed):
curl -L -o tools/bob.jar https://d.defold.com/archive/stable/6e41e89fcfe6b560631b4387edbe3740c398f73c/bob/bob.jar
tools/build.sh            # -> dist/BinHero/index.html   (tools/build.sh debug -> dist-debug/)
python -m http.server 8765 --directory dist    # open http://localhost:8765/BinHero/
```

You can also open the folder in the free Defold editor and press Build.

## Limits (honest list)

- **The class data is local.** Class boards and the teacher summary cover the games played on the same device (for example a classroom tablet or the teacher's laptop at the front). Students playing on their own phones do not appear in the teacher's summary yet; that needs a small server, which is the next step.
- **Local rules vary.** The regulation sets the bins and fractions, but not every item. A few items are sorted differently in some towns (for example small plastic items that are not packaging, like a toothbrush or a pen: many municipal guides say mixed, some accept them in yellow). Clearly local items (tissues in some places, crisp packets, grave candles) mostly stay out of the game, and the cheat sheet and facts screen say to check the local rules.
- **Performance** was measured in headless Chrome on one laptop, not on a range of real phones. The touch test uses Chrome's mobile emulation with real touch events, not a physical phone.
- No playtest numbers with real students yet (see DEVPOST-DRAFT.md: only real numbers will be added).

## Prior work and what is new

Before this hackathon I made **Segreguj**, a web app that recognises rubbish in a photo. Bin Hero is a **new project written from scratch during Cosmo Hacks** (from 19 December 2026): a new engine (Defold), new code, new rules data, new art.
I reused only my **knowledge** of which items people get wrong, not any code. The commit history of this repository shows the build, one commit per feature.

## How AI was used

AI tools were allowed by the rules, and I used them. I disclose it here:

- I used **Claude (Anthropic)** as a coding assistant. It wrote most of the code: the Lua game code, the shape-based icons, the art generator, the effects, the page template, the sound script and the browser tests, following my direction (the game idea, the five bins plus drop-off point, the trap list, the daily seed, the class code, and the features of this version: tutorial, levels by room, learning loop, teacher mode, accessibility).
- The legal facts were looked up in the official Sejm database during the build, with AI help, and each is cited above so anyone can check them. I decided which items and rules go into the game.
- I tested the game in the browser, and the automated browser tests, also written with AI help, play it and take the screenshots.
- No AI-generated images, sounds or voices are in the game. All graphics are drawn from code (the game screens and `tools/make_art.py`), and the sounds come from a small Python script.

I can explain how every part works: the game loop in `update_play`, the input handling in `press`, `move` and `release`, how the daily seed makes the same item sequence for everyone, how the quiz picks its questions, and how the icons and stars are built from shapes.

## Licence

Code: MIT (see `LICENSE`). Font: SIL Open Font License 1.1 (see `assets/fonts/OFL.txt`).
