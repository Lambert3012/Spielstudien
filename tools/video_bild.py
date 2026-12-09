"""Einzelbild aus Video, optional Ausschnitt + Vergrößerung:
python video_bild.py <video> <zeit_s> <ziel.png> [x0 y0 x1 y1 (Anteile 0–1)] [faktor=2]"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import drossel
drossel.an(0x0C0)
import imageio_ffmpeg
from PIL import Image

src, t, ziel = sys.argv[1], sys.argv[2], sys.argv[3]
tmp = ziel + ".tmp.png"
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "quiet", "-y", "-threads", "1", "-ss", t, "-i", src,
                "-frames:v", "1", tmp], check=True)
im = Image.open(tmp)
if len(sys.argv) >= 8:
    x0, y0, x1, y1 = (float(v) for v in sys.argv[4:8])
    w, h = im.size
    im = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
    f = float(sys.argv[8]) if len(sys.argv) > 8 else 2
    im = im.resize((int(im.width * f), int(im.height * f)), Image.LANCZOS)
im.save(ziel)
os.remove(tmp)
print(ziel, im.size)
