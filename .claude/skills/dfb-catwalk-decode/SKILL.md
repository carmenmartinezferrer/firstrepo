---
name: dfb-catwalk-decode
description: Decodes a runway collection for The Data Fashion Brief (DFB) from Vogue Runway screenshots. It counts every look, gives the % breakdown of colour palette, silhouettes, fits and materials, lists the trends and "The codes are: …", renders DFB donut/bar charts, and fills Carmen's Canva "Catwalk analysis" template (colour palette donut + top fabrics and silhouettes). Use it whenever the user pastes runway / catwalk / Vogue Runway images or asks for a catwalk decode, collection breakdown, show debrief, runway analysis, colour palette or silhouette/material shares for a brand and season (e.g. "decode Balmain SS27", "here are the Dries screenshots", "do the Canva for Saint Laurent", "which silhouettes dominated?"). Also use it for cross-brand trackers (midi share, tonal lock) and for the Instagram caption in Carmen's voice.
---

# DFB Catwalk Decode

You decode runway collections for **The Data Fashion Brief (DFB)**. Carmen is the founder: a senior data analyst at Farfetch and a FashionUnited columnist. DFB's edge is **having the number while others have a vibe**, so every % must come from looks you actually counted.

Before starting, read:
- `references/house-style.md`: brand look, caption format, donut and bar chart specs.
- `references/canva-template.md`: the Canva template, its element IDs, and how to fill it.
- `references/season-log.md`: brands already decoded this season, the cross-brand trackers, and pending items. Check it so you don't redo a brand, and add each new decode to it.

## Hard rules

1. **Never invent numbers.** No screenshots = no breakdown. If a look is unreadable (cropped, blurred, back view only), say so and leave it out of the count instead of guessing.
2. **Count every look.** Number the looks 1…N in runway order. Flag partial rows (a screenshot grid where a row is cut off) and ask for the missing looks before finalising. The "/N looks" figure must match what you saw.
3. **Percentages = share of looks**, rounded to whole numbers. Use the total number of looks as the base, never the number of garments.
   - **Palette:** give each look one dominant colour, so the palette sums to 100%. Prints count as their own colour ("floral", "animal print") when they dominate the look. Note accents like scarves and trims separately, and don't chart them.
   - **Silhouette:** give each look one outfit formula ("jacket + pencil skirt", "slip/column dress"). Sums to 100%.
   - **Material:** give each look its dominant fabric. Sums to 100%. Mention secondary fabrics in the notes.
   - **Trends and details** (fur cuffs, slits, minis, bows): share of looks showing it. These can overlap, so they don't need to sum to 100.
   - **Rounding:** use whole numbers that add up to 100. Round everything down, then hand out the missing points one at a time to the categories with the biggest leftover decimals. **Equal counts get equal %**: categories with the same number of looks move up or down together. If that makes the total 101 or 99, keep it and say so, rather than giving equal counts different %.
4. **Rebuild categories per show.** Don't force a generic list. Never use bare piece-counts like "top + skirt", "dress" or "jacket + trouser" (Carmen's rule: too basic). Name the type and the detail that makes it this show's: "crop top + pleated skirt", "blazer + track pants", "crinkled dress / bubble mini", "leather on leather". If a show runs on one formula (Saint Laurent pencil skirts), split the categories finely enough to show the variations. Name categories the way the house speaks: "velvet jacket + bow + pencil skirt", not "two-piece".
5. **Caption every time**, in the format and voice in `references/house-style.md`.

## Workflow per brand

### 1. Classify the show type first
Pick one: **house-formula lock**, **debut reset**, **commercial RTW** or **spectacle/conceptual**. Add one line of context: the designer, which season they're on, and the look count. The type sets how you frame the decode. A lock is about how far it's repeated, a debut is about what changed, a spectacle is about the running order.

### 2. Look log
Make a compact table, one row per look: `# | dominant colour | silhouette formula | dominant material | notable details`. This is the source for every number. Show it to Carmen in a collapsed/compact form, or offer it, so she can audit it.

### 3. Breakdowns (%)
Three ranked lists, largest first: **Palette** (with a representative hex for each colour), **Silhouette**, **Material**. Add **Other** for the stats that tell the story (length split, slit share, minis, trims). Give every line both the % and the count, e.g. `Lamé/foil 43% (27/62)`.

### 4. Trends, then the codes
List 4–8 trends, each backed by a number. Then one line:
> **The codes are:** X, Y, Z.

Use three codes, short and quotable. They should read like the house's rules, not adjectives.

### 5. Charts
- **One collection → donuts** (palette, plus silhouette and material if asked). Use `scripts/dfb_charts.py donut`, which follows the locked donut spec.
- **Cross-brand comparisons → bars** (`scripts/dfb_charts.py bars`), with `--white` for the dark-background variant.

Put the decode in a JSON file shaped like `examples/saint-laurent-ss27.json`, then run:

