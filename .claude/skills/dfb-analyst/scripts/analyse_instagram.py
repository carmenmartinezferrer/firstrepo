"""Join posts, insights and content-type labels, then print the comparison tables.

Usage:
    python3 analyse_instagram.py DATA_DIR [--since 2026-06-01]
Reads DATA_DIR/media.json + insights.json (from pull_instagram.py) and ../labels.json.
Writes DATA_DIR/instagram_post_by_post.csv and prints:
  - posts still missing a content type (label them first, see SKILL.md)
  - carousels by content type: reach, follows, follows/saves/shares per 1,000 reached
  - reels by content type: reach, saves/shares per 1,000, watch time
  - top posts by follows and by follow rate, top reels
  - day of week, UK time band, month
All percentages and rates are whole numbers.
"""
import csv, json, os, sys, statistics as st
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
LABELS = os.path.join(HERE, "..", "labels.json")
NAMES = {
    "trend_index": "Season trend index (Stop Calling Everything a Trend)",
    "catwalk_decode": "Single-show catwalk decode",
    "colour_story": "Colour story",
    "weekly_shifts": "Weekly 5 shifts",
    "brand_business": "Brand & business analysis",
    "personal": "Personal / career (Behind DFB)",
    "wearable_trend": "Wearable trend / what to buy",
    "pop_culture": "Pop culture & celebrity",
    "history": "Fashion history",
}
UK = ZoneInfo("Europe/London")


def num(x):
    return x if isinstance(x, (int, float)) else None


def med(v):
    v = [x for x in v if x is not None]
    return round(st.median(v)) if v else "-"


def per1k(rs, k):
    pairs = [(r["reach"], r[k]) for r in rs if num(r.get(k)) is not None and r["reach"]]
    R = sum(p[0] for p in pairs)
    return round(1000 * sum(p[1] for p in pairs) / R) if R else "-"


