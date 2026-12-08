# Digseum – Studie (Stand 08.12.2026)

> „A short incremental journey about digging up ancient relics and building the greatest museum ever.“ Rat Monthly (Solo), Release 09.12.2024, **2,99 €**, Solo, ~2,5 h, 8.153 Empfehlungen. Videos: Real Civil Engineer 1,35 Mio., Waligug 1,05 Mio., Floydsonson 772.000, DangerouslyFunny 634.000 Aufrufe – ein 3-€-Spiel mit Millionenreichweite.
> Quellen: Transkripte DangerouslyFunny „I Accidentally 100%ed Digseum“ (26 min), Dex „I 100% the Best Digging Incremental“ (1:10 h), Waligug „I dug 1,000,000 holes“ (58 min); `frames-log.md` (14 Bilder Carrot Helper, No Commentary); `steckbrief.md`, `steam_patchnotes.md` (2).

## 1. Kernschleife
```
Ort wählen (Eintritt kostet Gold) → Raster freiklopfen (Ausdauer begrenzt, „Schiffe versenken im Schlamm“)
→ Relikte finden → im Museum ausstellen → Besucher zahlen G/Besucher × Besucher/min (läuft im Hintergrund)
→ Upgrades (4 Stück!) → größere/stärkere Spitzhacke, mehr Ausdauer, mehr Besucher → nächster Ort
→ Dream Fragments (Splitter) finden → Prestige → Dream Tree → alles noch einmal, viel schneller
```
- **Aktiv + passiv getrennt:** Graben ist das einzige aktive Spiel (Klicken/Halten), das Museum verdient währenddessen.
- **Doppelfunde leveln:** Jedes Relikt hat ein Level; erneut gefunden → Level +1 → mehr G pro Besucher („Lv. 9 → 10, 156 → 182 G/Besucher“). Ort-Level steigt mit Grabungen und hebt alle Relikte des Ortes.
- Ein einziges Relikt kann 60 % des Einkommens tragen → man weiß immer, wo man graben will.

## 2. Zahlen und Kurve
- Start: 2 G/Besucher, 2 Besucher/min = **4 G/min**, 10 Ausdauer, Spitzhacke 1×1.
- Nach 1 Minute ~2.000 G/min, 3 min ~330.000, 7 min 41 Mio. G/min → erstes Prestige bei ~7–8 min.
- Ende: 1,61e27 G/Besucher, 3.100 Besucher/min, **4,98e30 G/min**; Erfolg „Octillionaire“.
- 12 Orte + Bonus-Orte: Mud Pit → Forest of Secrets → Echo Cave → Mushroom Grotto → Lost Pyramids → Mount Stone → Snowy Summit → Mucky Marsh → Jungle Temple → Volcanic Wasteland → Cloudtop Castle → Rainbow Bridge (1e19) → Key to Heaven → Astral Plane (5e26, unendlich Splitter) → Brink of Reality (Finale, 1 Relikt).
- Jeder Ort hat eigenes Material (Schlamm, Stein, Schnee, Wolke …) mit unterschiedlicher Härte → „Pickaxe Area“ hilft in Stein nichts, Stärke schon.

## 3. Upgrades (nur 4)
| Upgrade | Wirkung | Beispiel |
|---|---|---|
| Pickaxe Strength | Schaden je Schlag (Härte der Felder) | Lv 2 → 3: 10.000 G |
| Pickaxe Area | Fläche je Schlag (1 → 1,5 → 3×3 …) | 6.000 G |
| Stamina | Schläge je Grabung | 14 → 16: 8.000 G |
| Marketing | Besucher/min | 44 → 52: 15.000 G |
- Vier Knöpfe reichen, weil jedes Upgrade das **Graben-Gefühl sichtbar verändert** (Fläche!) oder das Einkommen verdoppelt. Später Preise wie 8e16.

