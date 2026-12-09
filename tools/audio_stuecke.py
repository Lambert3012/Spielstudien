"""Musikstücke trennen: python audio_stuecke.py <audio.webm> <tags.npz> [schwelle=0.35]
Für jeden Musikabschnitt (≥ 30 s laut AST) wird der Rohton geladen (22 kHz mono, nur der Abschnitt),
daraus Tempo (BPM), Tonart (Chroma-Mittel → Dur/Moll-Profil) und ein Chroma-Fingerabdruck berechnet.
Abschnitte mit ähnlichem Fingerabdruck + Tempo = vermutlich dasselbe Stück. Gedrosselt."""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import drossel
drossel.an(0xF00, threads=2)
import numpy as np
import imageio_ffmpeg
import librosa
sys.stdout.reconfigure(encoding="utf-8")

src, tags = sys.argv[1], sys.argv[2]
s = float(sys.argv[3]) if len(sys.argv) > 3 else 0.35
d = np.load(tags); t = d["t"]; labels = list(d["labels"]); m = d["p"][:, labels.index("Music")].astype(float) > s
SR = 22050
ff = imageio_ffmpeg.get_ffmpeg_exe()
NOTEN = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "H"]
DUR = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
MOLL = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])


def tonart(c):
    best = None
    for k in range(12):
        for name, prof in (("Dur", DUR), ("Moll", MOLL)):
            r = np.corrcoef(c, np.roll(prof, k))[0, 1]
            if best is None or r > best[0]:
                best = (r, f"{NOTEN[k]}-{name}")
    return best


abschn, i = [], 0
while i < len(t):
    if m[i]:
        j = i
        while j + 1 < len(t) and m[j + 1]:
            j += 1
        if j - i + 1 >= 3:
            abschn.append((t[i], t[j] + 10))
        i = j + 1
    else:
        i += 1
fmt = lambda x: f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{int(x % 60):02d}"
fps = []
for a, b in abschn:
    raw = subprocess.run([ff, "-v", "quiet", "-threads", "1", "-ss", str(a), "-t", str(b - a), "-i", src, "-ac", "1",
                          "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    y = np.frombuffer(raw, dtype=np.float32)
    if len(y) < SR * 10:
        continue
    harm = librosa.effects.harmonic(y)
    c = librosa.feature.chroma_cqt(y=harm, sr=SR).mean(1)
    tempo = float(np.atleast_1d(librosa.beat.beat_track(y=y, sr=SR)[0])[0])
    r, ta = tonart(c)
    fps.append((a, b, c / np.linalg.norm(c), tempo, ta, r))
    print(f"{fmt(a)}–{fmt(b)} ({b - a:>4.0f} s)  {tempo:5.1f} BPM  {ta:<8} (r {r:.2f})", flush=True)

# grobe Gruppen: Tonart gleich + Chroma-Cosinus > 0.97
print("\nGruppen (gleiche Tonart, Chroma-Cosinus > 0,97):")
gruppen = []
for f in fps:
    for g in gruppen:
        if g[0][4] == f[4] and float(np.dot(g[0][2], f[2])) > 0.97:
            g.append(f); break
    else:
        gruppen.append([f])
for g in sorted(gruppen, key=len, reverse=True):
    print(f"  {len(g):>2} × {g[0][4]:<8} ~{np.median([x[3] for x in g]):.0f} BPM  z. B. " +
          ", ".join(fmt(x[0]) for x in g[:5]))
