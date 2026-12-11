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

# Zusatzdaten (Fan-Rechner, v0.44.0): Stufen je Achse, Antrieb, Flags
stufen = {b["name"].replace("×", "x"): b for b in lade("bauteile_stufen")["bauteile"]}
rech = lade("wiki_rechner")
flags = {b["n"].replace("×", "x"): b["fl"] for b in rech["b"]}
ROLLE = {"Consumer": "Verbraucher", "Generator": "Quelle"}


def stufen_zeilen(n):
    b = stufen.get(n)
    if not b:
        return
    text = b["beschreibung"].split(" Buildable ", 1)[-1].strip()
    if text:
        w(f"\t\t- Spieltext (englisch): „{text}“")
    sp = b["spezifikation"]
    if sp.get("Carry speed"):
        w(f"\t\t- Beim Umsetzen in der Hand: Gehtempo {sp['Carry speed']} · Verkauf erstattet {sp.get('Sell refund', '?')}")
    if b.get("erfolge"):
        w(f"\t\t- Erfolg: {b['erfolge']}")
    a = b["antrieb"]
    if a:
        teile = [ROLLE.get(a.get("Role", ""), a.get("Role", ""))]
        for k, t in (("Stress load", "Last"), ("Stress capacity", "Kapazität"), ("Base speed", "Grund"),
                     ("Minimum speed", "min."), ("Reference speed", "Bezug"), ("Max effective speed", "max."),
                     ("Speed boost", "Tempo-Bonus"), ("Requires shaft power", "braucht Welle")):
            if k in a:
                v = a[k].replace(" (Stress / 1 rpm)", " je rpm").replace("Yes", "ja").replace("No", "nein (Hand/Shabti möglich)")
                teile.append(f"{t} {v}")
        w("\t\t- Antrieb: " + " · ".join(teile))
    for ach in b["upgrade_achsen"]:
        werte = " → ".join(x["wert"] for x in ach["stufen"])
        preise = " / ".join(zahl(str(x["preis"]).replace(",", "")) if "K" not in str(x["preis"]) else str(x["preis"])
                            for x in ach["stufen"][1:])
        zus = " (kleiner ist besser)" if ach["kleiner_besser"] else ""
        w(f"\t\t- Upgrade **{ach['achse']}**{zus}: {werte} · Stufenpreise {preise} · Summe {ach['summe']} – {ach['beschreibung']}")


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
        if flags.get(n):
            w("\t\t- Status: " + ", ".join(flags[n]).replace("Retired", "ausgemustert").replace("Hidden from shop", "nicht im Baumenü")
              .replace("Nile trader blueprint", "Blaupause vom Händler").replace("Grand Pyramid only", "nur Grand")
              .replace("Belt piece", "Bandteil").replace("Power piece", "Antriebsteil"))
        stufen_zeilen(n)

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
        for quelle, key in ((rech["t"], "Team"), (rech["p"], "Persönlich")):
            if g != key:
                continue
            for q in quelle:
                if q["n"] == n.replace(" (alt)", ""):
                    for i, lv in enumerate(q["lv"]):
                        preis = q["c"][i] if "c" in q and isinstance(q["c"], list) else lv.get("c")
                        frei = f", ab {zahl(lv['ul'])} Steinen" if lv.get("ul") else ""
                        w(f"\t\t- Stufe {i + 1} **{lv['n']}** ({zahl(preis)} Münzen{frei}): {lv['d']}")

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

# 4b Shabti-Daten aus dem Fan-Wiki
sw = lade("shabti_wiki")
w("- **Materialstufen (Fan-Wiki v0.44.0)**: Chance · Werte · Anzahl Merkmale · Chance je Merkmal positiv · Preisfaktor")
for st in sw["stufen"]:
    w(f"\t- {st['material']}: {st['chance']} · Stufe {st['werte']} · {st['merkmale']} Merkmale · {st['plus_chance']} positiv · {st['preisfaktor']}")
