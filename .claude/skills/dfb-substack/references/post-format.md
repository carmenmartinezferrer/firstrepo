# DFB post format (from it's critical., 4 Dec 2026)

Carmen loves how it's critical. (Emilee Russell) lays out her posts, reference:
https://itscritical.substack.com/p/ultimate-gift-guide-for-people-with (read 4 Dec 2026). Borrow the
**layout**, never the wording. Every Substack post pack Claude writes uses the markers below, so DFB
Publisher (Grok) can build the same layout in the Substack editor.

## What it's critical. does

- **Opening note to the reader**: one bold line, then a warm, funny greeting.
- **"This is for you if:"**: a short bullet list (about 6 items) with the key phrase of each bullet in bold.
- **Housekeeping**: "What makes this special?" bullets, bold lead phrase then the explanation, plus a
  colour legend (what orange and blue prices mean).
- **A subscribe button right after the intro**, with a playful line, and another at the very end.
- **A breaker image before every section**: a collage card for that section, with alt text describing it.
- **Sections (H2) with funny, named headings** ("The Bauhaus Bitch"), one line of intro, then items.
- **The same mini-template for every item**: bold name and price, an image, 2 or 3 sentences, then a
  horizontal divider before the next item.
- **A quick-list closer per section** ("More, More, More", an H3 with short bold one-liners).
- **A named ending section** (H2 "Thank You For Coming to the … Extravaganza") with a bulleted "here's how
  you can thank me": forward it to a friend, tell me in the comments which one you are, read the earlier
  editions. Then a cheeky sign-off and the final subscribe button.

## The DFB version (markers for the post pack)

Use these markers in the post pack body, each on its own line:

| Marker | What DFB Publisher does in Substack |
|---|---|
| `[SUBSCRIBE BUTTON: line]` | Inserts a subscribe button with that line above it |
| `[BREAKER: section name]` | Inserts `breaker-<n>.png` from the post's folder before the heading |
| `[DIVIDER]` | Inserts a horizontal divider |
| `[IMAGE n: description]` / `[CHART n]` | As before: sourced picture with its credit as caption, or the chart file |

Layout of every DFB post:
1. Bold opening line, then Carmen's greeting or scene (hers, never invented).
2. **"This one is for you if:"**, 4 to 6 bullets with bold key phrases.
3. Optional housekeeping: what's in it, where the data comes from, a legend if numbers are colour-coded
   (e.g. pink = DFB's own data).
4. `[SUBSCRIBE BUTTON: …]`
5. For each section (each shift, trend, brand, chapter): `[BREAKER: …]`, an H2 with a playful named
   heading (no AI-coded labels), then the same mini-template every time (bold lead line with the number,
   2 to 4 sentences, chart or image, the takeaway), and `[DIVIDER]` between items.
6. Optional quick-list at the end of a section: "Also on my radar", short bold one-liners.
7. **The DFB ending** (see below), then `[SUBSCRIBE BUTTON: …]` and the sources list.

## Breaker cards (draft design, 4 Dec 2026, awaiting Carmen's pick)

Claude makes them when it saves the post pack:
`node .claude/skills/dfb-substack/scripts/make_breakers.js sections.json <post folder> --style dark|light`
writes `breaker-1.png`, `breaker-2.png` … (1456 x 560). Each card has a pink top bar, a small pink uppercase
label ("Part 1", "Shift 3"), the heading in DM Serif Display with the emphasis line in pink italic, and "The
Data Fashion Brief" at the foot, on black or off-white. A licensed picture or a chart can go on the right
(`"image"`, and `"fit": "contain"` for charts). Charts always use the light style. Upload the PNGs to the
post's Drive folder next to the post pack for DFB Publisher.

## The DFB ending

Carmen wants every post to end like her own post at
https://substack.com/@thedatafashionbrief/p-227064404 (5 shifts #30/11). That post is paywalled to
Claude's reader, so the ending text is still to be pasted in here: **[TO ADD: Carmen's ending]**. Until
then, use the it's critical. shape in DFB words: a named closing H2, a bulleted "here's how you can help
me" (forward it, tell me in the comments one specific thing, read the related post), a one-line sign-off
in Carmen's voice, the subscribe button.
