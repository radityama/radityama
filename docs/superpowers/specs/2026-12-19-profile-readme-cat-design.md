# Profile README with an orange tabby cat

## Goal

Turn this copy of the `heymuskann/heymuskann` profile README into the GitHub profile README for `radityama`: same contribution-powered animated pet mechanic, with the hamster replaced by an orange tabby cat and all identity, copy, and links changed to Raditya's.

Accessible target repo: `radityama/radityama` (branch `main`). Local `origin` is still `heymuskann/heymuskann`; pushing is out of scope for the change and must be done after pointing the remote at `radityama/radityama`.

## Scope

In:

- `README.md` minimal structure: hero pet, shipped-lately line, contact line.
- Cat pixel-art sprite set and a committed dev-only art builder.
- `pet/pet.py` identity, copy, pixel font glyphs, bubble text, sprite references, and cat motion layers.
- Regenerated `pet/pet-light.svg` and `pet/pet-dark.svg`.
- Visual verification of both themes.

Out:

- Changing contribution data fetching or its fallback behaviour.
- Adding a build-time dependency to GitHub Actions.
- Pushing, rewriting git history, or deleting files in the remote profile repo.

## README

- Hero `<picture>` links to `https://github.com/radityama` and uses:
  - dark: `https://raw.githubusercontent.com/radityama/radityama/main/pet/pet-dark.svg`
  - light: `https://raw.githubusercontent.com/radityama/radityama/main/pet/pet-light.svg`
- Alt text describes the orange tabby cat animation and the speech line.
- Shipped-lately line: link to merged PRs by `radityama` in `centrys-labs/stagezero`, described as "mostly release, CI, and docs" (matches visible PRs #17-#20).
- Contact line: "say hi on github" linking to `https://github.com/radityama`.

## Cat design and animation

- Orange tabby: orange fur, darker stripes, cream muzzle/chest/paws, green or amber eyes, pink nose; chunky pixel style like the existing art.
- Keep the 12 px PNG canvas cell / 6 px display pixel scale and the 39x40 base canvas so existing face/eye/mouth/glasses coordinates in `pet/art/geometry.json` still line up.
- Sprite files:
  - new: `cat.png`, `tail.png`, `ear-l.png`, `ear-r.png`, `paw.png`
  - redrawn overlays: `talk.png`, `eyes.png`, `happy.png`, `blink.png`, `glasses.png`, `lenses.png`
  - removed: `hamster.png`
- Add `pet/art/build_sprites.py` using Pillow to draw the PNGs from pixel grids. Generated PNGs are committed; the Action does not run this script or need Pillow.
- Keep the existing 12 second story: nap, commit falls, wake, gulp commit, word-by-word speech, glasses drop, hop, blinks, sleep again. Timings for `T_WAKE`, `T_BUB`, `T_GLASS`, `T_HOP`, `T_OUT`, `T_SLEEP` stay unchanged.
- Cat motion additions:
  - tail swaying slowly around its root,
  - ear twitches at a few moments,
  - front paw lifting/raising when saying hi and when the second commit lands.
- Speech bubble lines:
  - `hi, i'm raditya` (pixel font needs new glyphs `d`, `f`, `w`, `b`, `l`)
  - `software engineer`
  - `building pensum`
- Word appearance times and syllable counts are adjusted to the new lines; chatter timing derives from them.
- Keep the existing navy/blue/orange palette (fits orange tabby). Change screen label from "TINY HAMSTER" to "TINY CAT"; update docstring, title, and aria-label to describe the cat.
- Bubble width follows its content; verify it stays inside the screen and does not cover the cat's face, tightening spacing or padding if needed.

## Code changes

- `pet/pet.py`:
  - `USER = "radityama"`, `JOINED = 2024-01-17`.
  - Replace hamster/Supermemory/Muskan references in copy, docstring, comments, title, aria-label.
  - New glyphs in `GLYPHS`, new `LINES`, updated `chatter` and hop `bumps` positions.
  - Update `IMG` map and geometry keys for renamed/new sprites.
  - Add tail, ear, and paw layers with transform origins from geometry; add their tracks.
  - Leave contribution fetch, 300-day guard, stats, theme selection, and file writing as is.
- `pet/art/geometry.json`: update sprite boxes, add tail/ear/paw boxes and pivots.
- `.github/workflows/pet.yml`: no functional change expected.

## Verification

1. Run `python3 pet/pet.py` and check the printed weekly/streak/age stats.
2. Parse `pet/pet-light.svg` and `pet/pet-dark.svg` as XML.
3. Render both SVGs to PNG and inspect key animation moments (nap, bubble with glasses, hop, sleep) for alignment, contrast, and bubble fit.
4. Check that the README URLs and links point to `radityama` and `centrys-labs/stagezero`.

## Deployment note

After approval, push to `radityama/radityama` only after changing the remote. The old `README.md` is replaced; `readme.png` there becomes unused.
