#!/usr/bin/env python3
"""Pull Apple Music country charts and write importable tracklists.

No API key, no account, no paid tier. Apple publishes these charts as a public
marketing feed. Each track comes with a direct Apple Music link and artwork.

    python3 charts.py in                 # India, top 50, writes all three exports
    python3 charts.py us gb in --limit 25

Writes, for each country: <cc>.txt (tracklist), <cc>.csv (with artwork and links),
and <cc>.m3u (importable by most players). Stdlib only.
"""
import csv
import json
import sys
import urllib.request

FEED = "https://rss.applemarketingtools.com/api/v2/{cc}/music/most-played/{n}/songs.json"
UA = "apple-charts/1.0 (chart export)"


def fetch(cc, limit=50):
    url = FEED.format(cc=cc, n=limit)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.loads(r.read().decode("utf-8"))
    feed = data.get("feed") or {}
    rows = []
    for i, s in enumerate(feed.get("results", []), start=1):
        rows.append({
            "position": i,
            "title": s.get("name", ""),
            "artist": s.get("artistName", ""),
            "album": "",
            "released": s.get("releaseDate", ""),
            "genre": (s.get("genres") or [{}])[0].get("name", ""),
            "apple_url": s.get("url", ""),
            "artwork": (s.get("artworkUrl100") or "").replace("100x100bb", "300x300bb"),
        })
    return feed.get("updated", ""), rows


def write(cc, updated, rows):
    with open(cc + ".txt", "w", encoding="utf-8") as f:
        f.write("\n".join("%s - %s" % (r["artist"], r["title"]) for r in rows) + "\n")

    with open(cc + ".csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["position"])
        w.writeheader()
        w.writerows(rows)

    m3u = ["#EXTM3U"]
    for r in rows:
        m3u.append("#EXTINF:-1,%s - %s" % (r["artist"], r["title"]))
        m3u.append("%s - %s.mp3" % (r["artist"], r["title"]))
    with open(cc + ".m3u", "w", encoding="utf-8") as f:
        f.write("\n".join(m3u) + "\n")

    print("%s: %d tracks (feed updated %s)" % (cc, len(rows), updated or "unknown"))


def main(argv):
    """Parse `cc... [--limit N]` or `[--limit=N]`."""
    args, limit = [], 50
    rest = argv[1:]
    i = 0
    while i < len(rest):
        a = rest[i]
        if a == "--limit":
            if i + 1 >= len(rest):
                print("--limit needs a number", file=sys.stderr)
                return 2
            limit = int(rest[i + 1])
            i += 2
            continue
        if a.startswith("--limit="):
            limit = int(a.split("=", 1)[1])
        elif not a.startswith("--"):
            args.append(a)
        i += 1
    if not args:
        print(__doc__)
        return 1
    for cc in args:
        updated, rows = fetch(cc, limit)
        if not rows:
            print("%s: feed returned nothing, skipped" % cc)
            continue
        write(cc, updated, rows)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
