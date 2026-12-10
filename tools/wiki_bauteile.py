"""Bauteil-Seiten von howtheybuilt.wiki (Fan-Seite, „Game data v0.44.0“) in eine Datentabelle umwandeln.
python tools/wiki_bauteile.py <ordner_mit_html> <ziel.json>
Je Bauteil: Beschreibung, Spezifikation (Freischaltung, Preis, Faktor, Limit, Tragetempo, Rückerstattung)
und je Upgrade-Achse alle Stufen mit Wert, Stufenpreis und Summe. Nur Ausgelesenes, nichts ergänzt."""
import glob, html, json, os, re, sys

sys.stdout.reconfigure(encoding="utf-8")


def text(p):
    s = open(p, encoding="utf-8").read()
    s = re.sub(r"<script.*?</script>|<style.*?</style>", "", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return html.unescape(re.sub(r"\s+", " ", s)).strip()


SPEC = ["Kind", "Tab", "Unlock threshold", "Unit cost", "Cost growth", "Max count", "Carry speed", "Sell refund"]
DRIVE = ["Role", "Stress load", "Stress capacity", "Reference speed", "Max effective speed", "Minimum speed",
         "Requires shaft power", "Speed boost", "Output speed", "Drives", "Base speed", "Tender bonus"]


def kv(block, keys):
    """Schlüssel-Wert-Paare aus Fließtext; Wert reicht bis zum nächsten bekannten Schlüssel."""
    pos = sorted((block.find(k), k) for k in keys if block.find(k) >= 0)
    d = {}
    for i, (a, k) in enumerate(pos):
        ende = pos[i + 1][0] if i + 1 < len(pos) else len(block)
        d[k] = block[a + len(k):ende].strip()
    return d


def teile(t):
    name = t.split(" — ")[0].strip()
    m = re.search(r"(?:Buildable|Upgrade) (.*?) Specs Copy", t)
    beschr = m.group(1).strip() if m else ""
    m = re.search(r"Game data (v[\d.]+)(.*?)(?:Related achievements|Price Scaling|Progression)", t)
    version = m.group(1) if m else ""
    spec = kv(m.group(2), SPEC) if m else {}
    m = re.search(r"Related achievements (.*?) (?:Price Scaling|Progression)", t)
    erfolge = m.group(1).strip() if m else ""
    achsen = []
    m = re.search(r"Progression Upgrade Track (.*?)(?: Mechanical Drive| Progression Pyramid Unlock)", t)
    if m:
        teile_ = m.group(1).split(" Total stat upgrade cost: ")
        for i in range(1, len(teile_)):
            vor = teile_[i - 1]
            cut = max(vor.rfind(" coins "), vor.rfind("— "), vor.rfind("50% · "))
            kopf = vor[cut:].split(" ", 2)[-1] if cut >= 0 else vor
            kopf = kopf.replace("coins ", "").strip()
            flags = [f for f in ("Lower is better", "Multiplier") if kopf.endswith(f)]
            for f in flags:
                kopf = kopf[: -len(f)].strip()
            am = re.match(r"([\d.,K]+) coins (.*?) Level Value Upgrade Cost Cumulative Cost (.*)", teile_[i])
            if not am:
                continue
            stufen = []
            for sm in re.finditer(r"Level (\d+) (.*?)(?= Level \d+ |$)", am.group(3)):
                km = re.match(r"(.*?) (?:Base —|([\d.,K]+) coins ([\d.,K]+) coins)", sm.group(2).strip())
                if km:
                    stufen.append({"stufe": int(sm.group(1)), "wert": km.group(1).strip(),
                                   "preis": km.group(2) or 0, "summe": km.group(3) or 0})
            achsen.append({"achse": kopf, "kleiner_besser": "Lower is better" in flags, "multiplikator": "Multiplier" in flags,
                           "summe": am.group(1), "beschreibung": am.group(2).strip(), "stufen": stufen})
    m = re.search(r"Mechanical Drive Power & Stress (.*?) Progression Pyramid Unlock", t)
    antrieb = kv(m.group(1), DRIVE) if m else {}
    m = re.search(r"Classic Pyramid Layer (\d+) of 26 (.*?)(?= Grand Pyramid)", t)
    frei = m.group(2).strip() if m else ""
    return {"name": name, "version": version, "beschreibung": beschr, "spezifikation": spec, "antrieb": antrieb,
            "erfolge": erfolge, "freischaltung_classic": frei, "upgrade_achsen": achsen}


def main(ordner, ziel):
    out = []
    for p in sorted(glob.glob(os.path.join(ordner, "*.html"))):
        d = teile(text(p))
        d["seite"] = "https://howtheybuilt.wiki/buildables/" + os.path.basename(p)[:-5] + "/"
        out.append(d)
    json.dump({"_hinweis": "Alle 80 Bauteile mit Upgrade-Stufen, ausgelesen 10.12.2026 von howtheybuilt.wiki (Fan-Seite, "
                           "nennt 'Game data v0.44.0', Methode nicht angegeben). Sekundärquelle: Werte gegen Guide/Frames geprüft, "
                           "Abgleich in pyramids/notizen/wiki-abgleich-2026-12-10.md.",
               "bauteile": out}, open(ziel, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    n_achsen = sum(len(d["upgrade_achsen"]) for d in out)
    n_stufen = sum(len(a["stufen"]) for d in out for a in d["upgrade_achsen"])
    print(len(out), "Bauteile,", n_achsen, "Upgrade-Achsen,", n_stufen, "Stufen ->", ziel)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
