"""Kontaktbögen aus einem Bildordner: python kontaktbogen.py <ordner> <ziel_prefix> [spalten=4] [zeilen=4] [breite=480] [ab_bild=0]
Jedes Bild bekommt seine Nummer (Reihenfolge wie index.tsv, sonst alphabetisch) links oben."""
import os, sys
from PIL import Image, ImageDraw

src, pre = sys.argv[1], sys.argv[2]
sp = int(sys.argv[3]) if len(sys.argv) > 3 else 4
ze = int(sys.argv[4]) if len(sys.argv) > 4 else 4
bw = int(sys.argv[5]) if len(sys.argv) > 5 else 480
idx = os.path.join(src, "index.tsv")
if os.path.exists(idx):
    rows = [l.rstrip("\n").split("\t") for l in open(idx, encoding="utf-8")][1:]
    files = [r[2] for r in rows if r[2] != "-"]
else:
    files = sorted(f for f in os.listdir(src) if f.lower().endswith((".jpg", ".png")))
bh = bw * 9 // 16
n = sp * ze
start = int(sys.argv[6]) if len(sys.argv) > 6 else 0  # ab Bild Nr. (für nachgeladene Bilder)
for b in range(start, len(files), n):
    bogen = Image.new("RGB", (sp * bw, ze * bh), (20, 20, 20))
    d = ImageDraw.Draw(bogen)
    for k, f in enumerate(files[b:b + n]):
        try:
            im = Image.open(os.path.join(src, f)).convert("RGB")
        except Exception:
            continue
        im.thumbnail((bw, bh))
        x, y = (k % sp) * bw, (k // sp) * bh
        bogen.paste(im, (x, y))
        d.rectangle([x, y, x + 46, y + 18], fill=(0, 0, 0))
        d.text((x + 3, y + 3), str(b + k), fill=(255, 255, 0))
    bogen.save(f"{pre}_{b // n:03d}.jpg", quality=80)
print(len(files), "Bilder ->", (len(files) + n - 1) // n, "Bögen")
