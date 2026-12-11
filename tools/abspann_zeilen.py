"""Abspann-Witzzeilen der Shabti („STARRING (your Shabti)“) aus der Steam-Screenshot-OCR sammeln.
python tools/abspann_zeilen.py <ocr.tsv> [ziel.tsv]
Ein Eintrag im Abspann = „Name – Sorte · Level N“ gefolgt von einer Zeile Charaktertext. Gesucht wird in allen
Sprachen (Level/Stufe/层/Poziom/Уровень/Seviye/Niveau/Nivel). Ausgabe: Sprache, Zeile, Anzahl, Belegbilder,
dazu die Schlusszeilen unter dem Abspann („Built by hand. Mostly.“ …)."""
import re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
STUFE = re.compile(r"(Level|Stufe|Poziom|Уровень|Ypoвeнь|Seviye|Niveau|Nivel|Livello|レベル|레벨)\s*[\d?]+|第\s*\d+\s*层", re.I)
ENDE = re.compile(r"^(ALSO ?STARRING|AUCH|友情出演|[0-9]+ ?Shabti)", re.I)
zeilen = defaultdict(lambda: [0, set()])
schluss = defaultdict(lambda: [0, set()])


def sprache(t):
    if re.search(r"[一-鿿]", t): return "zh"
    if re.search(r"[Ѐ-ӿ]", t): return "ru"
    if re.search(r"[äöüß]|Stufe|Nickerchen|Anleitung", t, re.I): return "de"
    if re.search(r"[ąęłśżź]|Poziom", t, re.I): return "pl"
    if re.search(r"[ğışİ]", t) or re.search(r"Seviye", t, re.I): return "tr"
    return "en"


def norm(t):
    t = re.sub(r"\s+", " ", t).strip(" .|")
    # OCR verschluckt Leerzeichen im Englischen: an Kleinbuchstabe→Großbuchstabe und nach Punkt trennen
    t = re.sub(r"([a-z])([A-Z])", r"\1 \2", t)
    t = re.sub(r"\.(?=\S)", ". ", t)
    return t


for z in open(sys.argv[1], encoding="utf-8"):
    datei, _, text = z.rstrip("\n").partition("\t")
    teile = [t.strip() for t in text.split("|")]
    if not any(re.search(r"STARRING|HAUPTROLLEN|主演|ГЛАВН|ROLACH|BAŞROL", t, re.I) for t in teile):
        continue
    for i, t in enumerate(teile[:-1]):
        if STUFE.search(t):
            nxt = teile[i + 1]
            if STUFE.search(nxt) or ENDE.search(nxt) or len(nxt) < 8:
                continue
            k = (sprache(nxt), norm(nxt))
            zeilen[k][0] += 1
            zeilen[k][1].add(datei.split(".")[0])
    for t in teile:
        if re.search(r"Built by hand|pharaohs were consulted|returned to their packaging|Verpackung|Pharaonen", t, re.I):
            k = (sprache(t), norm(t))
            schluss[k][0] += 1
            schluss[k][1].add(datei.split(".")[0])

out = open(sys.argv[2], "w", encoding="utf-8") if len(sys.argv) > 2 else sys.stdout
out.write("art\tsprache\tzeile\tanzahl\tbelege\n")
for art, d in (("abspann", zeilen), ("schluss", schluss)):
    for (sp, t), (n, b) in sorted(d.items(), key=lambda x: (x[0][0], -x[1][0], x[0][1])):
        out.write(f"{art}\t{sp}\t{t}\t{n}\t{','.join(sorted(b)[:4])}\n")
