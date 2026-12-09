"""Transkripte nach Themen durchsuchen, mit Zeitstempel + 2 Zeilen Kontext.
python themen_grep.py <transkript.txt> [...]  (Themen unten anpassen)"""
import re, sys

sys.stdout.reconfigure(encoding="utf-8")
THEMEN = {
    "Legende": r"legend|imhotep|hemiunu|merer|legende",
    "Ration": r"ration|hungry|hunger|food|essen",
    "Peitsche": r"\bwhip|peitsch|strike|streik|protest",
    "Hitze": r"\bheat|hitze|sunstroke|too much sun|camel|kamel",
    "Preis Shabti": r"(shabti|ushabti).{0,40}(cost|price|kost|preis)|(cost|price|kost|preis).{0,40}shabti",
    "Einstellungen": r"setting|option|einstellung|sensitivity|fov|vsync",
    "Ziegelpresse/Greifer": r"brick press|ziegelpresse|grabber|greifer|gear grab",
    "Level hoch": r"level (1[4-9]|[2-9]\d)\b|stufe (1[4-9]|[2-9]\d)\b",
    "Musik/Sound": r"\bmusic|\bsong|soundtrack|musik|\bsound",
    "Speicher/Netz": r"\bsave|lag\b|desync|host|server|speicher",
}
for path in sys.argv[1:]:
    lines = open(path, encoding="utf-8").read().splitlines()
    print(f"\n######## {path} ({len(lines)} Zeilen)")
    for name, pat in THEMEN.items():
        rx = re.compile(pat, re.I)
        hits = [i for i, l in enumerate(lines) if rx.search(l)]
        if not hits:
            continue
        print(f"\n=== {name}: {len(hits)} Treffer")
        last = -10
        shown = 0
        for i in hits:
            if i - last < 3:
                continue
            last = i
            print("  " + " / ".join(l.strip() for l in lines[max(0, i - 1):i + 2]))
            shown += 1
            if shown >= 12:
                print("  …")
                break
