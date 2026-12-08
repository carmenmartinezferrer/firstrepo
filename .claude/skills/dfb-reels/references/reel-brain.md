# The Reel Brain

The Reel Brain is how DFB's Reels get better every week instead of starting from the formula each time. It has three parts and one loop.

| Part | Who | Where it lives | What it holds |
|---|---|---|---|
| **Outside research** | Grok, "DFB Reels Scout" | Drive, DFB > Inbox: sheet `Reel swipe file`, doc `Reels research, week of …` | What the best educational Reels from other creators do, one row per Reel, with links. Grok instructions: `prompts/grok-dfb-reels-scout.md` |
| **Playbook** | Claude | This file, in the repo | The patterns that have shown up more than once, and how DFB uses them. Section 2 |
| **Own results** | Claude, from the DFB Analyst | Drive, DFB > Inbox: `DFB Analyst report …`, plus the ledger in section 3 | Which pattern each DFB Reel used and what it did for views, follows, saves and shares |

The loop: **Scout finds** what works elsewhere, **Claude writes** DFB's version on DFB's own numbers, **Carmen posts**, **the Analyst measures**, and the ledger decides which patterns earn another go. A pattern that works for other creators but not for DFB drops down the list, and the reverse.

Files Grok creates are read-only for Claude's Drive connector, so Claude never edits Grok's sheet or doc. Claude reads them and keeps its own conclusions here.

---

## 1. The DFB fit filter

An idea from outside only becomes a DFB Reel if it passes every line. If it fails one, change the idea, not the filter.

1. **DFB has the number.** There is a checkable figure from DFB's own data (runway tagging, Google Trends pulls, Trendalytics, a company report) or from a named source. The edge over the accounts being studied is having the number while they have a vibe. If the number is missing, write `[NEEDS DATA: …]`.
2. **There is a story around the data.** A named brand, moment or conflict, a before and after, two brands with opposite outcomes. Data with no thread is a chart, not a Reel.
3. **It teaches something the viewer can repeat.** One idea they could explain to a friend afterwards.
4. **It is Carmen's voice.** First person, casual, a bit funny, the way the jean Reel sounds (formula.md, section 8). Spoken in connected sentences with linking words, not clipped fragments, and no mirrored pairs like "X is winning. Y is losing."
5. **It is not someone else's Reel.** Same pattern is fine, same topic is fine, same wording or the same sequence of jokes and examples is not. See the originality rules below.
6. **It follows the house rules** in CLAUDE.md: no invented statistics, whole numbers, no em or en dashes, UK punctuation, accusations attributed.

### Originality rules

- Full transcripts of scouted Reels live in Grok's `Reels transcripts, week of …` docs in DFB > Inbox (since 4 Dec 2026). They are study material: read them for structure and timing. Common expressions and devices can be reused; a creator's distinctive lines, whole sentences, jokes, examples or one Reel rebuilt beat for beat cannot (dfb-reels SKILL.md, "What can be reused"). Never copy a transcript into this file.
- Borrow a **structure** (for example "verdict hook, news peg, two brands, twist, values question"), never the lines, the examples in the same order or the creator's recognisable phrases.
- The **topic angle must come from DFB's own data**. If the only angle is "the same thing the creator said", there is no Reel.
- Do not name or imitate a creator in the script or caption. Credit is not needed for a structure, and copying a person's style is not the aim.
- If Carmen asks for "a Reel like X", describe the structure back to her in your own words first, then write it on DFB's material.

---

## 2. Playbook

Patterns go in here only when they have **two or more Reels behind them** in the swipe file, or one Reel plus a DFB result. One Reel is an example, not a pattern, and stays in the sheet.

### 2a. Known patterns DFB already uses (from the formula and Carmen's own results)

| Pattern | Where it comes from | Use it for | Status |
|---|---|---|---|
| Withheld-answer trend Reel ("Just hear me out… already in your closet") | Carmen's jean Reel, Nov 2026, about 12K views in 24 hours, several times her usual | Consumer trend Reels built from a Substack post | Proven for DFB (one Reel) |
| Master "Shift I'm Seeing" | formula.md, section 3 | Weekly shifts, trend verdicts | In use |
| Comparison Reveal | formula.md, section 4 | Two brands or two strategies | In use |
| Story Reel (verdict hook, paradox, "should have… and yet", values question) | formula.md, section 7, from an outside viral Reel | News pegs, two brands with opposite outcomes | In use, not yet measured for DFB |

### 2b. Patterns learned from the Scout's research

No entries yet. The first Scout run fills the swipe file, and after it Claude distils the repeated patterns here with this layout:

| Pattern name | What it is, in one line | Reels behind it (links from the swipe file) | Typical hook type and length | How DFB should use it | Added on |
|---|---|---|---|---|---|

Rules for adding a row:
- Name the pattern by what it does, not by the creator.
- Link every Reel behind it. If the swipe file marks a Reel as "Caption and on-screen text only", it counts as half a Reel, because the structure was not watched.
- Say what DFB's version needs that the original does not (its number, its source).
- "Why it worked" in the sheet is Grok's hypothesis. Keep that wording here until the DFB ledger confirms it.

### 2c. Hook bank

Hooks that came out of the swipe file, sorted by hook type, with the Reel link. Hook words are kept to the first line only. Used as a prompt for new hooks, never pasted into a script.

| Hook type | Hook words (first line only) | Link | Used by DFB? |
|---|---|---|---|

---

## 3. DFB ledger (own results)

One row per DFB Reel after the Analyst has numbers for it. Fill it when Carmen says how a Reel did, or after a DFB Analyst run. Numbers come from the Analyst's report or the Instagram pull, never from memory.

| Posted | Reel (first line) | Pattern used | Hook type | Length (s) | Views | Follows | Saves per 1,000 reached | Shares per 1,000 reached | Read |
|---|---|---|---|---|---|---|---|---|---|
| Nov 2026 | "Just hear me out on this one… the jean you'll keep seeing next year" | Withheld-answer trend Reel | Withheld answer | about 40 | about 12K in 24 hours | not recorded here | not recorded here | not recorded here | Best talking-head Reel so far, several times her usual views |

How to read the ledger: compare a pattern against **DFB's own median Reel**, not against the outside creators. Two Reels is the minimum before calling anything a result. Follows per Reel matter more than views for DFB, because the aim is the follower and the subscriber, not reach alone (the Analyst measures both).

---

## 4. Modes

- **Write Reels** (the normal use). SKILL.md, step 0 reads the brain before writing.
- **Update the brain.** Read the newest `Reels research` doc and the last 8 weeks of the swipe file, then add or revise rows in section 2b and 2c. Only patterns with two or more Reels. Commit the change to `main`.
- **Log results.** Carmen says how a Reel did, or the Analyst has just run: add or update rows in section 3, then say in one line which pattern is ahead and which has not been tried.
- **Brain check.** Carmen pastes her own script: run it against section 1, the three-layer check from SKILL.md and the data check. Do not rewrite it unless asked.
- **Hard feedback** (Carmen, 8 Dec 2026). Blunt, evidence-based feedback on every line she writes and a weekly "Hard feedback" section after each Scout run: see SKILL.md, "Hard feedback, every round and every week".
