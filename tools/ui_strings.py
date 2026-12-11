"""Kandidaten für die UI-Stringtabelle aus allen OCR-Quellen sammeln.
python tools/ui_strings.py <ziel.tsv> <vault_notiz.md> <ocr.tsv> [weitere *.tsv ...]
Nimmt jedes |-Segment, normalisiert (Leerzeichen/Groß-klein/Ziffern → #), behält englische Segmente, die in
mindestens 2 verschiedenen Quellen (Bild bzw. Video) vorkommen – Chat-/Overlay-Rauschen fällt so weg.
Spalte „im_vault“ = ob der Text (ohne Leerzeichen, klein) schon im Vault-Baum steht."""
import re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
ziel, vault = sys.argv[1], sys.argv[2]
vtext = re.sub(r"[^a-z]", "", open(vault, encoding="utf-8").read().lower())
quellen = defaultdict(set)
beispiel = {}
for datei in sys.argv[3:]:
    for z in open(datei, encoding="utf-8"):
        kopf, _, text = z.rstrip("\n").partition("\t")
        quelle = datei if not datei.endswith("ocr.tsv") else kopf
        for seg in text.split("|"):
            seg = seg.strip()
            if len(seg) < 6 or not re.search(r"[A-Za-z]{3}", seg):
                continue
            if re.search(r"[Ѐ-ӿ一-鿿]|[äöüß]", seg):
                continue
            key = re.sub(r"\d+", "#", re.sub(r"[^a-z0-9]", "", seg.lower()))
            if len(key) < 6:
                continue
            quellen[key].add(quelle)
            if key not in beispiel or (" " in seg and " " not in beispiel[key]):
                beispiel[key] = seg
with open(ziel, "w", encoding="utf-8", newline="\n") as out:
    out.write("quellen\tim_vault\ttext\n")
    n = m = 0
    for key, q in sorted(quellen.items(), key=lambda x: -len(x[1])):
        if len(q) < 2:
            continue
        drin = re.sub(r"#", "", re.sub(r"[^a-z#]", "", key)) in vtext
        out.write(f"{len(q)}\t{'ja' if drin else 'nein'}\t{beispiel[key]}\n")
        n += 1; m += drin
print(f"{n} Kandidaten, davon {m} schon im Vault")
