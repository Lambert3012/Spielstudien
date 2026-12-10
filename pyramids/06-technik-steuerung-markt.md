# 06 – Minispiele, Steuerung, Technik, Markt und Spieler-Lehren

## 1. Minispiele: erst Handarbeit, dann Maschine
Fast jede Station hat eine Handversion mit eigenem Geschicklichkeitsspiel. Die spätere Maschine ersetzt **genau dieses** Minispiel. So kennt man jeden Prozess aus eigener Hand, bevor man ihn abgibt.

| Station | Eingabe | Was man tut | Wer es später übernimmt |
|---|---|---|---|
| Lehmgrube | 2, LMB | Topf ziehen, 250 g alle 0,15 s schöpfen | Mud Wheel, Clay Dredge, Shabti (Mud) |
| Clay Mold | RMB | auf die Form pusten: +50 % Trocknung in 2,4 m | Fächer, Ofen, Obelisk |
| Papyrus-Fächer | RMB halten | bis 6 Formen in 3,6 m mit ×2,5 fächeln | Standing Fan |
| Polishing Stone | LMB, E, Maus | Ziegel auflegen, mit der Maus schrubben | Polishing Wheel, Shabti |
| Scribe's Bench | E, Maus | schwache Hieroglyphe ruhig nachzeichnen → Gravur bis ×3 | Printing Press, Shabti (Thoth's Hand) |
| Sifting Tray | A / D | Schale im Takt des Wassers schwenken | Rocker Cradle, Shabti |
| Crucible | RMB gemeinsam | zusammen ins Feuer blasen, weißglühend spart 25 % Gold | Pot Bellows, Shabti |
| Weight Bench | LMB im Goldbereich | Nadel-Timing, Treffer = Combo, Fehler bricht sie | Shabti trainieren selbst |
| Treadmill | W tippen | Band 3 → 14 m/s, wer nicht mithält, fliegt hinten runter | Shabti trainieren selbst |
| Treadwheel | W oder A/D | im Rad laufen, 6–28 rpm, bis 560 Stress | Shabti-Läufer |
| Hand Crank | LMB halten | kurbeln, 64 Stress bei 8 rpm | Shabti, Wasserrad |
| Mason's Chisel | E, LMB, RMB | im Goldband schlagen, 0,5 s hebeln, 4–6 Fugen | niemand |
| Lunch Hearth | E, Gießen | zwei Zutaten im Farbverhältnis eingießen, 25 s | niemand |
| Trebuchet/Katapult | E | beladen, abfeuern | Shabti-Schützen, Thoth's Baboon |

**Regel:** Jede Maschine braucht eine Handversion, die *Spaß* macht, aber nicht skaliert. Das Minispiel ist Tutorial und Wertmaßstab zugleich.

## 2. Steuerung (PC)
| Taste | Funktion |
|---|---|
| WASD, Leertaste, Shift | laufen, springen (eine Stufe), sprinten |
| LMB | platzieren, schöpfen, Maschine bedienen, Kiste füllen |
| RMB | ausladen, pusten/fächeln, drehen |
| E | benutzen, aufheben, loslassen; Horn mit vollen Händen |
| F | Upgrades; Einstellungen an Sortierer, Stacker, Zahnrädern |
| B | Bauplan-Menü (Hammer) |
| Q halten | abreißen (Monumente mit Rückfrage); Shabti: alle absetzen |
| R / Strg+R | drehen (Bandrampen 8 Stufen); Trolley-Glocke |
| G | werfen (Eimerkette mit Mitspielern) |
| C | Außenansicht |
| Mausrad | Steine pro Klick bzw. Bauebene |
| Enter | Textchat |
| Tab halten | Spielertafel: befördern, stummschalten, kicken, bannen |
| 1–3 | Werkzeuggürtel (frei belegbar, Tastensymbole statt Text) |

Gamepad: seit 0.42 jedes Fenster per Controller bedienbar (A/B/Y, LB/RB), Steam-Deck-Voreinstellungen; 0.44 „Xbox controllers fixed“, Gürtel-Tasten frei belegbar. Die Steam-Seite führt keine Controller-Kategorie; wie vollständig die Spielsteuerung per Gamepad ist, ist nicht belegt (korrigiert 10.12., vorher unbelegt „fehlte“).

## 3. Optionen und Koop-Rahmen
- Sprachchat aus / Push-to-Talk / Sprachaktivierung, optional **Nähe-Sprachchat**.
- 23 Sprachen, Auto-Wahl beim ersten Start; Textgröße, Kamerakomfort, getrennte Lautstärken, Goldstein-Sound einzeln stumm.
- Lobby: öffentlich / Freunde / Einladung, optional Passwort. **Rollen:** Fremde sind Gäste (dürfen nur Ziegel machen und setzen), Host und Freunde bauen, reißen ab, geben Geld aus.
- Speichern beim Host, Steam Cloud, automatische Backups. Gespeichert wird beim Verlassen (Alt+F4 verliert Fortschritt).

