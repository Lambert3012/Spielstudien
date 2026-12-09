"""Mehrere Ausschnitte als ein Bogen: python video_bilder.py <video> <ziel.jpg> <x0> <y0> <x1> <y1> <zeit> [zeit ...]
Anteile 0–1; jedes Feld mit Zeitstempel, untereinander. Gedrosselt."""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import drossel
drossel.an(0x0C0)
import imageio_ffmpeg
from PIL import Image, ImageDraw

src, ziel = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = (float(v) for v in sys.argv[3:7])
zeiten = sys.argv[7:]
ff = imageio_ffmpeg.get_ffmpeg_exe()
teile = []
for t in zeiten:
    tmp = ziel + f".{t}.png"
    subprocess.run([ff, "-v", "quiet", "-y", "-threads", "1", "-ss", t, "-i", src, "-frames:v", "1", tmp], check=True)
    im = Image.open(tmp); w, h = im.size
    im = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))).copy()
    os.remove(tmp)
    ImageDraw.Draw(im).rectangle([0, 0, 50, 16], fill=(0, 0, 0))
    ImageDraw.Draw(im).text((3, 2), t, fill=(255, 255, 0))
    teile.append(im)
bw = max(i.width for i in teile)
bogen = Image.new("RGB", (bw * 2, sum(i.height for i in teile[::2])), "white")
y = 0
for k in range(0, len(teile), 2):
    bogen.paste(teile[k], (0, y))
    if k + 1 < len(teile):
        bogen.paste(teile[k + 1], (bw, y))
    y += teile[k].height
bogen.save(ziel, quality=88)
print(ziel, bogen.size)
