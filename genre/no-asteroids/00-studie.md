# No Asteroids – Studie (Stand 07.12.2026)

> „Ein Asteroid, 5 Mio. m³, 90 Tage. Du hast eine Spitzhacke.“ Unruled Games, Release 24.11.2026, 6,23 €, 1–8 Spieler Koop + Crossplay, 3.684 Steam-Empfehlungen (7.12.), 100.000 Wunschlisten vor Release, 15 Updates in 10 Tagen.
> Quellen: `notizen-transkripte.md` (Floydsonson 100 %, Bingis 100 %, Max V2, Trymacs), `frames-log.md` (23 Bilder Zhain no-commentary), `steckbrief.md`, `steam_patchnotes.md`.

## 1. Kernschleife (Tag-Struktur = Roguelite-Rhythmus ohne Tod)
```
Morgen auf dem Schiff: Kaffee, Pflanze gießen, Dusche, Nachrichten, Tagesauftrag lesen
→ Lander (E) → Landestelle wählen → Schicht: abbauen solange Luft reicht (30–90 s, später Minuten)
→ Cargo voll / Luft knapp → Tether zurück → Erz verkaufen (Tagespreis!) → Werkstatt/Lander/Schiff kaufen
→ schlafen → nächster Tag (Tag zählt hoch, Asteroid rückt näher)
```
- **Ein Tag = eine Schicht.** Luft ist das Zeitbudget pro Lauf, die 90-Tage-Frist das Gesamtbudget. Blackout = Tag verloren (kein Game Over).
- Zweite Schleife: **Schiffs-Automation** (Turrets, Orbital Strike, Collapsar, Drohnen) zerstört parallel; am Ende ~57 % der Masse.
- Dritte Schleife: **Sammeln** (Fundstücke, Teleskop-Ziele, Erfolge, Putzen, Minispiele) auf dem Schiff zwischen den Schichten.

## 2. Ziel und Fortschrittsanzeige
- Asteroid = Voxel-Volumen 5.000.000 m³ mit Schichten (Regolith → Basalt → Core Metal → **Strange Matter** im Herz). Härtere Schichten = Werkzeugschranke.
- Zähler überall: Hangar-Großbildschirm („M³ LEFT“, „IT WILL MISS“), HUD oben Mitte mit Rollziffern + „−X m³ this shift“, GNN-TV, Abschluss-Urkunde.
- Asteroid wird sichtbar löchrig („Apfel mit Würmern“, man sieht hindurch), lose Brocken schweben weg → **Verfall des Ziels als Belohnungsbild**.
- Erfolge bei 10 / 50 / 75 % („Apple core“) / 100 %.

## 3. Werkzeug- und Waffenleiter
| Stufe | Werkzeug | Preis | Besonderheit |
|---|---|---|---|
| 1 | Pickaxe | – | 0,95 Dmg, 1,5 m Radius, 2/s |
| 2 | Sledgehammer | 500 $ | |
| 3 | Drill | 1.200–2.000 $ | Dauertreffer, Combo |
| 4 | Laser | 42–63 k | Reichweite |
| 5 | Plasma Cutter | 125 k | bricht Basalt/Core Metal |
| 6 | Missile Swarm | 600 k | Streu ↔ Tunnel-Modus |
| 7 | Lance / Slicer | 800 k–1,2 Mio | bricht Strange Matter, nach Orbital Strike/Collapsar |
- Werkzeug-Upgrades je 20 Stufen: Hit Power (+5 %), Tempo, Sweep (Radius), Luck (Krit/Triple-Hit). Combo-Multiplikator ×1,5 bei Dauerfeuer.
- Ladungen (Verbrauchsgut): Plain 400 $, Shaped 1.200 $, Mining Rig 6.000 $, Shaker 10.000 $, Singularity 25.000 $, Beacon 200 $; Stock-Upgrade 12 → 36.
- Drohnen: Digger, Prospector, Oxygen (+8–9 s Luft/min), Sapper (setzt Ladungen); Schiffsslots: Auto Cannon, Seismic Cannon, Air Generator, Tractor Beam, Orbital Strike, Collapsar (Schwarzes Loch), Laser Beam.

## 4. Wirtschaft
- **~12 Rohstoffe mit Tagespreisen** und Markt-Abweichung (−78 % bis +29 %), große Verkäufe drücken den Preis, Erholung über Nacht → „horten und bei Hoch verkaufen“. Später Gestein für 2 $/Einheit (ab Tag 35).
- Kompaktor macht Erz dichter (Ice 4×, Iron 3×, Gold 2×) = mehr in den Rucksack.
- Skills am Terminal: Refining (+6 %/Stufe, 20 Stufen), Buyers (+20 % Nachfrage, 10 Stufen).
- **Tagesaufträge** sind die Hauptgeldquelle: 150 $ → 134.000 $ (Menge X von Mineral Y, Volumen, Probe aus Tiefe, lose Brocken zerstören). Passen sich an Restmenge im Asteroiden an.
- **„Next Tool – $X to go“** am Verkaufsterminal und „CAN AFFORD“-Badges = immer sichtbares nächstes Ziel.

