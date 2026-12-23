---
name: dfb-analyst
description: DFB Analyst, The Data Fashion Brief's content data analyst for Instagram and Substack. Pulls every Instagram post's real stats (reach, follows, saves, shares, watch time) through the Instagram API, reads the Substack stats table Grok saves to Drive, labels every post by content type, and finds which formats (carousel vs Reel) and which content types win new followers, saves, shares and Substack subscribers, then turns that into a weekly carousel and Reels strategy. Use it whenever Carmen asks what's working, which posts bring followers, a content strategy, a monthly performance review, "run the analyst", "how did this month do", "should I do more Reels", "best time to post", or wants Instagram or Substack analytics explained, even if she doesn't name the skill. Not for the media kit numbers (that's dfb-media-kit).
---

# DFB Analyst

Carmen wants to know, post by post, what actually grows The Data Fashion Brief: which formats and content
types bring new followers on Instagram and new subscribers on Substack, so she can tailor her carousel and
Reels strategy. This skill is the repeatable version of the first full analysis (30 Nov 2026).

Run it in its own chat ("DFB Analyst"), not inside a writing or building chat.

## Who does what

| Job | Who | Why |
|---|---|---|
| Instagram stats, every post | **Claude** (this skill, `scripts/pull_instagram.py`) | The Instagram API gives exact numbers; the token is injected by the environment proxy for `graph.instagram.com` |
| Substack stats, every post | **Grok** (DFB Admin or DFB Analyst routine) | Claude can't log into the Substack dashboard; Grok can |
| Reel follows | **Grok**, from the Instagram app | The API reports no follows for Reels |
| Analysis, strategy, report | **Claude** (this skill) | |

Grok saves its tables to **DFB > Inbox** in the DFB Google Drive (folder id `1yn5hJQy6o8zgYiRneoTp3OmvFiMHhNs0`):
- `Substack post by post` (Google Sheet): date, title, free/paid, email recipients, open rate, views,
  new free subscribers, new paid subscribers, likes, comments, restacks, plus the raw Substack Stats CSV exports.
- `Reels follows` (Google Sheet): date, first line, link, follows, as read from each Reel's Insights in the app.
- `Substack Notes history` (Google Sheet, `1xCpRan-1TqQ_nxe71NtYH5ie2wGPzLZ2ZAS_LE1XfPc`): every Note with likes,
  restacks, replies, **new subscribers and new followers per Note**, read from each Note's stats on Substack
  (Grok's Data analyst, every Sunday, backfilled from 1 Nov 2026; added 14 Dec 2026). In every weekly report,
  rank the week's Notes by new subscribers, then followers, and compare the week's total with the weeks before.
  A blank cell means not collected, never 0.

If a Grok table is missing or older than the analysis window, say so in the report and analyse what exists.
Never invent the missing numbers.

## Steps

1. **Pull Instagram.** `python3 scripts/pull_instagram.py <scratchpad>/ig`. If it stops with a token error,
   tell Carmen the token needs renewing (Meta developer app, then save it in the environment's Network secrets
   for `graph.instagram.com` as `Bearer <token>`). Never ask her to paste a token in chat.
2. **Label new posts.** `python3 scripts/analyse_instagram.py <scratchpad>/ig` lists every post with no content
   type. Read each caption in full (from `media.json`), not just the first line, and add `"<media id>": "<code>"`
   to `labels.json`. Labels are kept, so each run only labels the new posts.
3. **Run the analysis** again for the tables (default window: since 1 Jun 2026, when the account reached scale;
   use `--since` for a monthly review, e.g. the last 90 days).
4. **Read Substack** from the Grok sheet in DFB > Inbox: rank posts by new subscribers and by open rate, compare
   by the same content types, and match each Substack post to the Instagram post that promoted it (same week,
   same topic) to see which Instagram content drives sign-ups.
5. **Write the report** (structure below) and save it as a Google Doc in DFB > Inbox, named
   `DFB Analyst report <date>`. Save `instagram_post_by_post.csv` there too as a Google Sheet.
6. **Commit `labels.json`** to `main` so the next run starts from the labels already done.

## Content types (codes for labels.json)

| Code | Content type | Examples |
|---|---|---|
| `trend_index` | Season trend index, "Stop Calling Everything a Trend", season-wide verdicts | Paris Colour Index, PFW Edition, whimsymaxxing, Copenhagen "I tagged every look" |
| `catwalk_decode` | One show or collection decoded | "Fendi catwalk decode SS27", CPHFW day decodes |
| `colour_story` | One colour across runway and street | pink comeback, purple, green, red |
| `weekly_shifts` | Weekly 5 shifts / industry roundup | "these are the 5 shifts I'm seeing" |
| `brand_business` | One brand's business, results, resale, Lyst, AI in fashion | Gucci, Birkin, Vinted, Kering |
| `personal` | Behind DFB, career, fashion week diary, intros | flops, "corporate by day", first LFW |
| `wearable_trend` | A piece readers can buy or already own | the jean, the jacket everywhere, ballet flats |
| `pop_culture` | Celebrity, sport, film premieres | Hunger Games premiere, World Cup, Zendaya |
| `history` | Fashion history and explainers | Balenciaga in San Sebastián, Versace's era, what couture is |

A post fits the type of its main angle. When a new kind of post doesn't fit, add a type here and in
`NAMES` in `analyse_instagram.py`, rather than forcing it.

## Cover design tags (cover_tags.json)

Every post's cover is tagged by eye and kept in `cover_tags.json` (`"<media id>": {"image", "text", "stat"}`),
so each run only tags new posts. Get each cover with `/{media-id}?fields=media_url,thumbnail_url` (the image
hosts `scontent-ord5-1.cdninstagram.com` and `scontent-ord5-2.cdninstagram.com` are allowed in the
environment), tile the new ones into labelled contact sheets and look at them.

| Field | Codes |
|---|---|
| `image` | `R` runway photos, `K` cutout collage, `C` Carmen on camera, `P` celebrity, sport or street photo, `G` photo collage, `W` white page with icons, `D` chart or colour palette, `O` other image or graphic |
| `text` | `H` big headline, `S` small title, `N` no text |
| `stat` | `Y` a statistic (%, $, growth) or chart is on the cover, `N` otherwise |

The report's Cover design tab compares follows, saves, shares, likes and comments per 1,000 reached by
each field, plus a split within trend indexes only (cover text is tangled up with content type: decodes
use the small serif title). Baseline, 30 Nov 2026: runway, cutout and chart covers convert at 15 to 16
follows per 1,000; white-page and photo-collage covers at 5.

## Deliverable format

Carmen wants the report as a **Google Sheet** in DFB > Inbox (not a Doc): a Posts tab with every post and
every other tab as formulas over it (Summary, Content types, Formats and design, Cover design, Top posts,
When to post, Strategy, Data Sources). Build it as .xlsx with openpyxl and upload it through the Drive
connector with conversion to a Google Sheet; the Sheets connector can edit it in place only when it is
signed in to the DFB Gmail.

## Audience insights (what readers want, Carmen, 7 Dec 2026)

Carmen wants content based on what people actually ask for, not guesses.

**Collecting (Grok, the Data analyst assistant, which has Carmen's Instagram and Substack connected; moved from DFB Publisher on 7 Dec 2026).** The Instagram API token
returns comment and DM text empty, so Claude can't read them. Grok fills the **Reader voice** sheet
(`1UBs1sD-a_IuJmg7Gbjx9e0U9_C4d7LK0dVjIWU8WwSg`): a one-off backfill of all Instagram DMs and comments and all
Substack comments, Chat and messages since the account started, then every Saturday. One row per genuine
question, feedback or request, with the post it was on. No names, handles, emails or links that show one.
Replies to Carmen's Substack Notes count too (Carmen, 23 Dec 2026). **Check the DM coverage every run:** on
23 Dec the sheet held one Instagram DM for all of 2026, while Carmen gets many DMs asking for things, so if
DM rows are missing or near zero, say so in the report and ask Grok why, never read it as "nobody DMs".

**Analysing (Claude).** Weekly in the Sunday growth run (light: new rows, top themes, ideas for next week),
and in full in every DFB Analyst run. Write a tab **Audience insights** in the Reader voice sheet:
1. **What readers ask for**: themes ranked by how many people raised them (Times asked), split Gen Z and
   Millennials, with the newest examples.
2. **Questions we haven't answered**: each one with a content idea (Note, carousel, Reel or article).
3. **Feedback to act on**: corrections and pushback (e.g. Google searches aren't sales), and what to change.
4. **What each 5 shifts slide earned**: Instagram gives no per-slide numbers, so use the proxies: comments
   and DMs naming a shift, Substack comments on each shift, and how each shift's Note performed (likes,
   restacks, new subscribers from the Notes history sheet). Rank the shifts and flag the ones worth an
   article or a Reel.
5. **Best posts and why**: top posts by follows, saves and comments, with what readers said about them.

Every claim cites the rows it comes from. Small counts are flagged as early signals.

## Reel pattern test (Carmen, 14 Dec 2026)

From 14 Dec 2026 to 10 Jan 2027 every DFB Reel is built on one of six patterns (`.claude/skills/dfb-reels/references/reel-brain.md`, sections 2b and 2d), named in the Posting calendar row. On Mon 11 Jan 2027 (or when Carmen asks "pattern test"), pull every Reel posted in the window, match each to its pattern and topic, and rank the patterns by follows per 1,000 reached, then saves and shares per 1,000 and views against DFB's median Reel. Compare within a topic where possible, flag any pattern with fewer than 2 Reels as an early signal, and write the results into the reel-brain ledger (section 3) and the decision line in 2d. Also compare average watch time by retention device (reel-brain.md 2e). Every Reel named carries its link.

## Rules

- **Follows are the growth metric.** Rank content types by total follows and by follows per 1,000 accounts
  reached (the conversion rate). Reach alone is not success: brand and business posts reach well but convert at
  about 1 per 1,000.
- **Saves and shares per 1,000 reached** measure value to existing followers.
- **Whole numbers only**, no decimal percentages. No em or en dashes anywhere.
- **Medians, not averages**: one viral post (Paris Colour Index, 178,266 reach) would distort any average.
- **Leave out Reels under 300 reach** (trial Reels or re-uploads) and say how many.
- **Small samples get flagged**: under 5 posts in a group is an early signal, not a finding.
- **Content types are Claude's interpretation** of captions: say so, and tell Carmen she can correct the
  `content_type` column.
- **Separate seasonality from content.** Fashion weeks (Feb/Mar, Jun, Aug to Oct) drive the biggest growth
  months; compare like with like before calling a format better or worse.
- **Every post named in the report carries its Instagram or Substack link**, so Carmen can open it.
- Every number traces to the API pull or Grok's sheet. End the report with the sources list (CLAUDE.md rule 6).

## Niche benchmark (what the commentators DFB studies do, against DFB's own results)

Carmen's ask (Dec 2026): a strategist view of the 10 fashion commentators the Grok **DFB Reels Scout** watches
(prompt: `prompts/grok-dfb-reels-scout.md`), giving the top topics, the hook structures that work best and the
content gaps DFB could fill. Run it when she asks ("niche benchmark", "what are the others doing", "content gaps")
and as section 7b of the monthly report.

1. **Read** Grok's `Reel swipe file` sheet and the latest `Reels research, week of …` docs in DFB > Inbox (read
   only; files Grok made can't be edited by Claude). Use the `Niche accounts` sheet for the watchlist.
2. **Top topics**: group the logged Reels and carousels by topic, count how many cleared 2x their creator's median,
   and list the topics that over-perform for more than one creator.
3. **Hook structures**: count hook types and structures among the over-performers. A structure needs two or more
   posts from different creators to count as a pattern (same rule as the Reel Brain playbook).
4. **Check against DFB**: for every topic and hook type, look up DFB's own result in this skill's tables (follows
   per 1,000 reached by content type, the Reel ledger in `dfb-reels/references/reel-brain.md`). Say plainly
   when something works for them and not for DFB, or the reverse. DFB's own follows decide, not their views.
5. **Content gaps**: topics the commentators cover well that DFB hasn't posted, and topics DFB has the data for
   (runway dataset, Google Trends, results) that none of them cover. The second kind is the stronger gap.
6. **Honesty**: say how many posts the benchmark rests on and how many Grok actually watched with sound
   (Evidence quality column). Grok's "why it worked" is a hypothesis, keep it labelled as one. Never copy a
   creator's wording into a DFB idea, borrow structure only (Reel Brain originality rules).
7. New patterns that pass step 3 also go into the Reel Brain playbook (section 2b and the hook bank), so
   `dfb-reels` uses them.

## Report structure

1. **Headline**: in two or three sentences, what grew the account in this period and what didn't.
2. **Content types table** (carousels): posts, median reach, total follows, % of all follows, follows per
   1,000 reached, saves per 1,000.
3. **Carousels vs Reels**: median reach, saves and shares per 1,000, watch time, best Reels, plus Reel follows
   from Grok's sheet.
4. **Top posts**: top 10 by follows, top 10 by follow rate, worst 5 (what to stop).
5. **Substack**: posts ranked by new subscribers, open rate, and which Instagram posts drove sign-ups.
6. **When to post**: day and UK time band, with sample sizes.
7. **Strategy**: the weekly mix (slot, format, why) built from the findings, mapped to Carmen's slots: new
   followers, recurring followers, brand strategy, history, trend of the week, personal life as a fashion data
   analyst, and fashion calendar posts. Mark what's data-backed versus Claude's suggestion.
7b. **Niche benchmark**: top topics, hook structures and content gaps from the section above, when the
   Scout's sheet has data.
8. **Next tests**: two or three things to try next month and the number that will say whether they worked.
9. **Sources**.

## Baseline (first run, 30 Nov 2026, posts since 1 Jun 2026)

- Season trend indexes (21 posts) and single-show decodes (53) brought 82% of all new followers: 19,637 of 23,933.
- Brand and business carousels: about 1 follow per 1,000 reached. Personal posts: highest saves (35 per 1,000),
  few follows.
- Carousels: median reach 7,478. Reels: 3,402.
- Follows by month: August 5,350, September 6,493, October 8,537, November 974. Growth is tied to the fashion
  calendar, so the strategy needs an off-season grower.

Compare each new run against this baseline and the previous report.