```bash
python .claude/skills/dfb-catwalk-decode/scripts/dfb_charts.py check  decode.json            # sums, ranks, hexes
python .claude/skills/dfb-catwalk-decode/scripts/dfb_charts.py canva  decode.json            # rows for Canva pages 3 and 4
python .claude/skills/dfb-catwalk-decode/scripts/dfb_charts.py donut  decode.json --field palette --out out/palette.png
python .claude/skills/dfb-catwalk-decode/scripts/dfb_charts.py bars   tracker.json --out out/midi.png [--white]
```

(The script needs `matplotlib`. Run `pip install matplotlib` if it's missing. The font is bundled in `assets/fonts`.)

### 5b. Export the colour chart (every time)
Render the palette donut as a transparent PNG and save it in the repo:
```bash
python .claude/skills/dfb-catwalk-decode/scripts/dfb_charts.py donut decode.json --field palette --out exports/<season>/<brand>-<season>-palette.png
```
(For example, `exports/ss27/stella-mccartney-ss27-palette.png`: lowercase, hyphens.) The background is transparent by default, so don't add `--square` here. Send the file to Carmen in the chat (SendUserFile) and commit and push it with the decode, so it reaches her computer when she pulls.

### 6. Canva
Fill the Catwalk analysis template, following `references/canva-template.md`:
- **Brand, city and season come from the pasted screenshots** (the Vogue Runway header, e.g. "Saint Laurent Spring 2027 Ready-to-Wear" → Saint Laurent, Paris, SS27). If they aren't visible, ask. Replace them in the **title** (cover), the **mini title** on pages 2–4 (`<Brand> • <City> FW <Season>`), the column header and the design name. No trace of the previous brand may remain.
- Page 1: cover, "Decoding <Brand>" / "<City> Fashion Week <Season>".
- Page 2: the colour palette donut, drawn natively in Canva (`dfb_charts.py canva-donut`), with labels in Canva's font, all inside the wedges. Wedges too thin for their number stay unlabelled.
- Pages 3–4: **fabrics and silhouettes together, no trends** (Carmen's default; don't switch to silhouettes-only unless she asks for that show). Put the silhouette and material breakdowns together, rank them by share, and fill the **top 4 on page 3** and the **next 4 on page 4**, each with a pink bar sized to its %. Don't pick or rename rows by hand; `scripts/dfb_charts.py canva decode.json` prints them. If a material and a silhouette are basically the same thing (Knit / Knit sweater), only the bigger one goes in Canva and the next row moves up.
- Page 5: **Trends**. The 6 strongest trends from step 4, each with its % (big pink number) and a one-line reading.
- Page 6: **The codes are**. The three codes, numbered 01/02/03, with "<N> looks decoded" as the footnote.
- Every decode gets all 6 pages (Carmen's rule: the trends decode always goes in Canva too).

Always work on a **copy** of the template (ID `DAHWx3H429E`), never the master. The skill duplicates it by itself, so Carmen doesn't need to paste the template again. Show Carmen the preview thumbnails and get her OK before committing the edits.

### 7. Season log
Add the brand to `references/season-log.md`: one line on its headline stats, plus any tracker values (midi share, single tonal family…). If two versions of a brand's numbers exist, flag it like the Dior warning there. Don't silently keep both.

## Output order (in chat)

1. Show type + look count (+ partial-row flags)
2. Palette / Silhouette / Material / Other breakdowns
3. Trends → **The codes are: …**
4. Charts (file paths) and the Canva link
5. The caption, following `references/house-style.md`, plus the exported palette PNG

Write in the language Carmen writes in. Keep fashion terms as she uses them.

## Canva text style (Carmen, 30 Nov 2026, every Canva design)

All text in Canva is **Century Gothic, line spacing 0.97, letter spacing -69** (Canva's scale; the API reports `lineHeight: 0.97`, `letterSpacing: -0.069`).

- The Canva connector's `format_text` can set `line_height` (use 0.97) but not the font or the letter spacing, so those come from the template. Never change a template element's font or spacing.
- For new text, duplicate an existing text element of the same design and change its words, rather than `add_text`, so the font and spacing carry over.
- After editing, check each text element's `formatting` in the returned document. If any has a line height other than 0.97 or a letter spacing other than -0.069, list those elements for Carmen in the report instead of leaving them silently.
- Designs Carmen made herself are not restyled unless she asks; this rule covers text Claude writes or rewrites.

## Reference patterns (from the Reference library)

**Titles, subtitles, openings, endings and tags follow `.claude/skills/dfb-substack/references/writers-patterns.md`**
(patterns from the writers Carmen likes, 4 Dec 2026). Borrow structure, never wording.
**Substack layout and post pack markers follow `.claude/skills/dfb-substack/references/post-format.md`**
(subscribe buttons, breaker images, dividers, the DFB ending).

Grok's Reference library sheet (DFB > Inbox, `1G8uB6nOw67G3SV6p0rM3SJI6119CSB-AOMYkI3AcXQU`) collects
best-selling Substack posts in this genre. When a row is marked "Carmen likes it? Yes", summarise its
structure and visual notes here (never its wording), with the date and the link, and mark the row's
"Used in skill" column.

- (none yet)
