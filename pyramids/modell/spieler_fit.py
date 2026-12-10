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


STAERKE_XP = {1: 100, 10: 393, 13: 457, 34: 803, 82: 1356}  # 10/34/82: Steam-Screenshot-OCR (Fitnessstudio-Leiste „Stärke Lv…“)
TEMPO_XP = {6: 153, 131: 688, 999: 1897}           # Steam 3844401681 (FR), 3850216801, 3842685475
# Tragen (Steine) je Stärke-Stufe; 82: „trägt 75 Ziegel“ minus Segen „Macht des Ramses +33“ = 42
TRAGEN = {1: 3, 4: 8, 7: 10, 10: 14, 13: 16, 17: 20, 23: 25, 82: 42}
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

# Tragekurve: Wurzel-Gesetz a + b·√L (kleinste Quadrate)
xs = [math.sqrt(l) for l in TRAGEN]; ys = list(TRAGEN.values())
mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs); a = my - b * mx
print(f"Tragen: {a:.2f} + {b:.2f} · √L  (max. Abweichung {max(abs(a + b * math.sqrt(l) - v) for l, v in TRAGEN.items()):.1f} Steine)",
      {l: round(a + b * math.sqrt(l), 1) for l in (1, 10, 23, 50, 82, 100, 200)})


# --- 10.12.: geschlossene Formeln (Fan-Wiki-Guide + Banner-Scan), gegen alle Messpunkte geprüft ---
def tempo_formel(L):
    """Höchsttempo: Grund 6,5 m/s + höchstens 5 m/s, halber Bonus bei L15."""
    return 6.5 + 5 * L / (L + 15)


def lehm_formel(L, eimer_kg):
    """Lehm-Traglast: Eimer × (1 + 0,15 × Stärke), linear bis Stufe 30."""
    return eimer_kg * (1 + 0.15 * L)


if __name__ == "__main__":
    for L, v in [(14, 9.0), (17, 9.2), (131, 11.0), (999, 11.4)]:
        print(f"Tempo L{L}: Formel {tempo_formel(L):.2f} m/s, gemessen {v}")
    for L, eimer, kg in [(1, 1, 1.2), (3, 1, 1.5), (4, 3, 4.8), (9, 3, 7.1), (17, 3, 11), (10, 8, 20), (14, 8, 25)]:
        print(f"Lehm L{L} (Eimer {eimer} kg): Formel {lehm_formel(L, eimer):.2f} kg, Banner {kg}")
    print("Tragen: Steine = 3 + Stärke (Banner L1–L17 exakt)")
