---
name: koodattu-imagegen
description: Creates and edits raster images through the local Codex CLI on the user's ChatGPT plan, covering when an image is worth making, writing the brief, sheets of several objects, matching a set, transparent cutouts, and web-ready export, with guards on plan usage. Use when a task needs a photo, illustration, texture, background, product or object cutout, hero or social image, or game or site art, when an existing image needs a visual change, or when the user mentions image generation, imagegen, GPT Image, or Codex images. Not for icons, logos, diagrams, charts, UI mockups, or shapes that SVG, CSS, or canvas can draw, nor for only resizing, cropping, or converting files.
metadata:
  version: "1.1.1"
---

# Image generation

Covers making pictures and preparing them for use. Where they go in the
layout is `koodattu-product-ui-ux`; sprites and game art direction are
`koodattu-game-development`.

Each image spends the user's Codex allowance, which their coding work shares.
You are the art director: decide, write, and judge here, where it is free,
and call Codex only for the finished brief.

## Gotchas

- **Calling `codex exec` directly.** That skips the spending guards, the
  log, and the fixes for collecting the file. Use the script.
- **Rerolling.** Running the same brief again and hoping. Name the defect,
  change the one line that caused it, or edit the image you have.
- **One image per small prop.** Four props fit on one sheet, and they come
  out matching. Make a sheet unless a prop will be shown large.
- **Sheets for large objects.** Output is about 1.57 megapixels whatever you
  ask for: 1254x1254 square, 1536x1024 landscape. On a 2x2 sheet each object
  gets about 550 px; alone it gets about 1150 px. Divide by two for sharp
  display on high-density screens.
- **Text in the picture.** Labels, screens, and signs should be blank, with
  real HTML text on top. It stays sharp, translatable, and readable by
  screen readers.
- **Using an image straight from `.koodattu-imagegen/`.** Git ignores that folder, so
  the picture works locally and is missing once the site is deployed. Export
  it to the project's own image folder first.
- **Judging a cutout on white.** Pale edges and leftover haze only show on
  the real background colour. Check it there.

## Steps

`S` below stands for `python "<this skill's folder>/scripts/imagegen.py"`.
Write the full path out in each command, since shell variables and `cd` can
trigger extra permission prompts. It needs Pillow, numpy, scipy, and a
signed-in Codex CLI.

1. **Decide whether to generate.** Look for a suitable image in the project
   first, and prefer SVG or CSS for anything geometric. If the user asked for
   images, or for work that clearly needs them, go ahead. If images are only
   your own idea, suggest them and wait for a yes.

   Done when: you have a list of the images needed, each with its use, its
   largest display size, and whether it needs transparency.

2. **Plan the fewest images.** Group small props into sheets and give large
   objects and scenes their own image. For a set, make one image first and
   get the look right, then pass it as `--ref` for the rest. If the plan needs
   more than 4 images, tell the user the number before starting.

   Done when: every item on the list belongs to a planned image.

3. **Write the brief** to a text file in `.koodattu-imagegen/` at the project
   root, using [references/briefs.md](references/briefs.md). Settle camera,
   light, palette, and exclusions now; a vague brief is what causes retries.

   Briefs, raw images, and cut pieces all stay in that folder. The script
   makes git ignore it, so leave the project's `.gitignore` alone.

4. **Generate.** It takes about a minute; allow 10 in the command's timeout.
   Run one at a time, so a mistake in the first brief isn't repeated.

   ```bash
   S generate --brief .koodattu-imagegen/crt.txt --out .koodattu-imagegen/crt.png --transparent
   S generate --brief .koodattu-imagegen/phone.txt --out .koodattu-imagegen/phone.png --ref .koodattu-imagegen/crt.png
   ```

   Exit code 3 means a guard stopped it before spending: the plan is at 80%
   or more, its usage can't be read, or 40 images were made in the last hour.
   Tell the user what it printed and ask. Add `--approved` only after they say
   yes, and only for the images they agreed to.

5. **Look at the result** with the Read tool. Compare it with the brief:
   object count, camera, light direction, cropping, stray text or logos,
   edges. Accept small flaws nobody will see at display size. For a real
   defect, make one repair. If that also fails, show the user both and ask
   instead of spending a third.

   Done when: you have named what is right and wrong in the picture.

6. **Prepare the files.** These commands are free; repeat them as needed.

   ```bash
   S cut .koodattu-imagegen/sheet.png --names crt,cd,phone,vhs --out-dir .koodattu-imagegen/cut
   S export .koodattu-imagegen/cut/cd.png --out public/images/cd.webp --width 560
   ```

   `cut` names objects in reading order and fails when the count is wrong.
   `export` cleans the alpha, never enlarges, and writes the type given by
   the file extension (`--trim` crops to the object). Export every image
   that will be used into the folder where the project keeps such images,
   and follow its own image pipeline.

   Done when: the images are viewed in place, in the real page or on the real
   background colour, and nothing in the project refers to `.koodattu-imagegen/`.

7. **Report** how many images you generated, the plan usage printed after the
   last one, where the files are, and any flaw you left.

## When it fails

- **Model not supported or not found:** the Codex CLI is out of date. Ask the
  user to update it.
- **Not signed in:** ask the user to run `codex login`.
- **No image arrived:** read the message it printed. A refusal needs a
  different brief; a timeout may already have been billed. Don't loop.
- **Lost or overwritten a file:** originals stay in
  `~/.codex/generated_images/`, and `~/.claude/koodattu-imagegen/ledger.jsonl`
  maps each brief to its image.
