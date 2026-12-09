"""Zeitstellen einer AudioSet-Klasse: python audio_klasse.py <datei.npz> <klasse> [schwelle=0.1]
Gibt alle Fenster mit p ≥ Schwelle aus (h:mm:ss  p) und die Abstände zwischen Treffer-Gruppen."""
import sys
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
d = np.load(sys.argv[1])
labels = list(d["labels"])
k = labels.index(sys.argv[2])
s = float(sys.argv[3]) if len(sys.argv) > 3 else 0.1
p = d["p"][:, k].astype(float)
t = d["t"]
fmt = lambda x: f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{int(x % 60):02d}"
treffer = [(t[i], p[i]) for i in range(len(t)) if p[i] >= s]
gruppen = []
for ti, pi in treffer:
    if gruppen and ti - gruppen[-1][-1][0] <= 30:
        gruppen[-1].append((ti, pi))
    else:
        gruppen.append([(ti, pi)])
vor = None
for g in gruppen:
    a = g[0][0]
    print(f"{fmt(a)}  max p {max(x[1] for x in g):.2f}  {len(g)} Fenster" + (f"  (+{(a - vor) / 60:.1f} min)" if vor else ""))
    vor = a
