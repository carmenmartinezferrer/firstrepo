---
name: dfb-weekly-shifts
description: Builds Carmen's weekly "5 shifts in fashion" pack for The Data Fashion Brief (DFB) from the past week's fashion-business newsletters (BoF, Vogue Business, WWD, Retail Dive, Puck's Line Sheet, Modem Online, Modaes, All Things Fashion Tech) plus her own recent Substack posts, and saves it to Google Drive. One Google Doc with three copy-paste pieces - a Substack section (5 shifts, briefly explained), an Instagram carousel ("I'm a fashion data analyst. These are the 5 shifts I'm seeing in fashion right now"), and a Reel script. Use it for the Sunday scheduled run and whenever she asks for the weekly shifts, weekly briefing, "this week in fashion data", the five shifts, the shifts carousel or the weekly reel, even if she doesn't name the skill.
---

# DFB Weekly Shifts

Carmen is a fashion data analyst. Every week she posts the same three things, built from the same five shifts:

1. **Substack**: "This Week in Fashion Data", with 5 shifts, each briefly explained.
2. **Instagram carousel**: "I'm a fashion data analyst. These are the 5 shifts I'm seeing in fashion right now." One shift per slide, one or two sentences.
3. **Instagram Reel**: a spoken version of the same 5 shifts.

She copies and pastes the output. She doesn't want to edit it, so all three pieces have to be finished and publishable as written: right length, right voice, no notes to self inside them, and no placeholders. Anything that is only for her (sources, caveats, what nearly made the list) goes in a separate section at the bottom of the doc.

## 1. Research the week (past 7 days)

### Gmail first (her inbox is the best source for these)

| What | Gmail query |
|---|---|
| Vogue Business | `from:vogue@mail.vogue.com newer_than:8d` |
| All Things Fashion Tech | `from:allthingsfashiontech@substack.com newer_than:8d` (skip the "Job Board" issues) |
| The Business of Fashion | `from:businessoffashion.com newer_than:8d` |
| **Carmen's own posts** | `from:thedatafashionbrief newer_than:15d` (her sections send from `thedatafashionbrief+trends@substack.com` and `thedatafashionbrief+behind-the-fashion-data@substack.com`) |

Search results only show previews, so open the relevant threads with `get_thread` (`PLAIN_TEXT`) before using them. If Gmail errors or asks to re-authenticate, carry on with web search for every source, and say so in the "Behind the scenes" section and in the final report. Never skip the disclosure.

### The web, for all eight outlets

Search each outlet's coverage from the past 7 days, even when Gmail worked for it: BoF, Vogue Business, WWD, Retail Dive (fashion only), Puck's Line Sheet (Lauren Sherman), Modem Online, Modaes, All Things Fashion Tech. Use WebSearch, because WebFetch is blocked for several of these domains (substack.com, fashionunited). If an outlet published nothing relevant that week, skip it. Don't force it.

### The wider press (every week, after the eight outlets)

The eight outlets miss things. Run a second sweep of the past 7 days across: Bloomberg, Reuters and the FT (all paywalled, so search for their figures as quoted by others), Jing Daily (China), FashionNetwork, the UK trade press (Drapers, Retail Gazette, TheIndustry.fashion), Glossy / Modern Retail, and the week's company results releases (search "<company> Q3 results" for whoever reported). One search per outlet is enough. Carmen asked for this after a week when the eight outlets missed the FT's €251bn luxury market-value figure and the Birkin resale premium shrinking.

Also use this sweep to **check earlier shifts**: if new data contradicts something a previous pack said (a premium that was "stable" is now falling), that correction is itself a shift candidate, and say so in the copy.

### Don't repeat last week

Find last week's doc in the Drive folder (section 4) and read it with `read_file_content`. Don't reuse a shift unless there is genuinely new data, and if there is, lead with what's new.

## 2. Pick the five shifts

Exactly **5**. The series name is **shifts**, never "signals".

**A shift is a change in behaviour, not a reading of one event.** Test every shift line: does it describe something now true of the industry or the customer that wasn't before? "The hire is the tell" fails. "A creative director no longer gets time to build" passes. "The Chinese shopper hasn't stopped buying, she has moved down the price ladder" passes. If the line only explains this week's news, it isn't the shift yet; keep asking what changed.

**Pick by the shift, not by the news (Carmen, 20 Dec 2026: "these are not shifts, they are news").** On 20 Dec the five were chosen by how big the week's events were (Inditex passing LVMH, Nike's quarter, the Armani sale), the headlines named the event, and the shift was squeezed into the last line. Carmen rejected the pack. The order of work is: list the week's candidate stories (10 to 15), write the one-sentence shift for each (what is now true of the industry or the customer that wasn't before), rank the shifts by how much of the industry they change (every luxury house's plan beats one company's quarter, one company's quarter beats one store opening), pick the top five, and only then write the headline, which states the shift, and the proof line, which is this week's news with the number. Put the whole ranked list, with the one-line shift for each candidate and why the rest were left out, in Behind the scenes under "The week's shifts, ranked": Carmen asked to see it. A story with no shift behind it (a flagship opening, a sub-brand revival, a fund's return) is news and stays out, however big it is.

**Hot and a shift, both at once (Carmen, 20 Dec 2026).** Start from Scout's "Hot topics this week" (the 3 to 5 the industry is actually talking about) and keep the ones with a change in behaviour behind them. A hot topic with no shift (on 20 Dec, Louis Vuitton's 40,000 square foot Hong Kong store: one opening, no sales data) is out however much it is being shared. A shift nobody is talking about (on 20 Dec, Quince doubling its share of rich households' clothing spend) is for another week, unless the pack would otherwise be short of real shifts; then it goes in, in last place, and Behind the scenes says why. When a hot topic and a quieter shift compete for the last slot, the shift wins only if it carries a this-week number.

**Reference set (8 Nov 2026, as Carmen stated them after the carousel review).** Match this level:
- Kering: a creative director no longer gets time to build. Vaccarello had ten years, McGirr three, Piccioli under eighteen months. Kering gives a vision 18 months to sell, then buys back the one that did (Rose worked with Demna at Balenciaga 2015 to 2018).
- American brands: the Chinese shopper hasn't stopped buying, she has moved down the price ladder. The growth now goes to $200, not €2,000.
- Hand-drawn Christmas: the customer craves things that took effort to make. It's the same pull behind the 80s nostalgia and maximalism. Loewe got there first (three Ghibli capsules, 2021 to 2023).
- Closures: the middle has no cushion left. Depend on one distributor or on footfall and you're one partner away from closing.
- Spain: the brands grew up abroad, so the Spanish shopper is now the customer they can most afford to lose.

Each names who changed (a group, a shopper, a market), what they now do, and the number that proves it. Don't reuse these lines in later weeks unless the story genuinely moves on; use them as the bar.

A shift qualifies when it has all three:
- **A pattern**: more than one source, company or data point points the same way. Name the category-level pattern, not just the company ("fast fashion is getting regulated", not "Shein's IPO").
- **A hard number or a named quote**: a percentage, a euro or dollar figure, a share, a date.
- **An angle**: a real reading of what it means, not a summary of the news.

**Recap her own posts.** Carmen's own data counts as a source. If she published a finding in the last two weeks (a colour index, a denim share, a trend count), one shift can come back to it (two at most), ideally tied to this week's news ("I tracked X on the runway, and this week Y happened"). Write those in first person ("my Paris colour index found…"). Use only the numbers that are in her post.

Order the five from sharpest to softest for the Substack version. The Reel reorders them (section 3.3).

**Never invent or round a number.** DFB's credibility is the whole brand. If a shift needs a number you can't verify, drop the shift and pick another.

**Percentages are whole numbers, everywhere** (Carmen, 29 Nov 2026, following the CLAUDE.md rule): round to the nearest whole number in the Substack text, the caption, the carousel slides and the charts (27.6% becomes 28%, 13.4% becomes 13%). "Never round" above means never change what a number says; rounding a percentage to a whole number for print is the house style, and the exact figure stays in Behind the scenes and the speaker notes. A 0 is written "0%", never "+0%".

**Never infer a price from a neighbouring measure.** If the shift claims a premium, a discount or "the money went to X", the copy must carry the price of X itself, from a named source. A search spike is not a price, a listings count is not a price, and another house's archive price is not this house's price. On 15 Nov 2026 the first draft said the resale premium sat on the archive and not on Blazy's new Chanel, because it had Blazy searches and other houses' archive prices but no Blazy price; Fashionphile had his bags at 13-15% above retail, and the shift was the opposite. Carmen caught it. If the price for the thing you are claiming about doesn't exist, say so in Behind the scenes and claim less.

## 3. Write the three pieces

### Voice (all three pieces)

- **Thesis first.** The opening line is the claim, and the number comes in the first or second sentence.
- **Direct, no hedging.** Say what it means.
- **"The customer" or "the consumer", never "she" or "her" for the shopper.** Carmen asked for this on 23 Nov 2026. Rewrite the sentence rather than swap the pronoun.
- **A revision is never longer than the version it replaces.** When Carmen asks for a change, apply it and cut something else so the slide or paragraph ends up the same length or shorter. She flagged this twice.
- **End on a question or a provocation** (Substack shifts and the Reel close).
- **Spell out why it's news.** Don't lean on context the reader may not have. Write "Hermès was the one luxury house still growing through the slowdown. Not anymore", not "Even Hermès is slowing". Carmen asked for exactly this fix.
- **Name the measure and its scope.** A market index is not a company's sales: Acotex's figure is "fashion retail sales in Spain, the whole market", not "Inditex in Spain" or Mango's Spain sales. Write "the Spanish market". A region is not a country: "Asia excluding Japan" stays "Asia excluding Japan". Say what the number measures the first time you use it, and carry the publisher's own explanation when it gives one (Acotex blamed September 2026 on warm weather delaying autumn buying, October on uncertainty and shoppers waiting for Black Friday).
- **Concrete, checkable claims only.** No abstract aphorisms like "control is getting more expensive than growth": Carmen rejected exactly that kind of line. Every reading points at something specific.
- **Write like a person explaining the week, not like a slogan writer.** On 29 Nov 2026 Carmen said a pack "reads a bit AI". The tells she means: "not X, it is Y" constructions ("not strategy, inheritance"), a quotable metaphor at the end of every paragraph ("it moves where nobody can screenshot it", "the agent is in the queue"), three-beat lists for rhythm, headlines built as paradoxes, and "That is the new report by…" reveals. Instead: one fact per sentence, in the order it happened, with the plain verb ("ran a private sale", "fell 27.6%", "said it had run fewer promotions than planned"). A headline can be an ordinary sentence ("Luxury is discounting, just not in public"). One image per shift at most, and only if it is literally true. Read each paragraph aloud: if a line sounds like a caption, cut it.
- **Hyphens with spaces** ( - ), never em dashes. No bullet points inside a shift. No URLs in the copy.
- **Banned phrases:** "in the fashion industry", "it's important to note", "moreover", "furthermore", "additionally", "this raises questions about", "in today's landscape", "game-changer", and any meta-reference to "this article" or "this newsletter".
- British or American spelling: follow her recent posts.

### 3.1 Substack: "This Week in Fashion Data"

```
This Week in Fashion Data: 5 Shifts #DD/MM

Subtitle: <Under 160 characters, hard limit. Name the week's biggest names or themes, then what the reader gets. Count it.>

<Intro paragraph, first line of the post body, Carmen's standing text from 30 Nov 2026, used word for word, no list of the five shifts after it: "I'm a data strategist working in the fashion industry, and these are the five shifts I'm seeing in fashion this week, with the numbers behind each one. Every Monday I scrape the internet for you and, through my lens, pick the five shifts from the week in fashion that are worth knowing, so you can sip it with your coffee or prepare the key topics for the weeks ahead. The perfect catch-up to start your week.">

**1. <Headline sentence = the shift in plain words, bold, short. Example: "Americans spent their Christmas money on tech, and bought their clothes online.">** <The facts as a short story, in the order they happened, with the numbers and the cause in the same paragraph. Three or four sentences, 50-70 words.>

**The shift:** <one connected paragraph, 90-130 words: what changed, why it follows from the facts, what it means for brands and for the customer, Carmen's own view, then the closing question. Her earlier post on the subject linked on a phrase, one link at most.>

**2. …**
(through 5)
```

Each shift is two paragraphs, copied straight into Substack: the bold headline sentence followed by the facts in the same paragraph, then a **The shift:** paragraph (label in bold). Carmen set the story format on 23 Nov 2026 and asked for "the facts told as a clear and concise story that will lead their week", not a pile of clauses: one event per sentence, in the order it happened, nothing clever. Carmen's readers said the old version gave the facts but not the why or the shift; the explicit "The shift:" paragraph is the fix, and it is also what the carousel slide ends on. **No more than about 180 words per shift, both paragraphs together, and the whole post under about 800 words** (Carmen, 29 Dec 2026: "it needs to be short!!"). Cut rather than pad.

**The Why paragraph is gone (Carmen, 29 Dec 2026).** The 27 Dec pack had headline, body, chart, Why, shift for every point, and she found it "insanely long" and the Why "padding": each Why repeated the body in softer words. The cause now goes in one sentence of the body ("prices are still far higher than three years ago, so most people had money for one big present, and it was a phone") and the meaning goes in the shift paragraph. Headline, body, chart, shift is the rhythm; a fifth block makes it a report.

**The shift paragraph is one connected argument, written like a newspaper paragraph in her voice (Carmen, 29 Dec 2026: "the phrases do not connect with themselves", "write it like a professional New York Times paragraph without losing my voice").** She rejected three versions of the Kering shift that were correct lists of facts (the writedown, the ten-year low, the options) with no thread between them, and asked "what does this mean for brands and the customer?". The version she kept runs: the problem (Kering's problem is Gucci, more than half of its profit and shrinking for two years), the plan (Valentino was bought so a second, growing brand would buy time to repair the first), the collapse (that logic collapsed this week: investors now value the whole group on Gucci alone), the rule (a luxury group can no longer buy a new house to cover a weak one, so Gucci has to sell again on its own), the proof from her own work (two weeks ago I showed that people had already stopped visiting its stores), what it means for the customer ("I think that is good news, because a Gucci that has to prove itself will work harder to win them back in 2027, with new product and fewer price rises"), the loose end (Kering may still have to buy the other 70% in 2028 and 2029) and the question. Each sentence has to follow from the one before ("so", "because", "which is why"); if a sentence could be moved without anyone noticing, it is a list, not an argument. Opinion is welcome and marked as hers ("I think", "I do not think cheaper bags are the fix either"); it goes inside the shift paragraph, never in a separate block. Name the company before "its": "so Kering's shares are at a ten-year low", she asked "the shares of what" when it said "the shares". One link to her earlier work per shift, on a phrase; she had me drop a second link in point 1 because it diluted the point. When a shift is about a market rather than a brand (Louis Vuitton cutting prices because China's luxury market shrank two years running), the chart shows the market (Bain's year-on-year series), not the brand's price index, and the shift says what the sector has to do ("the real work for 2027 is winning that customer back with a reason to pay beyond the logo").

**Whole numbers, no decimals (Carmen, 29 Nov 2026).** She went through the Post pack and rounded every figure: 5.9% became 6%, 27.6% became 28%, 13.4% became 13%, 8.5% became 9%, 3.8% became 4%, and in the caption 53.2% became 53%. Write whole percentages in the Substack body, the caption, the slides and the Substack charts. Keep a decimal only when the decimal is the story (a 0.3% forecast, a 1.7% that is being compared with 1.4%). Behind the scenes and the speaker notes keep the exact figures with their sources.

**Say the stage of a deal exactly (Carmen, 29 Nov 2026).** "L'Oréal moved on a 15% stake in Armani, the sale Giorgio Armani set out in his will" became, in her edit, "reports that a L'Oréal-led group is in talks for the 15% of Armani that Giorgio Armani's will says must be sold". Reported talks are "reports that X is in talks for"; a bid is a bid; agreed is agreed; closed is closed. Never write a talk as a move. And say what the will, the filing or the contract actually says ("the will says must be sold"), not a paraphrase that sounds more decided than the source. No "worth digging into" lines here: research ideas go in Behind the scenes.

**Carmen's edits to the 30 Nov article, now standing rules:**
- **Spell out every abbreviation the first time, with what the body is.** She asked "what's FTC?". Write "the FTC, the US consumer watchdog", "Authentic Brands Group (ABG), a licensing company", "comparable sales, the sales of stores open for more than a year". EU, UK, US and AI need nothing.
- **Say what a company is when it is not a household name, and which brands a group owns.** "Burlington is the owner of what???" Write "Burlington, the US off-price chain that sells brand-name clothes at a discount", "Abercrombie & Fitch, the group that owns Abercrombie and Hollister", "Urban Outfitters, the group behind Free People and Anthropologie". Group and brand in the same paragraph is confusing unless each is introduced once.
- **No "didn't X for A, X for B" contrasts.** "People didn't buy Shein for the brand, they bought it for the price" was flagged as "very AI". Say the one thing that is true: "Shein's European customer was there for the price."
- **The shift line says what the industry has to do differently, not only what the shopper did.** On Black Friday the behaviour (deals handled through AI agents, sales still up) is the news; the shift is that retailers now sell to two customers, the person and the agent, so product data, prices and stock have to be readable by the agent and the marketing budget moves with it. Her words: "retailers have to be more present in AI, they are selling to the customer and to AI as well." Test: does the shift line tell a brand or retailer what changes for them on Monday?
- **The headline sentence names who and when.** Her rewrite of shift 1: "The luxury brands that never do Black Friday were discounting the same week, just not in public" instead of "Luxury is discounting, just not in public".
- **Hedge intent you cannot prove.** Her edit: "luxury hasn't stopped discounting, but it seems it has stopped showing it". When the data shows the behaviour but not the motive, "it seems" or "it looks like" is the honest version. And prefer the plain verb: "Amazon is selling the Birkin", not "the Birkin is on sale on Amazon".
- **No shorthand that only works if the reader remembers an earlier paragraph.** "The stock has to go somewhere, so it goes to the people on the list" made Carmen ask "what do you mean by people on the list?": the list was the invitation list from two paragraphs up. Say the thing: "so it goes quietly to the customers already on the brand's mailing list", and "How long does a discount stay private once every customer has the invitation?" Each paragraph has to read on its own, because on Substack and in a carousel it often will be.
- **Say the direction, never a "level".** "Prices are still at post-Covid levels" made Carmen ask "does it mean up? down?". Write what moved, which way and since when: "brands put their prices up sharply during the pandemic years and have not brought them back down". The same goes for "dynamics", "environment", "momentum", "normalising": each hides whether the number went up or down, so replace it with the movement, and with the figure if the pack has a sourced one.
- **Every example in a shift line must show the same mechanism.** "The private sale is the new outlet, and Amazon is selling the Birkin" made Carmen ask how a discount can be quiet when Amazon is public. The Row discounting by invitation is the brand hiding its discount; pre-owned Birkins on Amazon are resellers discounting in public, Hermès never does. Two mechanisms in one line read as a contradiction. Either say how they differ ("the brands cut prices by invitation and leave the visible discount to the resale market") or keep the second example in the facts paragraph. A resale discount is never written as the brand discounting, and the facts say who is selling ("pre-owned Birkins from resellers").

End the Substack section with a `Tags` line: 6-8 Substack tags, comma-separated. Always include `Fashion`, `Luxury`, `Fashion Industry`, `Data`, `Retail`; then 2-3 tags for this week's biggest names or themes (a brand, a group, a market). Example: `Tags: Fashion, Luxury, Fashion Industry, Data, Retail, Kering, Dior, Inditex`.

The post title must survive an email subject line on a phone (about 45 characters), so keep the weekly title short and fixed, and put the week's hook in the subtitle. **The subtitle is under 160 characters, always**: Substack cuts it there. The first 90 characters are what shows in the inbox preview, so the hook goes first. Count the characters before saving (`printf '%s' "<subtitle>" | wc -m`) and write the count next to the label in the doc. The one-sentence summary of all five shifts is too long for a subtitle; it is the opening paragraph of the post. **The fixed title is "This Week in Fashion Data: 5 Shifts #DD/MM"** (Carmen's choice, first used on the 9 Nov 2026 post, 43 characters including the date). Only the date changes; use the publish date.

### 3.2 Instagram carousel: lead with the shift

A reader told Carmen the carousel was "talking about data points, not shifts". The Substack paragraphs explain each shift; the slides were listing numbers. The carousel carries the shifts, the Reel carries the numbers (3.3). They are not the same script.

```
Slide 1
I'm a fashion data analyst.
These are the 5 shifts I'm seeing in fashion right now.

Slide 2
1. <Headline = the shift in plain words WITH a brand or place people recognise in it, under about 45 characters, two lines at the template size: "Investors now back Zara over LVMH", "Nike shoppers now buy Alo, Vuori and On", "Armani picked L'Oréal over LVMH". What happened and the number go in the body.>
<Body: two sentences, about 30 words, what happened and who said it. Nothing the chart already shows.>
**<Shift line: one sentence, about 15 words, the "so what" of the Substack paragraph.>**
Chart: <2-3 numbers for native Canva bars or tiles, with source; mark the highlight>

… (slides 3-6 for shifts 2-5)

Slide 7 (Carmen's standing close from 30 Nov 2026, used word for word)
Every Monday, I scrape the Internet and pick, through my strategist lens, the 5 most important shifts in fashion
comment "News" for the long free format article

Caption
<The Instagram caption, Carmen's own format from 30 Nov 2026, used as written. Lines 1, 3 and 4 are word for word; only the shifts block and the week-specific hashtag change:

I'm a fashion data analyst, and every Monday I scrape the internet and pick, through my lens, the most important things happening in fashion, why they happened and what they mean.

<the five shifts, very briefly, one short line each, whole numbers, no arrows needed>

I wrote a long free format article on @substack where it's explained better. Comment NEWS and I'll send you the link.

Which ones are you seeing too??? Am I missing something?

#fashionbusiness #fashionnews #dataanalysis #<one hashtag for the week's biggest story, e.g. #blackfriday> #fashiondata

Nothing else: no "My take", no "Data:" line, no extra hashtags. Lowercase hashtags, five of them. The opening line is not optional and does not move: on 30 Nov two versions that opened with the lead fact were rejected. The Substack intro paragraph (3.1) is a different, longer text; do not swap one for the other.>
```

Rules:
1. **Headline = the shift, in plain words, not the news (Carmen, 20 Dec 2026).** The 29 Nov rule (headline = what happened, with the number) produced news headlines on 20 Dec ("Nike's China sales fell 32%, its shares hit a 2013 low", "Armani sold 15%: L'Oréal gets 10% and a board seat") and Carmen rejected the whole pack: "these are not shifts, they are news". The headline names who now does what differently: "Investors stopped waiting for luxury to recover", "Nike is losing to small brands at both ends", "Americans now spend the extra on secondhand, not new", "US luxury shoppers have left the department store", "Armani's perfume maker is now its shareholder". The body carries what happened and the number. Her 29 Nov test still applies: it has to make sense to someone who has not read the news this week, so no verdicts that need the story ("Black Friday happened on the phone" was rejected as "not descriptive enough"); a shift headline passes because it says who and what, in words a stranger can repeat. Under about 50 characters so it stays on two lines at 70px.

   **Two-part title test for the carousel (Carmen, 21 Dec 2026).** A shift headline with an abstract subject ("Investors have given up on a luxury comeback", "Small brands are taking Nike's customer") passed the shift test and still felt flat next to the news version ("Zara's owner is now worth more than LVMH"), and Carmen worried that going to the news version would let people say "that is not a shift". The answer is both at once: the title stays a shift (who now does what differently) and it names at least one brand or place people recognise, so it stops the scroll on Instagram. 20 Dec titles rewritten this way: "Investors now back Zara over LVMH", "Nike shoppers now buy Alo, Vuori and On", "Armani picked L'Oréal over LVMH"; "Americans now buy secondhand instead of new" already passed both halves and stayed; "US luxury has left the department store" became, in Carmen's own words, "Americans buy luxury from the brand, not from department stores". The Substack headline keeps its own form (shift, then the news as proof after the colon), because there the reader is already reading. The bold "The shift:" line on every slide still carries the full shift sentence, so the title can be short.

   **Five different subjects and verbs (Carmen, 20 Dec 2026: "you are repeating a lot shoppers and have stopped").** Read the five Substack headlines, the five slide titles and the five shift lines in a row before handing over. If two of them open with the same subject (shoppers, Americans, investors) or lean on the same verb ("have stopped", "no longer", "now buy"), rewrite one so each shift has its own actor and its own verb.
2. **Every slide ends on the shift line, in bold, introduced by "The shift:".** It is the "The shift:" sentence from the Substack paragraph, and it names a change in behaviour (section 2), never a reading of one event. "The shift: a creative director no longer gets time to build." "The shift: the Chinese shopper has moved down the price ladder." "The shift: the middle has no cushion left." "The shift: the Spanish shopper is now the customer Spanish brands can most afford to lose." It must work with the number covered up.
3. **Body = two sentences, about 30 words, plus the shift line of about 15 words (Carmen, 29 Nov 2026: "the description shorter as well, not a lot of text").** What happened and who said it, in the order it happened; no number the chart or tiles already show. The reference is @mirandadoesbrands' "signals" carousels: big plain headline, the evidence as the visual, one short paragraph, nothing else on the slide. Cut any sentence that is not what happened or the take.
4. **Never repeat the headline's idea as a number in the body.** That space is for the shift.
5. **List slides end on the pattern.** When a slide lists cases (closures, exits), the last bullet is "One pattern." plus the mechanism, not a fourth case. The weakest case moves to the Substack.
6. **Name the exception** when one case doesn't fit ("Loewe makes sense: three Ghibli capsules since 2021, it would have done this AI debate or not"). It makes the pattern credible.
7. **Chart line under every slide:** two or three numbers that can be drawn as native bars or tiles in Canva, each with its source, and the highlight marked. Only numbers that are in the Substack text or Behind the scenes.
8. **Like against like on every chart:** same region, same measure, same period. Ralph Lauren China +35% sits next to Louis Vuitton's Chinese clients down mid-teens (drawn at -15%, starred as "mid-teens"), not next to Gucci worldwide. Worldwide figures go in the body. **Never add an unconfirmed number to complete a chart**: a single-source figure stays off the chart even if it would make the bars line up.

9. **Slide order = shift order.** The template's pages are not in shift order (its page 2 held the five-bar chart, which suited shift 4 on 29 Nov), so after filling the pages reorder them with `reorder_page` and check the thumbnails page by page before saving. The 29 Nov export went to the Ready to post folder in template order the first time.
10. **The carousel ends on Carmen's close slide.** Added by her on 30 Nov 2026 as page 7 of the 29 Nov design: the Every Monday line and the "News" keyword call, white page, DFB logo. Since the weekly build copies last week's design, the close comes along; keep it as the last page, keep its text word for word, and export it as the last slide file.

11. **Explain it as a story, in words anyone would say out loud (Carmen, 6 Dec 2026: "its extremely AI... there are sentences that I don't understand, it needs to be explained as a story").** Each sentence is one thing that happened, said the way you would tell a friend: "Since July, every parcel under 150 euros coming into the EU pays 3 euros of duty. Temu and Shein have since lost 50% to 80% of their web visits in Europe." The shift line is the plain consequence, not a compressed image. Rejected on 6 Dec: "The shift: in the US mall the growth is in underwear and upstairs, and the brand in the middle stands still" (what is "upstairs"? which brand?). Accepted instead: "The shift: Americans are buying underwear and premium, and the mid-priced mall brand is stuck." Tells to cut: a noun standing in for a group ("the middle", "upstairs", "the agent"), a sentence that only makes sense if you know the Substack paragraph, a clever verb where a plain one exists ("stands still" for "is not growing"). Test: read the slide to someone who has not read the news this week; if they ask "what does that mean?", rewrite.
11b. **The shift line names who does what, with the actual words a shopper would use (Carmen, 7 Dec 2026).** She read "The shift: shoppers use AI to find the product and then buy it themselves, so brands need to be the answer the AI gives" and asked "what does this mean?". The fix that she approved and asked to be the standing language: "The shift: people now ask AI what to buy and then go and buy it themselves, so the brand the chatbot names is the one that gets the sale." The difference: "people ask AI what to buy" instead of "use AI to find the product", "go and buy it themselves" instead of "buy it themselves", "the brand the chatbot names gets the sale" instead of "brands need to be the answer the AI gives". Rules that follow: say who is doing the thing (people, the shopper, the brand), use the verb they would use (ask, buy, pay, name), and end on the consequence for the sale or the shopper, not on an instruction to brands. Name the tool by its category (AI, a chatbot) unless the source names the product: Adobe's number covers all AI sources, so "ChatGPT" was wrong and "AI" is right. When a line can be read two ways (she asked whether "the brand the chatbot names gets the sale" implied the others fail to convert), check the source for the fact that settles it and put that fact in the body if there is room: Adobe says AI-referred visitors converted 72% better than other visitors, so there is no conversion problem, the under 1% is the agent paying by itself.

12. **The title is the news, something striking that makes people stop scrolling (Carmen, 6 Dec 2026).** Not a category, not a theme, the actual event with the number: "Europe's Shein shoppers have moved to Vinted", "Gucci is cutting prices, while Zara keeps growing 8%", "Black Friday didn't save Spain: fashion sales fell 5%", "US mall: underwear up 18%, jeans down 1%". When Carmen has rewritten a title in the doc or the design, keep hers word for word and only renumber it. Two lines at the template size (about 45 characters); if it wraps to three, shorten the title, never the font.
13. **Body fits in four lines at 34px, shift line in two or three.** Longer bodies pushed the shift line into the chart on 6 Dec. After replacing text, read the returned `top` and `height` of the body and move the shift line (and the tiles or chart subtitle under it) down with `position_element` so there is a 20px gap, then check the thumbnail before committing.

**Check before handing over:** for each slide, cover the number. Can a reader still say what changed, for whom, and why it matters? If not, rewrite the headline or add the shift line.

### 3.2b What the weekly task does after the carousel (29 and 30 Nov 2026, all tested)

The scheduled task's own text drives these steps; this is what worked and what Carmen changed, so the run does not rediscover it.

**Carousel copy, latest rules (they live in dfb-data's dfb-carousel skill, rules 15 to 20; mirrored here because dfb-data's main may lag):** headline = what happened, with the number, under about 50 characters ("Shein's sales in Europe fell 28% after the EU parcel fee"); body two sentences, about 30 words, no number the chart shows; shift line about 15 words; whole numbers everywhere; group names when a brand shares its name ("the Abercrombie group", "Gap group"); periods in months ("August to October"), the fiscal label in the footnote; no "comps", "Q3", "revenue", "converted" on a slide; pages reordered into shift order with `reorder_page` before `commit` (the template's pages are not in shift order); re-read the design before every edit because Carmen edits between saves (on 29 Nov she rounded every chart value and changed a logo font while a transaction was open).

**Substack cover (Pinterest route, Carmen, 30 Nov and 7 Dec 2026; the task text is the spec).** The image comes from her Pinterest board page `https://uk.pinterest.com/user_ih0009/weekly-wrapped/` (uk.pinterest.com, www.pinterest.com and i.pinimg.com are on the environment's allowed hosts; plain `curl -sS -fL`). Do not rely on the board's RSS feed: on 6 Dec it listed 2 of the board's 10 pins. The page HTML carries every pin image as `https://i.pinimg.com/236x/xx/xx/xx/<hash>.jpg` (also 474x copies of the same hashes); de-duplicate by hash, download `originals/` and fall back to `736x/`, then look at each one (Read the file) and pick by mood against the lead shift. The page does not expose clean pin links, so log the board link and the image URL in "Cover images used" (DFB > Inbox, created 7 Dec 2026, one line per week) and skip any image already logged. **Start from last week's finished cover, not the template:** copy the most recent "DFB – Cover, <date>" in the archive folder (FAHZMJtvdZI), which carries Carmen's DFB icons (pink bars, pie, donut, line chart, bag, shoes) around the title, and change only the background photo: `create-upload-url` (one raw POST of the bytes, `Content-Type: application/octet-stream`, response `{"mediaId": ...}`), `update_fill` on the background rect (LBrqg7qNgW8Q6CKg in the 29 Nov and 6 Dec covers) and `crop_media` so the image box covers the 800 x 600 page (portrait image: width 800, height = 800 x image height / width, top = (600 - height) / 2, e.g. 900 x 1200 became 800 x 1067 at top -233). Title, byline, overlay and icons stay. `update_title` "DFB – Cover, <date>", commit, `move-item-to-folder` FAHZMJtvdZI, export PNG, save as `cover.png` in the week's Ready to post folder. Carmen asked for exactly this on 7 Dec ("the cover has to be like this and only change the pic") after the first 6 Dec cover was built from the bare template; the template (DAHcVkux650) is only the fallback when no earlier cover exists. The 6 Dec pick was the film camera and iced coffee flatlay for the Vinted lead shift, and Carmen then sent her own image (a trench coat, laptop and pink feather bag) with "swap for this image"; when she sends one, it replaces the board pick on the same cover (a webp has to be converted to jpg with ImageMagick `convert` before the upload), and the "Cover images used" line says it was her own image.

**Canva in the unattended run (learned 6 and 7 Dec 2026).** The session's worker restarts often during the Sunday run, and every restart drops any parallel tool calls that were in flight and, after a while, the open Canva transaction with every unsaved page in it: on 6 Dec a transaction with five filled slides expired before commit and the slides had to be redone the next morning. So: open the transaction, edit one page per call, and `commit` as soon as a page or two are right (reopen with `read-design` `open_transaction` for the next ones, the transaction id changes each time); keep at most two or three tool calls in flight per turn; never leave a filled transaction open across a long gap. `update_title` and `reorder_page` go in with a page edit. If Carmen changes the doc while the Canva work is pending (she swapped shifts 1 and 3 on 7 Dec via her main chat), re-read the doc before the next page and build from its current text; the main chat may also have written the Post pack already, in which case do not write a second one.

**Canva editing is now `edit-design-v2` (learned 13 and 14 Dec 2026).** The JSON `edit-design` tool was retired mid-run on 13 Dec; the replacement takes a `code` string (a JavaScript function body that calls macros such as `replace_text`, `format_text`, `move`, `resize`, `recolor`, `remove`, `update_fill`, `crop_media`, `update_title`, `reorder_page`, `replace_speaker_notes` and returns an `ops` array), and `read-design` with `open_transaction: true` returns the guide and a transaction id (`filter.fields` takes only design_metadata, page_metadata, design_content, thumbnails, presenter_notes). What held on 13 Dec: (1) `replace_text` returns the measured box, so cascade in the same call (shift top = body.bottom + 22, chart subtitle = shift top + shift.height + 36) instead of reading warnings back. (2) To keep "The shift: " bold and the sentence normal, pass `spans` and then `format_text` with `bounds: { index: 11, length: <sentence length> }` and `font_weight: "normal"` in the same call; the spans alone come back all bold. (3) Never pass `max_lines` on labels or subtitles, it shrinks the font (a 22 px label became 13 px); shorten the text or widen the box, then `format_text` `font_size` back to the template size. (4) `recolor` is refused on text, use `format_text` `color`. (5) The template's white backing rectangles behind charts (e.g. LB2ZH56HHDkwZY70, LBkrDzB6nJ6Rhry6) are invisible and trip every overlap warning, `remove` them. (6) Bar charts rebuild from the template's own bars: `resize` with `preserve_aspect_ratio: false`, then `move`; pick a px-per-point scale so the biggest bar is 200 to 250 px; labels in a row of 142 px boxes on 144 px centres do not overlap. (7) A commit is refused while warnings remain; `commit_despite_warnings: true` is only for the cover and close slides, where Carmen's full-bleed photo and icons overlap by design. (8) The build took one transaction per one or two pages, 13 edit calls in all, with no restart losses.

**Ready to post folder.** DFB > Ready to post > `YYYY-MM-DD`: `01-slide.png` to `06-slide.png` from `export-design` (download needs export-download.canva.com, allowed on the environment since 29 Nov), `chart-1.png` onwards from `scripts/substack_charts.py` in dfb-data, `cover.png`, and the Google Doc "Post pack" (title, subtitle, body with `[CHART n]` markers after the facts paragraph of each charted shift, tags, caption; upload as HTML through md_to_html.py so bold survives). Write each file once; if slides change after the export, replace the files rather than adding a second set (29 Nov ended with duplicates that had to be trashed).

**Carmen's comments on the 13 Dec pack, now standing rules (14 Dec 2026).** (1) **No source names in the Substack body.** Cut "Reuters analysed", "Circana, the US retail data company", "Gallup says", "BoF and McKinsey's", "Bloomberg reported", "by TheIndustry.fashion's arithmetic" and the like; state the fact plainly ("Location data for nearly 20 Gucci stores shows...", "One adult in nine in America now takes a GLP-1 drug"). A platform stays in the text only when it is the thing being measured (searches on Lyst, saves on Pinterest, card data). Every number still traces to a link: put a numbered **Sources** block at the bottom of the article, one entry per shift, each source named with its link, Carmen's own data marked "no public link". The source lines on the carousel slides stay as they are. (2) **Shift lines carry the history and the diagnosis**, not just the turn: for the GLP-1 story she wanted "after years of brands putting real work and money into size inclusivity... now it changes"; for Lululemon she wanted "the hero product is still good, the problem is that the brand has not found what sells around it" instead of "a hero product has a shelf life". Before writing a shift line, ask what the brands did for years that this number reverses, and whether the product or what surrounds it is the problem. (3) She reorders shifts by comment ("this shift goes second"): when that happens renumber the Substack body, the carousel slide titles and page order, the chart files (chart-n.png follows the new order) and the caption, and replace the exported slides and charts in the Ready to post folder rather than adding a second set. (4) Her comments arrive as inline text in the weekly doc, not as Google Docs comments: the Docs API returns no comments, so compare the doc text with the pack and look for " - ", "—" or "I would say" after a paragraph.

**Carmen's second round on the 13 Dec Post pack, now standing rules (14 Dec 2026).** (5) **Explain every piece of trade jargon the first time it appears**, in a few plain words inside the sentence: "missy sizes, the regular women's range up to about a US 16, roughly XS to XL", "a GLP-1 drug, the weight-loss injections sold as Ozempic, Wegovy and Mounjaro", "Torrid, the American plus-size clothing chain". If a reader outside the trade would ask "what is this?", say it. (6) **No aphorisms that sound written by a machine.** She struck "The customer is dropping a size, and the rail is following" and "a fashion search no longer starts with the brand name, it starts with the look" as "very AI". The tell is a neat two-clause mirror with an abstract subject (the customer, the rail, a search). Say what people actually do instead: "People are simply buying a size smaller than they did two years ago, and the shops are starting to stock for it", "people now type what they want to look like, not who makes it". On 21 Dec she struck three more from the slides with "explain it SIMPLER" and "sounds AI": a shift line that began "each house now gives a reason to..." and the phrase "earn the visit" (slide 2), and "Kering has lost its shop window" and "licensee" (point 4). Her replacements were the plainest version of the fact: "Nike shoppers now buy Alo, Vuori and On", "Americans buy luxury from the brand, not from department stores". When a shift line needs a metaphor or a trade word to work, it is not finished. (7) **Link her own work, on a phrase, not as a bare URL (Carmen, 28 Dec 2026: "instead of putting the link here link it to specific phrase").** Write the reference as a markdown link on the words that describe the earlier finding, `[Black Friday did not add sales, it moved them online](url)`, never `(url)` in brackets after the sentence; md_to_html.py turns it into a real hyperlink in the Google Doc, which survives the paste into Substack. The Sources block at the bottom keeps the plain URLs. When a shift is a topic she has already posted on, cite it in the body with the link: her earlier 5 Shifts post ("the drop I flagged in my 9 November analysis"), and her Instagram post or Reel on the subject in a short sentence after the shift line. Find the Instagram links through Metricool (brand 7118813, metrics IGPO03/IGPO06 for feed posts and IGRE03/IGRE06 for Reels, by date range) and the Substack link from the "Shareable assets" or "Stats for your post" email in Gmail; if neither turns up the link, leave "[PASTE LINK]" and say so, she will paste it. (8) She also comments inside the Post pack doc, not only the weekly doc: when she says "made some changes", compare both docs against the last uploaded text.

**Slide images come from Grok's Scout run (Carmen, 14 Dec 2026).** Claude cannot fetch press or stock photos (the session's network blocks them, and Pinterest search pages are empty without a browser), so from 14 Dec Scout's Saturday routine also saves 2 to 4 real photos per hot topic in DFB > Inbox > "Carousel images, week of <date>" (topic-1-a.jpg, topic-1-b.jpg, ...) and lists them with source links in the research doc. On Sunday, after the text is in, download the images for the five chosen shifts, upload each (`create-upload-url` + raw POST), and place them in the slide's image frames (`update_fill` + `crop_media` on the template's empty rects, or `add_image` where the layout has none, kept below the shift line and beside the chart as Carmen does by hand). Never AI images, never a photo that does not literally show the shift. If the folder is missing, leave the frames empty and list the images needed, as before. Carmen's own placements from 13 Dec are the reference: a 2 x 2 stagger of campaign shots beside the chart (GLP-1), four street-style cutouts behind the bars (searches), one product cutout under each bar label (Gucci bags), brand logo and flags above the bars (Lululemon).

**Carmen's carousel review of 14 Dec 2026, now the slide format.** (9) **The title carries the whole story or sparks curiosity**, two lines at the template size, no source names: "One in nine Americans is on Ozempic, plus sizes fell 6%", "Shoppers search for a look now, not a brand", "Luxury shoppers still pay full price, they just skip Gucci", "UK shoppers buy clothes more often, spend no more". A number-only title ("Searches by brand name fell 3%, by look rose 66%") is what she replaced. (10) **The body is two plain sentences with the numbers and no source names at all** (no "Circana counted", "Gallup says", "Reuters got", "Lyst says", "Barclays' card data"); the small source line at the bottom of the slide carries the attribution. A platform stays only when it is the thing measured ("Brand-name searches on Lyst fell 3%"). (11) If two sources sit in one body, say in words why they belong together; she asked "don't understand the link???" when Pinterest followed Lyst with only "is built the same way". (12) She works in the Canva itself: her edits land as changed text, inline notes typed into a text box, a new cover page with her own photo (then delete the old cover page), and charts nudged by hand, so re-read the design before touching it and keep her chart positions. list-comments returns nothing for these. (13) Animations she adds to slide images in Canva do not survive the PNG export (she asked on 21 Dec why they did not show after download): the Ready to post PNGs are still images, and an animated version needs a video or GIF export from Canva, which is her call and not part of the Sunday run.

**Carmen's edits to the 29 Nov Post pack, now standing rules:** every figure rounded to a whole percent, and "L'Oréal moved on a 15% stake in Armani" became "reports that a L'Oréal-led group is in talks for the 15% of Armani that Giorgio Armani's will says must be sold" (see 3.1).

### 3.3 Instagram Reel (about 45 seconds): keep the numbers

**The voice says the shift, the screen shows the number.** Each beat's voiceover is the shift line (the behaviour change), spoken plainly; the on-screen text carries that shift's number. **One spoken number in the whole Reel**, the hard stat, placed at the peak (the last beat before the close). Everything else is shown, not said. It does not reuse the carousel's slide copy.

Use the DFB Reels method from `.claude/skills/dfb-reels/references/formula.md`, section 3 (Master formula) and section 6 (three acts, rising attention peaks, every sentence has a job), adapted to a five-shift list:

- **Hook (0-3s):** "I'm a fashion data analyst, and these are the 5 shifts I'm seeing right now." Or a sharper tension-first line if the week has one. The on-screen hook text has to work with the sound off.
- **Five beats (about 7s each):** one spoken sentence or two per shift, the shift itself, with its number on screen. **Order them so the attention peaks climb**: the beat with the spoken hard stat goes last.
- **Close (last 3-5s):** one quotable line plus "follow for the data behind the drama" or a question to drive comments.
- 110-130 spoken words in total. Short sentences. No greeting.

Format it as a table: `Time | Voiceover | On-screen text`. Then the full read-through script and a 2-3 line caption.

### 3.4 Behind the scenes (for Carmen only, last section of the doc)

- **Sources per shift:** outlet plus headline or newsletter subject (no URLs needed).
- **Sources this week:** which of the eight outlets had usable material, whether Gmail was accessible, and which of her own posts were recapped.
- **Worth digging into:** one line per shift, a research or long-form angle she could take further (Substack deep dive or FashionUnited piece).
- **The week's shifts, ranked:** every candidate (10 to 15) as a one-line shift, biggest to smallest by how much of the industry it changes, the five chosen marked, and one clause on why each of the others was left out (Carmen, 20 Dec 2026).
- **Nearly made it:** 2-3 stories that didn't qualify, one line each.

## 4. Save to Google Drive

- **Folder:** "DFB / Weekly Briefings", folder ID `1OmNOBqzof3F_lMj-os1yI8UD2eIeD4xv`. If that ID fails, search Drive for `title = 'Weekly Briefings' and mimeType = 'application/vnd.google-apps.folder'`.
- **Title:** `DFB Weekly Shifts — Week of <DD Month YYYY>`, using the run's date (the Sunday).
- **Body:** in this order, with each heading on its own line: `SUBSTACK`, `CAROUSEL`, `REEL`, `BEHIND THE SCENES`.
- **Bold must survive**, because Carmen pastes the Substack section straight into the editor (bold headline sentence, bold "The shift:", bold shift line on each carousel slide). So the doc is uploaded as HTML, not plain text: write the pack as a scratch `.md` file (`# ` section, `## ` sub-heading, `**bold**`, `---` rule), convert it with `python3 .claude/skills/dfb-weekly-shifts/scripts/md_to_html.py pack.md pack.html` (one line per `<p>`, `**bold**` to `<b>`), get the file's sha256 with `sha256sum`, then call `create_file` with `parentId` = the folder, `contentMimeType: "text/html"`, `base64Content` as a file reference `sha256:<hex>:<absolute path>`, and **no** `disableConversionToGoogleType`. Drive converts the HTML into a native Google Doc with the bold intact (confirmed on the 22 Nov v6 doc).
- Fallback if the HTML upload errors: `contentMimeType: "text/plain"` with `textContent` (bold is lost, say so in the report). Don't pass `application/vnd.google-apps.document` as the content type together with content: Drive rejects that ("requires an external mime type").
- Before saving, write the full text to a scratch file, so nothing is lost if the Drive call fails.

## 5. Report

End with 3-4 lines:
- The doc link.
- The five shift headlines.
- Which outlets had usable content, and whether Gmail was accessible.
- Anything Carmen should check before posting (e.g. a number from a single source).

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
