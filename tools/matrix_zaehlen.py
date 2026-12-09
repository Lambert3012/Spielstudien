"""Zählt ✔/◐/✗ je Bereich der Wissensmatrix: python matrix_zaehlen.py <07-wissensmatrix.md>"""
import re, sys
sys.stdout.reconfigure(encoding="utf-8")
bereich, z = None, {}
for zeile in open(sys.argv[1], encoding="utf-8"):
    m = re.match(r"## ([A-M]) ", zeile)
    if m:
        bereich = m.group(1); z[bereich] = [0, 0, 0]; continue
    if zeile.startswith("## "):
        bereich = None; continue
    if bereich and zeile.startswith("|"):
        zellen = [c.strip() for c in zeile.strip().strip("|").split("|")]
        if len(zellen) >= 2 and zellen[1] in ("✔", "◐", "✗"):
            z[bereich]["✔◐✗".index(zellen[1])] += 1
ges = [0, 0, 0]
for b, (v, h, n) in z.items():
    p = v + h + n
    print(f"{b} {p:3} {v:3} {h:3} {n:3} {100 * (v + h / 2) / p:5.1f} %")
    ges = [ges[0] + v, ges[1] + h, ges[2] + n]
p = sum(ges)
print(f"Σ {p:3} {ges[0]:3} {ges[1]:3} {ges[2]:3} {100 * (ges[0] + ges[1] / 2) / p:5.1f} %")
