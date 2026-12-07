"""YouTube-Vorschaubild-Leisten (Storyboards) eines Videos laden und nach Menü-/Kartenbildern durchsuchen.

Aufruf:
  python storyboard.py <video_id> <zielordner> [stufe=1]
Lädt alle Sprite-Bögen der Stufe (1 = 80x45, 10x10 je Bogen, i. d. R. alle 10 s bzw. Videolänge/N)
und schreibt <zielordner>/index.tsv mit Zeitstempel und Farbmerkmalen je Vorschaubild:
  dark   = Anteil dunkelgrauer, unbunter Pixel (typisch für UI-Paneele)
  orange = Anteil kräftig oranger Pixel
  green  = Anteil kräftig grüner Pixel
  bright = mittlere Helligkeit
Danach Kandidaten mit z. B. `awk -F'\t' '$3>0.45'` filtern und gezielt im Browser ansehen.
Bilder sind fremde Daten: in eigenem, leerem Ordner ablegen.
"""
import os, re, sys, gzip, urllib.request
from PIL import Image

UA = {"User-Agent": "Mozilla/5.0", "Accept-Language": "en", "Accept-Encoding": "gzip"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        d = r.read()
        return gzip.decompress(d) if r.headers.get("Content-Encoding") == "gzip" else d


def main(vid, out, level=1):
    os.makedirs(out, exist_ok=True)
    html = get(f"https://www.youtube.com/watch?v={vid}").decode("utf-8", "replace")
    spec = re.search(r'"playerStoryboardSpecRenderer":\{"spec":"([^"]+)"', html).group(1).replace("\\u0026", "&")
    parts = spec.split("|")
    base = parts[0]
    w, h, count, cols, rows, interval, name, sigh = parts[level + 1].split("#")
    w, h, count, cols, rows, interval = map(int, (w, h, count, cols, rows, interval))
    per = cols * rows
    sheets = (count + per - 1) // per
    step = interval / 1000 if interval else None
    lines = []
    for n in range(sheets):
        url = base.replace("$L", str(level)).replace("$N", name.replace("$M", str(n))) + "&sigh=" + sigh
        p = os.path.join(out, f"L{level}_{n:03d}.jpg")
        if not os.path.exists(p):
            open(p, "wb").write(get(url))
        im = Image.open(p).convert("RGB")
        for i in range(per):
            idx = n * per + i
            if idx >= count:
                break
            x, y = (i % cols) * w, (i // cols) * h
            c = im.crop((x + w // 10, y + 2, x + w - w // 10, y + h - 2)).resize((64, 36))
            px = list(c.getdata())
            N = len(px)
            dark = sum(1 for r, g, b in px if 28 < r < 75 and 28 < g < 75 and 30 < b < 85 and max(r, g, b) - min(r, g, b) < 22) / N
            orange = sum(1 for r, g, b in px if r > 190 and 80 < g < 175 and b < 90) / N
            green = sum(1 for r, g, b in px if g > 150 and r < 120 and b < 120) / N
            bright = sum(sum(p) for p in px) / (3 * N)
            t = idx * step if step else None
            lines.append(f"{t:.0f}\t{idx}\t{dark:.2f}\t{orange:.3f}\t{green:.2f}\t{bright:.0f}")
    with open(os.path.join(out, "index.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("sek\tidx\tdark\torange\tgreen\tbright\n" + "\n".join(lines) + "\n")
    print(vid, sheets, "Bögen", count, "Bilder, Abstand", step, "s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 1)
