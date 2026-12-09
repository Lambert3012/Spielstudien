"""Texterkennung über ein Video: python video_ocr.py <video> <ziel.tsv> [alle_s=2] [threads=8]
Schreibt je Bild: sekunde <TAB> Text (Zeilen mit ' | '). Für Stichwortsuche in Menüs/Tooltips."""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import drossel
th = sys.argv[4] if len(sys.argv) > 4 else "8"
drossel.an(0xF00, threads=th)
import numpy as np
import imageio_ffmpeg
from rapidocr_onnxruntime import RapidOCR
sys.stdout.reconfigure(encoding="utf-8")

src, ziel = sys.argv[1], sys.argv[2]
alle = float(sys.argv[3]) if len(sys.argv) > 3 else 2
W, H = 1280, 720
ocr = RapidOCR(intra_op_num_threads=int(th))
p = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "quiet", "-i", src, "-vf", f"fps={1 / alle},scale={W}:{H}",
                      "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
n = 0
with open(ziel, "w", encoding="utf-8") as out:
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        img = np.frombuffer(b, dtype=np.uint8).reshape(H, W, 3)[:, :, ::-1]
        res, _ = ocr(img)
        text = " | ".join(r[1] for r in res) if res else ""
        out.write(f"{n * alle:.0f}\t{text}\n"); out.flush()
        n += 1
print(src, n, "Bilder")
