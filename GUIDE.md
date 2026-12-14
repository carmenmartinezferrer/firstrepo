# DFB skills guide: which repo, what to say

Last updated: 1 December 2026 (Reel Brain added). Every branch is merged into `main` by a scheduled task each Sunday evening.

---

## 0. The two rules

1. **Always start a session on the `main` branch.** Both repos. Every skill now lives there.
2. **At the end of a session, say "merge this into main".** Claude Code saves each session's work on its own `claude/<two-words>` branch. Until it's merged, the next session won't see it. If you forget, nothing is lost: the work sits on that branch and the next session can merge it.

Which repo:

| Repo | Use it for |
|---|---|
| **`firstrepo`** | Everything you publish or send: Instagram decodes, Reels, Substack, FashionUnited, weekly shifts, media kit, calendar, invoices, Trendalytics forecast pieces. 13 skills. |
| **`dfb-data`** | Tagging shows into the research dataset, dataset questions, and the two Canva carousel skills. 3 skills. |

`dfb-trend-tagger` is the tagger web page and `thedatafashionbrief` is old. Neither has skills.

---

## 1. Cheat sheet: "I want to…"

| I want to… | Repo | Skill | Say something like |
|---|---|---|---|
| Decode a runway show for Instagram | firstrepo | `dfb-catwalk-decode` | "Decode Balmain SS27" + screenshots |
| Turn a Substack post into Reels | firstrepo | `dfb-reels` | "Make Reels from this post" + link or text |
| See what the best educational Reels are doing, update the Reel Brain | Grok Bot (DFB Reels Scout) then firstrepo `dfb-reels` | `dfb-reels` | "Update the brain from this week's Reels research" |
| Write or edit a Substack post, or a Behind DFB edition | firstrepo | `dfb-substack` | "Write a Substack post about…" + notes |
| The Sunday "5 shifts" pack | firstrepo | `dfb-weekly-shifts` | "Weekly shifts for this week" |
| A Runway Colour Combos carousel (cut-outs, hex swatches) | firstrepo | `runway-colour-combos` | "Colour combinations for these looks" + screenshots |
| A Runway Decode Trend Report for Substack | firstrepo | `runway-decode-trends` | "Trend report for Paris SS27, text first" + workbook |
| A Runway Decode Colour Index for Substack | firstrepo | `runway-decode-colour` | "The colour piece for Paris SS27" + colour data |
| A trends and/or colour piece from a Trendalytics forecast report | firstrepo | `trendalytics-forecast-decode` | "Here's the FW27 forecast, article in my voice, text first" + the PDF |
| A FashionUnited article or a revision | firstrepo | `fashionunited-article` | "FashionUnited version of the maximalism piece" |
| A personal essay, no charts | firstrepo | `dfb-personal-essay` | "Something more personal about…" |
| Refresh the media kit (1st and 15th) | firstrepo | `dfb-media-kit` | "Refresh the media kit" |
| See which posts bring followers, content strategy | firstrepo (own "DFB Analyst" chat) | `dfb-analyst` | "Run the DFB Analyst for the last 90 days" |
| Write the week's Substack Notes (4 a day, for approval) | firstrepo | `dfb-notes` | "Notes for next week" / "Career Notes about my tools" |
| Put a deadline or meeting in Notion / Google Calendar | firstrepo | `calendar-assistant` | "FashionUnited wants the piece by Friday" |
| Make an invoice, or see what I've invoiced | firstrepo | `dfb-invoice` | "Invoice FashionUnited 600 euros for the maximalism piece" |
| Tag a show into the dataset | dfb-data | `dfb-dataset` | "Dior SS27" + screenshots, one house per message |
| Ask the dataset a question | dfb-data | `dfb-dataset` | "What share of Paris SS27 looks were black?" |
| A data carousel in Canva (Trends CSV, results) | dfb-data | `dfb-carousel` | "Carousel on the ballet flat" + CSV |
| A personal / Behind DFB carousel in Canva | dfb-data | `dfb-personal-carousel` | "Personal carousel: how I got into fashion data" + photos |

You don't need to name the skill. It loads when your message matches. Naming it ("use dfb-reels") also works.

---

## 2. Skill by skill: what it needs, what to say

### 2.1 `dfb-catwalk-decode` (Instagram decode)

