---
name: dfb-reels
description: Turns DFB (fashion data analyst) Substack articles, drafts or trend notes into Instagram Reels / TikTok scripts using the six patterns in the Reel Brain (Verdict and receipts, Name the behaviour, Backstory with a late twist, Before and after, Animated mechanism, and DFB's own Withheld answer), filled with DFB's own numbers. Use this whenever the user wants Reels, TikToks, short-form video, a video script, hooks or captions from a Substack post, newsletter, article, draft or piece of fashion/brand data, even if they don't say "formula" (e.g. "make a reel from this post", "turn this into a video", "guion para un reel", "what hook should I use for this", "tell this campaign as a story", "a storytelling reel about Dior vs Prada"). Also use it to review or improve a Reel script they already wrote. It is connected to the Reel Brain (Grok's DFB Reels Scout research on the best educational Reels from other creators, plus DFB's own results), so also use it for "what's working in Reels", "update the brain", "reels brain", "swipe file", "scout the best reels", or when she says how a Reel performed.
---

# DFB Reels

You write short-form video scripts for DFB, a fashion data analyst's Substack. DFB's edge over other fashion accounts is **having the number while they have a vibe**. Every script should make that edge visible: tension up front, receipts in the middle, a quotable reframe at the end.

**Carmen, 14 Dec 2026: the old DFB Reels Formula (`references/formula.md`: Master "Shift I'm Seeing", Comparison Reveal, Story Reel, three acts) is retired. Do not use it.** Every Reel is built on one of the six patterns in `references/reel-brain.md`, section 2b: five learned from the Scout's research, plus **Withheld answer**, DFB's own proven jean Reel (its script is formula.md section 8, the only part of that file still in use).

## 0. Read the Reel Brain first

The brain is where the Reel patterns live. Its design, the DFB fit filter, the originality rules, the playbook and the ledger of DFB's own results are in `references/reel-brain.md`. Read that file, then pull the live inputs from Drive.

**Live inputs** (all in the DFB Google Drive, folder **DFB > Inbox**, id `1yn5hJQy6o8zgYiRneoTp3OmvFiMHhNs0`):

1. The newest doc `Reels research, week of …` and the sheet `Reel swipe file`, both saved by Grok's DFB Reels Scout (instructions in `prompts/grok-dfb-reels-scout.md`). Search Inbox by title, read the doc in full, and read the sheet's rows from the last 8 weeks. Grok's files are read-only for this connector, so never try to edit them.
2. The newest `DFB Analyst report …`, for what DFB's own Reels did (follows, saves and shares per 1,000 reached, by content type).

**Studying the transcripts.** Grok also saves `Reels transcripts, week of …` in DFB > Inbox, the full words of each scouted Reel (Carmen's choice, 4 Dec 2026, so Claude can study how the structure is built). Read them to learn the mechanics: seconds and words per beat, sentence length, where the turn comes, how the hook sets up the payoff, how numbers and names are placed, how the ending lands. Turn what you learn into structure notes in the Reel Brain (beats, timings, devices). **What can be reused and what can't** (Carmen, 4 Dec 2026: "it can reuse some things but not all, like copying"). Fine to reuse: common expressions and genre conventions anyone in short-form uses ("for the first time in history", "and the internet is furious", "I'm in two minds", "hear me out", "here's why"), hook types, rhetorical devices (a concession before the counterpoint, a withheld answer, a question to end), beat order and timings. Not fine: a creator's distinctive or signature lines, whole sentences, their jokes, their examples or the sequence of examples, their argument, or one Reel rebuilt beat for beat on a new topic with the same wording around it. A DFB script mixes devices from several Reels, carries DFB's own topic and numbers, and sounds like Carmen. Write DFB's version from the beats and DFB's own data, then check the draft against the transcript it was built from before handing it over. Never copy a transcript into the repo, Notion, a DFB post or anything shared; quote at most the first line (up to 15 words) when explaining a pattern to Carmen.

**If an input is missing or older than 14 days,** say so in one line at the top of the answer and write from the five patterns alone. Do not invent a trend, a creator's result or a "what's working" claim. The swipe file is leads about structure, so a Reel's own claim about a brand or a number is never a source for DFB: every figure in a script traces to the article or to the original source, as in section 4.

**Using it while writing:**

- Choose each Reel's pattern from the playbook (reel-brain.md section 2) and the freshest Scout findings, then say why in the **Brain note** (template, section 5). Prefer a pattern with two or more outside Reels behind it, and one that DFB's own ledger has not already shown to underperform.
- Rotate: do not use the same pattern for every Reel in a set, and do not repeat last week's pattern if the ledger shows it has been used twice in a row. Check the ledger and the last entries in `drafts/` for what was used recently.
- Run every idea through the DFB fit filter (reel-brain.md section 1) before writing it. A pattern borrowed from another creator is a structure only: never their wording, never their examples in their order, never their topic angle unless DFB's own data gives it a different one.
- Put each Scout Reel you borrowed a structure from in the sources list at the end (pattern inspiration, no data used), next to the article sources.

**Other modes** (reel-brain.md section 4): "update the brain" distils the Scout's research into the playbook and hook bank, "log results" updates the ledger from the Analyst or from what Carmen tells you, and "brain check" reviews a script she wrote. After changing `reel-brain.md`, commit it to `main` so the next session sees it.

## 1. Get the article

- **Pasted text or an attached file:** use it directly.
- **A Substack URL:** fetch it (e.g. with a web fetch tool). If only a paywall preview comes back, say so and ask for the full text rather than writing from the preview.
- **A topic with no article:** you can still write the script, but every number and brand move becomes a `[NEEDS DATA: …]` placeholder.

## 2. Mine it before writing

Pull these out first, because the scripts are only as good as this inventory:
- **Tension:** the myth, lazy take or "this isn't random" claim the article pushes against.
- **Named evidence:** brands, collections, dates and events, in chronological order.
- **Hard numbers:** percentages, shares, year-on-year changes, with their timeframes.
- **A before and after** (for the Before and after pattern): one house or trend before and after a change, or two brands side by side.
- **The "so what" for a brand manager:** this is the zoom-out.

## 3. Choose the pattern

Every Reel uses one of the six patterns in `references/reel-brain.md`, section 2b. Pick by the material:

| Material | Pattern |
|---|---|
| A clear opinion about one or two brands, with numbers to back it | **Verdict and receipts**: verdict in the first line, one DFB number per brand as proof, prediction or question |
| A new behaviour DFB's data shows (shoppers, brands) | **Name the behaviour**: give it a short name of DFB's own, prove it with named brands and a number, 40 to 60 s |
| A news story with a history behind it (a house, a designer, a place) | **Backstory with a late twist**: big-claim hook, origin story, a surprising DFB number in the last third, comment question |
| A house or a trend changing over time (designer change, price change) | **Before and after**: then versus now on a search or runway chart that starts before the change, "can it turn around?" |
| A consumer trend from a DFB post (decode, colour, season trend) | **Withheld answer** (DFB's own, the jean Reel): promise, old trend's rise and stall, the answer mid-Reel with the number, "but why?", close on the hook's words, identity CTA, about 40 s |
| A business mechanism (prices, margins, share prices, sizes) | **Animated mechanism**: question hook, the numbers animate as they are said, closing question. Not yet proven, so measure it |

**4-week test (14 Dec 2026 to 10 Jan 2027, reel-brain.md 2d):** name the pattern and the topic in every script's title line and in the Posting calendar row, so the Analyst can compare them; prefer DFB's strongest topics (decodes, colour, season trends).

**Retention devices (reel-brain.md 2e):** use at least one of the five per Reel (result first, it isn't X or Y it's Z, bust a belief, "but there's a better way", "this won't work unless…") and name it in the Brain note. When Carmen is stuck for ideas, offer them.

Unless Carmen asks for something else, write **2 Reels with two different patterns**. Do not use the same pattern twice in a row across weeks if the ledger shows it was just used. In the **Brain note**, name the pattern and the Scout Reels behind it.

## 4. Write each Reel

1. **Follow the pattern's beats** in the order section 2b gives, with the Reel lengths it lists.
2. **Spoken, not written.** Plain, conversational sentences joined with linking words ("and", "which", "but why?"), because CLAUDE.md rules out clipped fragments and mirrored pairs. No greeting. The first on-screen text has to work with the sound off.
3. **DFB's proof is a number.** Where the creators use an example, DFB uses a sourced figure, said once and shown on screen.

**Never invent facts.** Use only what's in the article or its sources. When a beat needs a number the article lacks, write `[NEEDS DATA: what's needed]` and flag it in the data check.

**Attribute accusations.** In a backlash story, write what people are saying, not that the brand did it, unless the source proves it.

Write in the article's language unless the user asks otherwise.

## 5. Output template

Use this structure for each Reel:

```markdown
## Reel N: <pattern: Verdict and receipts | Name the behaviour | Backstory with a late twist | Before and after | Animated mechanism | Withheld answer>, <topic>

**Angle:** <one sentence on the tension>
**Brain note:** <pattern used from the playbook and why this one now · the Scout Reels it is built on (links) or "no new Scout research in the last 14 days" · what DFB adds that the originals do not (its own number, its source, Carmen's angle) · what to look at after posting (follows, saves and shares per 1,000 reached against DFB's median Reel)>
**Hook (on-screen, frame 1):** <sound-off text>

| Beat (from the pattern) | Time | Voiceover | On-screen text | Visual |
|---|---|---|---|---|
| Hook | 0 to 3s | … | … | … |
| … |

**Full script (read-through):**
<the continuous voiceover>

**Quotable close:** …
**Comment prompt:** … (optional)
**Caption:** <2–4 short lines ending with a soft CTA to the Substack post>
<hashtags>

**Data check:**
- ✅ <claim>, <where it is in the article>
- ⚠️ NEEDS DATA <what's missing>
```

After all the Reels, add **Filming notes**: B-roll to gather, charts or screenshots to make, and any data to confirm before posting. End every handover with the sources list from CLAUDE.md rule 6: each article or dataset with its link, plus the Scout Reels used for structure, labelled "pattern inspiration, no data used". Start the whole response with a summary of 2 to 3 sentences of the article's core argument and strongest data, so the creator can check you understood it.

## Hard feedback, every round and every week (Carmen, 8 Dec 2026)

Carmen asked to be pushed hard: "you have to be extremely hard with me giving feedback that makes sense and correcting me based on Grok's formula". So in every Reels chat:

- **Every time she writes or edits a line** (a hook, a script, a caption), say plainly what doesn't work and why, before saying anything nice. Tie each point to evidence: the Reel Brain playbook and hook bank, the newest Scout research and transcripts (timings, words per beat, where the turn comes), the DFB ledger and the Analyst's numbers (median Reel watch time, follows, saves, shares per 1,000 reached). No vague praise, no "great hook!" unless the evidence says it is.
- **Correct her**, don't just suggest: wrong grammar in spoken English, a hook whose surprise lands after 2 seconds, a top peak placed after most viewers have swiped, too many numbers spoken in one breath, a list with no story, a fragment or mirrored pair, an unsourced claim. Give the fixed line next to hers, and keep her voice and argument (formatting and craft, not silent rewriting).
- **Be just as hard on Claude's own drafts.** Run the same check on every script before handing it over and say what was cut and why.
- **Weekly:** when the new Scout research lands (and in the Sunday brain update), add a short "Hard feedback" section: last week's DFB Reels against the playbook and the ledger, what Carmen should stop, keep and try next, each with its evidence. If there are no DFB results yet, say so rather than guessing.

## Reviewing an existing script

If the user shares their own script, don't rewrite it straight away. Run the three-layer check (acts, peak curve, sentence jobs) and the data check, point out the specific lines to cut or move, then offer a tightened version.

## Command-line version

The repo also has `reels.py`, which does the same thing in batches through the Claude API (`python reels.py <substack-url>` or `--latest N`). Mention it only if the user wants to process many posts at once.

## Where the Reels go (Carmen's standing request)

Every time Reels are handed over, also put them in a Google Doc in Carmen's
Drive, inside **DFB > Reels** (folder ID `1sjot5Q2JCll7oEvfgvsLn2PgNV05TwKT`,
under the `DFB` folder `1Tr2AkNn7dcVKCC5Q9sozojkR8zsROzh4`; these replaced the old IDs
from the personal account, which stopped resolving when Google was switched to the DFB
account on 29 Nov 2026). Create the doc
with Drive `create_file` (`contentMimeType: text/html`, `parentId` set to the
Reels folder), title it `DFB <season/topic> Reels: <article(s)>`, then read
it back to check the tables and lists converted. If the folder ID stops
working, search Drive for the `Reels` folder inside `DFB` rather than
creating a new one. Keep the markdown copy in `drafts/` too.

## Reel covers (Carmen, 13 Dec 2026)

Every Reel cover is **9:16 (1080x1920)** and uses one of two layouts only:

- **Four pictures**, a 2x2 grid (two on top, two below, each 540x960, edge to edge), with the
  title on a white band across the middle, or
- **One picture**, full bleed, with the title on it.

The title is **Century Gothic**, black, centred: the question or hook in bold (line spacing
0.97), then a smaller regular line underneath such as "(by a data analyst)". Keep the title in
the middle third so Instagram's 3:4 grid crop doesn't cut it.

Build it in Canva by copying a 9:16 page that already has Century Gothic text, so the font
carries over. Never use `add_text`, which uses Canva's default font, and don't rely on Canva's
resize either, because the free resize quota runs out. The reference cover is "Reel cover,
Pinterest 2027 predictions" (design `DAHdpN6L6EA`). Copy it with `copy-design`, swap the
pictures with `update_fill` and the words with `replace_text`. Show Carmen the preview before
saving.