## 4. Technik
| Bereich | Befund |
|---|---|
| Engine | **Unity 6** (6000.4.10f1, aus einer Absturzmeldung), DX12 Standard, `-force-d3d11` als Fallback |
| Mindestsystem | Win10 64-bit, i3 3 GHz, 4 GB RAM, GTX 960, 2 GB Speicher (Download 441 MB) |
| Netz | Steam-Lobbys, ein Spieler hostet (Listen-Server, Host-Autorität), Versionsprüfung mit eigener Protokollnummer („0.44.0/p53“); Einzelspiel läuft ebenfalls als lokaler Host. Code-Zitate aus dem Forum (`Pantry.OnStartServer`, `LunchHearth.ServerFinish`) zeigen das NetworkBehaviour-Muster von **Mirror oder FishNet** (10.12., 07 H) |
| Weltgröße | 23.426 bzw. 105.995 Steine plus Hunderte Maschinen |

**Wie 100.000 Steine gehen:** Die Pyramide ist ein festes Raster (51×51 bzw. 85×85, je Schicht 2 schmaler). Jede Zelle ist ein Slot mit Sorte, Gravur, Qualität. Daraus folgen die Regeln „nur die oberste Schicht ist offen“, „Steine rasten ein“, „blockierte Zelle wird rot“. Gerendert wird mit großer Wahrscheinlichkeit gebündelt (GPU-Instancing); Physik haben nur getragene und fliegende Steine.

**Für eigene Unity-Spiele:** Monument = Datenraster + Instancing-Renderer pro Sorte; Physikobjekt nur im Übergang (Wurf, Trage-Stapel), beim Einrasten zurück ins Raster.

**Rechenregeln der Fabrik (rekonstruiert und geprüft, `modell/fabrik_modell.py`):**
- **Welle:** Jede Quelle trägt eine feste Last (Wasserrad 256, mit 2 Shabti 360), jede Maschine verbraucht Last × rpm (Presse 12/rpm, Bagger 10, Wiege 6, Ofen und Blasebalg 4). Übersetzungen heben die Drehzahl und kosten selbst nichts. Überlast: `ist_rpm = soll_rpm × min(1, Kapazität / Bedarf)`, und **alle** Maschinen der Leitung werden gleich langsam. Unter der Mindestdrehzahl (Presse 8, Blasebalg 4) steht die Maschine.
- Dieses eine lineare Gesetz erklärt alle veröffentlichten Faustregeln exakt: 2 Pressen @32 = 768 = 3 Wasserräder; 16 Wasserräder = 4.096 → 10 Pressen @32 oder 16 Pressen @21,3 rpm.
- Das Modell gleicht dem Spannungssystem („Stress Units“) der Minecraft-Mod *Create*. Das ist meine Einschätzung: Begriff „Stress“, rpm, kostenlose Übersetzungen und Verlangsamung statt Bruch passen genau dazu. Das Spiel übernimmt also ein bewährtes Tüftler-System, macht es aber gutmütiger (keine Blockade bei Überlast, nur Verlangsamung).
- **Gold-Kette:** Tiegel 3 Splitter/s × Gießen × Tempel × Besatzung, gedeckelt bei ×6. Endfabrik 16 Pressen Stufe 3 = 25.360 Gravuren/h ↔ 63,4 Splitter/s ↔ 4 Tiegel am Deckel (72/s). Alle Guide-Zahlen sind untereinander stimmig, also stammen sie aus denselben Spielformeln.
- Folgerung für die Umsetzung: Die Simulation braucht **keinen Takt je Maschine**. Es reicht, je Wellen-Leitung beim Umbau einmal Kapazität und Bedarf neu zu summieren (Graph-Komponenten), und jede Maschine produziert mit `Rate × ist_rpm / 32`. Das ist billig, auch bei Hunderten Maschinen.

