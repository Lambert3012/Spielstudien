"""Hitze-Verlauf: je Sekunde „IN SHADE“-Marke (OCR oben rechts) und orange Randfärbung messen.
python hitze_verlauf.py <video.mp4> <start_s> <ende_s> <ausgabe.tsv>"""
import subprocess, sys
sys.path.insert(0, r"C:\Projekte\Spielstudien\tools")
import drossel
drossel.an(0xF00, threads=2)
import numpy as np
import imageio_ffmpeg
from rapidocr_onnxruntime import RapidOCR
ff = imageio_ffmpeg.get_ffmpeg_exe()
vid, a, b, ziel = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
W, H = 1280, 720
p = subprocess.Popen([ff, "-v", "quiet", "-ss", str(a), "-t", str(b - a), "-i", vid, "-vf", f"fps=1,scale={W}:{H}",
                      "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
ocr = RapidOCR(intra_op_num_threads=2)
out = open(ziel, "w", encoding="utf-8")
out.write("s\tzeit\tschatten\trand_orange\tmitte_orange\ttext\n")
i = 0
while True:
    buf = p.stdout.read(W * H * 3)
    if len(buf) < W * H * 3:
        break
    img = np.frombuffer(buf, dtype=np.uint8).reshape(H, W, 3).astype(int)
    rand = np.concatenate([img[:40].reshape(-1, 3), img[-40:].reshape(-1, 3), img[:, :40].reshape(-1, 3), img[:, -40:].reshape(-1, 3)])
    mitte = img[260:460, 440:840].reshape(-1, 3)
    ro = float((rand[:, 0] - rand[:, 2]).mean())
    mo = float((mitte[:, 0] - mitte[:, 2]).mean())
    c = np.ascontiguousarray(img[55:140, 1050:1275].astype(np.uint8)[:, :, ::-1])
    r, _ = ocr(c)
    t = " ".join(x[1] for x in (r or []))
    sch = "SHADE" in t.upper().replace(" ", "") or "SHADE" in t.upper()
    s = a + i
    out.write(f"{s}\t{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}\t{int(sch)}\t{ro:.1f}\t{mo:.1f}\t{t}\n")
    out.flush()
    i += 1
