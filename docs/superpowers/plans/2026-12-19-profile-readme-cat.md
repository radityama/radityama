# Profile README with Orange Tabby Cat Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the hamster profile README with an orange tabby cat that eats contributions and belongs to `radityama`.

**Architecture:** Keep `pet/pet.py` as the SVG/CSS animation generator fed by `pet/pet-light.svg` and `pet/pet-dark.svg`. Add a committed developer script that draws all cat PNG sprites from pixel grids into `pet/art/`, then update `pet/pet.py` for identity, copy, new pixel-font glyphs, sprite wiring, and tail/ear/paw layers. Regenerate the SVGs and rewrite `README.md` for `radityama/radityama`.

**Tech Stack:** Python 3 standard library for `pet/pet.py`; Pillow only for the local sprite builder; SVG + CSS animations; GitHub Actions unchanged.

**Spec:** `docs/superpowers/specs/2026-12-19-profile-readme-cat-design.md`

## Global Constraints

- `pet/pet.py` and the GitHub Action stay Python-standard-library-only; Pillow is allowed only in `pet/art/build_sprites.py`.
- Keep the 12-second story cycle and `CYCLE = 12.0`; keep `T_WAKE = 1.4`, `T_BUB = 2.35`, `T_GLASS = 4.15`, `T_HOP = 6.6`, `T_OUT = 10.9`, `T_SLEEP = 11.3`.
- Keep existing light/dark palette values and 830x330 SVG dimensions.
- Keep existing data fetching, 300-day guard, stats, and workflow behaviour.
- Do not push or change the `origin` remote.
- Sprite art uses a 12 px PNG cell drawn at 6 display px, with the existing base canvas of 39x40 cells.
- Speech lines are exact: `hi, i'm raditya` / `software engineer` / `building pensum`.
- README URL base is `https://raw.githubusercontent.com/radityama/radityama/main/pet/`.

## Review Focus

- Missing or misnamed sprite: any name in `IMG` or geometry keys must resolve to an existing PNG and valid box; test by importing/using the generator and parsing the SVG.
- Missing pixel-font glyph: every character in `LINES` and the new labels must exist in `GLYPHS`; test by running `python3 pet/pet.py`.
- Long bubble lines: `software engineer` must keep the bubble inside the screen and off the cat's face; test the computed bubble box and inspect rendered output.
- Old identity leaks: no hamster/Muskan/Supermemory copy may remain in the README, SVG text, or generator strings; test with a grep over project files.
- Layer pivots: tail, ears, and paw transforms must rotate around plausible body points so the cat does not detach; inspect rendered frames at nap, bubble, hop, and sleep moments.

---

### Task 1: Pixel-art builder and cat sprites

**Files:**
- Create: `pet/art/build_sprites.py`
- Create: `pet/art/cat.png`, `pet/art/tail.png`, `pet/art/ear-l.png`, `pet/art/ear-r.png`, `pet/art/paw.png`
- Regenerate: `pet/art/talk.png`, `pet/art/eyes.png`, `pet/art/happy.png`, `pet/art/blink.png`, `pet/art/glasses.png`, `pet/art/lenses.png`, `pet/art/geometry.json`

**Interfaces:**
- Consumes: none.
- Produces: PNG files at 12 px per art cell; `geometry.json` with existing keys `pix`, `stand_h`, `glasses`, `lenses`, `eyes`, `talk`, `happy`, `blink`, `mouth`, `top` plus:
  - `cat`: `[234, 240]`
  - `tail`: `[x, y, w, h]` in display px relative to the cat box, `tail_root`: `[x, y]`
  - `ear-l`, `ear-r`: `[x, y, w, h]`, `ear-l-base`, `ear-r-base`: `[x, y]`
  - `paw`: `[x, y, w, h]`, `paw-base`: `[x, y]`

- [ ] **Step 1: Write `pet/art/build_sprites.py`**

