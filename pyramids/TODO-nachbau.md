# TO-DO: Restlücken bis zum (theoretischen) 1:1-Nachbau – How They Built the Pyramids

Ziel (Nutzer 10.12.2026): so lange weiterarbeiten, bis ein 1:1-Nachbau *theoretisch* möglich wäre – kein Unterschied in
Regeln, Zahlen, Abläufen und Texten. Eigene Assets (Modelle, Klang, Musik) zählen nicht als Wissenslücke.
Quelle der Liste: Vault-Abschnitt 23 „Nachbau-Prüfung“. Abhaken mit Datum + Beleg.

> **Stand 11.12. abends: fertig, soweit ohne das Spiel möglich.** Offene [~]/[ ] Punkte sind aus öffentlichen Quellen ausgeschöpft (die Spielerhitze wird z. B. nirgends als Zahl angezeigt). Schließen ließen sie sich nur mit dem Spiel, das nach Nutzerentscheid vom 09.12. nicht gekauft wird. Für eigene Spiele: `BAUPLAN-3D-Incremental.md` §8.

## Regeln und Zahlen
- [x] 11.12. Team-Upgrades (5 Pfade, alle Stufen, Texte) mit Fan-Wiki abgeglichen – waren vollständig; Reichweite korrigiert (Leihen 9 → 21 m, Fangwinkel ±70° → ±170°, Ablegen +6 m)
- [x] 11.12. Herd-Einstellwerte (43 Spieldaten: Brau-Hitze 30 %/s pusten, −5 %/s, min. 35 %; Gieß-Minispiel; Qualitätsstufen) → `daten/rezepte.json` „tuning“
- [x] 11.12. Hantel-Minispiel vermessen (03NzRQAt0g0 3:43–3:55, 60 fps, Nadel/Zonen je Bild → Werte in 02 §7, Vault §7): XP-Formel, Zonen, Zonen-Schrumpfung, Nadeltempo
- [~] 11.12. Hitze-Zuwachs: zweite Messung (_IeH21HMqcY 36:00–43:13, Schatten-OCR je Sekunde, Ohnmacht 43:13) → r ≤ 0,28–0,31/s; widerspricht der ersten (≈ 0,43/s) → Zuwachs vermutlich nicht konstant (Rested −20 %, Tätigkeit?). Nachbau-Annahme 0,35/s, im Vault als Annahme markiert
- [~] 11.12. Trockner-Stapelung: verschiedene Quellen addieren (belegt); „+300 %“ war ein Einzelfächer Stufe IV, kein Stapel; Grundtempo 4 %/s bestätigt. Abschwächung mehrerer Fächer unbeziffert → Annahme Crew-Abfallkurve (×1, +0,6, +0,4, +0,3), im Vault als Annahme markiert
- [x] 11.12. Gravur-Minispiel (Schreibtisch): Faktor = 3^(2q−1) gefittet, Live-Wortstufen, Zusatzaufgabe Randlinien, ≈ 20 s je Motiv (_IeH21HMqcY 39:52)
- [ ] Meißel (Mason's Chisel, Stein ausschlagen): „strike in the gold, then pry it out“ – Goldband/Tempo unvermessen (Nebensache, seit 0.43 gratis)
- [x] 11.12. Laufband: 3,0 → 14,0 m/s, Beschleunigung 0,26–0,38 m/s², XP = 1 je Meter, Texte, Tempo-Formel per Banner bestätigt (E2oV5dU2-os 6:16, Vault §7)
- [x] 11.12. Goldstein-Event: keine Formwahrscheinlichkeit – zeitgesteuert (ab 200 Steinen alle 150–300 s wird eine *fertige* Form golden, 90 s; Fan-Wiki-Guide); Auswahl unter fertigen Formen vermutlich gleichverteilt
- [~] Belagerung: Reichweite (Tribok-Salve 63 m, bis 12 Steine), Flugzeit ≈ 1,5 s, Physik nur im Flug, Einrasten ins Raster belegt; Streuung/Bogenhöhe offen
- [~] 11.12. Awards: Mindestwerte vollständig (Mudslinger ≥ 1 kg, Trolley ≥ 50, Napper nur ab 2 Spielern); Gleichstand-Regel unbelegt
- [~] 11.12. Wurf (G): Weite 9 m (+3 m je Long-Reach-Stufe bis 21 m), Fangwinkel ±70° → ±170° belegt (Wiki-Upgradetexte); Bogenform/Flugzeit offen
- [x] 11.12. XP-Kurven: Tempo = ceil(40·√(1+2,25·L)) exakt (7/7), Stärke = round(95,79·(L+0,505)^0,6005), L0 60 (8/8); „L1 100“ widerlegt (`modell/spieler_fit.py`)

## Texte
- [~] 11.12. UI-Strings: ~90 Texte wörtlich (HUD, Erste Schritte, Kontext-Hinweise, Gym, Hammer, Ende) per `tools/ui_strings.py`, Vault §16; offen: Hauptmenü/Einstellungen/Lobby vollständig
- [x] 11.12. Abspann: 27 Witzzeilen + Aufbau + 4 Schlusszeilen (`tools/abspann_zeilen.py` → `auswertung/abspann_zeilen.tsv`, Vault §13); ~9 Merkmalssätze noch unbelegt
- [~] 11.12. NOW-Zeile: 3 Vorlagen belegt (Markt, „Working at the ‹Platz› · ‹%›“, „In ‹Spieler›'s arms“); Streik/Gym/untätig offen
- [x] 11.12. Shabti-Namen: Generator (Grundname + 1 Zusatz) + ~95 Grundnamen → `daten/shabti_namen.json`


## Abläufe und Bedienung
- [x] 11.12. Einstellungen vollständig wörtlich: Sichtfeld 74° (Regler ≈ 60–100°), Maus 1.00x, Gamepad 1.00x, Head bob/Kamerawackeln 100 %, alle Zeilen der 6 Gruppen (Vault §20 „Einstellungen“)
- [~] 11.12. Figur: Gehtempo 6,5 m/s (+ bis 5 m/s über Tempo-Stufen), Sprung schafft genau 1 Stufe (1,2 m), Schuhe/Getränke ±% belegt; Beschleunigung/Sprungzeit aus Ego-Video nicht messbar (Horizont bewegt sich bei Höhenänderung nicht)
- [~] 11.12. Bauraster: schon belegt Band 1 Kachel (Rampe 1 × 2 Kacheln, hebt 1,2 m), Monument-Zelle 1,25 × 1,5625 m, Grundflächen der 5 Monumente (x × z × y Blöcke), Merger/Splitter auf bestehende Bänder, R dreht; offen: Drehschritt Strg+R, Kachelmaß der Bänder in m

## Bleibt offen (nur mit dem Spiel; Spiel wird nicht gekauft)
- Netzbibliothek Mirror vs. FishNet, Bandbreite
- Draw Calls / Instancing-Nachweis
