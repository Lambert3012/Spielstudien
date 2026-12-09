"""Rekonstruktion der Fabrik-Rechenregeln von "How They Built the Pyramids" (v0.44).

Kein Spielcode: ein Modell, das aus den veröffentlichten Werten (Guide g_3841863942, Patchnotes)
die Regeln ableitet und prüft, ob die gemessenen Faustregeln daraus folgen.
Aufruf: python fabrik_modell.py   (alle Prüfungen müssen "ok" melden)
"""

# --- 1. Wellen: Last ("Stress") je rpm, Quellen tragen feste Last ------------------------------
QUELLE = {  # getragene Last (unabhängig von der Drehzahl der Leitung)
    "Wasserrad": 256, "Wasserrad+1 Shabti": 320, "Wasserrad+2 Shabti": 360,
    "Tretrad (1 Shabti, 16 rpm)": 320, "Handkurbel (1 Shabti, 8 rpm)": 64,
}
TRETRAD_JE_RPM = 20  # Tretrad trägt rpm × 20: 16→320, 28→560 (Guide), 41→820 (Steam-Screenshot 3841041098, Shabti Tempo Lv7)
LAST_JE_RPM = {"Presse": 12, "Lehmbagger": 10, "Wiege": 6, "Glasurofen": 4, "Blasebalg": 4,
               "Polierrad": 6}  # Polierrad direkt abgelesen: "Braucht 84 Belastung" bei 14 U/min (Steam-Screenshot 3847967974)
# Jede Maschine zählt mit IHRER Drehzahl (nach Zahnrädern); Übersetzungen skalieren die Last nicht.


def tempo_handbetrieb_plus_welle(rpm):
    """Polierrad-Tooltip: "Alle 16 U/min bringen ×1 Tempo", 14 U/min -> ×1.88: Grundtempo 1 (von Hand) + rpm/16."""
    return 1 + min(rpm, 32) / 16
MIN_RPM = {"Presse": 8, "Blasebalg": 4}  # darunter steht die Maschine
MAX_NUTZ_RPM = 32                        # mehr bringt nichts


def leitung(quellen, maschinen, soll_rpm):
    """Eine Welle: alle Maschinen drehen gleich schnell. Übersetzungen (Speed Cogs) heben die
    Drehzahl, kosten aber selbst keine Last. Überlast -> laut Guide 0.44 proportional langsamer; ein Grand-Video (Version unklar) zeigt dagegen "Overloaded ... stopped"."""
    kapazitaet = sum(QUELLE[q] for q in quellen)
    bedarf = sum(LAST_JE_RPM[m] for m in maschinen) * soll_rpm
    ist_rpm = soll_rpm * min(1.0, kapazitaet / bedarf) if bedarf else soll_rpm
    laufen = [m for m in maschinen if ist_rpm >= MIN_RPM.get(m, 0)]
    return ist_rpm, kapazitaet, bedarf, laufen


# --- 2. Gold-Kette ----------------------------------------------------------------------------
SPLITTER_JE_GOLDSTEIN = {"normal": 20, "poliert": 16, "glasiert": 12}
SPLITTER_WEISSGLUT = {"normal": 15, "poliert": 12, "glasiert": 9}   # ab 85 % Hitze: -25 %


def tiegel_splitter_s(giessen=1.0, tempel=1.0, crew=1.0):
    """Schmelztempo: 3 Splitter/s × Gießen × Tempel × Besatzung, höchstens ×6."""
    return 3 * min(6.0, giessen * tempel * crew)


PRESSE_JE_H = {1: 720, 2: 1080, 3: 1585}   # Gravuren/h bei 32 rpm


def pruefe(name, ist, soll, tol=0.02):
    ok = abs(ist - soll) <= tol * max(1, abs(soll))
    print(f"{'ok ' if ok else 'FEHLER'} {name}: Modell {ist:,.1f} | Quelle {soll:,.1f}")
    return ok


