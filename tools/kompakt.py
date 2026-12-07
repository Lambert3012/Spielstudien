"""Transkript kompakt: Zeilen je Minute zusammenfassen. Aufruf: python kompakt.py datei.txt [von_min] [bis_min]"""
import re, sys
lines = open(sys.argv[1], encoding="utf-8").read().splitlines()
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
b = int(sys.argv[3]) if len(sys.argv) > 3 else 10**6
buck = {}
for l in lines:
    m = re.match(r"\[(\d+):(\d+):(\d+)\] (.*)", l)
    if not m: continue
    mi = int(m[1]) * 60 + int(m[2])
    if a <= mi <= b: buck.setdefault(mi, []).append(m[4])
for mi, t in buck.items():
    print(f"[{mi//60}:{mi%60:02d}] " + " ".join(t).replace("[Music]", "").replace("  ", " "))