## 5. Markt und Spieler-Trichter
- 5,99 $, Release 13.11.2026, ~77.000 verkaufte Kopien (Schätzung), 96 % positiv. **Spielerzahl stieg in Woche 4** (Spitze 8.416 am 6.12.), Spitzen jeweils am Wochenende, Patches jeweils kurz davor.
- **Stand 10.12.** (`auswertung/steam_stand_2026-12-10.md`): 3.356 Spieler gleichzeitig an einem Mittwochnachmittag, 1.784 Empfehlungen, kein neuer Patch seit 0.44, Krönungsquote 61,9 % (steigt weiter).
- Reichweite fast nur über Creator (7,2 Mio. Aufrufe in 104 Videos; DE-Kanäle fast die Hälfte). Offizielle Trailer: je ~3.000 Aufrufe.
- Trymacs-Folgen (yt-dlp, Stand 10.12.2026): Folge 1 „Die PYRAMIDE STEIN für STEIN BAUEN“ (VYJcqSnMb9o, 30.11.) **1,40 Mio.** · „PYRAMIDE in GOLD fertig GEBAUT!“ (t7KuT3rcpVM, 04.12.) **0,71 Mio.** · Grand in Gold (omEkdug88l0, 06.12.) **0,65 Mio.**
- **Internationale Stichprobe** (08.12., 15 Suchen in 8 Sprachen, `daten/creator_videos.json`): 47 Videos, 30 Kanäle, 2,83 Mio. Aufrufe. Das größte Einzelpaket ist das französische Duo Wankil Studio (1,13 Mio. = 40 %), dann ein russischer Kanal (0,33 Mio.), TheBorgGaming EN (0,22 Mio.), dazu Tamil-, japanische und polnische Kanäle. Drei Kanäle tragen zwei Drittel der Aufrufe. → **Reichweite kommt in Klumpen**: wenige große Koop-Kanäle je Sprachraum (DE: Trymacs 0,68 Mio.; FR: Wankil). Der Koop-Fokus des Spiels passt genau zu Duo- und Gruppenkanälen. Die 23 Sprachen öffnen diese Märkte überhaupt erst.
- **Die Spielziele sind Videotitel:** „in Gold“, „100 % von Hand“, „Weltrekord“, „alle Erfolge“. Golden Skin und Hand-Made sind eingebaute Video-Aufhänger.
- Trichter aus Erfolgen (Daten in `daten/erfolge.json`): 99 % erster Stein → 92 % Goldstein → 87 % Schicht 1 → 64 % Schicht 10 → **61 % krönen**. Der einzige große Verlust liegt in der ersten Schicht; wer Schicht 10 schafft, hört fast nie auf. Nur 18 % schaffen die Meister-Gravur (100).
- Speedruns nach 3 Wochen: solo 2:20 → 1:23 h, Koop 1:02 h. Das schärfste Prestige-Zeitlimit (solo 8 h) lässt also viel Raum; Druck entsteht erst durch das Gold-Ziel.

## 6. Lehren aus dem Steam-Forum (156 Themen)
1. **Fehlerzustände müssen sagen, *was* fehlt.** Häufigstes Problem: Shabti zeigen nur „?!“ (Reichweite zu klein, falsche Ebene, kein Weg).
2. **Host-Rechte von Anfang an:** Griefing in öffentlichen Lobbys, Wunsch nach Pause und Abriss-Bestätigung.
3. **Bestenlisten brauchen Prüfung:** Ein Spieler zeigte per Simulation, dass > 272 Steine/min solo nicht ehrlich möglich sind.
4. **Wörter zählen:** „Rations“ statt „Wages“ verwirrt, halb übersetzte Texte und vermutete KI-Texte schaden dem Eindruck.
5. **Kein Engpass darf Boni ignorieren:** Der Tiegel reagierte vor 0.43 auf keinen Bonus – nach Beschwerden bis ×6 beschleunigbar.
6. **Die Kernschleife trägt, wenn Spieler „mehr vom Gleichen, nur größer“ wollen:** eigene Pyramidengröße, Komplexe, NG+ mit besseren Werten, Zeitraffer.
7. Lose Reste brauchen einen Ausweg (Trick der Spieler: Band ins Wasser).

## 7. Datendateien zu dieser Studie
| Datei | Inhalt |
|---|---|
| `daten/bauteile.json` | 80 Bauteile: Freischaltung, Preis, Faktor, Limit, Crew, Wirkung |
| `daten/upgrades.json` | 102 Upgrade-Pfade mit Stufen, Kosten, Endwert |
| `daten/schichten.json` | 26 Schichten: Größe, kumuliert, Münzwert, Banner, Freischaltungen |
| `daten/shabti_traits.json` | 24 Merkmale mit Gegenpaaren |
| `daten/shabti_jobs.json` | Wert-Gewichtung je Job, Stufen- und Preisformel |
| `daten/haendler.json` | 32 Händlerangebote mit Bezahloptionen |
| `daten/rezepte.json` | 9 Getränke/Gerichte mit Segen und Nebenwirkung |
| `daten/erfolge.json` | 18 Erfolge mit Abschlussquote |
| `daten/awards.json` | 10 End-Awards |
| `daten/wertung_faktoren.json` | Prestige-Faktoren, Zeitstufen, Ränge |