- **Attach:** every Vogue Runway screenshot of the show, in runway order, header visible (brand, city and season are read from it). Don't crop off rows.
- **Connectors:** Canva.
- **Prompts:**
  - "Decode Balmain SS27. Here are the screenshots."
  - "Here are the Dries screenshots, do the full decode and the Canva."
  - "Which silhouettes dominated at Chanel? Palette and materials too, with the caption."
  - "Midi tracker: add Valentino and give me the cross-brand bar chart."
- **You get:** show type + look count, palette / silhouette / material %, trends, "The codes are: …", the palette donut PNG in `exports/<season>/`, the Canva copy filled, the caption in your voice.
- **Open items in the season log:** Dior SS27 has two sets of numbers to reconcile. Balmain and Dries Van Noten are still pending screenshots.
- **Canva template:** the current master is `DAHZS6ez0MM` (the old `DAHWx3H429E` was deleted on 30 Oct). The skill works on a copy.

### 2.2 `dfb-reels` (Reels / TikTok scripts)

- **Attach:** the Substack URL, or paste the text (paywalled posts need the text), or your draft.
- **Connectors:** Google Drive (saves a Google Doc to DFB > Reels).
- **Prompts:**
  - "Make Reels from this post: https://thedatafashionbrief.substack.com/p/…"
  - "Turn this draft into a video script, 2 master formula + 1 comparison reveal."
  - "Guion para un reel de este artículo, en español."
  - "Review my Reel script, don't rewrite it, tell me what to cut."
- **You get:** 2 Master "Shift I'm Seeing" Reels + 1 Comparison Reveal as beat tables (act, time, voiceover, on-screen text, visual, attention peak), read-through, sentence breakdown, caption, data check with `[NEEDS DATA]` flags, filming notes.
- **Formats (from 18 Nov):** Master "Shift I'm Seeing" and Comparison Reveal as before, plus the **Story Reel** for news, campaigns, launches or backlashes, ideally two brands doing the same thing with opposite outcomes (verdict hook, news peg, paradox, "should have… and yet" twist, values question; 150 to 220 words for 45 to 75 seconds). Every Reel comes with one or two alternative hooks built from the storytelling devices (verdict hook, paradox, signposting, antithesis pairs). Accusations are attributed ("has been accused of"), never stated as fact.
- **Reference script:** the formula file keeps Carmen's best-performing talking-head Reel ("The jean you'll keep seeing next year", Nov 2026) as the model for the withheld-answer trend Reel. Say "like the jean Reel" to get that shape.
- **Reel Brain (from 1 Dec):** `dfb-reels` now reads what Grok's **DFB Reels Scout** saved to DFB > Inbox (the sheet `Reel swipe file` and the doc `Reels research, week of …`: the best educational Reels from @blomjemima, @mirandoesbrands, @databutmakeitfashion, Ben Gallagher (added 14 Dec, animated explainers) and anyone you approve later, with the hook, the structure and why it worked) and DFB's own results from the Analyst, then picks the pattern for each Reel and says why in a **Brain note**. It borrows structures, never wording, and every number still comes from your article. Its playbook, fit filter and ledger of your own Reels are in `.claude/skills/dfb-reels/references/reel-brain.md`.
  - "Update the brain from this week's Reels research" = Claude reads Grok's doc and sheet and adds the patterns that show up in two or more Reels to the playbook.
  - "The Reel about [topic] did well / did badly, here are the numbers" = Claude adds it to the ledger so the next set leans on what works for DFB.
  - "Brain check: here's my script" = a review against the fit filter, no rewrite.
  - If Scout's research is more than 14 days old, Claude says so and writes from the formula alone.
- **Batch option:** `python reels.py --latest 3 https://thedatafashionbrief.substack.com` on your computer (needs an Anthropic API key).

### 2.3 `dfb-substack` (regular Substack posts)

- **Attach:** notes, a voice-note transcript, a rough draft, or the data. Topic only = Claude asks for your angle first.
- **Prompts:**
  - "Write a Substack post about Prada's Q3 results. Here are my notes."
  - "Turn this voice note into an article."
  - "Edit my draft, keep my wording, just fix what's unclear."
  - "Behind The Data Fashion Brief this week: how I got into fashion data. Article, Reel and carousel."
  - "What should I call this post? Three options and a subtitle."
  - "Do the charts for this post" (after the text is approved: line, bubble or bar charts, white background, saved to the post pack folder; builder in `dfb-substack/scripts/charts`).