## 4. Prestige: Dream Tree
- Währung **Dream Fragments** (türkiser Stern), versteckt in jedem Ort (Anzeige „0/6 Found“). Prestige setzt Gold, Upgrades, Ortlevel zurück.
- Baum (dunkelgrün, Sternenhimmel, gold umrandete gekaufte Knoten). Knoten-Arten:
  - Startwerte: Relikt-/Ortstartlevel, Basis-Besucher 2 → 10 → 38, Basis-Stärke, Basis-Ausdauer.
  - Behalten: Ort-Level, Relikt-Level, Upgrades, freigeschaltete Orte, 10 % Gold.
  - Splitter-Wirtschaft: „Mystic Radar“ +1 Splitter je Ort, Erscheinungschance 30 → 60 → 100 %, mehrere Splitter je Grabung, Wert je Splitter.
  - **Neue Mechanik:** „Ghost Digger“ (jeder Schlag gräbt zusätzlich ein Zufallsfeld), „Wishes“ (Splitter in +3/+5 Level für alle Relikte tauschen; Knopf gedrückt halten = Dauerkauf, Patch 1.1).
  - **Schwellen-Multiplikatoren:** „alle 100 Level ×100“, „Godlike Relics: alle 1.000 Level ×10.000“ → Ziel-Level statt Prozente; Zahl springt sichtbar (Giant Feather Lv 100 → 101: 2,5 Mrd. → 284 Mrd.).
  - „Reveal new upgrades“: Baum wächst während des Spiels, man muss heraus-zoomen.
- Rhythmus: 6–8 Prestiges in ~1,5 h; jeder Lauf holt den alten Stand in Minuten ein, dann neuer Ort.

## 5. Präsentation
- Pixelart, extrem reduziert: dunkelgrauer Grund (#2a2a2a-Bereich), weiße 1-px-Rahmen, Pixel-Schrift, Farben nur für Bedeutung: Gold = Geld, Türkis = Splitter/Dream, Rot = Schließen/Excavate, Grün = Kaufbar/Upgrades.
- **Das Museum ist der Fortschrittsbalken:** Sockel mit Relikten oben, darunter Besucher-Figürchen in allen Farben – erst 3, dann ein buntes Gewimmel, am Ende ein vollflächiges Konfetti-Meer. Kein Diagramm nötig.
- Grabung: Raster in der Mitte, Ausdauerbalken + Zahl oben, Splitter-Kästchen (□□□ → gefüllt) darunter; Bröckel-Partikel beim Schlagen.
- Fundfenster: „Relic Obtained! – Lv. 9 → 10 – 156 → 182 G/Besucher“ (Vorher → Nachher in Gelb), daneben großer roter „Quick Restart“ (Patch 1.1).
- HUD unten: Gold links, Splitter-Anzahl, drei Knöpfe Upgrades / Dream Tree / Excavate; links unten Kasten G/Besucher, Besucher/min, G/min.
- Lo-Fi-Soundtrack (Loyalty Freak Music, frei lizenziert).

## 6. Erzählung und Ende
- Zwei Sprechblasen-Figuren (blau) kommentieren knapp („What if there were still people living in there?“ beim Kartenwechsel).
- Splitter heißen **Dream** Fragments, Wunsch-Knöpfe „Wish“ → Vorbereitung der Pointe: Im letzten Ort (Brink of Reality) gibt es nur ein Relikt; ein schwarzes Loch saugt alles ein, die Figur **wacht auf** – Eröffnung des echten Museums mit 3 Besuchern – und legt sich wieder schlafen.
- Abspann als persönlicher Brief des Entwicklers („thanks for playing my weird little game“) + Hinweis auf die Steam-Entwicklerseite.

## 7. Was ich übernehme
1. **Wenige Upgrades, die das Handgefühl ändern** (Fläche, Stärke, Ausdauer) statt 50 Prozent-Knöpfe.
2. **Doppelfunde = Level** statt Müll → jede Aktion zahlt ein, auch spät.
3. **Ergebnis als Menge in der Welt** (Besuchergewimmel) statt Zahl – das Bild selbst wird immer voller.
4. Schwellen-Multiplikatoren (×100 bei Level 100) erzeugen konkrete Ziele und „Zahl-springt“-Momente.
5. Versteckte Prestige-Währung je Ort mit „x/6 Found“ → Grund, alte Orte erneut zu besuchen.
6. Quick Restart + Halten-zum-Kaufen: Reibung entfernen, sobald Spieler sie melden (Patch in Woche 1).
7. Pointe, die im Namen der Währung schon versteckt war; Abspann als Brief.
8. 3 € + 2,5 h + „100 % ist schaffbar“ = YouTube-Titel „I 100%ed …“ schreibt sich selbst.