if __name__ == "__main__":
    alles = []
    # Faustregel 1: zwei Pressen @32 rpm brauchen drei Wasserräder
    rpm, kap, bed, _ = leitung(["Wasserrad"] * 3, ["Presse"] * 2, 32)
    alles.append(pruefe("2 Pressen an 3 Wasserrädern, rpm", rpm, 32))
    rpm, *_ = leitung(["Wasserrad"] * 2, ["Presse"] * 2, 32)
    print(f"     (Vorhersage ohne Quelle: 2 Pressen an 2 Wasserrädern -> {rpm:.1f} rpm)")
    # Faustregel 2: 16 Wasserräder tragen 10 Pressen @32 rpm oder 16 Pressen @ ~21 rpm
    rpm, *_ = leitung(["Wasserrad"] * 16, ["Presse"] * 10, 32)
    alles.append(pruefe("10 Pressen an 16 Wasserrädern, rpm", rpm, 32))
    rpm, *_ = leitung(["Wasserrad"] * 16, ["Presse"] * 11, 32)
    print(f"     (11 Pressen: {rpm:.1f} rpm -> die 11. Presse kostet allen Tempo)")
    rpm, *_ = leitung(["Wasserrad"] * 16, ["Presse"] * 16, 32)
    alles.append(pruefe("16 Pressen an 16 Wasserrädern, rpm", rpm, 21.0, tol=0.03))
    # Schmelzdeckel: goldener Tempel ×3,8 × Gießen ×2 = 7,6 -> gekappt auf ×6 = 18/s = 7.200 Steine/h
    s = tiegel_splitter_s(giessen=2, tempel=3.8)
    alles.append(pruefe("Tiegel gekappt, Splitter/s", s, 18))
    alles.append(pruefe("Tiegel gekappt, Goldsteine/h (glasiert, Weißglut)", s / SPLITTER_WEISSGLUT["glasiert"] * 3600, 7200))
    # Volle Endfabrik: 16 Pressen Stufe 3 ≈ 25.400/h, brauchen ≈ 63 Splitter/s, 4 Tiegel reichen
    gravuren_h = 16 * PRESSE_JE_H[3]
    alles.append(pruefe("16 Pressen Stufe 3, Gravuren/h", gravuren_h, 25400, tol=0.01))
    splitter_s = gravuren_h / 3600 * SPLITTER_WEISSGLUT["glasiert"]
    alles.append(pruefe("dafür nötige Splitter/s", splitter_s, 63, tol=0.02))
    print(f"     4 Tiegel am Deckel schmelzen {4 * 18} Splitter/s >= {splitter_s:.1f} -> reicht")
    # Stromrechnung der Endfabrik: 16 Pressen @32 = 6.144 Last
    _, _, bedarf, _ = leitung(["Wasserrad"], ["Presse"] * 16, 32)
    print(f"     16 Pressen @32 rpm brauchen {bedarf} Last = {bedarf / 256:.0f} nackte Wasserräder "
          f"oder {bedarf / 360:.1f} mit je 2 Shabti (Limit 16 je Gebäude)")
    # Getriebe-Tooltip (Grand, Schicht 1): "machines need 552 stress, the line makes 460 ·
    # On this line: Treadwheel +460, Treadwheel, Printing Press -414 and 1 more (Polishing Wheel)".
    # Presse 414 / 12 = 34,5 rpm; Rest 138 = Polierrad 6/rpm bei 23 rpm, d. h. hinter Zahnrädern ×1,5
    # (34,5 / 1,5 = 23). Früher als "4 je rpm bei gleicher Drehzahl" gedeutet – der direkte Tooltip widerlegt das.
    rpm_presse = 414 / LAST_JE_RPM["Presse"]
    bedarf = LAST_JE_RPM["Presse"] * rpm_presse + LAST_JE_RPM["Polierrad"] * rpm_presse / 1.5
    alles.append(pruefe("Presse 34,5 rpm + Polierrad 23 rpm (Zahnräder ×1,5), Bedarf", bedarf, 552))
    print(f"     bei 460 Kapazität: {460 / 552 * 100:.0f} % (das Spiel meldet 'stopped': Mindest-rpm oder Aus bei Überlast)")
    # Polierrad-Tooltip (DE): "Welle 14 U/min -> ×1.88 Tempo · Durch Zahnräder ×1.75: 8 -> 14 U/min ·
    # Alle 16 U/min bringen ×1 Tempo · Braucht 84 Belastung · Leitung nutzt 224 von 512"
    alles.append(pruefe("Polierrad 8 rpm × Zahnräder 1,75", 8 * 1.75, 14))
    alles.append(pruefe("Polierrad-Last bei 14 rpm", LAST_JE_RPM["Polierrad"] * 14, 84))
    for rpm, soll in ((16, 320), (28, 560), (41, 820)):
        alles.append(pruefe(f"Tretrad-Kapazität bei {rpm} rpm", TRETRAD_JE_RPM * rpm, soll))
    alles.append(pruefe("Polierrad-Tempo bei 14 rpm", tempo_handbetrieb_plus_welle(14), 1.88, tol=0.005))
    print("ALLES OK" if all(alles) else "ABWEICHUNG – Modell prüfen")
