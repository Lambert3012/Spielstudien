"""Spielerwerte fitten: python spieler_fit.py
Stärke-XP, Tempo-XP und Höchsttempo aus abgelesenen Bannern/Leisten (Steam-Screenshots, Transkripte)."""
import math
import sys

sys.stdout.reconfigure(encoding="utf-8")


def potenz(punkte):
    xs = [math.log(l) for l in punkte]; ys = [math.log(v) for v in punkte.values()]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return math.exp(my - b * mx), b


STAERKE_XP = {1: 100, 13: 457, 82: 1356}           # 82: Steam 3849842257
TEMPO_XP = {6: 153, 131: 688, 999: 1897}           # Steam 3844401681 (FR), 3850216801, 3842685475
TOPSPEED = {14: 9.0, 17: 9.2, 131: 11.0, 999: 11.4}  # m/s, Banner „SPEED UP! … top speed“

for name, p in (("Stärke-XP", STAERKE_XP), ("Tempo-XP", TEMPO_XP)):
    a, b = potenz(p)
    print(f"{name}: {a:.1f} · L^{b:.3f}  ->", {l: round(a * l ** b) for l in p})

# Höchsttempo sättigt: v = vmax − c · L^−k, grob per Gitter
best = None
for vmax in [x / 100 for x in range(1145, 1200)]:
    for k in [x / 100 for x in range(30, 120)]:
        cs = [(vmax - v) * l ** k for l, v in TOPSPEED.items()]
        c = sum(cs) / len(cs)
        err = max(abs(vmax - c * l ** -k - v) for l, v in TOPSPEED.items())
        if best is None or err < best[0]:
            best = (err, vmax, c, k)
err, vmax, c, k = best
print(f"Höchsttempo: v = {vmax:.2f} − {c:.1f} · L^−{k:.2f}  (max. Abweichung {err:.2f} m/s)",
      {l: round(vmax - c * l ** -k, 2) for l in TOPSPEED})
print("Summe Tempo-XP bis L999:", f"{sum(potenz(TEMPO_XP)[0] * l ** potenz(TEMPO_XP)[1] for l in range(1, 1000)):,.0f}")
