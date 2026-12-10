"""Wandelt Studien-Markdown (Überschriften, Absätze, Listen, Tabellen) verlustfrei in eine
Obsidian-Gliederung um: H2 bleibt Oberpunkt, H3/H4 werden fette Listenpunkte, darunter
eingerückt der Inhalt; jede Tabellenzeile wird ein Punkt „Spalte: Wert · …“.

Nutzung:
  python tools/obsidian_baum.py genre "C:/Projekte/Wissen/Spielwissen/Genre Riesenaufgabe"
Erzeugt je Spiel eine Notiz (Studie + Steckbrief + Bildprotokoll + Transkript-Notizen)
und eine Genre-Notiz (Querschnitt + Marktüberblick)."""
import os, re, sys, io, datetime

EIN = "    "


def tabelle(zeilen, tiefe):
    zellen = [[c.strip() for c in z.strip().strip("|").split("|")] for z in zeilen]
    trenn = lambda z: re.fullmatch(r"[:\- ]*", "".join(z)) is not None
    if len(zellen) > 1 and trenn(zellen[1]):
        kopf, rest = zellen[0], [z for z in zellen[2:] if not trenn(z)]
    else:  # Fortsetzung ohne eigenen Kopf: alle Zeilen sind Daten
        kopf, rest = [""] * max(len(z) for z in zellen), [z for z in zellen if not trenn(z)]
    out = []
    for z in rest:
        if not any(z):
            continue
        erst = z[0] or "–"
        teile = []
        for h, v in zip(kopf[1:], z[1:]):
            if v:
                teile.append(f"{h}: {v}" if h else v)
        out.append(EIN * tiefe + f"- **{erst}**" + (" – " + " · ".join(teile) if teile else ""))
    return out


def baum(text, basis_h2=True):
    """Gibt die Gliederung als Zeilenliste zurück (ohne H1)."""
    out, tiefe = [], 0
    zeilen = text.replace("\r\n", "\n").split("\n")
    i, code = 0, False
    while i < len(zeilen):
        z = zeilen[i]
        if z.strip().startswith("```"):
            code = not code
            out.append(z.strip())
            i += 1
            continue
        if code:
            out.append(z)
            i += 1
            continue
        if z.startswith("# "):
            i += 1
            continue
        m = re.match(r"^(#{2,6}) (.+)$", z)
        if m:
            n = len(m.group(1))
            if n == 2:
                out += ["", "## " + m.group(2).strip(), ""]
                tiefe = 0
            else:
                t = n - 3
                out.append(EIN * t + f"- **{m.group(2).strip()}**")
                tiefe = t + 1
            i += 1
            continue
        if z.strip().startswith("|"):
            block = []
            while i < len(zeilen) and zeilen[i].strip().startswith("|"):
                block.append(zeilen[i])
                i += 1
            out += tabelle(block, tiefe)
            continue
        if z.startswith(">"):
            out.append(z)
            i += 1
            continue
        if not z.strip() or z.strip() == "---":
            i += 1
            continue
        m = re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$", z)
        if m:
            ebene = len(m.group(1).replace("\t", "    ")) // 2
            zeichen = m.group(2)
            inhalt = m.group(3)
            if zeichen[0].isdigit():
                inhalt = zeichen + " " + inhalt
            out.append(EIN * (tiefe + ebene) + "- " + inhalt)
        else:
            out.append(EIN * tiefe + "- " + z.strip())
        i += 1
    # doppelte Leerzeilen weg
    rein = []
    for z in out:
        if z == "" and rein and rein[-1] == "":
            continue
        rein.append(z)
    return rein


def titel(text, ersatz):
    m = re.search(r"^# (.+)$", text, re.M)
    return m.group(1).strip() if m else ersatz


def lies(p):
    return io.open(p, encoding="utf-8").read() if os.path.exists(p) else None


def schreibe(p, zeilen):
    io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(zeilen).rstrip() + "\n")


def main(src, ziel):
    os.makedirs(ziel, exist_ok=True)
    heute = datetime.date.today().isoformat()
    spiele = []
    teile = [("00-studie.md", "Studie"), ("steckbrief.md", "Steckbrief (Steam-Daten)"),
             ("notizen-transkripte.md", "Notizen aus Transkripten"), ("frames-log.md", "Bildprotokoll (Frames)")]
    for d in sorted(os.listdir(src)):
        ordner = os.path.join(src, d)
        studie = lies(os.path.join(ordner, "00-studie.md"))
        if not os.path.isdir(ordner) or not studie:
            continue
        t = titel(studie, d)
        name = re.split(r" [–-] ", t)[0].strip()
        spiele.append((name, d, t))
        z = ["---", f"title: \"{name}\"", "typ: wissen", f"spiel: \"{name}\"", f"stand: {heute}",
             f"repo: C:/Projekte/Spielstudien/genre/{d}", "erzeugt_von: tools/obsidian_baum.py",
             "tags:", "  - spielwissen", "  - genre-riesenaufgabe", "---", "", f"# {t}", "",
             "> [!abstract] Was diese Notiz ist",
             f"> Vollständige Genre-Studie aus `Spielstudien/genre/{d}/` als Gliederung (automatisch umgewandelt, nichts gekürzt).",
             "> Teil von [[Genre Riesenaufgabe]] · Ordner [[Spielwissen]] · Maßstab [[How They Built the Pyramids]].",
             f"> Rohquellen (Patchnotes, Transkripte, Bilder) liegen im Repo unter `genre/{d}/`.", ""]
        for datei, ueber in teile:
            text = lies(os.path.join(ordner, datei))
            if not text:
                continue
            if datei != "00-studie.md":
                z += ["---", "", f"# {ueber}", "", f"> {titel(text, datei)}", ""]
            z += baum(text)
            z.append("")
        schreibe(os.path.join(ziel, f"{name}.md"), z)
    # Genre-Notiz
    g = ["---", "title: \"Genre Riesenaufgabe\"", "typ: wissen", f"stand: {heute}",
         "repo: C:/Projekte/Spielstudien/genre", "erzeugt_von: tools/obsidian_baum.py",
         "tags:", "  - spielwissen", "  - genre-riesenaufgabe", "---", "",
         "# Genre „Riesenaufgabe“ – Querschnitt und Markt", "",
         "> [!abstract] Was diese Notiz ist",
         "> Querschnitt aller Genre-Studien (`genre/00-genre-riesenaufgabe.md`) und Marktüberblick (`genre/markt-ueberblick.md`) als Gliederung.",
         "> Ordner [[Spielwissen]] · Maßstab-Spiel [[How They Built the Pyramids]].", "",
         "## Einzelstudien", ""]
    for name, d, t in spiele:
        g.append(f"- [[{name}]] – {t.split('–', 1)[-1].strip() if '–' in t else t}")
    g.append("")
    for datei in ["00-genre-riesenaufgabe.md", "markt-ueberblick.md"]:
        text = lies(os.path.join(src, datei))
        if text:
            g += ["---", "", f"# {titel(text, datei)}", ""] + baum(text) + [""]
    schreibe(os.path.join(ziel, "Genre Riesenaufgabe.md"), g)
    print(len(spiele), "Spiele +", "Genre Riesenaufgabe.md ->", ziel)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
