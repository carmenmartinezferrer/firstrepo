"""Read the Substack exports Grok saves to Drive (DFB > Inbox) and print the media kit's Substack numbers.

    python3 -I media-kit/read_substack_exports.py --subscribers <subscriber-export-*.csv> --posts <posts_stats_raw_unrounded_*.csv> [--asof YYYY-MM-DD] [--json out.json]

Inputs (download the newest of each from DFB > Inbox, folder 1yn5hJQy6o8zgYiRneoTp3OmvFiMHhNs0, into a temp
folder outside the repo; never commit them):
- subscriber-export-<date>.csv: Substack's subscriber list. It holds readers' emails and names, so this script
  reads only Type, Country and Start date, never prints or saves anything personal, and the file must be
  deleted after the run.
- posts_stats_raw_unrounded_<date>.csv: one row per post (email_recipients, open_rate, total_views...),
  saved weekly by Grok's Data analyst.

Prints: subscribers (current list, author excluded), paid subscribers, top countries, avg. open rate and avg.
views per post over the last 90 days (plain means, as the kit defines them), the top newsletter by views, and
the subscriber count to use for the current month's growth bar. Followers are not in any export: keep the
owner-reported value.
"""
import argparse
import csv
import json
import sys
from collections import Counter
from datetime import date, timedelta


def pct(s):
    s = (s or "").strip().rstrip("%")
    return float(s) if s else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--subscribers", required=True)
    ap.add_argument("--posts", required=True)
    ap.add_argument("--asof", default=date.today().isoformat())
    ap.add_argument("--json")
    a = ap.parse_args()
    asof = date.fromisoformat(a.asof)

    with open(a.subscribers, newline="", encoding="utf-8") as f:
        rows = [{"type": (r.get("Type") or "").strip(), "country": (r.get("Country") or "").strip()}
                for r in csv.DictReader(f)]
    subs = [r for r in rows if r["type"].lower() != "author"]
    paid = sum(1 for r in subs if r["type"] and not r["type"].lower().startswith("free"))
    known = [r["country"] for r in subs if r["country"]]
    top = Counter(known).most_common(5)
    countries = [[c, round(100 * n / len(known))] for c, n in top]
    countries.append(["Other", 100 - sum(p for _, p in countries)])

    with open(a.posts, newline="", encoding="utf-8") as f:
        posts = list(csv.DictReader(f))
    cutoff = asof - timedelta(days=90)
    recent = [p for p in posts if p.get("date") and cutoff <= date.fromisoformat(p["date"][:10]) <= asof]
    opens = [pct(p["open_rate"]) for p in recent if pct(p["open_rate"]) is not None]
    views = [int(p["total_views"]) for p in recent if (p.get("total_views") or "").isdigit()]
    best = max(recent, key=lambda p: int(p["total_views"]) if p["total_views"].isdigit() else -1) if recent else None

    out = {
        "asof": a.asof,
        "subscribers": len(subs),
        "paid_subscribers": paid,
        "countries_pct_of_known": countries,
        "countries_known_share": round(100 * len(known) / len(subs)) if subs else 0,
        "posts_last_90_days": len(recent),
        "avg_open_rate_90d": round(sum(opens) / len(opens)) if opens else None,
        "avg_views_per_post_90d": round(sum(views) / len(views)) if views else None,
        "top_newsletter_90d": {"title": best["title"], "views": int(best["total_views"]),
                               "open_rate": round(pct(best["open_rate"]))} if best else None,
        "latest_email_recipients": int(posts[0]["email_recipients"]) if posts and posts[0]["email_recipients"].isdigit() else None,
    }
    print(json.dumps(out, indent=1, ensure_ascii=False))
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    sys.exit(main())
