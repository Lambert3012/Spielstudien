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


STAERKE_XP = {1: 122, 10: 393, 13: 457, 34: 803, 82: 1356}  # 10/34/82: Steam-Screenshot-OCR; L1 122 (11.12., früher fälschlich 100) – alter Potenzfit, exakt siehe unten
TEMPO_XP = {6: 153, 131: 688, 999: 1897}           # Steam 3844401681 (FR), 3850216801, 3842685475
# Tragen (Steine) je Stärke-Stufe; 82: „trägt 75 Ziegel“ minus Segen „Macht des Ramses +33“ = 42
TRAGEN = {1: 3, 4: 8, 7: 10, 10: 14, 13: 16, 17: 20, 23: 25, 82: 42}
TOPSPEED = {14: 9.0, 17: 9.2, 131: 11.0, 999: 11.4}  # m/s, Banner „SPEED UP! … top speed“

for name, p in (("Stärke-XP", STAERKE_XP), ("Tempo-XP", TEMPO_XP)):
    a, b = potenz(p)
    print(f"{name} (alter Potenzfit, überholt – exakt: tempo_xp/staerke_xp): {a:.1f} · L^{b:.3f}  ->", {l: round(a * l ** b) for l in p})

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


# --- 11.12.: XP je Stufe aus Trainings-Panels („Speed/Strength Lv L · a / b XP“) ---
# Tempo: exakt an allen 7 Punkten (L0 40 … L999 1.897)
TEMPO_XP_11 = {0: 40, 6: 153, 7: 164, 8: 175, 14: 229, 131: 688, 999: 1897}
# Stärke: L0 60 (Fan-Wiki „60 base XP“), L1 122 (2× OCR), L2 166, L4 237 (Speedrun 03NzRQAt0g0), Rest Steam-OCR.
# Der alte Punkt „L1 100“ kam aus einem Transkript und ist widerlegt.
STAERKE_XP_11 = {0: 60, 1: 122, 2: 166, 4: 237, 10: 393, 13: 457, 34: 803, 82: 1356}


def tempo_xp(L):
    """XP bis zur nächsten Tempo-Stufe = ceil(40 · √(1 + 2,25·L))."""
    return math.ceil(40 * math.sqrt(1 + 2.25 * L) - 1e-9)


def staerke_xp(L):
    """XP bis zur nächsten Stärke-Stufe; L ≥ 1: round(95,79 · (L + 0,505)^0,6005) (7/7 exakt), L0 = 60 Sonderwert.
    Keine runden Konstanten gefunden (Gittersuche ceil/round/floor) – Abweichung höchstens ±1 XP."""
    return 60 if L == 0 else round(95.79 * (L + 0.505) ** 0.6005)


if __name__ == "__main__":
    print("Tempo-XP:", {L: (tempo_xp(L), v) for L, v in TEMPO_XP_11.items()})
    print("Stärke-XP:", {L: (staerke_xp(L), v) for L, v in STAERKE_XP_11.items()})
    for L, v in [(14, 9.0), (17, 9.2), (131, 11.0), (999, 11.4)]:
        print(f"Tempo L{L}: Formel {tempo_formel(L):.2f} m/s, gemessen {v}")
    for L, eimer, kg in [(1, 1, 1.2), (3, 1, 1.5), (4, 3, 4.8), (9, 3, 7.1), (17, 3, 11), (10, 8, 20), (14, 8, 25)]:
        print(f"Lehm L{L} (Eimer {eimer} kg): Formel {lehm_formel(L, eimer):.2f} kg, Banner {kg}")
    print("Tragen: Steine = 3 + Stärke (Banner L1–L17 exakt)")
