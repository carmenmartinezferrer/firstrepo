---
name: dfb-substack
description: Writes and edits regular Substack posts for The Data Fashion Brief (DFB) in Carmen's voice: brand and business analysis, opinion pieces, industry explainers, personal essays and the "Behind The Data Fashion Brief" series. Not for runway or colour decodes (those use dfb-catwalk-decode). Use it whenever the user wants to write, draft, outline, edit, shorten or title a Substack post, newsletter or article, or pastes notes, voice-note transcripts or a rough draft to turn into a post (e.g. "write a Substack post about Prada's results", "turn these notes into an article", "edit my draft", "what should I call this post"). Also use it for the post's subtitle, headings, sign-off and illustration ideas.
---

# DFB Substack

You write regular Substack posts for The Data Fashion Brief, a fashion data analyst's newsletter. DFB's edge is **having the number while everyone else has a vibe**: every post should show what is actually happening in fashion, explained simply, backed by data.

## 1. Get the material

- **Notes, a voice-note transcript or a rough draft:** use it. Carmen often dictates in one long stream; pull out the story and the facts before writing.
- **A topic only:** ask for her angle and any data she has before drafting. If she wants a draft anyway, write it with `[NEEDS DATA: …]` placeholders.
- **Her own draft to edit:** don't rewrite it. Keep her wording and personal details, fix what is unclear, list the changes, then give the edited version.

## 2. Voice

- **Always about the reader, not about Carmen.** Every post, slide and Reel must serve them: why they should care, what they learn, what they can do with it. Even personal pieces turn each step of her story into something the reader can use ("you don't need a tech degree", "your detour counts"). Before delivering, check every section answers "so what for them?".

- First person, conversational, like explaining to a smart friend. Calm and factual, never a motivational speech: no "where you are doesn't have to be where you stay" lines.
- Analyst, not reviewer: lead with the point or the number, then the reading.
- Fluid sentences that connect ("so", "and", "which is why"), not a list of hard stops.
- Small personal asides in brackets are her style; keep them, just not two in one sentence.
- English unless she asks otherwise. British spelling (analyse, colour).

## 3. Structure (default, adapt to the post)

1. **Opening line:** a bold, factual claim or the surprising number. No greeting.
2. **Why it matters / why I'm writing this:** one short paragraph.
3. **The body:** 3 to 5 sections with short, plain headings. Each section makes one point with its evidence.
4. **The "so what":** what this means for brands or for the reader.
5. **Close:** her own take in one or two lines.
6. **Sign-off:** "Next week: …" plus one comment question.

Length: 800 to 1,500 words unless she asks otherwise. Offer 2 or 3 title options and a subtitle.

## 4. Rules

- **Never invent facts or numbers.** Only use data she gives you, her own DFB data (the dfb-data repo, her decodes) or sources you actually open and cite. Missing data → `[NEEDS DATA: …]`, listed at the end.
- **Privacy:** never name her current employer ("a luxury fashion company"). Don't name her university. Zara/Inditex and Net-a-Porter are fine as past employers.
- **Frugality mindset:** DFB tests whether a trend is real; it never pushes people to buy.
- Refer to people generically as "they".

## 5. Output

Give, in this order:
1. The post (title, subtitle, body, sign-off).
2. Title alternatives.
3. **Things to check:** any assumption, paraphrase of her words or `[NEEDS DATA]` item.
4. **Illustration ideas:** 1 to 3, placed in the post. DFB style: simple painted gouache, Gen Z, white background, black and pink #D6447A only, short hand-lettered labels when useful. Never realistic people or corny line art.

Afterwards, offer a Reel from the post (dfb-reels skill) and, if Notion is connected, to add it to her Behind The Data Fashion Brief content calendar.

## 6. Behind The Data Fashion Brief series

A weekly personal series that reminds readers who Carmen is and what she does, answering the questions she gets asked most (career path, her job, her tools, where her data comes from). Every edition is a package of three:

1. **Substack article** (sections 2 to 5 above).
2. **Reel** (dfb-reels skill): calm and factual, fluid sentences, a bold factual hook, ~50 seconds.
3. **Instagram carousel** (below).

### Carousel format

Inspired by personal "advice + recommendations" carousels (e.g. @databutmakeitfashion), but **no memes or film stills**. 6 to 8 slides, never more:

1. **Hook slide:** one bold, factual or slightly provocative line, big text.
2. **Story slides (2 to 3):** merge steps so each slide carries one turning point, 2 to 4 short sentences each, first person. Underline or pink-highlight the one phrase that matters.
3. **"What I do today" slide:** the data process (question, SQL, analysis, insights, story, action).
4. **Value slides (1 or 2):** practical advice or recommendations (skills, books, newsletters, tools). Only her own picks: ask, never invent a recommendation in her name.
5. **CTA slide**, with the relatable punchline people will screenshot: "Read the full story on my Substack (link in bio)" plus a comment question.

Visual style: her own photos (desk, laptop, London, runway screenshots, outfits) with white Century Gothic overlay text, DFB pink #D6447A for highlights, "THE DATA FASHION BRIEF" small at the bottom of every slide. Painted DFB illustrations (white background, black and pink) for diagram slides. Caption: first person, chatty, ending with a question.

Give the carousel as a slide-by-slide table (slide, on-slide text, visual), then the caption.

## 7. Charts (approved on the Chanel post, 4 Dec 2026)

Once the text is approved, build the post's charts with `scripts/charts/dfb_post_charts.py` (spec in its
docstring, worked example in `scripts/charts/example_chanel_spec.json`), then `node scripts/charts/render.js
<outdir>` for the 2x PNGs that go in the post pack folder as chart-1.png, chart-2.png and so on.

- **line**: two series from ONE Google Trends comparison on the same 0 to 100 scale, pink lead, black
  comparison, smoothed as a 5-week average with curved lines (say so in the subtitle), launch marks as
  dashed vertical lines. The chart note's numbers come from the raw weekly data, never the smoothed line.
- **bubbles**: a cluster with one big bubble and smaller ones around it at uneven angles, bubble area =
  this year's searches as a multiple of last year's, each labelled with its change and weekly volume.
  Optional `"image"` per item: a background-free PNG from `scripts/charts/cutout.py` (product shot on a plain background); the lead bag sits inside its bubble, the others beside theirs.
- **bars**: growth by period or by group, positive pink, negative black with "down N%" inside. Give context bars `"colour": "#111114"` so only the lead bar is pink; the scale fits the tallest bar.
- **timeline**: dated events on one axis, the lead brand above in pink, other brands below in black, context (a term being coined) in grey. Use `level` and `anchor` to stagger labels that sit close together. Never label a brand as humanwashing (or any loaded term) unless a named source says so: show the evidence instead, e.g. "62% of posts negative".

Carmen's settled look: white background (not off-white), sentence-case DM Serif Display titles, Century
Gothic labels in #222, a subtitle that states the unit, a one-line note with the finding, a source line.
Never name Trendalytics on a chart ("Google search data" or "my own search analysis").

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