- **Every post ends** with your closing block from the 30/11 shifts post ("thanks for being part of The Data Fashion Brief…"): the post pack marks it `[DFB ENDING]` and DFB Publisher copies it word for word.
- **You get:** post (title, subtitle, body, sign-off), title alternatives, things to check, 1 to 3 illustration ideas. Behind DFB = article + Reel + 6 to 8 slide carousel.
- **Rules it enforces:** never names your current employer or university, no invented numbers, British spelling.

### 2.4 `dfb-weekly-shifts` (Sunday pack)

- **Attach:** nothing. It reads your Gmail newsletters, searches the eight outlets plus the wider press, and reads last week's doc so it doesn't repeat.
- **Connectors:** Gmail, Google Drive (DFB / Weekly Briefings), web search.
- **Prompts:**
  - "Weekly shifts for this week."
  - "This week in fashion data, the five shifts, save the doc."
  - "Run the weekly shifts but make shift 3 about the Hermès slowdown."
- **You get:** one Google Doc with SUBSTACK (fixed title "This Week in Fashion Data: 5 Shifts #DD/MM", subtitle under 160 characters, 5 shifts of 90 to 120 words each with a "Why:" and a "The shift:" line, a Tags line), CAROUSEL (7 slides: headline = the verdict, body = number + mechanism + consequence, every slide ends on the shift line in bold, a chart line with 2 or 3 numbers), REEL (about 45 seconds: the voice says the shift, the screen shows the number), BEHIND THE SCENES, plus a 3 to 4 line report in chat.
- **What counts as a shift (from 9 Nov):** a change in behaviour, not a reading of one event. Who changed, what they now do, and the number that proves it. Never "signals". Never a price inferred from a neighbouring measure, and a market index is never a company's number.

### 2.5 `runway-colour-combos` (Instagram colour carousel)

- **Attach:** Vogue Runway app screenshots of single looks, header visible. Optionally a Google Trends CSV for the closing slide.
- **Connectors:** Canva.
- **Prompts:**
  - "Colour combinations for these looks."
  - "Remove the background and give me the hex codes for these three."
  - "Purple carousel: 6 looks and the Trends CSV for 'purple dress'. Fill the Canva deck."
  - "Feedback on the deck before I post."
- **You get:** model cut-outs (transparent PNG), sampled hex per garment, Pantone-style swatch cards, the Canva carousel filled, a handover table and the standing notes (hex from photo not Pantone, image licences).

### 2.6 `runway-decode-trends` (Substack trend report)

- **Attach:** the tagging workbook from dfb-data (`build/SS27/SS27-paris.xlsx`) or a Catwalk Decode export, plus a Google Trends export for the search comparison. Runway photos if you want the Canva look collage filled.
- **Prompts:**
  - "Trend report for Paris SS27 from this workbook. Text only first."
  - "Stop Calling Everything a Trend: Milan edition. Here's the data."
  - "Add the search comparison chart: midi skirt vs slip dress, same scale."
  - "Put these six looks in the PFW collage."
- **Workflow it follows:** text first, you correct it, then charts and HTML. No visuals before you approve the text.

### 2.7 `runway-decode-colour` (Substack colour index)

- **Attach:** the colour data: the workbook's "Colour mix donut" tab, a colours CSV, or your manual per-brand colour %.
- **Prompts:**
  - "Give me the colour piece for Paris SS27."
  - "Rebuild the season palette and swap in the Loewe donut."
  - "Does the red finding hold up against what the press said?"
  - "Put the three palettes in the swatch grid style, one line each."
- **You get:** season palette, per-house donuts, swatch grid, palette swatch rows (one row per palette or mood, the number inside each block), per-colour over-indexing deep dive.

### 2.7b `trendalytics-forecast-decode` (forecast report to Substack, carousel and Reels)

- **Attach:** the Trendalytics report PDF (or export). Your own Google Trends year-on-year pulls for each colour or item when you have them, they put everything on one scale.
- **Connectors:** Canva (editable colour carousel), Google Drive (Reels doc).
- **Prompts:**
  - "Here's the FW27 forecast, do the article in my voice, text first."
  - "One article for trends and another for colours."
  - "Explain the Trendalytics methodology in the piece."
  - "Put the three palettes in the swatch grid style, one line each."
  - "Colour carousel I can edit in Canva, plus a Reel."
  - "One carousel per aesthetic, in the format of my Paris trends carousel, with Pinterest images, cutouts on the cover and the bold runs." (send the Pinterest board links or pins)
