"""Obergrenze der Hitzerate aus Schatten-/Sonnensekunden bis zur Ohnmacht.
python hitze_rate.py hitze_ie.tsv <ohnmacht_s>"""
import sys
rows = [l.rstrip("\n").split("\t") for l in open(sys.argv[1], encoding="utf-8")][1:]
ohn = int(sys.argv[2])
sek = [(int(r[0]), int(r[2])) for r in rows if int(r[0]) < ohn]
schatten = sum(s for _, s in sek)
sonne = len(sek) - schatten
start = sek[0][0]
print(f"Fenster {start}–{ohn} s: {len(sek)} s, Sonne {sonne} s, Schatten {schatten} s")
# Hitze(ohn) = H0 + r·Sonne − 0,45·Schatten (ohne Sonnensegel-Zusatz) >= 99,5; H0 >= 0
for abzug in (0.45, 0.80):
    print(f"  Abbau {abzug}/s im Schatten: r <= {(99.5 + abzug * schatten) / sonne:.3f}/s (falls H0 = 0 und kein Krug/Liege)")
# Schattenblöcke
bl, cur = [], None
for s, f in sek:
    if f and cur is None: cur = s
    if not f and cur is not None: bl.append((cur, s - 1)); cur = None
print("Schattenblöcke:", bl)
