"""Einzelne Steam-Screenshots in voller Auflösung laden: python steam_shot_voll.py <zielordner> <id> [id ...]"""
import os, re, sys, urllib.request

ziel = sys.argv[1]
os.makedirs(ziel, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0", "Accept-Language": "en"}
for fid in sys.argv[2:]:
    with urllib.request.urlopen(urllib.request.Request(
            f"https://steamcommunity.com/sharedfiles/filedetails/?id={fid}", headers=UA), timeout=30) as r:
        d = r.read().decode("utf-8", "replace")
    m = re.search(r'<a href="(https://images\.steamusercontent\.com/ugc/[^"]+)"[^>]*target="_blank"', d) or \
        re.search(r'(https://images\.steamusercontent\.com/ugc/\d+/[0-9A-F]+/)', d)
    if not m:
        print(fid, "kein Bild"); continue
    url = m.group(1).split("?")[0]
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        open(os.path.join(ziel, f"{fid}.jpg"), "wb").write(r.read())
    from PIL import Image
    print(fid, Image.open(os.path.join(ziel, f"{fid}.jpg")).size)