def build(data_dir):
    media = json.load(open(f"{data_dir}/media.json"))
    ins = json.load(open(f"{data_dir}/insights.json"))
    labels = json.load(open(LABELS)) if os.path.exists(LABELS) else {}
    rows = []
    for m in media:
        s = ins.get(m["id"], {})
        t = datetime.strptime(m["timestamp"][:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc).astimezone(UK)
        fmt = "Reel" if m.get("media_product_type") == "REELS" else (
            "Carousel" if m["media_type"] == "CAROUSEL_ALBUM" else "Image")
        reach = s.get("reach") or 0
        rows.append(dict(
            id=m["id"], date=t.strftime("%Y-%m-%d"), day=t.strftime("%a"), hour_uk=t.hour, format=fmt,
            content_type=NAMES.get(labels.get(m["id"]), "UNLABELLED"),
            first_line=(m.get("caption") or "").split("\n")[0][:120],
            reach=reach, views=s.get("views"), likes=s.get("likes"), comments=s.get("comments"),
            saves=s.get("saved"), shares=s.get("shares"),
            follows=s.get("follows") if fmt != "Reel" else None,  # API gives no follows for Reels
            profile_visits=s.get("profile_visits"),
            follows_per_1k_reach=round(1000 * s["follows"] / reach) if reach and num(s.get("follows")) is not None and fmt != "Reel" else None,
            saves_per_1k_reach=round(1000 * (s.get("saved") or 0) / reach) if reach else None,
            shares_per_1k_reach=round(1000 * (s.get("shares") or 0) / reach) if reach else None,
            avg_watch_s=round((s.get("ig_reels_avg_watch_time") or 0) / 1000) if fmt == "Reel" else None,
            link=m["permalink"]))
    rows.sort(key=lambda r: r["date"], reverse=True)
    with open(f"{data_dir}/instagram_post_by_post.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    return rows


def report(rows, since):
    un = [r for r in rows if r["content_type"] == "UNLABELLED"]
    if un:
        print(f"!! {len(un)} posts have no content type. Label them in labels.json, then rerun:")
        for r in un:
            print(f"   {r['id']}  {r['date']} {r['format']} | {r['first_line'][:80]}")
        print()
    W = [r for r in rows if r["date"] >= since]
    trial = [r for r in W if r["format"] == "Reel" and r["reach"] < 300]
    W = [r for r in W if r not in trial]
    feed = [r for r in W if r["format"] != "Reel"]
    reels = [r for r in W if r["format"] == "Reel"]
    print(f"Window: since {since}. {len(W)} posts ({len(feed)} feed, {len(reels)} reels). "
          f"{len(trial)} reels under 300 reach left out (likely trial reels or re-uploads).\n")

    print("== FEED (carousels + images) by content type ==")
    print("type | posts | median reach | median follows | total follows | follows/1k | saves/1k | shares/1k")
    out = []
    for code, name in NAMES.items():
        g = [r for r in feed if r["content_type"] == name]
        if g:
            out.append((name, len(g), med([r["reach"] for r in g]), med([r["follows"] for r in g]),
                        sum(r["follows"] or 0 for r in g), per1k(g, "follows"), per1k(g, "saves"), per1k(g, "shares")))
    tot = sum(o[4] for o in out) or 1
    for o in sorted(out, key=lambda o: -o[4]):
        print(" | ".join(map(str, o)), f"| {round(100 * o[4] / tot)}% of all follows")

    print("\n== REELS by content type (no follows: the API does not report them for Reels) ==")
    print("type | reels | median reach | saves/1k | shares/1k | median watch s")
    for code, name in NAMES.items():
        g = [r for r in reels if r["content_type"] == name]
        if g:
            print(name, len(g), med([r["reach"] for r in g]), per1k(g, "saves"), per1k(g, "shares"),
                  med([r["avg_watch_s"] for r in g]), sep=" | ")

    car = [r for r in feed if r["format"] == "Carousel"]
    print(f"\nCarousels: median reach {med([r['reach'] for r in car])}, saves/1k {per1k(car,'saves')}, shares/1k {per1k(car,'shares')}")
    print(f"Reels:     median reach {med([r['reach'] for r in reels])}, saves/1k {per1k(reels,'saves')}, "
          f"shares/1k {per1k(reels,'shares')}, median watch {med([r['avg_watch_s'] for r in reels])}s")

    print("\n== Top 15 feed posts by follows ==")
    for r in sorted(feed, key=lambda r: -(r["follows"] or 0))[:15]:
        print(f"  {r['date']} | {r['follows']} follows | {r['reach']} reach | {r['follows_per_1k_reach']}/1k | {r['content_type'][:26]} | {r['first_line'][:60]} | {r['link']}")
    print("\n== Best follow rate (reach 5,000+) ==")
    for r in sorted([r for r in feed if r["reach"] >= 5000], key=lambda r: -(r["follows_per_1k_reach"] or 0))[:10]:
        print(f"  {r['date']} | {r['follows_per_1k_reach']}/1k | {r['follows']} follows | {r['content_type'][:26]} | {r['first_line'][:60]} | {r['link']}")
    print("\n== Top 10 reels by reach ==")
    for r in sorted(reels, key=lambda r: -r["reach"])[:10]:
        print(f"  {r['date']} | {r['reach']} reach | {r['shares']} shares | {r['avg_watch_s']}s | {r['content_type'][:26]} | {r['first_line'][:60]} | {r['link']}")
    print("\n== Worst 10 feed posts by reach ==")
    for r in sorted(feed, key=lambda r: r["reach"])[:10]:
        print(f"  {r['date']} | {r['reach']} reach | {r['follows']} follows | {r['content_type'][:26]} | {r['first_line'][:60]} | {r['link']}")

    print("\n== Feed by day (posts, median reach, median follows) ==")
    for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]:
        g = [r for r in feed if r["day"] == d]
        print(f"  {d} | {len(g)} | {med([r['reach'] for r in g])} | {med([r['follows'] for r in g])}")
    print("\n== Feed by UK time (posts, median reach, median follows) ==")
    for a, b in [(0, 9), (9, 13), (13, 17), (17, 21), (21, 24)]:
        g = [r for r in feed if a <= r["hour_uk"] < b]
        print(f"  {a:02d}:00-{b:02d}:00 | {len(g)} | {med([r['reach'] for r in g])} | {med([r['follows'] for r in g])}")
    print("\n== Feed by month (posts, median reach, total follows) ==")
    mo = {}
    for r in feed:
        mo.setdefault(r["date"][:7], []).append(r)
    for m in sorted(mo):
        g = mo[m]
        print(f"  {m} | {len(g)} | {med([r['reach'] for r in g])} | {sum(r['follows'] or 0 for r in g)}")


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "."
    since = sys.argv[sys.argv.index("--since") + 1] if "--since" in sys.argv else "2026-06-01"
    report(build(d), since)
