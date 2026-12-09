"""Echte Spiel-Bildrate aus einem 60-fps-Video schätzen: zählt Bilder, die sich vom Vorgänger unterscheiden.
python video_fps.py <video> [fenster_s=5]
Liegt die Spiel-FPS unter der Video-FPS, wiederholen sich Bilder -> eindeutige Bilder/s ≈ Spiel-FPS (gedeckelt auf 60)."""
import subprocess, sys
import numpy as np
import imageio_ffmpeg
sys.stdout.reconfigure(encoding="utf-8")
src = sys.argv[1]
fen = float(sys.argv[2]) if len(sys.argv) > 2 else 5
W, H = 320, 180
p = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "quiet", "-i", src, "-vf", f"scale={W}:{H}",
                      "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
# Video-FPS aus ffprobe-Ersatz: ffmpeg -i Ausgabe
info = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-i", src], capture_output=True, text=True, errors="ignore").stderr
import re
vfps = float(re.search(r"([\d.]+) fps", info).group(1))
prev, n, neu, werte = None, 0, 0, []
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H:
        break
    f = np.frombuffer(b, dtype=np.uint8).astype(np.int16)
    if prev is not None and np.abs(f - prev).mean() > 0.35:
        neu += 1
    elif prev is None:
        neu += 1
    prev = f; n += 1
    if n % int(vfps * fen) == 0:
        werte.append(neu / fen); neu = 0
w = np.array(werte)
print(f"{src}: Video {vfps:.0f} fps, {n} Bilder, eindeutige Bilder/s je {fen:.0f}-s-Fenster:")
print("  Median %.1f · 10-%%-Quantil %.1f · Min %.1f · Max %.1f" % (np.median(w), np.percentile(w, 10), w.min(), w.max()))
print("  ", " ".join(f"{x:.0f}" for x in w))