Use Pillow and a small grid renderer (list of equal-length strings mapped to RGBA palette entries, each cell rendered at 12x12 px, nearest-neighbor, transparent background). Draw an orange tabby sitting cat on a 39x40 cell canvas:
  - palette: orange `#F28A2E`, dark stripe `#C75C0E`, cream `#FFE2B8`, outline `#0A182F`, pink nose/inner ear `#F6A9A0`, eye green `#9FD356`, pupil/ink dark.
  - head occupies roughly columns 8-31, rows 0-22; cream muzzle/chest; tabby forehead/cheek/body stripes; body/paws within visible rows 0-31.
  - draw separate `ear-l.png` (left ear, ~6x6 cells), `ear-r.png` (right ear, ~6x6 cells), `tail.png` (curling tail ~10-14 cells wide/tall), and `paw.png` (front paw ~6x5 cells). The base `cat.png` leaves those areas transparent so the layers sit over/behind without duplicates.
  - redraw overlays: `talk.png` 8x4 cells (open mouth over the mouth box), `eyes.png` 13x4 cells (open green eyes), `happy.png` and `blink.png` 13x2 cells, `glasses.png` 23x8 cells, `lenses.png` 15x6 cells.
  - keep existing overlay placement values so the face lines up: eyes box `[78, 30, 78, 24]`, talk `[90, 102, 48, 24]`, happy/blink `[78, 36, 78, 12]`, glasses `[48, 18, 138, 48]`, lenses `[72, 24, 90, 36]`, mouth `[114, 111]`, top `[111, 0]`.
  - write `geometry.json` from a dict in the builder; include a `__main__` guard that renders all sprites.

- [ ] **Step 2: Generate and verify assets**

Run: `python3 pet/art/build_sprites.py`
Expected: all listed PNGs exist, are RGBA/RGB images with width/height divisible by 12, and `geometry.json` parses as JSON with all required keys. Spot-check the sprite grid with a quick Pillow color summary.

- [ ] **Step 3: Commit**

```bash
git add pet/art
git commit -m "art: draw orange tabby cat sprites"
```

### Task 2: Identity, copy, speech, and pixel font

**Files:**
- Modify: `pet/pet.py`

**Interfaces:**
- Consumes: existing generator structure.
- Produces: updated `USER`, `JOINED`, `GLYPHS`, `LINES`, `chatter`, hop/bump timing lists, labels/title/docstring. Existing sprites still referenced until Task 3.

- [ ] **Step 1: Update identity and copy**

- Set `USER = "radityama"` and `JOINED = dt.date(2024, 1, 17)`.
- Update module docstring, screen label to `TINY CAT`, title/aria-label to describe the orange tabby cat, Raditya, software engineer, building Pensum.
- Remove all Muskan/Supermemory/hamster copy from comments and strings, including the docstring's mention of the X banner/V-sign hamster.
- Replace `LINES` with exact lines: `[("hi,", 2.55, 1), ("i'm", 2.9, 1), ("raditya", 3.25, 3)]`, `[("software", 4.7, 2), ("engineer", 5.05, 3)]`, `[("building", 5.45, 2), ("pensum", 5.8, 2)]`.
- Update the hop `bumps(...)` calls to `bumps(2.55, 2.9, 3.25)` and `bumps(5.05, 5.45, 5.8)` (keep other timing constants).

- [ ] **Step 2: Add missing glyphs**

Add 9-row glyphs in `GLYPHS` for lowercase `d`, `f`, `w`, `b`, `l` (4-column style where possible, `w` 5 columns). Confirm every character in the new `LINES` and label text has a glyph.

- [ ] **Step 3: Regenerate and check**

Run: `python3 pet/pet.py`
Expected: command exits 0 and prints weekly/streak/age stats; both SVG files are well-formed XML when parsed with `xml.etree.ElementTree`.
Run: `grep -RniE "muskan|supermemory" pet/pet.py README.md`
Expected: no output. The old `hamster` sprite filename may remain in `IMG` until Task 3; that is fine.

- [ ] **Step 4: Commit**

```bash
git add pet/pet.py
git commit -m "pet: point speech and identity at radityama"
```

### Task 3: Wire cat sprites and cat motion layers

**Files:**
- Modify: `pet/pet.py`
- Delete: `pet/art/hamster.png`

**Interfaces:**
- Consumes: Task 1 PNGs/geometry and Task 2 copy.
- Produces: working SVG using `cat`, `tail`, `ear-l`, `ear-r`, `paw` layers plus updated overlays.

- [ ] **Step 1: Update sprite map and geometry usage**

