"""Datentabellen einer Studie als Obsidian-Gliederung (Oberpunkt → Unterpunkt → …) ausgeben.
python obsidian_daten.py <daten_ordner> <ziel.md>
Erzeugt die Notiz „How They Built the Pyramids – Datentabellen“ aus pyramids/daten/*.json, damit keine Zahl abgetippt wird."""
import json, os, sys
from collections import defaultdict

src, ziel = sys.argv[1], sys.argv[2]


def lade(name):
    with open(os.path.join(src, name + ".json"), encoding="utf-8") as f:
        return json.load(f)


def zahl(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return str(x)
    if v.is_integer():
        return f"{int(v):,}".replace(",", ".")
    return str(x).replace(".", ",")


o = []
w = o.append
w("---\ntitle: How They Built the Pyramids – Datentabellen\ntyp: wissen\nspiel: How They Built the Pyramids\n"
  "quelle: C:/Projekte/Spielstudien/pyramids/daten/*.json\nerzeugt_von: tools/obsidian_daten.py\ntags:\n  - spielwissen\n  - daten\n---\n")
w("# How They Built the Pyramids – Datentabellen\n")
w("> [!info] Automatisch erzeugt aus `Spielstudien/pyramids/daten/*.json` (`tools/obsidian_daten.py`), Stand v0.44.")
w("> Erklärungen und Zusammenhänge stehen im Hauptbaum [[How They Built the Pyramids]]. Hier nur die vollständigen Werte.\n")

# 1 Bauteile
d = lade("bauteile")
w("## 1. Bauteile (80) nach Kategorie\n")
w("- **Lesehilfe**: *frei ab* = gesetzte Steine im Classic-Modus („Start*“ = Händler-Blaupause) · *Preis* = erstes Stück · "
  "*Faktor* = Preis × Faktor je weiterem Stück · *Limit* = Stück je Welt · *Crew* = Shabti-Plätze")
gr = defaultdict(list)
for b in d["bauteile"]:
    gr[b[1]].append(b)
for kat in sorted(gr):
    w(f"- **{kat}** ({len(gr[kat])})")
    for n, _, frei, preis, fak, lim, crew, wirk in gr[kat]:
        w(f"\t- **{n}**")
        w(f"\t\t- Wirkung: {wirk}")
        lim = "unbegrenzt" if lim == "inf" else lim
        crew = "keine" if crew in ("-", "") else crew
        w(f"\t\t- frei ab {frei} · Preis {zahl(preis)} · Faktor ×{zahl(fak)} · Limit {lim} · Crew {crew}")

# 2 Upgrades
d = lade("upgrades")
w("\n## 2. Upgrades (102) nach Gruppe\n")
w("- **Lesehilfe**: Stufen · Kosten der ersten Stufe · Summe bis zum Maximum · Endwert")
gr = defaultdict(list)
for u in d["upgrades"]:
    gr[u[1]].append(u)
for g in sorted(gr):
    w(f"- **{g}** ({len(gr[g])})")
    for n, _, st, k1, kg, end in gr[g]:
        w(f"\t- **{n}** – {st} Stufen")
        w(f"\t\t- Endwert: {end}")
        w(f"\t\t- Kosten: erste Stufe {zahl(k1)}, gesamt {zahl(kg)}")

# 3 Schichten
d = lade("schichten")
w("\n## 3. Schichten der Classic-Pyramide (26)\n")
w(f"- **Hinweis**: {d['_hinweis'].split('Quelle')[0].strip()}")
for s, seite, st, kum, ant, mz, ban, frei in d["schichten"]:
    w(f"- **Schicht {s}** – {seite}×{seite} = {zahl(st)} Steine")
    w(f"\t- kumuliert {zahl(kum)} ({zahl(ant)} % der Pyramide) · {zahl(mz)} Münze(n) je Lehmstein")
    if ban:
        w(f"\t- Banner: „{ban}“")
    if frei:
        w(f"\t- Freischaltungen: {frei}")

# 4 Shabti
d = lade("shabti_jobs")
w("\n## 4. Shabti\n")
w(f"- **Formeln** – {d['_hinweis'].split('Quelle')[0].strip()}")
w("- **Wert-Gewichtung je Arbeit** (Kraft / Tempo / Ausdauer / Geschick in %)")
for j, k, t, a, g in d["jobs"]:
    w(f"\t- {j}: {k} / {t} / {a} / {g}")
d = lade("shabti_traits")
w("- **Merkmale (24)**")
for art, titel in (("+", "positiv"), ("-", "negativ")):
    w(f"\t- {titel}")
    for n, a, wirk, aus in d["traits"]:
        if a.startswith(art):
            zus = f" – schließt aus: {aus}" if aus else ""
            note = f" ({a[1:].strip(' ()')})" if len(a) > 1 else ""
            w(f"\t\t- **{n}**{note}: {wirk}{zus}")

# 5 Händler
d = lade("haendler")
w("\n## 5. Händler am Nil (32 Angebote)\n")
w(f"- **Regeln**: {d['_hinweis'].split('Quelle')[0].strip()}")
gr = defaultdict(list)
for a in d["angebote"]:
    gr[a[1]].append(a)
for g in gr:
    w(f"- **{g}**")
    for n, _, wirk, bez in gr[g]:
        w(f"\t- **{n}** – {wirk}")
        w(f"\t\t- Bezahlung (eine wird gewürfelt): {bez}")

# 6 Rezepte
d = lade("rezepte")
w("\n## 6. Mittagsherd – Rezepte (9)\n")
w(f"- **Regeln**: {d['_hinweis'].split('Quelle')[0].strip()}")
for n, zut, seg, neb, bz, dau, gl, crew in d["rezepte"]:
    w(f"- **{n}** ({zut})")
    if seg:
        w(f"\t- Segen: {seg} · Nebenwirkung: {neb}")
    else:
        w(f"\t- nur Nebenwirkung: {neb}")
    w(f"\t- Brauzeit {bz} · Dauer {dau} · {gl} Gläser" + (f" · Crew-Bonus {crew}" if crew else ""))

# 7 Wertung
d = lade("wertung_faktoren")
w("\n## 7. Wertung (Prestige)\n")
w(f"- **Formel**: {d['_hinweis'].split('Quelle')[0].strip()}")
gr = defaultdict(list)
for f_ in d["faktoren"]:
    gr[f_[1]].append(f_)
for g in gr:
    w(f"- **{g}**" + (" (nur einer zählt)" if g == "Platzierung" else ""))
    for n, _, bed, fak, bonus in gr[g]:
        w(f"\t- **{n}**: {bed} → ×{zahl(fak)}" + (f", +{zahl(bonus)} Rohpunkte" if bonus else ""))
d = lade("awards")
w("- **End-Awards (zusammen 15.001 Rohpunkte)**")
for n, p, dis in d["awards"]:
    w(f"\t- **{n}** – {zahl(p)} Punkte – {dis}")

# 8 Erfolge
d = lade("erfolge")
w("\n## 8. Steam-Erfolge (18) – Anteil der Besitzer am 10.12.2026\n")
api = d.get("api_namen", {})
gr = defaultdict(list)
for e in d["erfolge"]:
    gr[e[2]].append(e)
for g in gr:
    w(f"- **{g}**")
    for n, bed, _, p in sorted(gr[g], key=lambda x: -x[3]):
        w(f"\t- **{n}** – {zahl(p)} % – {bed}" + (f" (`{api[n]}`)" if n in api else ""))

# 9 Creator
d = lade("creator_videos")
w("\n## 9. Creator-Stichprobe international (47 Videos, 08.12.)\n")
gr = defaultdict(list)
for v in d["videos"]:
    gr[v[2]].append(v)
reihe = sorted(gr.items(), key=lambda kv: -sum(x[4] for x in kv[1]))
for kanal, vs in reihe:
    summe = sum(x[4] for x in vs)
    w(f"- **{kanal}** – {zahl(summe)} Aufrufe in {len(vs)} Video(s)")
    for vid, titel, _, laenge, auf in vs:
        w(f"\t- „{titel}“ ({laenge}, {zahl(auf)}) – `{vid}`")

with open(ziel, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(o) + "\n")
print("geschrieben:", ziel, len(o), "Zeilen")
