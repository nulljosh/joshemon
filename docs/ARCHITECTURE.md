# Architecture

Joshemon is a monster-collecting RPG for the Game Boy Advance, written in C with no engine and no standard library on the cartridge. The world, creatures, art and music are its own; battle rules follow the third generation handheld games. The same ROM runs on real hardware, in any GBA emulator, in the browser, and inside small Mac and iPhone apps.

## How it runs

Cartridge: the build first runs a painter on the host computer, which draws every map and person from the world data and writes them out as C tables. Those, the songs and the game code are then compiled with `arm-none-eabi-gcc` into `joshemon.gba`. On the console, drawing and the sound mixer run from fast internal RAM, and sound is driven by the screen's vertical blank interrupt.

Browser: the landing page offers the ROM as a download and can play it on the page with EmulatorJS, loaded from its CDN only when you press play.

Mac and iPhone: both apps build the mGBA 0.10.5 core from source and bundle the ROM. `mac/player.c` runs the emulator, paced by the audio queue. The Mac app adds keyboard and game controller input; the iPhone app draws a touch pad.

## Files

| File | What it does |
|---|---|
| `gba/src/main.c` + `main_2.inc`, `main_3.inc` | Overworld, text drawing, dialog, saving, game loop |
| `gba/src/battle*.inc` | Battles, move effects, team screen, evolution |
| `gba/src/story*.inc` | Trainers and cutscenes |
| `gba/src/menus*.inc` | Bag, creature index, shops, storage, options, town map, field skills |
| `gba/src/sound.inc` | Four tone channels plus a software mixer for sampled instruments |
| `gba/src/rules.c` | Damage, stats, catching and experience formulas |
| `gba/data/world.c` + `gba/data/parts/` | Maps, warps, people, trainers, items and story flags, edited by hand |
| `gba/data/dex.c` + `dex_*.inc` | Creatures, moves and the type chart |
| `gba/data/art.c.gz` | Creature, battle scene and title art, kept gzipped |
| `gba/tools/paint.c` | Draws maps and people and packs them for the hardware |
| `gba/tools/compose.py` + `gba/music/` | Turns written melodies and chords into song data |
| `gba/tools/samples.py` | Synthesizes the sampled instruments from math |
| `gba/tools/legend.py`, `gba/tools/redraw_*.py` | Draw and redraw creature sprites |
| `gba/tools/gbarun.c` + `gba/scripts/` | Headless player that follows key scripts for testing |
| `gba/tools/rules_test.c`, `warps_test.c` | Unit checks run by `make test` |
| `mac/Game.swift`, `mac/JoshemonApp.swift`, `mac/player.c` | Shared picture and save code, Mac window, emulator glue |
| `ios/JoshemonApp.swift` | iPhone touch pad app |
| `web/index.html`, `web/crt.js` | Landing page, browser player and screen shader |

Large C files are split into numbered `.inc` parts that the parent includes in order, so the compiler still sees one file.

## Where data lives

Saves live in the cartridge's battery-backed SRAM. There are two save slots written in turn, each with a count and checksum, so a power cut while saving leaves the other one whole.

The Mac and iPhone apps keep that save as `joshemon.sav` in Application Support. The browser player keeps it in the browser. No account or server is involved.

## Build and deploy

In `gba/`: `make` builds the ROM, `make test` checks the battle formulas and that every warp lands on a walkable tile. It also compiles the game code with the host compiler to catch code that does not build. `make mac`, `make mac-zip`, `make ios` and `make iphone` build the apps. `gba/tools/regress.sh` builds test ROMs and plays the regression scripts headless.

CI (`.github/workflows/test.yml`) runs `make test`.

The site is static files in `web/`, served by Cloudflare at `joshemon.jaybulb.com`. `deploy.sh` rebuilds the ROM, copies it into `web/` and runs Wrangler. Before any deploy, `web-rom.sh` makes sure a ROM is present, fetching the latest released one if needed.
