"""Ein Bogen aus mehreren kurzen Clips: je Clip eine Zeile mit n Bildern.
python clips_bogen.py <ziel.jpg> <n_bilder> <clip1.mp4> [clip2.mp4 ...]   (Beschriftung = Dateiname)"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import drossel
drossel.an(0x0C0)
import imageio_ffmpeg
from PIL import Image, ImageDraw

ziel, n, clips = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
bw, bh = 384, 216
ff = imageio_ffmpeg.get_ffmpeg_exe()
bogen = Image.new("RGB", (n * bw, len(clips) * bh))
d = ImageDraw.Draw(bogen)
for z, c in enumerate(clips):
    raw = subprocess.run([ff, "-v", "quiet", "-threads", "1", "-i", c, "-vf", f"fps={n / 10},scale={bw}:{bh}",
                          "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    for k in range(len(raw) // (bw * bh * 3)):
        bogen.paste(Image.frombytes("RGB", (bw, bh), raw[k * bw * bh * 3:(k + 1) * bw * bh * 3]), (k * bw, z * bh))
    d.rectangle([0, z * bh, 110, z * bh + 16], fill=(0, 0, 0))
    d.text((3, z * bh + 2), os.path.basename(c)[:-4], fill=(255, 255, 0))
bogen.save(ziel, quality=85)
print(ziel, bogen.size)
