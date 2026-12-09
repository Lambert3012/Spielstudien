"""Steam-Guides eines Spiels auflisten: python steam_guides.py <appid> [seiten]
-> id | titel | autor (ohne Login, Browse-Seite sortiert nach 'toprated' und 'mostrecent')"""
import re, sys, html, urllib.request

sys.stdout.reconfigure(encoding="utf-8")
UA = {"User-Agent": "Mozilla/5.0", "Accept-Language": "en"}
app = sys.argv[1]
pages = int(sys.argv[2]) if len(sys.argv) > 2 else 3
seen = {}
for order in ("toprated", "mostrecent"):
    for p in range(1, pages + 1):
        url = (f"https://steamcommunity.com/app/{app}/guides/?browsefilter={order}"
               f"&browsesort={order}&p={p}")
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r:
            d = r.read().decode("utf-8", "replace")
        found = 0
        for m in re.finditer(r'filedetails/\?id=(\d+)".*?workshopItemTitle[^>]*>(.*?)<.*?'
                             r'workshopItemAuthorName[^>]*>(.*?)</div>', d, re.S):
            gid, title, author = m.group(1), html.unescape(m.group(2)).strip(), re.sub("<[^>]+>", "", m.group(3)).strip()
            found += 1
            if gid not in seen:
                seen[gid] = (title, author)
        if found == 0:
            break
for gid, (t, a) in seen.items():
    print(f"{gid} | {t} | {a}")
print(len(seen), "Guides")