- In `IMG`, replace `hamster` with `cat`, add `tail`, `ear-l`, `ear-r`, `paw`; keep `talk`, `lenses`, `eyes`, `happy`, `blink`, `glasses`.
- Update `img()` to read the geometry arrays; keep its box handling for four-element boxes.
- Remove `pet/art/hamster.png` after references are gone.

- [ ] **Step 2: Add cat layers**

- Draw `tail` behind the body, anchored at `tail_root`; draw `ear-l`/`ear-r` behind the head with their base pivots; draw `cat` body; draw overlays in the existing order; draw `paw` on top at its box anchored at `paw-base`.
- Add track animations:
  - tail: gentle continuous rotate around root, roughly -4 deg to +4 deg across the cycle;
  - ears: short twitch pulses (2-4 deg or ~3-4 px lift) around the wake, hop, and nap moments, left and right slightly offset;
  - paw: lift/rotate up around the greeting around 2.35-3.0 s and around the second commit landing around 1.55-2.1 s, returning to rest.
- Keep existing body movement, sway, breathing, blink, happy, talk, glasses drop, and z animations working.

- [ ] **Step 3: Verify and commit**

Run: `python3 pet/pet.py` and parse both SVGs with `ElementTree`.
Expected: success; SVG contains no `hamster` reference and has `cat`, `tail`, `ear-l`, `ear-r`, `paw` images with `data:image/png;base64,` hrefs.

```bash
git rm pet/art/hamster.png
git add pet/pet.py
git commit -m "pet: orange tabby cat with tail, ear, and paw motion"
```

### Task 4: Rewrite README for radityama

**Files:**
- Modify: `README.md`

**Interfaces:**
- Consumes: regenerated `pet/pet-light.svg`, `pet/pet-dark.svg`.
- Produces: GitHub profile README linking to `radityama/radityama` raw SVGs.

- [ ] **Step 1: Replace README content**

Write:

```markdown
<a href="https://github.com/radityama">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/radityama/radityama/main/pet/pet-dark.svg">
    <img alt="a tiny pixel orange tabby cat that swishes its tail and eats my commits. it wakes up, says hi, i'm raditya, then puts on its glasses for software engineer building pensum" src="https://raw.githubusercontent.com/radityama/radityama/main/pet/pet-light.svg" width="830">
  </picture>
</a>

**shipped lately:** [my merged PRs](https://github.com/centrys-labs/stagezero/pulls?q=is%3Apr+is%3Amerged+author%3Aradityama) in centrys-labs/stagezero, mostly release, CI, and docs

**say hi** on [github](https://github.com/radityama)
```

- [ ] **Step 2: Verify links and commit**

Run: `grep -nE "radityama|centrys-labs/stagezero" README.md`
Expected: both raw SVG URLs use `radityama/radityama/main/pet/`, PR query has `is%3Apr+is%3Amerged+author%3Aradityama`, and contact link goes to `https://github.com/radityama`.

```bash
git add README.md
git commit -m "docs: rewrite profile README for radityama with cat pet"
```

### Task 5: Full verification and visual check

**Files:**
- Verify: `pet/pet.py`, `pet/pet-light.svg`, `pet/pet-dark.svg`, `README.md`, `pet/art/*`
- Commit: regenerated SVGs if the working tree changed.

- [ ] **Step 1: Run automated checks**

Run `python3 pet/pet.py`; parse both SVGs as XML; assert all `IMG` paths exist and all PNG metadata is sane; check no stale `muskan`, `supermemory`, or `hamster` strings remain in `README.md`, `pet/pet.py`, or SVG text.

- [ ] **Step 2: Visual check**

Render both SVGs to PNG (headless browser or available SVG renderer), inspect the resting first frame and key timed states (nap, bubble with glasses, hop, sleep) for cat alignment, contrast in light/dark, tail/ear/paw attach points, and bubble staying inside the screen and off the cat's face. If the bubble overlaps the face or screen edge, adjust padding/spacing in `pet.py` and regenerate.

- [ ] **Step 3: Final commit**

```bash
git add pet/pet-light.svg pet/pet-dark.svg
git commit -m "feed the cat"
```

No push. Report that the user must point the remote to `radityama/radityama` and push there, and that the old `readme.png` in that repo becomes unused.
