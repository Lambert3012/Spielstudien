"""Öffentliche Steam-Community-Screenshots eines Spiels sammeln (ohne Login).
python steam_screenshots.py <appid> <zielordner> [max_seiten=40] [breite=1024]
Schreibt <ziel>/index.tsv (id, titel, datei) und lädt die Bilder (Vorschau in gewählter Breite).
Danach mit kontaktbogen.py zu Übersichten zusammenfassen."""
import html, os, re, sys, time, urllib.request

sys.stdout.reconfigure(encoding="utf-8")
app, out = sys.argv[1], sys.argv[2]
maxp = int(sys.argv[3]) if len(sys.argv) > 3 else 40
breite = int(sys.argv[4]) if len(sys.argv) > 4 else 1024
os.makedirs(out, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0", "Accept-Language": "en"}
gesehen = {}
for filt in ("toprated", "mostrecent"):
    for p in range(1, maxp + 1):
        url = (f"https://steamcommunity.com/app/{app}/homecontent/?screenshotspage={p}&numperpage=50"
               f"&browsefilter={filt}&appHubSubSection=2&l=english&p={p}")
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                d = r.read().decode("utf-8", "replace")
        except Exception as e:
            print("Seite", filt, p, "Fehler", e); break
        neu = 0
        for m in re.finditer(r'data-publishedfileid="(\d+)">(.*?)apphub_CardContentTitle[^>]*>(.*?)</div>', d, re.S):
            fid, block, titel = m.group(1), m.group(2), html.unescape(re.sub("<[^>]+>", "", m.group(3))).strip()
            img = re.search(r'apphub_CardContentPreviewImage" src="([^"?]+)', block)
            if fid in gesehen or not img:
                continue
            gesehen[fid] = (titel, img.group(1)); neu += 1
        print(filt, "Seite", p, "neu", neu, "gesamt", len(gesehen), flush=True)
        if neu == 0:
            break
        time.sleep(1)
with open(os.path.join(out, "index.tsv"), "w", encoding="utf-8") as f:
    f.write("id\ttitel\tdatei\n")
    for fid, (titel, img) in gesehen.items():
        datei = f"{fid}.jpg"
        ziel = os.path.join(out, datei)
        if not os.path.exists(ziel):
            try:
                req = urllib.request.Request(f"{img}?imw={breite}&ima=fit&impolicy=Letterbox&letterbox=false", headers=UA)
                with urllib.request.urlopen(req, timeout=30) as r:
                    open(ziel, "wb").write(r.read())
            except Exception as e:
                print("Bild", fid, "Fehler", e); datei = "-"
        f.write(f"{fid}\t{titel}\t{datei}\n")
print("fertig", len(gesehen), "Screenshots")