w("- **Markt-Formeln**: " + sw["markt"]["formel_kauf"] + "; Neuwurf " + sw["markt"]["formel_neuwurf"] + "; frei ab 400 Steinen")
w("- **Rationen, Streik, Grenzen**: " + sw["rationen"])
w("- **Sitzplatz-Abfall** (Crew nach Effizienz sortiert): " + " · ".join(f"Platz {a} ×{zahl(b)}" for a, b in sw["sitzabfall"]))
w("- **Arbeitsposten-Modi**: " + sw["arbeitsposten_modi"])
w("- **Alle 18 Arbeitsarten** (Kraft / Tempo / Ausdauer / Geschick → Arbeitsplätze)")
for a in sw["arbeiten"]:
    w(f"\t- {a['arbeit']}: {a['kraft']} / {a['tempo']} / {a['ausdauer']} / {a['geschick']}" + (f" → {a['plaetze']}" if a["plaetze"] else ""))
w("- **21 Arbeitsplätze** (Arbeit · Plätze · braucht Bediener · Crew-Bonus · Grundrate)")
for a in sw["arbeitsplaetze"]:
    w(f"\t- {a['platz']}: {a['arbeit']} · {a['plaetze']} · {'ja' if a['braucht_antrieb'] == 'Yes' else 'nein'} · {a['crew_bonus']} · {a['grundrate']}")
w("- **Merkmale wörtlich (Fan-Wiki)**: Name (Spitzname) – Wirkung – betroffene Arbeiten – schließt aus")
for t in sw["merkmale"]:
    zus = f" [{ {'Retired': 'ausgemustert', 'Trader only': 'nur vom Händler'}[t['status']] }]" if t["status"] else ""
    nick = f" („{t['spitzname']}“)" if t["spitzname"] else ""
    w(f"\t- {'+' if t['art'] == 'Positive' else '−'} **{t['name']}**{nick}{zus}: {t['wirkung']} – {t['arbeiten']}" + (f" – schließt aus {t['schliesst_aus']}" if t["schliesst_aus"] else ""))
w("- **Legenden**: " + sw["legenden"])
w("- **Streik-Texte**: " + sw["streik_texte"])
nm = lade("shabti_namen")
w(f"- **Namen** (Grundname + höchstens ein Zusatz; {nm['_hinweis'].split('. ')[0]})")
w("\t- Herkunft: " + " · ".join(nm["zusatz_herkunft"]))
w("\t- Alter: " + " · ".join(nm["zusatz_alter"]))
w("\t- Beinamen: " + " · ".join(f"{b[0]} ({b[1]})" if isinstance(b, list) and len(b) > 1 and b[1] else (b[0] if isinstance(b, list) else b) for b in nm["zusatz_beiname"]))
w("\t- Deutsch: " + nm["deutsch"])
w(f"\t- {len(nm['grundnamen'])} Grundnamen: " + ", ".join(nm["grundnamen"]))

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
if d.get("tuning"):
    w(f"- **Herd-Einstellwerte ({sum(len(g[1]) for g in d['tuning'])}, Spieldaten)** – Quelle: {d['tuning_quelle']}")
    for gname, werte in d["tuning"]:
        w(f"\t- **{gname}**")
        for k, v in werte:
            w(f"\t\t- {k}: {v}")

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

