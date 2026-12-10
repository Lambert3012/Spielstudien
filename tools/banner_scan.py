"""Meilenstein-/Monument-Banner aus einem ganzen YouTube-Video lesen (gedrosselt).
python tools/banner_scan.py <video_id> <ziel.tsv> [arbeitsordner]

Lädt das Video in 480p (nur Bild), prüft jede Sekunde den Bannerstreifen oben in der Mitte auf die
orange Bannerschrift. Nur bei Banner läuft RapidOCR, getrennt für Titel („1,750 BRICKS!“) und
Unterzeile („7.4 % … · +532 coins for the team“), Unterzeile 3-fach vergrößert. Je Banner (aufeinander-
folgende Sekunden) wird die längste Unterzeile mit Ziffern behalten. Ausgabe:
sekunde <TAB> h:mm:ss <TAB> Titel <TAB> Unterzeile; dazu <arbeitsordner>/<vid>_banner/<sekunde>.png
(Unterzeilen-Ausschnitt) zur Sichtprüfung. Läuft mit 4 Threads und Leerlauf-Priorität (tools/drossel.py)."""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import drossel
drossel.an(0xF00, threads=4)
import numpy as np
import imageio_ffmpeg
from PIL import Image
from rapidocr_onnxruntime import RapidOCR
sys.stdout.reconfigure(encoding="utf-8")

vid, ziel = sys.argv[1], sys.argv[2]
arbeit = sys.argv[3] if len(sys.argv) > 3 else os.path.dirname(os.path.abspath(ziel))
os.makedirs(arbeit, exist_ok=True)
bilder = os.path.join(arbeit, vid + "_banner")
os.makedirs(bilder, exist_ok=True)
ff = imageio_ffmpeg.get_ffmpeg_exe()
datei = os.path.join(arbeit, vid + ".mp4")
if not os.path.exists(datei):
    subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--ffmpeg-location", ff, "-f", "bv*[height<=480][ext=mp4]/bv*[height<=480]",
                    "-o", datei, f"https://www.youtube.com/watch?v={vid}"], check=True)

W, H = 854, 480
X0, X1 = 180, 674
TITEL, UNTER = (48, 86), (84, 102)
ocr = RapidOCR(intra_op_num_threads=4)


def lies(img, y, faktor):
    c = img[y[0]:y[1], X0:X1]
    c = np.array(Image.fromarray(c).resize((c.shape[1] * faktor, c.shape[0] * faktor), Image.LANCZOS))
    res, _ = ocr(np.ascontiguousarray(c[:, :, ::-1]))
    return " ".join(t[1] for t in res) if res else "", c


p = subprocess.Popen([ff, "-v", "quiet", "-i", datei, "-vf", f"fps=1,scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                     stdout=subprocess.PIPE)
n, treffer, gruppe = 0, 0, None   # gruppe = [start, titel, unterzeile, bild, letzte_sekunde]


def schreibe(out, g):
    global treffer
    s, titel, unter, bild, _ = g
    out.write(f"{s}\t{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}\t{titel}\t{unter}\n")
    out.flush()
    if bild is not None:
        Image.fromarray(bild).save(os.path.join(bilder, f"{s}.png"))
    treffer += 1


with open(ziel, "w", encoding="utf-8") as out:
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        img = np.frombuffer(b, dtype=np.uint8).reshape(H, W, 3)
        band = img[TITEL[0]:TITEL[1], X0:X1].astype(int)
        r, g, bl = band[..., 0], band[..., 1], band[..., 2]
        if ((r > 200) & (g > 110) & (g < 190) & (bl < 80)).sum() > 150:
            titel, _ = lies(img, TITEL, 2)
            unter, ausschnitt = lies(img, UNTER, 3)
            kern = re.sub(r"\W", "", titel.lower())[:12]
            if gruppe and n - gruppe[4] <= 2 and re.sub(r"\W", "", gruppe[1].lower())[:12] == kern:
                gruppe[4] = n
                if re.search(r"\d", unter) and len(unter) > len(gruppe[2]):
                    gruppe[2], gruppe[3] = unter, ausschnitt
            else:
                if gruppe:
                    schreibe(out, gruppe)
                gruppe = [n, titel, unter if re.search(r"\d", unter) else "", ausschnitt, n]
        n += 1
    if gruppe:
        schreibe(out, gruppe)
print(vid, "Sekunden:", n, "Banner:", treffer, flush=True)
