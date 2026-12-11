# TO-DO: Restlücken bis zum (theoretischen) 1:1-Nachbau – How They Built the Pyramids

Ziel (Nutzer 10.12.2026): so lange weiterarbeiten, bis ein 1:1-Nachbau *theoretisch* möglich wäre – kein Unterschied in
Regeln, Zahlen, Abläufen und Texten. Eigene Assets (Modelle, Klang, Musik) zählen nicht als Wissenslücke.
Quelle der Liste: Vault-Abschnitt 23 „Nachbau-Prüfung“. Abhaken mit Datum + Beleg.

## Regeln und Zahlen
- [x] 11.12. Team-Upgrades (5 Pfade, alle Stufen, Texte) mit Fan-Wiki abgeglichen – waren vollständig; Reichweite korrigiert (Leihen 9 → 21 m, Fangwinkel ±70° → ±170°, Ablegen +6 m)
- [x] 11.12. Herd-Einstellwerte (43 Spieldaten: Brau-Hitze 30 %/s pusten, −5 %/s, min. 35 %; Gieß-Minispiel; Qualitätsstufen) → `daten/rezepte.json` „tuning“
- [x] 11.12. Hantel-Minispiel vermessen (03NzRQAt0g0 3:43–3:55, 60 fps, `tools/hantel_messung` im Scratchpad → Werte in 02 §7): XP-Formel, Zonen, Zonen-Schrumpfung, Nadeltempo
- [~] Hitze-Zuwachs je Sekunde in der Sonne – abgeleitet ≈ 0,43/s (Fata Morgana 55 nach ≈ 127 s effektiver Sonne); zweite Messung (Ohnmacht-Zeitpunkt) fehlt
- [ ] Trockner-Stapelung („more fans stack, less each“) – 1 Beleg (Fächer +300 % + Bastet +50 % → ×4,25, Katze zählt halb). Tooltip-Scan ganzer Videos (`tools/tooltip_scan.py`) läuft
- [ ] Meißel-Minispiel: Goldband-Breite, Tempo
- [ ] Laufband-Minispiel: Beschleunigung des Bandes, Abwurfgrenze
- [ ] Goldstein-Event: Wahrscheinlichkeit je Form
- [ ] Belagerung: Flugbahn/Streuung Tribok, Katapult, Palmenschleuder
- [ ] Award-Messgrößen im Detail (Gleichstand, Mindestwerte)
- [ ] Wurf-Physik (G-Taste): Weite, Bogen
- [ ] Stärke-XP-Kurve neu fitten (neuer Punkt L4 = 237 passt nicht zu 100·L^0,592) – Trainings-Panel-Scan des Speedruns läuft

## Texte
- [~] 11.12. UI-Strings: ~90 Texte wörtlich (HUD, Erste Schritte, Kontext-Hinweise, Gym, Hammer, Ende) per `tools/ui_strings.py`, Vault §16; offen: Hauptmenü/Einstellungen/Lobby vollständig
- [x] 11.12. Abspann: 27 Witzzeilen + Aufbau + 4 Schlusszeilen (`tools/abspann_zeilen.py` → `auswertung/abspann_zeilen.tsv`, Vault §13); ~9 Merkmalssätze noch unbelegt
- [~] 11.12. NOW-Zeile: 3 Vorlagen belegt (Markt, „Working at the ‹Platz› · ‹%›“, „In ‹Spieler›'s arms“); Streik/Gym/untätig offen
- [x] 11.12. Shabti-Namen: Generator (Grundname + 1 Zusatz) + ~95 Grundnamen → `daten/shabti_namen.json`


## Abläufe und Bedienung
- [ ] Kamera-Sichtfeld, Standard-Mausempfindlichkeit
- [ ] Figur: Beschleunigung, Sprunghöhe in Zahlen
- [ ] Bauraster-Snapping für Bänder/Wellen

## Bleibt offen (nur mit dem Spiel; Spiel wird nicht gekauft)
- Netzbibliothek Mirror vs. FishNet, Bandbreite
- Draw Calls / Instancing-Nachweis
