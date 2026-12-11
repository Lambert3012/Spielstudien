"""Tooltip-Fenster aus einem ganzen YouTube-Video lesen (gedrosselt).
python tools/tooltip_scan.py <video_id> <ziel.tsv> <filter-regex> [arbeitsordner] [hoehe]

Lädt das Video (Standard 720p, nur Bild), prüft jede Sekunde die Bildmitte auf ein dunkles Tooltip-Feld
(viele sehr dunkle Pixel vor hellem Wüstenboden). Nur dann läuft RapidOCR auf dem Mittelausschnitt
(1,5-fach vergrößert). Behalten werden Zeilen, die auf <filter-regex> passen (z. B. Trocknungs-Kette
„Drying ×4.25 – Standing Fan +300 %, …“); gleiche Ergebnisse direkt hintereinander werden zusammengefasst.
Ausgabe: sekunde <TAB> h:mm:ss <TAB> alle Tooltip-Zeilen (|-getrennt); dazu <arbeitsordner>/<vid>_tip/<s>.jpg.
Läuft mit 4 Threads und Leerlauf-Priorität (tools/drossel.py)."""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import drossel
drossel.an(0xF00, threads=4)
import numpy as np
import imageio_ffmpeg
from PIL import Image
from rapidocr_onnxruntime import RapidOCR
sys.stdout.reconfigure(encoding="utf-8")

vid, ziel, muster = sys.argv[1], sys.argv[2], re.compile(sys.argv[3], re.I)
arbeit = sys.argv[4] if len(sys.argv) > 4 else os.path.dirname(os.path.abspath(ziel))
hoehe = int(sys.argv[5]) if len(sys.argv) > 5 else 720
os.makedirs(arbeit, exist_ok=True)
bilder = os.path.join(arbeit, vid + "_tip")
os.makedirs(bilder, exist_ok=True)
ff = imageio_ffmpeg.get_ffmpeg_exe()
datei = os.path.join(arbeit, f"{vid}_{hoehe}.mp4")
if not os.path.exists(datei):
    subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--ffmpeg-location", ff,
                    "-f", f"bv*[height<={hoehe}][ext=mp4]/bv*[height<={hoehe}]",
                    "-o", datei, f"https://www.youtube.com/watch?v={vid}"], check=True)

W, H = hoehe * 16 // 9, hoehe
# Tooltips erscheinen rechts neben dem Fadenkreuz: Ausschnitt x 45–85 %, y 35–85 %
X0, X1, Y0, Y1 = int(W * .45), int(W * .85), int(H * .35), int(H * .85)
ocr = RapidOCR(intra_op_num_threads=4)

p = subprocess.Popen([ff, "-v", "quiet", "-i", datei, "-vf", f"fps=1,scale={W}:{H}", "-f", "rawvideo",
                      "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
n, letzte, treffer = 0, "", 0
with open(ziel, "w", encoding="utf-8") as out:
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        img = np.frombuffer(b, dtype=np.uint8).reshape(H, W, 3)
        c = img[Y0:Y1, X0:X1]
        dunkel = (c.max(axis=2) < 60).mean()
        if dunkel > 0.06:
            g = np.array(Image.fromarray(c).resize((c.shape[1] * 3 // 2, c.shape[0] * 3 // 2), Image.LANCZOS))
            res, _ = ocr(np.ascontiguousarray(g[:, :, ::-1]))
            zeilen = [t[1] for t in (res or [])]
            if any(muster.search(z) for z in zeilen):
                text = " | ".join(zeilen)
                kern = re.sub(r"\W", "", text.lower())
                if kern != letzte:
                    out.write(f"{n}\t{n // 3600}:{n % 3600 // 60:02d}:{n % 60:02d}\t{text}\n")
                    out.flush()
                    Image.fromarray(c).save(os.path.join(bilder, f"{n}.jpg"), quality=85)
                    treffer += 1
                letzte = kern
        n += 1
print(f"{vid}: {n} s geprüft, {treffer} Tooltips -> {ziel}")