# 10 Rechenregeln + Pyramiden-Daten aus dem Fan-Rechner
pr, pc, pg = rech["py"]["pr"], rech["py"]["c"], rech["py"]["g"]
w("\n## 10. Rechenregeln, Meilensteine und Pyramiden-Daten (Fan-Rechner v0.44.0)\n")
w("- **Quelle**: Datenblock des Rechners auf howtheybuilt.wiki (`daten/wiki_rechner.json`); enthält ausgemusterte und versteckte Einträge – wirkt wie aus den Spieldaten gezogen.")
w("- **Preis des n-ten Stücks**: Grundpreis × Faktor^(Anzahl schon gebaut), Faktor als 32-Bit-Float, Ergebnis auf ganze Münzen gerundet (bei ,5 zur geraden Zahl); Verkauf erstattet 50 %.")
w("- **Upgrades**: feste Preisliste je Stufe (keine Formel) – siehe Abschnitt 1 und 2.")
for name, py in (("Classic", pc), ("Grand", pg)):
    w(f"- **{name}-Pyramide**: {py['bs']}×{py['bs']}, {py['lc']} Schichten, {zahl(py['tb'])} Steine, Außenring der ersten Schicht {zahl(py['ex'])}" +
      (" · alle Baupläne und der Shabti-Markt ab dem ersten Stein offen" if py["all"] else ""))
    w(f"\t- Steinzahl-Meilensteine ({len(py['ms'])}): " + ", ".join(zahl(x) for x in py["ms"]))
    w("\t- Münzen je gesetztem Lehmstein, Schicht 1 → oben: " + " ".join(str(x) for x in py["bv"]) + " (Schlussstein 100)")
    w("\t- Höhen-Banner: " + " · ".join(f"Schicht {a} „{b}“ ({c})" for a, b, c in py["lt"]))
w("- **Prestige-Konstanten**")
w(f"\t- Steinpunkte Lehm/poliert/glasiert/Gold: {' / '.join(str(x) for x in pr['kp'])} · Gravur Anzahl × Qualität × {pr['gpq']}")
w(f"\t- Außenring poliert/glasiert/Gold {pr['rpp']}/{pr['rgp']}/{pr['rop']} je Stein + {pr['rf']} je fertigem Ring · gravierter Ring {pr['crp']} je Stein, Fries ×{zahl(pr['frf'])}")
w(f"\t- Frieze Master ab {pr['frm']} Steinen, {pr['frp']} je Stein · Zebra ab {pr['zml']} Schichten, {zahl(pr['zpl'])} je Schicht")
w(f"\t- Schlussstein {zahl(pr['pcp'])}, golden {zahl(pr['gcp'])} · Mirror Finish +{zahl(pr['mp'])} und ×{zahl(pr['mm'])} · Golden Skin +{zahl(pr['gsp'])} und ×{pr['gsm']} · Golden Tip (oberste {pr['gtl']} Schichten) +{zahl(pr['gtp'])} und ×{zahl(pr['gtm'])}")
w(f"\t- **Zeitstufe**: effektive Stunden = Spielzeit × (Crew / {pr['cref']})^{zahl(pr['cexp'])}; Grenzen " +
  " · ".join(f"{t['t']} ≤ {t['mh'] if t['mh'] < 1e6 else '∞'} h → ×{zahl(t['m'])}" for t in pr["tt"]))
w("\t- **Größen-Skalierung**: Grand-Grenzen (Zeitstufen und Ränge) × Steinzahl Grand/Classic = 105.995/23.426 = 4,525; Rang wird mit Punkte ÷ 4,525 bestimmt.")
w("\t- Ränge: " + " · ".join(f"{r['g']} {r['t']} ab {zahl(r['mp'])}" for r in pr["rk"]))
w("\t- Faktoren werden multipliziert, auf 5 Nachkommastellen gerundet, dann Punkte × Faktor auf ganze Zahl (bei ,5 zur geraden).")
w("\t- Awards mit Mindestbedingung: " + " · ".join(f"{a['t']} {zahl(a['pts'])}" + (f" (ab {a['mp']} Spielern)" if a['mp'] > 1 else "") +
  (f" (ab Wert {zahl(a['mv'])})" if a['mv'] > 1 else "") for a in pr["aw"]))
w("\t- Platzierungen: " + " · ".join(f"{x['t']} ab {int(x['ms'] * 100)} % → ×{zahl(x['m'])}" for x in pr["wf"]))

with open(ziel, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(o) + "\n")
print("geschrieben:", ziel, len(o), "Zeilen")