## 5. Schiff als Zuhause (Hub)
Hangar, Werkstatt, Kantine (Mikrowelle, Kaffee, Retro-PC mit Snake/Minesweeper/Tetris-Klon), Maschinenraum, Brücke (Teleskop, Pilotensitz, Self-Destruct), Museum (Vitrinen je Sammlung), Schlafzimmer, Dusche, Pflanzen. Rituale geben Tagesboni (Kaffee +Luft, Pflanze +1 %, Dusche, Erste Hilfe +15 s). Deko-Shop (Repair Station). Hochdruckreiniger-Minispiel (Räume 95–100 % sauber → Boni).

## 6. Sammeln und Geheimnisse
- **39 Fundstücke in ~8 Sammlungen** (From the Depths, Internet, Sci-Fi & Games, Lost in Orbit, Space History …), je 100 $–13,5 k und Set-Boni. Popkultur-Gags: Planet mit Rose, Monolith, Tesla Roadster, Golden Record, Dino-Tagebuch, Katze in Box.
- Scanner-Upgrade zeigt Funde mit Distanz. Schwebende Funde brauchen Jetpack-Präzision.
- Teleskop-Ziele (Erde: Buchmacher, Demo, Sekte; All: Nebel, Galaxien, Aliens hinter dem Mond).
- Story-Haken: GNN meldet Hohlraum unter der Far Side → **Strange Matter-Herz** mit Inhalt.

## 7. Ton und Präsentation
- Rahmen als **Papier-Comic**: UN-Sicherheitsrat vertagt, Held = Ex-Minenarbeiter mit roter Nase. Zettel „Impact in N days“ mit roter Stempelziffer. Ende: Konfetti-Siegerehrung, Urkunde mit Statistik, Polaroid des Helden.
- 3D-Spiel: saubere Sci-Fi-Industrie (Weiß/Grau, Orange, Warnstreifen, Cyan-Holo). Unter Tage dunkel mit hellen Effekten (Kritik: blendend, desorientierend).
- Politsatire über Nachrichten-Ticker („not a cent spent from the budget“), Wetten gegen den Spieler, Weltuntergangssekte.

## 8. Zahlen zur Spielzeit
- Floydsonson: ~1 Tag Spiel, 62 Spieltage; Zhain: 4:41 h Video, **59 Tage**, 51.029 Treffer, 2,17 Mio. m³ selbst + 2,83 Mio. durch Schiffswaffen, 23/39 Funde, 7,8 Mio. $ verdient.
- Kurve: Tag 6 → 0,4 %; Tag 25 → 3 %; Tag 37 → 10 %; Tag 45 → 20 %; Tag 52 → 48 %; Tag 59 → 100 % (Explosion der Schiffswaffen am Ende, wie Moon Sweepers' Roboter).

## 9. Probleme laut Läufen/Patches
- „UI cluttered“, Desorientierung unter Tage, Dauer-Strahl blendet → Scanner-Farbe/Ausblenden je Mineral, Drohnen aus dem Blickfeld nachgepatcht.
- Automation fühlt sich lange nutzlos an (Spieler „stiehlt“ den Drohnen die Arbeit) – erst die Statistik zeigt den Anteil. → Anteil der Automation **im HUD/Tagesbericht** zeigen.
- Mitten im Lauf Patch mit neuen Rohstoffen/Erfolgsänderungen → Spieler fühlen sich „gescammt“.
- Koop-Balance musste nachgezogen werden (90 % Erlös, teurere Endwaffen bei Crews).

## 10. Was ich übernehme
1. **Tag/Schicht-Struktur mit Ressourcen-Timer** (Luft) + harter Gesamtfrist: jede Runde kurz, klarer Abschluss, „noch ein Tag“-Sog.
2. Hub zwischen den Runden mit **kleinen Ritualen**, die Boni geben (Kaffee, Pflanze, Dusche) – Wärme statt Menü.
3. Schichtenhärte als natürliche Werkzeugschranke; Geheimnis im Kern als Story-Ziel.
4. Tagespreise + Tagesaufträge = jede Runde ein anderes Mini-Ziel ohne neue Inhalte.
5. Menüs am Ort (Werkzeugwand, Lander, Terminal) und „Next Tool – $X to go“ als Dauerziel.
6. Endstatistik als **Urkunde** (teilbar, Thumbnail-tauglich) + NG+ als **Auswahlkarte absurder Ziele** (Würfel, Burger, Gummiente) mit Prämie.
7. Fundstücke als Popkultur-Gags in Sammlungen mit Set-Boni + Detektor-Upgrade.
8. Anteil der Automation sichtbar machen, sonst wirkt sie wertlos.
9. Unter Tage: Orientierungshilfen (Rückweg-Tether, Kompass, Radar) sind Pflicht; Effekte dürfen das Bild nicht weiß fluten.
