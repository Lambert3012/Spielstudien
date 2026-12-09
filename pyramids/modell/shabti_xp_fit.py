"""Shabti-XP je Stufe aus Profilfenstern fitten: python shabti_xp_fit.py
Messpunkte: Stufe -> XP bis zur nächsten Stufe (Profil-Screenshots, Trymacs + Steam 3852745431, 3850330514)."""
import math
import sys

sys.stdout.reconfigure(encoding="utf-8")

PUNKTE = {3: 174, 4: 197, 5: 218, 6: 237, 8: 271, 12: 329, 16: 378}

xs = [math.log(l) for l in PUNKTE]
ys = [math.log(x) for x in PUNKTE.values()]
n = len(xs)
mx, my = sum(xs) / n, sum(ys) / n
b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
a = math.exp(my - b * mx)
print(f"Potenzgesetz: XP(L) = {a:.1f} * L^{b:.3f}")
for l, xp in PUNKTE.items():
    print(f"  L{l:2}: gemessen {xp}, Modell {a * l ** b:6.1f}")

# Alternative: lineare Form a + c*L ?
c = (PUNKTE[16] - PUNKTE[3]) / 13
print(f"Linear aus L3/L16: {PUNKTE[3] - 3 * c:.1f} + {c:.2f}*L ->",
      {l: round(PUNKTE[3] - 3 * c + c * l) for l in PUNKTE})
summe = sum(a * l ** b for l in range(1, 20))
print(f"Summe XP L1->L20 (Potenzgesetz): {summe:,.0f}")

# --- Effizienz-Prüfung: 60 % + 4 % × gewichteter Level, × Merkmal ------------------------------
GEWICHT = {"Laufrad/Mud Wheel": (0, .7, .3, 0), "Wasserrad pflegen": (0, .7, 0, .3),
           "Wiege schaukeln": (.7, 0, .3, 0), "Schleppen": (.5, .5, 0, 0)}


def effizienz(werte, job, faktor=1.0):
    lv = sum(w * g for w, g in zip(werte, GEWICHT[job]))
    return (60 + 4 * lv) * faktor


FAELLE = [  # (Name, Werte Kraft/Tempo/Ausdauer/Geschick, Job, Merkmal-Faktor, angezeigt)
    ("Moses (Pharaoh's Favourite ×1,2)", (8, 16, 12, 12), "Laufrad/Mud Wheel", 1.2, 143),
    ("Moses", (8, 16, 12, 12), "Wasserrad pflegen", 1.2, 143),
    ("Moses JETZT an der Wiege", (8, 16, 12, 12), "Wiege schaukeln", 1.2, 116),
    ("Sobekankh", (6, 3, 3, 5), "Schleppen", 1.0, 78),
    ("Sobekankh am Schlammrad (Vergesslich: Maschinen −8 %)", (6, 3, 3, 5), "Laufrad/Mud Wheel", 0.92, 66),
]
print("Effizienz (Steam-Screenshots 3850330514, 3852745431):")
for name, werte, job, f, soll in FAELLE:
    ist = effizienz(werte, job, f)
    print(f"  {'ok ' if abs(ist - soll) < 1 else 'FEHLER'} {name}, {job}: Modell {ist:.1f} % | Spiel {soll} %")
