# Writing briefs

The brief goes to the image model word for word. Short labelled lines work
better than prose. Include only the lines that matter for this picture.

## What makes a brief work

- **State the use.** "Cutout for a website; HTML covers the screen" changes
  what the model draws.
- **Describe what a camera would see:** lens, angle, light direction,
  material, wear. Words like "stunning" or "8K" add nothing.
- **Photographs need imperfection.** Ask for texture, dust, scuffs, and grain,
  or the result looks like a 3D render.
- **Fix the camera in geometric terms** when content sits on top: "straight
  from the front, no rotation, the screen is an upright rectangle".
- **Say what must be absent:** text, logos, watermark, cables, extra objects.
- **Don't invent.** Leave out props, brands, and people the user didn't ask
  for.
- **Leave room.** For a background, say where the quiet area for copy is.

## One object

Pass `--transparent`. This brief worked on the first try.

```text
Use case: product-mockup
Asset: a single large cutout for a portfolio website; the screen will be covered by real HTML content
Request: one late-1990s beige CRT computer monitor on its tilt-swivel base, switched off
Look: photorealistic studio product photograph, 70 mm lens; slightly yellowed ABS plastic with fine texture, light scuffs and faint dust in the vents
Composition: seen straight from the front at screen height, no rotation; fills about 90% of the frame with a small clear margin on every side
Light: warm lamp from the upper left, cool dim fill from the right
Background: fully transparent; no floor, no cast shadow, no backdrop
Constraints: one object, complete and uncropped; no text, logos, badges or watermark
```

Any described floor, wall, or scene works against transparency. Add shadows
in CSS, where they can follow the layout.

## A sheet of objects

Pass `--transparent`, then `cut`. Up to four objects; more get too small.

```text
Use case: product-mockup
Asset: a 2x2 sheet of four separate cutouts, to be cut apart
Request: four objects, one centred in each quarter
- top left: <object>
- top right: <object>
- bottom left: <object>
- bottom right: <object>
Look: <shared medium, lens, and material wear>
Camera: identical for all four: <angle>
Light: identical for all four: <direction and colour>
Composition: each object stays inside its own quarter, with wide empty gutters; nothing touches or overlaps
Background: fully transparent; no floor, no cast shadows, no dividing lines
Constraints: exactly four objects, each complete; blank labels; no text, logos or watermark
```

Repeat the camera line inside an object's own line when its usual pose
differs, such as a phone, which tends to be drawn standing up.

## A scene or background

```text
Use case: photorealistic-natural
Asset: website hero background, landscape 3:2
Request: <place, time of day, weather>
Composition: <what is where>; the left half is quiet and dark for page copy
Light: <sources, direction, colour>
Palette: <page colours it has to sit with>
Constraints: no people, text, logos or watermark
```

State the shape (square, landscape 3:2, portrait 2:3). It guides the model
but isn't exact, so keep important things away from the edges and crop later.

## Matching an earlier image

Pass the file with `--ref`, and give each reference one role:

```text
Input images: Image 1 is a style reference only. Match its lighting, colour grade and material realism. Do not copy its objects.
```

Use the best single image as the reference for the whole set. Using each new
image as the reference for the next lets the style drift.

## Editing an image

Pass the image with `--ref`, name one change, and list what stays:

```text
Use case: precise-object-edit
Input images: Image 1 is the image to edit.
Request: change only the screen glass to a dim green phosphor glow
Keep unchanged: monitor shape, plastic colour, camera, framing, light direction, transparent background
```

The whole picture is drawn again, so small details can move. Compare the
result with the original, and do crops, colour shifts, and masks locally
instead: they are free and exact.
