"""Musikprofil einer Tonspur: python audio_musik.py <datei.npz> [schwelle=0.35]
1. häufigste Instrument-/Stil-Klassen in Musikfenstern (Mittel-p)
2. je Musikabschnitt (≥ 30 s) das Top-3-Profil -> zeigt, ob verschiedene Stücke laufen
3. Musikanteil nach Spielphase (Viertel der Spielzeit)"""
import sys
from collections import Counter
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
d = np.load(sys.argv[1]); s = float(sys.argv[2]) if len(sys.argv) > 2 else 0.35
labels = list(d["labels"]); p = d["p"].astype(float); t = d["t"]
M = labels.index("Music")
WEG = {"Music", "Speech", "Silence", "Inside, small room", "Narration, monologue", "Sound effect", "Video game music",
       "Background music", "Soundtrack music"}
idx = [i for i, l in enumerate(labels) if l not in WEG]
an = p[:, M] > s
mus = p[an]
mittel = mus[:, idx].mean(0)
print(f"Musikfenster {an.sum()} von {len(t)}; Stilklassen (Mittel-p):")
for j in np.argsort(mittel)[::-1][:22]:
    print(f"  {labels[idx[j]]:<32} {mittel[j]:.3f}")
for k in ("Video game music", "Background music", "Soundtrack music", "Middle Eastern music", "Ambient music",
          "Happy music", "Tender music", "Exciting music", "Funny music"):
    if k in labels:
        print(f"  [{k}] {p[an, labels.index(k)].mean():.3f}")
fmt = lambda x: f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{int(x % 60):02d}"
print("\nAbschnitte ≥ 30 s mit Top-3-Profil:")
profile = Counter()
i = 0
while i < len(t):
    if an[i]:
        j = i
        while j + 1 < len(t) and an[j + 1]:
            j += 1
        if j - i + 1 >= 3:
            v = p[i:j + 1][:, idx].mean(0)
            top = tuple(labels[idx[k]] for k in np.argsort(v)[::-1][:3])
            profile[top] += 1
            print(f"  {fmt(t[i])}–{fmt(t[j] + 10)} ({(j - i + 1) * 10:>3} s): {' / '.join(top)}")
        i = j + 1
    else:
        i += 1
print("\nHäufigste Profile:")
for k, n in profile.most_common(10):
    print(f"  {n:>3} × {' / '.join(k)}")
n4 = len(t) // 4
print("\nMusikanteil je Viertel:", " ".join(f"{an[q * n4:(q + 1) * n4].mean() * 100:.0f} %" for q in range(4)))
