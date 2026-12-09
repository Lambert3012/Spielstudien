"""Stichwortsuche in der OCR-Tabelle: python ocr_suche.py <ocr.tsv> <index.tsv> wort [wort ...]
Gibt je Treffer Bild-Nr. (Reihenfolge index.tsv), Datei und Textausschnitt aus. Groß/klein egal."""
import re, sys
sys.stdout.reconfigure(encoding="utf-8")
ocr, idx = sys.argv[1], sys.argv[2]
woerter = [w.lower() for w in sys.argv[3:]]
nr = {}
for i, z in enumerate(open(idx, encoding="utf-8").read().splitlines()[1:]):
    teile = z.split("\t")
    if len(teile) > 2:
        nr[teile[2]] = i
for z in open(ocr, encoding="utf-8"):
    datei, _, text = z.rstrip("\n").partition("\t")
    tl = text.lower()
    for w in woerter:
        k = tl.find(w)
        if k >= 0:
            print(f"{nr.get(datei, '?'):>5} {datei}  [{w}]  …{text[max(0, k - 80):k + 160]}…")
            break
