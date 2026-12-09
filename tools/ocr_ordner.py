"""OCR über alle Bilder eines Ordners (gedrosselt): python ocr_ordner.py <ordner> <ziel.tsv> [max_threads=3]
Schreibt je Bild eine Zeile: datei <TAB> erkannter Text (Zeilen mit ' | ' verbunden). Bereits erledigte Dateien werden übersprungen."""
import os, sys
sys.stdout.reconfigure(encoding="utf-8")
threads = sys.argv[3] if len(sys.argv) > 3 else "3"
os.environ["OMP_NUM_THREADS"] = threads
if sys.platform == "win32":
    import ctypes
    ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x40)  # Idle
from rapidocr_onnxruntime import RapidOCR

src, ziel = sys.argv[1], sys.argv[2]
ocr = RapidOCR(intra_op_num_threads=int(threads), inter_op_num_threads=1)
fertig = set()
if os.path.exists(ziel):
    fertig = {l.split("\t", 1)[0] for l in open(ziel, encoding="utf-8")}
dateien = sorted(f for f in os.listdir(src) if f.lower().endswith(".jpg") and f not in fertig)
with open(ziel, "a", encoding="utf-8") as out:
    for i, f in enumerate(dateien):
        try:
            res, _ = ocr(os.path.join(src, f))
        except Exception as e:
            res = None
            print(f, "Fehler", e)
        text = " | ".join(r[1] for r in res) if res else ""
        out.write(f"{f}\t{text}\n")
        out.flush()
        if i % 50 == 0:
            print(i, "/", len(dateien), flush=True)
print("fertig", len(dateien))
