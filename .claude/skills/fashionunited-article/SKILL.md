---
name: fashionunited-article
description: >
  Write or adapt a trend analysis article for FashionUnited, the
  independent B2B fashion trade publication Carmen contributes to, built
  on The Data Fashion Brief's runway and search data but written in
  FashionUnited's neutral, news-led house voice rather than DFB's
  first-person Substack register. Use this whenever Carmen mentions
  FashionUnited, "the trade piece", "the article for the editor", a
  pitch or version two for FashionUnited, or asks to turn a DFB trend
  report, colour index or Runway Decode finding into a piece for a news
  or trade outlet, even if she doesn't name the publication. Also trigger
  when she pastes editor feedback on a FashionUnited draft and wants a
  revision. If she wants the Substack version itself, that's
  `runway-decode-trends`, `runway-decode-colour` or `dfb-personal-essay`
  instead.
---

# FashionUnited Article

Turns DFB's data work into a piece FashionUnited can publish as
independent trade journalism. Read the repo root `CLAUDE.md` first: every
non-negotiable there (no fabricated statistics, no em or en dashes, no
decimal percentages, no short punchy fragments, no AI-coded mirrored
constructions, UK punctuation, no unverified claims, text before any
visuals) still applies here without exception. What changes is the
**voice and the structure**, which are FashionUnited's, not DFB's.

Reference implementation: Carmen's published quiet luxury to colour
piece, saved at `reference-articles/fashionunited-quiet-luxury-colour-published.md`.
The newest published reference is the cummerbund piece (November
2026, standing rule 12), which supersedes the quiet luxury piece on
layout. The editor adds the dateline, image credits, "The text continues
below the photo", tags and metadescription herself (rule 21), so drafts
leave them out.
Read it before drafting. It's the ground truth for register, section
shape, how DFB is referred to, the methodology note and the credit
lines. The data underneath usually comes from a finished DFB piece built
with `runway-decode-trends` or `runway-decode-colour`, reuse its figures
exactly, and grep that piece for every number you carry over so a
correction made there isn't missed here (CLAUDE.md's source-data
consistency rule).

## The editor's standing feedback

These came from FashionUnited's editor on the menswear SS27 bag trend
draft (version one) and are the house rules for every piece, not one-off
notes:

1. **One main focus, held throughout.** The draft moved between several
   topics and the angle got lost. Pick the single story (e.g. the
   menswear bag trend) and keep every section serving it. If the piece
   is genuinely broader (an SS27 menswear trend analysis), make that
   breadth explicit in the title, the introduction and the structure
   itself, rather than letting a narrow title sit on a wide piece.
2. **Lead with the news.** FashionUnited is a news platform, so the
   newest, most newsworthy development goes first, then a deeper
   analysis of that news, then related trends and broader context. Not
   the DFB habit of building up to the finding.