- **You get:** trends piece and/or colour piece (series title Stop Calling Everything a Trend, Forecast Edition), charts (same-scale growth bars, share donut, palette swatch rows, runway cross-check), HTML build, native Canva colour carousel, one carousel per aesthetic (cover with white-outlined cutouts, one code per slide with the forecast's trend name and every photo's number in the body), Reels in DFB > Reels, sources list.
- **Rules it enforces:** Trendalytics named once in the intro and once in the methodology, never on charts; percentages, not raw volumes or views; every palette explains why it has that name; your own Trends pulls where the report leaves gaps; text approved before any visual.
- **Reference:** the FW27 pair in `drafts/fw27-forecast-trendalytics-draft.md` and `drafts/fw27-forecast-colour-draft.md`.

### 2.8 `fashionunited-article` (trade article)

- **Attach:** the finished DFB piece the data comes from, and any editor feedback.
- **Research (automatic):** Claude writes a request doc for Grok's **DFB Article Scout** in DFB > Inbox, Grok's routine saves "Grok research, FashionUnited, <topic>, <date>", and Claude's scheduled check writes the draft from it. You just ask for the piece.
- **Prompts:**
  - "Write the FashionUnited piece from Grok's research on the shoe after the ballet flat."
  - "FashionUnited version of the maximalism piece, about 600 words, four image slots."
  - "The editor sent this feedback on the denim draft, revise it."
  - "Pitch for FashionUnited from the Paris colour index."
- **Rules it enforces:** news first, third person, DFB cited as a source, no other outlet names in the body, no exclamation points, licensed images only.

### 2.9 `dfb-personal-essay` (no-data pieces)

- **Attach:** your story notes. It will ask what the actual story is.
- **Prompts:**
  - "I want to write something more personal about what I learned this fashion week."
  - "An essay about my career, Zara to Net-a-Porter to now. Not analytical."

### 2.10 `dfb-media-kit` (15-day refresh)

- **Attach:** nothing for a normal refresh. New Substack stats = the Stats screenshot in Drive. New partnership = the row in your 260921_DFB_Growth sheet.
- **Connectors:** Instagram API token (`graph.instagram.com`), Google Drive, Canva. Not Metricool.
- **Prompts:**
  - "Refresh the media kit."
  - "Media kit: Substack is at 8.3k subscribers, update it."
  - "Add DeMellier as a partnership and rebuild."
  - "Typo check on the Canva media kit."
- **You get:** updated `media-kit/data.json` and `stats_history.csv`, the 2-page PDF in chat, Canva numbers updated in place, a short summary of what moved.
- **Deadline:** the Instagram token **expires around 26 November 2026**. Renew it in the app dashboard (Instagram → API setup with Instagram login → Generate token) and store it in the environment, never in chat.

### 2.10b `dfb-analyst` (Instagram and Substack performance, content strategy)

- **Where**: its own chat on firstrepo, called "DFB Analyst".
- **Needs**: nothing for Instagram (the API token is in the environment). For Substack, Grok saves
  "Substack post by post" and "Reels follows" sheets to DFB > Inbox first.
- **Say**: "Run the DFB Analyst" / "Run the DFB Analyst for November" / "Which posts brought the most followers?"
- **Gives**: a post-by-post sheet with links, content types, follows/saves/shares per 1,000 reached, carousels vs
  Reels, best day and time, Substack sign-ups, and a weekly carousel and Reels strategy, saved to DFB > Inbox.

### 2.10c `dfb-notes` (Substack Notes, 4 a day)

- **Where**: any firstrepo chat on `main`; the Sunday "DFB weekly growth run" task uses it automatically.
- **Needs**: nothing. It reads Grok's "Substack Notes history" sheet (likes, restacks, replies and, since 14 Dec, new
  subscribers and followers per Note) for what works, and the facts bank in the skill.
- **Say**: "Notes for next week" / "A Note about the Fendi decode" / "Career Notes about how I juggle DFB".
- **Gives**: 4 Notes a day (08:00, 12:30, 17:30, 20:00) in the DFB Growth Plan sheet, tab Notes queue, each with
  its source. Mark Approve = Yes and Grok posts it at that time. Grok never posts a row that isn't Yes.

