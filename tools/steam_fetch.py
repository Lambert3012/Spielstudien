"""Steam-Rohdaten eines Spiels sichern: Store-Daten, Review-Zusammenfassung, Patchnotes.

Aufruf: python steam_fetch.py <appid> <zielordner>
Schreibt steam_appdetails.json, steam_reviews.json, steam_news.json, steam_patchnotes.md, steckbrief.md
"""
import json, os, re, sys, urllib.request, gzip, html

UA = {"User-Agent": "Mozilla/5.0", "Accept-Encoding": "gzip"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            data = gzip.decompress(data)
    return json.loads(data.decode("utf-8"))


def strip(t):
    t = re.sub(r"<br\s*/?>|</p>|</li>", "\n", t or "")
    t = re.sub(r"\[/?[a-z0-9*]+[^\]]*\]", "", t)  # BBCode
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"[ \t]+", " ", html.unescape(t)).strip()


def main(appid, out):
    os.makedirs(out, exist_ok=True)
    det = get(f"https://store.steampowered.com/api/appdetails?appids={appid}&l=german")
    json.dump(det, open(os.path.join(out, "steam_appdetails.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    g = det[str(appid)]["data"]
    try:  # Steam leitet diesen Endpunkt teils auf die Startseite um (302) -> optional
        rev = get(f"https://store.steampowered.com/appreviews/{appid}?json=1&language=all&purchase_type=all&num_per_page=20&filter=all")
        json.dump(rev, open(os.path.join(out, "steam_reviews.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    except Exception:
        n = g.get("recommendations", {}).get("total", 0)
        rev = {"query_summary": {"total_reviews": n, "total_positive": 0, "review_score_desc": "Review-API gesperrt, nur Empfehlungen"}, "reviews": []}
    news = get(f"https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid={appid}&count=60&maxlength=0")
    json.dump(news, open(os.path.join(out, "steam_news.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    items = [n for n in news["appnews"]["newsitems"] if n.get("feedname") == "steam_community_announcements"]
    with open(os.path.join(out, "steam_patchnotes.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# Ankündigungen/Patchnotes {g['name']} ({len(items)})\n\n")
        for n in sorted(items, key=lambda x: x["date"]):
            import datetime
            d = datetime.datetime.fromtimestamp(n["date"], datetime.timezone.utc).strftime("%Y-%m-%d")
            f.write(f"## {d} – {n['title']}\n\n{strip(n['contents'])}\n\n")
    q = rev["query_summary"]
    pos = round(100 * q["total_positive"] / max(1, q["total_reviews"])) if q["total_positive"] else "?"
    with open(os.path.join(out, "steckbrief.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# {g['name']} – Steckbrief (Steam, automatisch)\n\n")
        f.write(f"- AppID {appid} · Release {g.get('release_date', {}).get('date')} · Preis {g.get('price_overview', {}).get('final_formatted', 'gratis/–')}\n")
        f.write(f"- Entwickler {', '.join(g.get('developers', []))} · Publisher {', '.join(g.get('publishers', []))}\n")
        f.write(f"- Reviews {q['total_reviews']} ({pos} % positiv, {q['review_score_desc']})\n")
        f.write(f"- Genres {', '.join(x['description'] for x in g.get('genres', []))}\n")
        f.write(f"- Kategorien {', '.join(x['description'] for x in g.get('categories', []))}\n")
        f.write(f"- Plattformen {', '.join(k for k, v in g.get('platforms', {}).items() if v)} · Ankündigungen {len(items)}\n\n")
        f.write("## Kurzbeschreibung\n" + strip(g.get("short_description")) + "\n\n")
        f.write("## Beschreibung\n" + strip(g.get("detailed_description")) + "\n\n")
        f.write("## Mindestanforderungen\n" + strip((g.get("pc_requirements") or {}).get("minimum", "")) + "\n\n")
        f.write("## Hilfreichste Reviews (Auszug)\n")
        for r in rev.get("reviews", [])[:20]:
            txt = strip(r["review"]).replace("\n", " ")[:400]
            h = round(r["author"].get("playtime_forever", 0) / 60, 1)
            f.write(f"- [{'+' if r['voted_up'] else '−'} · {h} h · {r['language']}] {txt}\n")
    print(g["name"], q["total_reviews"], pos, "%", len(items), "Ankündigungen")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
