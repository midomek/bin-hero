# Devpost draft: Bin Hero (Cosmo Hacks 2026)

> **Division: Middle/High School (ages 13-18)**
> Theme: Tech for Student & Community Life
> Sponsor categories to tick: **Best Game Made with Defold** (and the Defold prize)

Fields marked **TODO** need real input from you (team, playtest numbers, links). Do not submit invented numbers.

---

## Project name
Bin Hero

## Tagline (short description)
A Defold arcade game that teaches Polish waste sorting through its traps (receipts, pizza boxes, milk cartons, mugs, batteries), with levels, a mistake quiz and a teacher mode for whole classes.

## Inspiration
In Poland every home has to sort rubbish, and the bins are set by law: blue for paper, green for glass, yellow for metal and plastic, brown for bio, plus mixed waste. Everybody knows the colours. Almost everybody fails the same items:
a shop receipt goes in paper (wrong: it is thermal paper with chemicals), a greasy pizza box goes in paper (wrong: grease ruins it), a milk carton goes in paper (wrong: the regulation puts multi-material cartons in yellow), a broken drinking glass goes in glass (wrong: tableware glass melts at a different temperature than bottles).

One wrong item can spoil a whole load of recycling, and Polish municipalities must reach a legal recycling level (56% for 2026, rising to 65% by 2035). Schools still teach sorting with worksheets. Before this hackathon I built a photo-recognition app for sorting, and I kept seeing that the problem is not the colours, it is the traps. So I made a short game that a whole class can play in a lesson, that explains every mistake in one sentence, and that tells the teacher what the class still gets wrong.

## What it does
- **Arcade core:** items fall; each lands in the bin below it, so you **drag** or **flick** it into the right one (keys 1-6 on a computer). Five home bins plus a sixth target for the **drop-off point (PSZOK), shop box or pharmacy**.
- **56 items, 30 of them traps.** A mistake stops the game and shows a card: what you picked, the right bin and a one-line reason.
- **First-time tutorial:** three guided items (drag a bottle, flick a peel, spot the receipt trap) with a ghost hand, then a one-screen goal.
- **Levels by room:** Kitchen, School, Bathroom, Garage & Garden, then a boss **Trap Wave**. Each level shows its traps before you play, gives 1-3 stars, and one star unlocks the next.
- **Learning loop:** "What you learned" after each round (missed items + the rule), a **mastery %** per bin saved on the device, and a **5-question mistake quiz** built from your own mistakes. A right answer "fixes" a mistake so it stops coming back.
- **Teacher mode:** with a class code, every game on the device adds to a class summary: games, students, accuracy, the **top 5 class mistakes**, class mastery per bin and a 15-minute lesson idea. Copy it, print it / save as PDF, or download a .txt.
- **Why it matters:** seven facts from Polish law (bin colours, cartons in yellow, compulsory sorting and the 2-4x higher fee, recycling levels, batteries, e-waste take-back at shops, PSZOK), each with the act and article.
- **Daily challenge** (same 30 items for everybody that day), **endless mode**, **cheat sheet**, **class board** with an in-game keypad for the class code.
- **Juice:** particles, bin wobble, screen shake, combo popups, confetti, 10 synthesised sounds, smooth score counter.
- **Accessibility:** every bin has a shape as well as a colour (square, diamond, circle, leaf, cross, "!"), large text, sound toggle, reduced motion (follows the system setting), a highly legible font, Polish and English.
- Runs in the **browser** (HTML5/WebAssembly) on phones, tablets and school computers, with a custom loading screen.

