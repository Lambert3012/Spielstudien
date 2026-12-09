"""YouTube-Suche ohne Browser: python yt_search.py "suchbegriff" [...] -> id | titel | kanal | länge | aufrufe"""
import gzip, json, re, sys, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
UA = {"User-Agent": "Mozilla/5.0", "Accept-Language": "en", "Accept-Encoding": "gzip"}
seen = set()
for q in sys.argv[1:]:
    req = urllib.request.Request("https://www.youtube.com/results?search_query=" + urllib.parse.quote(q), headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        d = r.read(); d = gzip.decompress(d) if r.headers.get("Content-Encoding") == "gzip" else d
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", d.decode("utf-8", "replace"), re.S)
    def walk(o):
        if isinstance(o, dict):
            v = o.get("videoRenderer")
            if v and v["videoId"] not in seen:
                seen.add(v["videoId"])
                t = "".join(x["text"] for x in v.get("title", {}).get("runs", []))
                print(" | ".join([v["videoId"], t[:75], (v.get("ownerText", {}).get("runs") or [{}])[0].get("text", ""),
                                  v.get("lengthText", {}).get("simpleText", "-"), v.get("viewCountText", {}).get("simpleText", "-")]))
            for x in o.values(): walk(x)
        elif isinstance(o, list):
            for x in o: walk(x)
    if m: walk(json.loads(m.group(1)))
