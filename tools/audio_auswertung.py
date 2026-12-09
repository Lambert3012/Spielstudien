"""Auswertung der AST-Etiketten (audio_tags.py) mehrerer Tonspuren.
python audio_auswertung.py <a.npz> [b.npz ...]  -> Bericht auf stdout
1. Musikanteil über die Zeit (je 10 min)
2. Musik-Abschnitte (zusammenhängende Fenster mit Music > Schwelle) und Pausen dazwischen
3. Track-Cluster: Einbettungen der Musikfenster, agglomerativ geclustert, über ALLE Dateien hinweg
   (taucht ein Cluster bei zwei verschiedenen Uploadern auf, ist es Spielmusik, keine Unterlegung)
4. SFX-Katalog: häufigste Nicht-Musik-Klassen (Top-3 je Fenster), mit Zeitbeispielen
"""
import sys
from collections import Counter, defaultdict
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
MUSIK_SCHWELLE = 0.35
files = sys.argv[1:]
data = []
for f in files:
    d = np.load(f)
    data.append((f.split("/")[-1].replace(".npz", ""), d["t"], d["p"].astype(np.float32), d["e"].astype(np.float32), list(d["labels"])))
labels = data[0][4]
MUSIC = labels.index("Music")
MUSIK_KLASSEN = {i for i, l in enumerate(labels) if any(k in l.lower() for k in (
    "music", "instrument", "drum", "guitar", "synth", "techno", "electronic", "flute", "string", "percussion",
    "mandolin", "harp", "sitar", "oud", "zither", "bowed", "plucked", "orchestra", "piano", "keyboard", "bass",
    "tabla", "rock", "pop", "jazz", "ambient", "new-age", "soundtrack", "middle eastern", "world", "folk",
    "tambourine", "cymbal", "hi-hat", "snare", "rhythm", "melody", "song", "lute", "banjo", "ukulele",
    "dubstep", "house", "trance", "drum and bass", "hip hop", "funk", "reggae", "dance", "disco", "background music",
    "theme music", "video game", "christmas", "wedding", "lullaby", "happy music", "sad music", "tender music",
    "exciting music", "angry music", "scary music", "funny music", "vibraphone", "marimba", "glockenspiel",
    "bell", "chime", "gong", "steelpan", "accordion", "harmonica", "violin", "cello", "trumpet", "brass",
    "saxophone", "clarinet", "wind instrument", "timpani", "choir", "vocal", "a capella", "beatboxing"))}


def hms(s):
    s = int(s); return f"{s//3600}:{s%3600//60:02d}:{s%60:02d}"


alle_emb, alle_ref = [], []
for name, t, p, e, _ in data:
    m = p[:, MUSIC]
    print(f"\n######## {name}: {len(t)} Fenster, {t[-1]/3600:.2f} h, Musik>{MUSIK_SCHWELLE} in {np.mean(m>MUSIK_SCHWELLE)*100:.0f} %")
    print("Musikanteil je 10 min:", " ".join(f"{np.mean(m[(t>=a)&(t<a+600)]>MUSIK_SCHWELLE)*100:.0f}" for a in range(0, int(t[-1]) + 1, 600)))
    # Abschnitte
    an = m > MUSIK_SCHWELLE
    abschn, start = [], None
    for i, a in enumerate(an):
        if a and start is None: start = i
        if (not a or i == len(an) - 1) and start is not None:
            ende = i if not a else i + 1
            if ende - start >= 2: abschn.append((t[start], t[ende - 1] + 10))
            start = None
    laengen = [b - a for a, b in abschn]
    print(f"Musik-Abschnitte ≥20 s: {len(abschn)}, Länge Median {np.median(laengen) if laengen else 0:.0f} s, max {max(laengen) if laengen else 0:.0f} s")
    pausen = [abschn[i + 1][0] - abschn[i][1] for i in range(len(abschn) - 1)]
    if pausen: print(f"Pausen dazwischen: Median {np.median(pausen):.0f} s, max {max(pausen):.0f} s")
    for i in np.where(m > MUSIK_SCHWELLE)[0]:
        alle_emb.append(e[i]); alle_ref.append((name, t[i]))

# Cluster über alle Dateien
if alle_emb:
    X = np.array(alle_emb); X = X / np.linalg.norm(X, axis=1, keepdims=True)
    from scipy.cluster.hierarchy import linkage, fcluster
    Z = linkage(X, "average", metric="cosine")
    for schnitt in (0.10, 0.15):
        cl = fcluster(Z, schnitt, "distance")
        groessen = Counter(cl)
        print(f"\n=== Track-Cluster (Cosinus-Schnitt {schnitt}): {len(groessen)} Cluster, davon ≥6 Fenster: {sum(1 for g in groessen.values() if g >= 6)}")
        for c, n in groessen.most_common(14):
            refs = [alle_ref[i] for i in np.where(cl == c)[0]]
            je = Counter(r[0] for r in refs)
            bsp = ", ".join(f"{r[0][:4]} {hms(r[1])}" for r in refs[:: max(1, len(refs) // 4)][:4])
            print(f"  C{c}: {n} Fenster ({n*10/60:.0f} min) | " + " | ".join(f"{k} {v}" for k, v in je.items()) + f" | z. B. {bsp}")

# SFX
for name, t, p, e, _ in data:
    zaehl, bsp = Counter(), defaultdict(list)
    for ti, row in zip(t, p):
        for j in row.argsort()[::-1][:4]:
            if j in MUSIK_KLASSEN or row[j] < 0.08: continue
            zaehl[labels[j]] += 1
            if len(bsp[labels[j]]) < 3: bsp[labels[j]].append(hms(ti))
    print(f"\n=== SFX-Klassen {name} (Top-4 je Fenster, p≥0,08, ohne Musik)")
    for l, n in zaehl.most_common(45):
        print(f"  {l}: {n}  ({', '.join(bsp[l])})")
