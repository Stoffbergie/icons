# Stoffbergie icons

The app icons for every Stoffbergie project, and the rules for drawing the next one.

![All icons on light and dark, at 96, 40 and 20 px](sheet.png)

## The system

Every icon is the same container holding one constructed mark in two colours.

| Part | Spec |
| --- | --- |
| Canvas | `viewBox="0 0 512 512"` |
| Container | Rounded square with straight sides: `rect` 512×512, `rx="116"` (22.6%). No squircles or bulging sides. |
| Container fill | Vertical gradient `#2d2e34` → `#0f0f12` |
| Rim | Inset 4px stroke, 8px wide, white at 34% → 12% → 8% opacity top to bottom |
| Primary (silver) | Vertical gradient `#ffffff` → `#bfc4cf`, from y=110 to y=402 |
| Accent (periwinkle) | Vertical gradient `#a9baec` → `#7b90cf`, from y=110 to y=402 |
| Mark area | About 250–290px across, optically centred |

## Rules for a mark

- **Two colours, always.** A silver primary shape plus exactly one periwinkle accent element. The accent is "your thing": the port, the file, the payload, the cursor.
- **Constructed, not drawn.** Build from circles, rounded rects and arcs. Use negative-space cuts (masks) and overlaps. Stroke weights around 40–52px; solid fills where possible.
- **Original.** Nothing that looks like an icon pack (Lucide, Heroicons, SF Symbols, Material). No stock glyphs: monitor and cursor, `>_`, lightning bolt, chat bubble, browser window, bookmark, bar chart, padlock, globe, upload cloud, rocket, letters.
- **No brand lookalikes.** Never echo another product's logo.
- **Legible at 20px.** Check the small row on both backgrounds before shipping.
- **Family resemblance.** Siblings share a motif. The CLI tools (beam, hook, keep, reach, site) all carry the same accent dot.

## The marks

| Icon | Idea | Accent |
| --- | --- | --- |
| tailview | A screen with a bite taken out of the corner and a dot seated in it: the remote screen and the point you control it from | the dot |
| strus | A ring with a centre hole and three cuts | the top segment |
| sysprompt | Heavy brackets holding a block cursor: a template slot being edited | the cursor |
| keep | A block with a deep slot and the dot dropped to the bottom: put in, stays in | the dot |
| reach | The dot pushes an arm through a gap in a wall | the dot |
| record | A disc cut into three slices: time as segments | the middle slice |
| better-teams | Three staggered pills: a quiet thread, no bubble | the middle pill |
| project-zap | A block with a launch ramp cut into it and the dot on the lip: ready to go | the dot |
| beam | The dot in the corner with one band spreading outward | the dot |
| hook | A U-turn: the request comes in along the top and goes back out | the dot |
| site | The dot over a flat isometric tile: a thing placed on a plot | the dot |
| maildust | A solid envelope with the flap cut out and a dome under it | the dome |
| cosmosql | A slab cut into a three-by-three grid: a container split into partitions | the partition cell |
| icons | The container itself, holding the dot: one mark in one box | the dot |

## Adding an icon

1. Add a function to `build.py` that returns the mark's SVG (use `W(n)` for silver and `A(n)` for the accent, and prefix ids with `n`), then add it to `icons`.
2. Run `python3 build.py` (needs `rsvg-convert`). It writes `svg/`, `png/` and `sheet.png`.
3. Check `sheet.png` at every size on both backgrounds.
4. Add `svg/<name>.svg` and `png/<name>.png` here, and the icon to the profile list in [Stoffbergie/.github](https://github.com/Stoffbergie/.github).

## Using an icon in a project

- **Web:** `favicon.svg` is the SVG as is, `apple-touch-icon.png` is 180px and `favicon.ico` holds 16, 32 and 48px layers, all full bleed.
- **macOS app icons** (`icon.png`, `.icns`): draw the icon at 824px centred on a transparent 1024px canvas, the standard macOS grid, then build the `.icns` with `iconutil`.
- Keep the `<title>` in the SVG; lint rules such as Biome's `noSvgWithoutTitle` require it.