### 2.11 `calendar-assistant`

- **Connectors:** Notion ("My Calendar"), Google Calendar.
- **Prompts:**
  - "FashionUnited wants the maximalism piece by Friday."
  - "Call with Patricia Tuesday at 3."
  - "What's due this week?"
  - "I sent the article" / "Move the denim deadline to the 12th."
- **You get:** one or two lines confirming the item, the exact date and the Notion link. DFB posts go to the Posting calendar, ideas to Idea cards, freelance deadlines to My Calendar.

### 2.12 `dfb-dataset` (research dataset, repo `dfb-data`)

- **Attach:** one house per message: the house name + its Vogue Runway screenshots.
- **Prompts:**
  - "Dior SS27." + screenshots
  - "Add Lanvin, Paris SS27, here are the looks."
  - "What share of Paris SS27 looks were black? With counts."
  - "Fix Chanel SS27: look 14 is tweed, not bouclé."
  - "Give me the Paris report."
- **You get:** the look log to check, `data/<season>/<city>/<house>.json`, rebuilt workbooks (`build/SS27/SS27-paris.xlsx`), palette slices, top materials and formulas, committed and pushed.
- **In the dataset now:** 16 Paris SS27 shows (1,037 looks with Prada SS21). Balmain, Dior and Dries Van Noten are tagged here even though their Instagram decodes are still pending in firstrepo.
- **Not this skill:** charts, captions, Canva. Those are `dfb-catwalk-decode` in firstrepo.

### 2.13 `dfb-invoice` (invoices PDF)

