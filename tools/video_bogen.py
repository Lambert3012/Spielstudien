"""Kontaktbögen aus einem Video: python video_bogen.py <video> <ziel_prefix> [fps=4] [start_s=0] [dauer_s=30] [breite=384]
Jedes Feld trägt die Zeit (s.ss) – zum Vermessen von Animationen. Gedrosselt (Leerlauf, 2 Threads)."""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import drossel
drossel.an(0x0C0)
import imageio_ffmpeg
from PIL import Image, ImageDraw

src, pre = sys.argv[1], sys.argv[2]
fps = float(sys.argv[3]) if len(sys.argv) > 3 else 4
start = float(sys.argv[4]) if len(sys.argv) > 4 else 0
dauer = float(sys.argv[5]) if len(sys.argv) > 5 else 30
bw = int(sys.argv[6]) if len(sys.argv) > 6 else 384
bh = bw * 9 // 16
ff = imageio_ffmpeg.get_ffmpeg_exe()
cmd = [ff, "-v", "quiet", "-threads", "2", "-ss", str(start), "-t", str(dauer), "-i", src,
       "-vf", f"fps={fps},scale={bw}:{bh}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
raw = subprocess.run(cmd, capture_output=True).stdout
n = len(raw) // (bw * bh * 3)
sp, ze = 6, 5
for b in range(0, n, sp * ze):
    bogen = Image.new("RGB", (sp * bw, ze * bh))
    d = ImageDraw.Draw(bogen)
    for k in range(min(sp * ze, n - b)):
        i = b + k
        im = Image.frombytes("RGB", (bw, bh), raw[i * bw * bh * 3:(i + 1) * bw * bh * 3])
        x, y = (k % sp) * bw, (k // sp) * bh
        bogen.paste(im, (x, y))
        d.rectangle([x, y, x + 52, y + 16], fill=(0, 0, 0))
        d.text((x + 3, y + 2), f"{start + i / fps:.2f}", fill=(255, 255, 0))
    bogen.save(f"{pre}_{b // (sp * ze):02d}.jpg", quality=82)
print(n, "Bilder")
