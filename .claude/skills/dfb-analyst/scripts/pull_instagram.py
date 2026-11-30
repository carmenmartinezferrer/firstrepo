"""Pull every Instagram post, its insights and account-level data for @thedatafashionbrief.

The Instagram token is injected by the environment proxy for graph.instagram.com,
so no key is needed here. Usage:
    python3 pull_instagram.py OUT_DIR
Writes OUT_DIR/media.json, insights.json, account.json.
"""
import json, os, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

BASE = "https://graph.instagram.com"
FEED_METRICS = "reach,views,saved,shares,total_interactions,likes,comments,follows,profile_visits"
REEL_METRICS = "reach,views,saved,shares,total_interactions,likes,comments,ig_reels_avg_watch_time"


def get(url):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            body = e.read().decode()[:300]
            if e.code >= 500 and attempt < 2:
                time.sleep(2); continue
            return {"error": body}
        except Exception as e:  # network blips
            if attempt < 2:
                time.sleep(2); continue
            return {"error": str(e)}


def media_list():
    fields = "id,caption,media_type,media_product_type,timestamp,permalink,like_count,comments_count"
    url, out = f"{BASE}/me/media?fields={fields}&limit=100", []
    while url:
        page = get(url)
        if "error" in page:
            sys.exit(f"Instagram API error: {page['error']}\nIf it says the token is invalid or expired, "
                     "Carmen renews it (Meta developer app) and saves it in the environment's Network secrets "
                     "for graph.instagram.com as 'Bearer <token>'.")
        out += page.get("data", [])
        url = page.get("paging", {}).get("next")
    return out


def insights(m):
    metrics = REEL_METRICS if m.get("media_product_type") == "REELS" else FEED_METRICS
    r = get(f"{BASE}/{m['id']}/insights?metric={metrics}")
    if "error" in r:  # older posts reject some metrics: fall back one by one
        vals = {}
        for k in metrics.split(","):
            x = get(f"{BASE}/{m['id']}/insights?metric={k}")
            if "data" in x and x["data"]:
                vals[k] = x["data"][0]["values"][0]["value"]
        return m["id"], vals
    return m["id"], {d["name"]: d["values"][0]["value"] for d in r.get("data", [])}


def account():
    a = {"profile": get(f"{BASE}/me?fields=username,followers_count,follows_count,media_count")}
    for b in ["country", "age", "gender", "city"]:
        a["demo_" + b] = get(f"{BASE}/me/insights?metric=follower_demographics&period=lifetime"
                             f"&timeframe=this_month&metric_type=total_value&breakdown={b}")
    now = int(time.time()); since = now - 30 * 86400
    a["totals_30d"] = get(f"{BASE}/me/insights?metric=reach,views,accounts_engaged,total_interactions"
                          f"&period=day&metric_type=total_value&since={since}&until={now}")
    return a


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    media = media_list()
    with ThreadPoolExecutor(8) as ex:
        ins = dict(ex.map(insights, media))
    json.dump(media, open(f"{out}/media.json", "w"))
    json.dump(ins, open(f"{out}/insights.json", "w"))
    json.dump(account(), open(f"{out}/account.json", "w"))
    print(f"{len(media)} posts, insights for {sum(1 for v in ins.values() if v)}, saved to {out}")