- **Attach:** nothing, just the job. First time only, Claude asks for your legal name, address, tax number and IBAN and saves them in `invoices/profile.json`, which is git-ignored because the repo is public (a new cloud session won't have it, so re-attach an old invoice). Per client it needs their legal name, address, VAT ID if any, what the work was, the amount and whether VAT applies. You confirm the VAT treatment, Claude never decides it.
- **Prompts:**
  - "Invoice FashionUnited 600 euros for the maximalism piece."
  - "Invoice [brand]: 1 sponsored carousel at 850 and 2 story sets at 120 each, 30 days."
  - "Who hasn't paid me yet?" / "ASOS paid."
  - "Credit note for invoice DFB-2026-003."
- **You get:** a one-page PDF in `invoices/` (numbered `DFB-2026-001`, `-002`, ...), totals worked out by the script, a row in `invoices/log.csv` (PDFs and the log are never pushed to GitHub), and an offer to draft the email to the client in Gmail (a draft, never sent for you).

### 2.13 `dfb-carousel` (data carousel in Canva, repo `dfb-data`)

- **Attach:** a Google Trends CSV, company results, or dataset numbers. Cut-out images if you have them.
- **Connectors:** Canva.
- **Prompts:**
  - "Carousel on the ballet flat, here's the Trends export."
  - "DeMellier carousel: made in Spain, +65% revenue, searches 4x. Build it in Canva."
  - "5 slides, title asks the question, last slide answers it."
  - "Colour palette carousel, I want to edit the donut chunks in Canva." (the colour palette type: native donut, bars and rings, built from your Colour palette design)
- **You get:** the slide plan for your OK, the Canva design (5 slides, 6 max), charts as PNGs with labels left as Canva elements, caption, and `carousels/<yyyy-mm>-<slug>/README.md`. The colour palette type gives 4 slides where every wedge, bar and number is an editable Canva element.

### 2.14 `dfb-personal-carousel` (Behind DFB carousel in Canva, repo `dfb-data`)

- **Attach:** your photos (HEIC is fine) and the story.
- **Connectors:** Canva.
- **Prompts:**
  - "Personal carousel: how I got into fashion data without a tech degree."
  - "Hi, I'm Carmen re-intro carousel for 30k, here are my photos."
- **You get:** 6 to 9 slides from the "Every decision in fashion is based on data" reference design, caption, README in `carousels/`.

---

## 3. Routines and dates

| When | What | Repo |
|---|---|---|
| Saturday 8pm | Grok "DFB Scout" researches the week and saves "Grok research, week of …" to Drive DFB > Inbox | Grok Bot |
| Friday 8pm | Grok "DFB Reels Scout" logs the best educational Reels from the watchlist to the sheet `Reel swipe file` and saves `Reels research, week of …` to DFB > Inbox | Grok Bot |
| Sunday 7:59am | Weekly shifts pack (reads newsletters, Scout's doc and the web), then the 5 shifts carousel in Canva (`dfb-carousel`), then the post pack in DFB > Ready to post > YYYY-MM-DD (slides 01…, chart-1…, "Post pack" doc) | firstrepo + dfb-data |
| Sunday 12:00 | Grok "DFB Publisher" makes the Substack draft from the post pack, never publishes | Grok Bot |
| Monday | Carmen publishes on Substack (title dated with the Monday) | |
| 1st and 15th | Media kit refresh | firstrepo |
| Around 26 Nov 2026 | Instagram API token expires. Renew a week before. | Instagram app dashboard |
| Every decode | Brand added to `season-log.md`, palette PNG exported | firstrepo |
| Every show tagged | `build/` rebuilt and pushed | dfb-data |

---

### Reel Brain: set-up checklist (1 Dec 2026)

1. In Grok, create the assistant **DFB Reels Scout**, paste in the instructions from `prompts/grok-dfb-reels-scout.md` (everything under the line), connect it to the DFB Google account, and add a routine for Friday 8pm.
2. Run it once by hand: "Run the first scout: check the three handles, log the best Reels from the last 14 days." Check the doc's "Not reached" section: if Grok cannot watch Reels (only read captions), the sheet marks it and the structure column is thin. In that case send Grok the links of 5 to 10 Reels you rate, or screen-record them, so the first playbook rows are built on Reels it actually watched.
3. In a firstrepo chat on `main`: "Update the brain from this week's Reels research." After that, every `dfb-reels` run uses it.
4. Files Grok creates are read-only for Claude's Drive connector (and the reverse), so Grok owns the swipe file and doc, and Claude keeps its conclusions in the repo. Don't edit Grok's sheet by hand mid-week, it appends to it.

### DFB Article Scout: set-up checklist (2 Dec 2026)

Claude talks to Grok through Drive: it writes "Request for Grok, FashionUnited, …" in DFB > Inbox, Grok's routine answers with "Grok research, FashionUnited, …", Claude's scheduled check picks it up and writes the draft. Carmen's part is only this one-off set-up:

1. In Grok, create the assistant **DFB Article Scout**, paste in the "Standing instructions" from `prompts/grok-fashionunited-research.md`, connect it to the DFB Google account.
2. Stay logged in to Trendalytics in the browser Grok uses.
3. Add a routine: every 2 hours, 8am to 10pm Europe/London, message "Check DFB > Inbox for new requests."

### Grok Bot and Claude: who does what (set up 29 Nov 2026)

- Google (Gmail, Drive, Calendar) is connected to the DFB account in both Claude and Grok. The personal account is no longer connected.
- Grok gathers and posts, Claude writes. Grok's research is leads only: every number is checked against the original link before it goes in a piece.
- One Grok assistant per job, one chat each: **DFB Scout** (research), **DFB Article Scout** (research for FashionUnited pieces, picks up Claude's request docs in DFB > Inbox on a routine, instructions in `prompts/grok-fashionunited-research.md`), **DFB Reels Scout** (other creators' best Reels, instructions in `prompts/grok-dfb-reels-scout.md`), **DFB Publisher** (all posting: a routine per recurring post, one-off posts asked in its chat). DFB Analyst (what works on Instagram and Substack, the weekly content mix) is next.
- Still to do: Publisher posting the carousel to Instagram after the Monday Substack publish (needs a posting plugin connected to Instagram), forwarding the newsletters from the personal inbox to the DFB one.

## 4. If a session can't find a skill

Paste this as your first message (change the skill name):

```
Read .claude/skills/dfb-reels/SKILL.md and follow it for this task.
```

If the skill folder isn't there at all, you started on an old branch. Say: "Fetch origin/main and check it out", then try again.

---

## 5. Still to decide

- **One repo for all skills?** `dfb-carousel` and `dfb-personal-carousel` sit in dfb-data because they use the dataset; every other publishing skill is in firstrepo. Moving them to firstrepo would mean one repo to remember for anything you publish.
- **Default branch of firstrepo.** It is still named `claude/busy-einstein-eini0p` on GitHub (it now has the same content as `main`). Switching the default to `main` is one setting: GitHub → firstrepo → Settings → Default branch.