## How we built it
- **Defold 1.14.2**, built from the command line with the official `bob.jar` (Java 25) to an HTML5 bundle, with a custom page template (loading screen hooked into Defold's progress events, favicon, title).
- **Lua, about 3,000 lines** in eight modules: screens and game loop, rules data, sourced facts, effects, shape icons, a deterministic random generator for the daily seed, the save file and the PL/EN text.
- **Art drawn by code.** A Python script (`tools/make_art.py`, Pillow) draws every picture: sticker-style items from shape lists, the bins, a UI kit of rounded slice-9 shapes and soft shadows, and a background scene for each room. Nothing downloaded, nothing AI-generated. Particles are GUI nodes animated with `gui.animate` and capped so they never flood the node budget.
- **Teacher export** builds the summary in Lua and passes it to a few lines of JavaScript (`html5.run`) to copy, print or download it. Nothing leaves the device.
- **Automated browser tests** (headless Chrome via puppeteer) play the real build: the tutorial, all five levels, endless, daily, quiz, teacher mode, the keypad; a mobile test with real touch events in a 390x844 portrait viewport; a colour-blindness test through deuteranopia/protanopia filters; and a performance test (about 60 fps in a busy endless game in headless Chrome).
- The facts were checked against the current consolidated legal texts in the Sejm database.

## Challenges we ran into
- **Learning Defold without the editor.** Everything is built from the command line, so I learned the project file formats by reading the engine's built-in files and fixing build errors.
- **Drawing everything from shapes.** 56 items, stars and accessibility symbols with no art files. A five-pointed star from triangles came out wrong, so it is now made of rotated, squashed squares.
- **Flicks that were silently dropped.** Input arrives once per frame, so a fast swipe could have zero measured time. The fix measures a swipe over at least one frame.
- **A law that changed.** My first notes cited the 2016 segregation regulation; checking the official database showed it was replaced on 1 July 2021, so the game and the write-up now cite the 2021 one.
- **Rules that differ by town.** The regulation sets the bins but not every item. I kept clearly local items out and the game says to check local rules.
- **TODO (your own words):** anything that went wrong for you while testing.

## Accomplishments that we're proud of
- A complete game with real progression, not just a demo: tutorial, five levels, quiz, teacher mode, daily challenge, two languages.
- Every mistake teaches something, and the quiz brings your own mistakes back until you fix them.
- Teachers get something they can use in a lesson the same day: the class's top mistakes on one printable page.
- Every fact on the impact screen has a legal source; no invented statistics.
- **TODO playtest:** if you test with classmates, add a small table here, for example "5 classmates: trap accuracy in round 1 vs after the quiz". Only real numbers.

## What we learned
- How a game engine organises a project (collections, game objects, components, GUI scenes) and how Defold builds for the web, including custom HTML templates.
- Game feel: easing, particles, screen shake, and how to make all of it optional for players who need less motion.
- Why deterministic random numbers matter for fair daily challenges.
- How to read Polish law at the source, and that rules change.

## What's next for Bin Hero
- An **online class board and teacher summary** with a tiny server, so students can play on their own phones and still appear in the teacher's report.
- **Local rule packs** for different towns.
- More languages (Ukrainian for the many Ukrainian students in Polish schools).
- A "bin audit" mini-game: sort a real photo of a full bin.

## Built with
defold, lua, html5, webassembly, javascript, java (bob.jar), python, puppeteer

## Team
**TODO:** your name / Devpost username (solo entry, Middle/High School division).

## How AI was used (required disclosure)
I used **Claude (Anthropic)** as a coding assistant. It wrote most of the code (Lua game code, shape drawings, effects, page template, sound script, browser tests) under my direction: the idea, the bins, the trap list, the daily challenge, the class code and the features of this version were my plan. The legal facts were looked up in the official Sejm database with AI help and are cited so anyone can check them. I chose the items and rules, tested the game and reviewed the screenshots. There are no AI-generated images, sounds or voices in the game. I can explain how each part works (game loop, input, daily seed, quiz, shape icons).

## Prior work disclosure
Before Cosmo Hacks I made **Segreguj**, a web app that recognises rubbish in a photo. Bin Hero is a new project started during the build window: new engine, new code, new data, new art. Only my knowledge of the common mistakes carried over. The GitHub commit history shows the build, one commit per feature.

## Links (TODO)
- GitHub repo: https://github.com/TODO/bin-hero
- Play in the browser: https://TODO.github.io/bin-hero/
- Demo video (2-3 min, states the division at the start): TODO YouTube link
