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
- **A breaker before every section**: a thin decorative graphic of her own.
- **Grey boxes** (a Substack block) for housekeeping and legends, with coloured bold lead phrases.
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
| `[BREAKER]` | Inserts a DFB breaker image before the section heading, alternating `dfb-breaker-1.png` and `dfb-breaker-2.png` (1, 2, 1, 2…) |
| `[BOX] … [/BOX]` | Puts everything between the two markers in a grey box block in the Substack editor, keeping bold and colours |
| `[DIVIDER]` | Inserts a horizontal divider |
| `[IMAGE n: description]` / `[CHART n]` | As before: sourced picture with its credit as caption, or the chart file |

Layout of every DFB post:
1. Bold opening line, then Carmen's greeting or scene (hers, never invented).
2. **"This one is for you if:"**, 4 to 6 bullets with bold key phrases.
3. Optional housekeeping in a `[BOX]`: what's in it, where the data comes from, a legend if numbers are
   colour-coded (e.g. pink = DFB's own data).
4. `[SUBSCRIBE BUTTON: …]`
5. For each section (each shift, trend, brand, chapter): `[BREAKER]`, an H2 with a playful named
   heading (no AI-coded labels), then the same mini-template every time (bold lead line with the number,
   2 to 4 sentences, chart or image, the takeaway), and `[DIVIDER]` between items.
6. Optional quick-list at the end of a section: "Also on my radar", short bold one-liners.
7. **The DFB ending** (see below), then `[SUBSCRIBE BUTTON: …]` and the sources list.

## The breakers (chosen by Carmen, 4 Dec 2026)

Two original DFB breakers, used alternately before each section (first section 1, second 2, and so on):
- `assets/dfb-breaker-1.png`: a straight pink line with dots, one bigger like a highlighted data point.
- `assets/dfb-breaker-2.png`: small black bars with one pink bar, sitting on a pink line with end dots.

Both are 1456 x 164 transparent PNGs in DFB pink #D6447A, also in Drive at DFB > Inbox (ids
1Ee28l9lDoti9JkIfRN3MMGPJ82LSzEQQ and 1mbM05FkFQFFxq0u_ZtuUKes2dPMNqZOY). `scripts/make_divider.py --style
dots` and `--style dots_bars` rebuild them. Never use another writer's breaker design.

## The DFB ending

Carmen wants **every post** to end with the same closing block as her own post
https://substack.com/home/post/p-227064404 (5 shifts #30/11): the "thanks for being part of The Data
Fashion Brief" part (confirmed by Carmen, 6 Dec 2026). That post is paywalled to Claude's reader, so the
exact text isn't stored here yet: **[TO ADD: paste the closing block here]**.

Until it's pasted here:
- In the post pack, end the body with the marker `[DFB ENDING: copy the closing block from
  https://substack.com/home/post/p-227064404 word for word]`, after the comment question and before the
  sources list.
- DFB Publisher (Grok, logged in to Substack) copies that block exactly, with its formatting and
  buttons, into every draft it builds. Claude never rewrites or invents that ending.