3. **No first person, no self-promotion.** No "I", no "my tool", no
   "my analysis". DFB is cited in the third person as a source, the
   same way any other source would be ("according to The Data Fashion
   Brief's analysis", "based on The Data Fashion Brief's analysis of
   Copenhagen Fashion Week SS27"). Methodology is described neutrally
   ("The Data Fashion Brief built an AI-assisted tool that..."), not
   sold.
4. **Neutral, independent language.** The editor likes Carmen's energy,
   keep the momentum and the confident argument, but strip anything that
   reads as promotional or marketing-led: no exclamation points, no
   shopping confessions, no "obsessed", no hype adjectives, no calls to
   subscribe or follow, no rhetorical question to the reader as a
   sign-off. This is the one place CLAUDE.md's loose, funny voice note
   does **not** apply.
5. **Image rights.** FashionUnited can only publish:
   - images supplied by official PR teams or the fashion houses
     themselves, with the photo credit they specify,
   - AFP images (licensed),
   - Launchmetrics runway images (subscribed), credited as
     `©Launchmetrics/spotlight`,
   - DFB's own charts, credited `The Data Fashion Brief`.

   Never suggest Instagram screenshots, Pinterest images, street style
   found online, Getty, Vogue Runway or any other unlicensed source.
   Claude doesn't source images, it lists the slots and what each should
   show, Carmen pulls them from Launchmetrics, AFP or the brand's press
   office.

6. **No publication names in the body.** FashionUnited does not name
   other outlets in its copy. Press coverage can be used for substance
   and listed in the sources, but the body says "press coverage of the
   shows", "reviews of the collection", "buyers surveyed after the
   shows", never "WWD reported" or "according to Who What Wear". The
   only outlet named in the text is The Data Fashion Brief, as the
   source of the data. (Carmen, maximalism piece, October 2026.)
   Research and data providers are different: the editor asked for the
   name of the research in the text ("add the name of this research
   here"), so reports, surveys, forecasters and fairs are named in the
   body (The State of Fashion by BoF and McKinsey, Lectra, Heuritech,
   Trendalytics, Première Vision, a WWD buyers' survey), as are
   Google Trends and Pinterest as data sources. The rule covers other
   outlets' articles and reviews, not the sources of numbers.

7. **Look one season ahead.** The editor wants a forward-looking
   perspective, not only a read of the season just shown: how the
   trend carries into the next season (FW27 after SS27), whether it
   can continue, and what the buying and trade fair calendar will
   test. Build it from sources that work a season ahead (Première
   Vision and the fabric fairs, the data forecasters, DFB's own search
   data) and hedge it as forecast rather than runway fact.
   (Maximalism piece, October 2026.)

8. **Don't re-cover a topic from a recent FashionUnited piece.** If
   something was the subject of last month's article (quiet luxury in
   the Bold Color piece), keep it to one concise paragraph, out of the
   title and the introduction, so it doesn't overshadow the main focus.
   Check the previous piece before drafting. (Maximalism piece,
   October 2026.)

9. **A broader view is welcome.** The editor likes a short look at the
   trend outside fashion (home, interiors) or as a reflection of the
   economic moment, sourced the same way, as an optional extra, never
   in place of the main focus. (Maximalism piece, October 2026.)

10. **Short is sufficient.** The editor's length model is a piece of
    about 500 to 800 words (she pointed to a Future Snoops colour
    forecast, "After Dusk: why Spring/Summer 2028 is going dark").
    One focus, no repetition, every section earning its place; cut
    adjacent topics (a colour section, a quiet luxury section) rather
    than compressing them. The maximalism piece went from about 2,000
    words to about 1,200 at her request. (Editor, 30 October 2026.)

11. **Every draft ends with a sources list,** and the editor checks it:
    she asked "is this source list still accurate/complete?" when the
    doc carried five links for a piece with twenty sources. Paste the
    complete list into the doc with every version. Carmen's own standing rule:
   whenever a version of the article is handed over, close it with a
   bullet-point list of every source used anywhere in the piece, each
   with its link, grouped by what it backs up (runway data, search data,
   company results, press). DFB's own unpublished data and Carmen's
   uploaded files are listed too, named plainly, with "no public link"
   where there isn't one. Never drop the list because a source was
   already cited in an earlier turn.

12. **The layout Carmen hands over (updated 3 Dec 2026).** Title
    options with standfirsts, then the body, then "Other references"
    (rule 13). The methodology note sits straight after the first DFB
    data paragraph, small and italic. Chart slots stay in, with
    "Credits: The Data Fashion Brief", since the charts are DFB's own.
    Image slots only where Carmen asks for one, written her way, which
    can be a question to the editor ("Image: Givenchy SS27, sculptural
    wedge?"). Everything else in the published page is the editor's job,
    see rule 21. Every FashionUnited piece lives as its own tab in
    Carmen's articles doc ("Carmen MF - Scripts",
    `1CgDEP7ZYGTWHjZTz30Pr5IJCONYpnPx5T5xc7NP4MrI`); read the newest tab
    before drafting the next piece.

13. **"Other references" is links only, kept short** (Carmen, ballet
    flat piece, 3 Dec 2026, replacing the written-out format). One bare
    link per line, each starting with "- ", including FashionUnited's
    own articles linked in the body. Sources without a public link
    (Trendalytics, Google Trends pulls, DFB tagging) stay in the
    methodology note, not in this list. The editor earlier asked for a
    short list ("ideally we make this list as short as possible"); if
    she asks again for titles and authors, go back to "title, outlet, by
    author, date, link" with commas, never a dash. Keep the full
    written-out list in the repo draft and in the source list for Carmen.

14. **Link FashionUnited's own articles in the body.** The editor wants
    hyperlinks to FashionUnited's own coverage in the text ("good to have
    the hyperlinks and our own content"), e.g. the barrel jean piece
    linked where the relaxed-fit argument comes up. A DFB piece linked in
    the body is then removed from the "Previously from The Data Fashion
    Brief" promo list, the editor maintains that list herself.

15. **No red carpet or celebrity images.** FashionUnited has no rights to
    them. A celebrity or red carpet mention can stay in the text when it
    is verified and a good cue (the editor kept Juliette Binoche and
    Sarah Paulson in the cummerbund piece), but never as an image slot.

16. **One currency, written out.** FashionUnited writes "dollars" or
    "euros" in words, never symbols, and keeps one currency throughout a
    piece, adding an approximate conversion in brackets where a source
    reports in another.

17. **The B2B close is the trade-down customer.** The cummerbund and
    denim pieces both closed on why the item suits a shopper trading
    down (Bain's luxury study, McKinsey's State of the Consumer, results
    from Burberry, Coach and Tapestry). Reuse that frame when it fits the
    item, with fresh, dated results, never the old figures recycled.

18. **Trendalytics is DFB's tool, not a source in the body** (Carmen,
    ballet flat piece, 3 Dec 2026). In the text, write "The Data Fashion
    Brief's analysis of weekly search volumes" (or "of the Autumn/Winter
    2027 forecasts"), never "Trendalytics shows". Name Trendalytics only
    in the methodology note, as the platform DFB used. This supersedes any earlier habit of naming it in the body.
19. **A raw search volume needs a comparison.** "154,000 weekly searches"
    means nothing alone. Express it against another item (growth vs the
    ballet flat's growth, "nearly five times as often as wedge heels"),
    or use the trajectory label (accelerating vs slowing). Take volume
    ratios from one source only: Google Trends and Trendalytics volumes
    disagree on ranking, so never mix the two in one comparison.
20. **No season-analysis label in titles or standfirsts.** "SS27 analysis"
    reads old to Carmen by the time the piece runs. The season can stay
    in the body and captions, just not in the title or standfirst.

21. **Leave the editor's parts to the editor** (Carmen, 3 Dec 2026). The
    editor (Esmee) adds the `DATA ANALYSIS - ` dateline, the homepage
    image and every photo, the Launchmetrics/AFP credit lines, "The text
    continues below the photo", tags and metadescription. Claude never
    writes any of these into the draft or the tab: Carmen doesn't know
    which pictures the editor will choose. Notes or questions Carmen
    writes for the editor in the tab ("sculptural wedge?") are meant for
    the editor to read, so leave them exactly as written.

## How it differs from the DFB version

| | DFB Substack | FashionUnited |
|---|---|---|
| Voice | first person, casual, funny | third person, neutral, analytical |
| Opening | hook, scene, personal angle | the news, stated plainly |
| Order | build-up to the finding | news, then analysis, then context |
| DFB's role | "my tool", "I tagged" | a cited source, third person |
| Methodology | primer up top, full detail at bottom | one italic note after the first chart |
| Close | question to the reader, sign-off | forward look for the industry |
| Images | anything Carmen chooses | PR, AFP, Launchmetrics, DFB charts only |
| Shopping | Exhibit A, affiliate links | none |
| Percentages | "20%" | "20 percent" |

## Structure

Follow the published reference's shape:

1. **News-led introduction** (one or two paragraphs, no heading): what
   is happening now and why it matters, with the single angle named in
   the first paragraph. Context for the reader who doesn't follow the
   trend comes in the same paragraph, briefly, as in the reference's
   quiet luxury opener, not as a separate preamble.
2. **The evidence** (sentence-case subheading, e.g. "The colour has
   evidence"): the DFB runway finding, attributed to The Data Fashion
   Brief, with named houses and their real shares. Chart slot, then the
   italic methodology note, then a runway image slot.
3. **Deeper analysis**: why this season, who else is doing it (named
   collections, dates, places, all verifiable), search data on the same
   scale where it exists, with the head-to-head finding stated
   concretely. In The Press style corroboration lives here as plain
   prose with no outlet names (standing rule 6), the links go in the
   sources list, not a DFB callout block.
4. **Related trends or broader context** (its own subheading, e.g. "A
   closer look at quiet luxury's actual customer"): earnings, consumer
   segments, historical precedent, only where it serves the main angle.
   Every company figure needs a named, checkable source (results
   release, earnings report).
5. **What this means for brands and retailers**: the closing section,
   forward-looking and practical for a B2B reader, ending on the next
   real test (the next fashion week, the next earnings season) and a
   measured read of where things stand. Hedge honestly ("a signal, not a
   verdict") when the data is one season deep.

Subheadings are sentence case, descriptive and reader-facing, never
DFB-style series labels ("Stop Calling Everything a Trend") and never
the Trend Autopsy section names.

## Title and standfirst

Propose two or three title options. News-led and specific, naming the
trend and the season or event ("Colour returns as quiet luxury fades,
Copenhagen SS27 data shows"), neutral rather than clickbait. If the
piece is broad, the title says so. Offer a one-sentence standfirst under
each title option.

## Methodology note

One italic paragraph straight after the first DFB chart, starting
`*Methodology:`, in the third person, covering: what the tool does
(AI-assisted, scans every look, tags by garment type, fit, fabric,
colour), the two ways each trend is measured (within a house, across the
season), and the full list of houses. Pull the house list and count from
the actual season's data, never from a previous piece. If search data is
used, add one sentence naming Google Trends and the period.

## Image and chart slots

Chart slots only, in this format:

```
[Chart: <what it shows>]
Credits: The Data Fashion Brief
```

**Chart look: always the standard DFB bar chart** (Carmen, 3 Dec 2026),
the one in `runway-decode-trends` ("Chart style": white background,
vertical bars, dark grey with one pink bar, bold lowercase Playfair title,
Century Gothic/Questrial labels, source line at the bottom). Reuse its
`bar_chart()`; never invent a new look (no pink stripe on top, no
off-white panel, no horizontal bars). The ballet flat build is in
`drafts/ballet-flat-charts/build_charts.py`.

No photo slots, captions or photo credits: the editor picks and credits
the images (rule 21). If Carmen adds an image line or a question for the
editor herself, keep it as she wrote it. Licensed images only still
applies to anything Carmen supplies (PR, AFP, Launchmetrics).
Chart titles and subtitles still carry no house counts, per
CLAUDE.md.

## Numbers

- Write "percent" in full, as FashionUnited does, not "%".
- CLAUDE.md's no-decimals rule stands: round to whole numbers. Company
  results are the one judgement call, the published reference kept
  Brunello Cucinelli's "9.5 percent reported, 13.3 percent at constant
  currency" exactly as the company reported them. Default to rounding
  ("up about 10 percent reported, 13 percent at constant currency") and
  ask Carmen per piece if she wants the reported decimals kept.
- Every figure that isn't DFB's own needs a source Carmen can link for
  the editor. If one can't be verified by search, flag it in the
  delivery notes rather than writing it in.

## Workflow

1. Get the source: the finished DFB piece and its data, plus any editor
   feedback or brief for this specific article.
   When the piece needs outside research (press, forecasts, demand
   data, Trendalytics), it comes from Grok's **DFB Article Scout**
   (set-up and standing instructions in
   `prompts/grok-fashionunited-research.md`). See "Working from Grok's
   research" below.
2. Confirm the single angle with Carmen before drafting if the source
   supports more than one, the editor's first note is exactly this.
3. Draft **text only**, in the structure above, with bracketed image
   and chart slots. No HTML, no chart builds.
4. Deliver alongside the draft: the title options, a list of every
   non-DFB claim with its source link (or flagged as unverified), and
   the image slots with the licensed source each should come from.
5. Expect rounds of edits from Carmen and then from the editor. When
   editor feedback arrives, apply it as written and add any new
   standing rule to the "editor's standing feedback" list in this file
   so it carries into the next piece.
6. Before handing over, run a final check on the draft: no "I", "my",
   "we", no exclamation points, no em or en dashes, no "%", no decimals
   unless Carmen approved them, no publication names in the body, every image credited with a licensed
   source, title matches the actual scope of the piece.

## Working from Grok's research

0. **Ask Grok, automatically.** Carmen doesn't relay messages to Grok.
   Claude creates a Google Doc in DFB > Inbox
   (`1yn5hJQy6o8zgYiRneoTp3OmvFiMHhNs0`) titled
   `Request for Grok, FashionUnited, <short topic>, <D Month YYYY>`
   with: topic, short topic for the file name, items, seasons, what to
   record from Trendalytics (search volume, year-on-year change,
   lifecycle label, date looked), the Google Trends comparison wanted
   (terms on one chart, worldwide, past 5 years, January to November
   averages), what DFB already covers, and the exact name to save as.
   Grok's DFB Article Scout routine picks it up within a couple of
   hours. Then schedule a check in this session (`send_later`, about
   3 hours) that reads Drive for the research doc; if it isn't there,
   schedule another check, and after 24 hours tell Carmen the routine
   may not be running. First request: 2 Dec 2026, after the ballet
   flat (`1dGDFP3Q91zLYNW3tfMuKh8VcNnz-cm4fyZpg9oooJhQ`).
   Once a draft exists, add to the request doc (Claude owns it, so it
   can append) a numbered list of the draft's claims Claude couldn't
   open itself, for Grok to mark Confirmed or Not confirmed with a
   screenshot, and the chart data wanted as CSVs in DFB > Inbox
   (Google Trends weekly, all terms in one comparison so they share a
   scale; Trendalytics as one table: item, search volume, year-on-year
   change, lifecycle label, date, screenshot name). Charts are built
   from those CSVs only after Carmen approves the text.
1. Find the doc: Drive search for titles containing
   `Grok research, FashionUnited` in DFB > Inbox, newest first, and
   confirm the topic matches. Also look in DFB > Inbox for Carmen's own
   Google Trends CSVs and Trendalytics exports for the same topic.
2. Read "Not found" and "Trendalytics" first, so the gaps are known
   before drafting.
3. Treat every number as a lead. Open the link and confirm the figure,
   what it measures, the period and the region before it goes in. If
   the page won't open, it doesn't go in the body: list it in the
   delivery notes as unverified. Blog and affiliate numbers stay out
   even when Grok saved them.
4. DFB's own runway numbers come from `dfb-data` (Paris SS27 tags
   footwear, accessories and garments per look), never from Grok.
   Say plainly where the taxonomy can't answer (e.g. heel height,
   straps), per CLAUDE.md's vagueness rule.
5. Pick the angle from the evidence, not from Grok's summary. If the
   research supports more than one angle, ask Carmen before drafting
   (standing rule 1).
6. Claude writes the piece, the title options and standfirsts. Grok never
   does. Tags and metadescription are the editor's (rule 21).
7. Use the FashionUnited links Grok found for in-body hyperlinks
   (standing rule 14), and build "Other references" from the verified
   sources only (standing rule 13).
8. Grok's files are read-only for Claude's Drive connector. Never edit
   Grok's doc; keep notes in the draft in `drafts/`.

## What Claude doesn't do here

- Doesn't rewrite Carmen's argument, it reshapes order and register to
  fit the publication and flags what it changed.
- Doesn't source, download or embed images.
- Doesn't add shopping or affiliate links.
- Doesn't invent quotes, brand statements or press coverage to fill a
  section.

## Reference patterns (from the Reference library)

Grok's Reference library sheet (DFB > Inbox, `1G8uB6nOw67G3SV6p0rM3SJI6119CSB-AOMYkI3AcXQU`) collects
best-selling Substack posts in this genre. When a row is marked "Carmen likes it? Yes", summarise its
structure and visual notes here (never its wording), with the date and the link, and mark the row's
"Used in skill" column.

- (none yet)
