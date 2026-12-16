# Substack stats for the DFB media kit

Substack has **no official API and no Claude connector**. The owner chose **A + B** (27 Sep 2026):
public data automatically, plus one Stats screenshot from her every 15 days. **Don't** ask for her
Substack session cookie: it gives full account access (publishing, settings, subscriber emails),
breaks often, and is against Substack's rules. She decided against it.

## Grok's weekly Substack exports (main source from 16 Dec 2026)

Substack's own exports land in **DFB > Inbox** (Drive folder `1yn5hJQy6o8zgYiRneoTp3OmvFiMHhNs0`), so the kit no
longer waits for a screenshot or an owner-reported number. The post stats come weekly from Grok's Data analyst
(1, 8 and 15 Dec 2026); the subscriber export has so far appeared on 30 Nov, 1 Dec and 16 Dec 2026, not weekly:
- `subscriber-export-<date>.csv`: Substack's full subscriber list. **It holds readers' emails and names.**
- `posts_stats_raw_unrounded_<date>.csv`: one row per post (email_recipients, open_rate, total_views, signups).

Every refresh:
1. Find the newest of each with `search_files` (`parentId = '1yn5hJQy6o8zgYiRneoTp3OmvFiMHhNs0'`, title contains
   `subscriber-export` / `posts_stats_raw_unrounded`, newest first) and download them with
   `download_file_content` into the scratchpad, **never into the repo**.
2. Run `python3 -I media-kit/read_substack_exports.py --subscribers <file> --posts <file> --asof <export date>`.
   It reads only Type, Country and Start date from the subscriber list and prints: subscribers (author
   excluded), paid subscribers, top countries, 90-day avg. open rate and views per post (plain means, whole
   numbers), the top newsletter of the last 90 days and the latest email recipients.
3. Delete the downloaded subscriber export straight after the run. Never print, quote, commit or upload
   any email, name or row from it.
4. Into the kit: `substack.tiles` subscribers, avg. open rate and avg. views/post; the current month's
   `substack.growth` bar (label it with the export date if the month isn't over); `substack.countries`;
   `stats_history.csv` (source "Substack subscriber export <date>"). Replace `substack.top` only if the new
   one has more views and the owner agrees.
5. If either export is older than 14 days, say so and keep the last values; don't guess.
6. Followers are in no export: keep the owner-reported value until she gives a new one. Latest: **15.5K Substack followers, reported by the owner on 16 Dec 2026** (was >12K).

Values on 16 Dec 2026 (subscriber export 16 Dec, post stats 15 Dec): 10,089 subscribers (44 paid); 90-day
open rate 28%, 3,847 views per post (19 posts); top newsletter of the last 90 days "Stop Calling Everything a
Trend: The Paris FW Colour Index", 5,193 views, 29% open rate; countries US 26%, GB 11%, IN 8%, FR 5%, AU 4%,
other 46%.

## A. Public data: `media-kit/fetch_substack.py`
- Needs `substack.com` and `thedatafashionbrief.substack.com` in the environment's allowed domains
  (these apply to new sessions only).
- `python3 media-kit/fetch_substack.py --dry-run --raw` prints posts and any public
  subscriber/follower counts, and saves the raw JSON to `media-kit/.substack_raw/` (git-ignored).
  **The first time, inspect the raw JSON** and fix the field names in the script if Substack uses
  different ones. It was written without network access and hasn't been run yet.
- Without `--dry-run`, it writes `media-kit/substack_posts.csv` (date, title, url, likes,
  comments, restacks).
- Public counts are often rounded ("7K+"). **Exact numbers come from B.**

## B. Stats screenshots from the owner (in Drive)
- Folder: **DFB / Media Kit / Substack stats**, Drive id `19Haium6oDIzEnvdBjz7t0zlHVTKUetWi`.
- She uploads a screenshot of her Substack dashboard **Stats** page (and, if she likes, the
  Subscribers page) around the 1st and 15th of each month.
- Find the newest one with Google Drive `search_files` (`parentId = '19Haium6oDIzEnvdBjz7t0zlHVTKUetWi'`,
  newest `createdTime`), then read it with `read_file_content` (images are supported).
- Take from it: **total subscribers, followers, open rate, views per post** (or total views ÷
  posts, if that's what's shown), and the top newsletter if visible. Write down the screenshot's
  date. If a number isn't visible, keep the last value and tell her which one was missing.
- If there's no screenshot newer than the last refresh, don't guess: keep the last values and remind her.

## Into the kit
- `data.json` → `substack.tiles`: followers, subscribers, avg. open rate, avg. views/post.
- `substack.growth`: add or replace the current month's bar with the exact subscriber count
  (`[MM/YY, number, label]`); month-on-month labels are computed automatically.
- `substack.top`: the top newsletter (views · open rate). Replace it only with a better, confirmed one.
- `stats_history.csv`: fill substack_subscribers and substack_followers for the refresh date.
- Current values (27 Sep 2026, reported by the owner): >12K followers, 7.3K subscribers,
  32.7% open rate, 2,193 avg. views/post.

## Substack's own CSV exports (best source, added 27 Sep 2026)
The owner can export these from her Substack dashboard into the same Drive folder:
- `thedatafashionbrief_emails_<date>.csv`: **daily total subscribers** (date,count). Take the
  last day of each month for the growth chart (**the chart starts at 01/26**, at the owner's request).
- `thedatafashionbrief_email_stats_<date>.csv`: one row per newsletter (title, post_date,
  audience, views, engagement_rate, signups, subscribes, estimated_value, open_rate). Kit:
  **avg. open rate and avg. views/post = plain means over posts from the last 90 days**; top
  newsletter = the most views.
- `..._growth_sources_<date>.csv`: daily visitors and new subscribers by traffic source. There's no
  personal data, but it's big, so summarise it with a subagent. It's not on the kit; it's useful
  for the owner (Notes bring ~48% of new subscribers).
- Substack **followers** aren't in any export: keep the owner-reported value (15.5K since 16 Dec 2026, was >12K) until she
  gives a new one.
- Values on 27 Sep 2026: 7,341 subscribers; 90-day open rate 27.7%, 3,125 views/post (all-time
  31.8% and 2,518); top newsletter "How To Break Into Fashion Data Analytics (The Honest Way)",
  4,014 views · 28.3% open rate. Month-ends: 01 27 · 02 521 · 03 2,843 · 04 4,107 · 05 5,694 ·
  06 6,002 · 07 6,333 · 08 6,978 · 27 Sep 7,341.
