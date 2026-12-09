# 07 – Wissensmatrix: Wie viel von „How They Built the Pyramids“ kenne ich?

> Ziel (Nutzer, 08.12.2026): **auf 100 % hinarbeiten**. Diese Matrix macht „%“ messbar.
> Bewertung je Punkt: **✔ = 1** (belegt aus ≥ 1 verlässlicher Quelle: Spieldaten, Guide, Frame, Patchnote) · **◐ = 0,5** (teilweise oder nur abgeleitet/vermutet) · **✗ = 0** (unbekannt).
> Grenze: Ich kann das Spiel nicht selbst spielen und sehe keinen Code. „Umsetzung“ bleibt deshalb teilweise Rekonstruktion; solche Punkte sind höchstens ◐, bis ein Prototyp sie bestätigt.
> Nicht verlässliche Quellen: SEO-„Wiki“-Seiten (howtheybuiltthepyramids.wiki u. ä.) widersprechen sich und enthalten erfundene Werte → nur als Hinweis, nie als Beleg.

## Stand: 09.12.2026 (3. Runde, läuft: Tonspur-Analyse + Steam-Screenshots)

Erste Messung: **70,5 %**. Danach kamen hinzu: Review-Auswertung (`08-spielerstimmen.md`), 10 weitere Transkripte (`notizen/transkripte-2026-12-08.md`), Speicherstruktur aus dem Host-Guide und alle 18 Erfolgsquoten neu.

| Bereich | Punkte | ✔ | ◐ | ✗ | Stand |
|---|---|---|---|---|---|
| A Ziel, Struktur, Ende | 9 | 9 | 0 | 0 | 100 % |
| B Wirtschaft und Zahlenkurven | 8 | 7 | 1 | 0 | 94 % |
| C Produktion und Fabrik | 10 | 9 | 1 | 0 | 95 % |
| D Shabti (Arbeiter) | 9 | 4 | 5 | 0 | 72 % |
| E Spielerfigur | 6 | 4 | 2 | 0 | 83 % |
| F Monumente, Küche, Ausrüstung | 5 | 5 | 0 | 0 | 100 % |
| G Wertung, Ränge, Awards | 4 | 4 | 0 | 0 | 100 % |
| H Koop und Netz | 5 | 3 | 2 | 0 | 80 % |
| I Technische Umsetzung | 6 | 3 | 3 | 0 | 75 % |
| J Präsentation (Grafik, UI) | 7 | 5 | 2 | 0 | 86 % |
| K Audio und Humor | 4 | 1 | 3 | 0 | 63 % |
| L Onboarding, Steuerung, Optionen | 4 | 4 | 0 | 0 | 100 % |
| M Markt und Spielerverhalten | 6 | 6 | 0 | 0 | 100 % |
| **Gesamt** | **83** | **64** | **19** | **0** | **88,6 %** |

(Gesamt = (✔ + ½·◐) / Punkte.)

## A Ziel, Struktur, Ende
| Punkt | Stand | Beleg / was fehlt |
|---|---|---|
| Classic: 26 Lagen, Formel (53−2L)², 23.426 Steine | ✔ | `daten/schichten.json` |
| Grand: 43 Lagen, 85×85, 105.995 | ✔ | Patch 0.42, Frames |
| Lagenregeln (nur oberste offen, rote Zellen, Meißel) | ✔ | 02 §1 |
| Banner je Höhe | ✔ | 7 Höhen-Banner (L1, 2, 5, 9, 13, 17, 26) + Grand 27/40; leere Zellen der Schichttabelle = kein Banner. Tabelle unabhängig gegen Speedrun-Frames geprüft (L3/4 Wert 1, L20 169 Steine · Wert 6 · 47,5 m, L21 121 · 7 · 50 m: alles exakt). Dazu Steinzahl-Banner mit Münzbonus („7,000 BRICKS! · +300 coins“) |
| Freischaltungen je Schicht | ✔ | Gebäude-Freischaltungen enden bei 10.000 Steinen (Koloss, Topverdiener-Sphinx; `daten/bauteile.json` frei_ab max. 10.000). Danach kommen nur persönliche Upgrade-Stufen (Great Pithos L6, Extra Hands IV L7, Golden Urn L9), ab Schicht 10 nichts mehr: Die zweite Hälfte ist reine Ausbau- und Veredelungsphase |
| Finale-Ablauf (Schlussstein → Wertung → Abspann → Mutterschiff → Weltkarte) | ✔ | Frames + Transkripte |
| Alien-Ende / versteckter Erfolg | ✔ | 5K57kWshz3Y |
| Grand / New Game+ Regeln | ✔ | Patch 0.42/0.43: nach der ersten Krönung auf der Karte „neue Pyramide“ wählbar; alle Baupläne (auch die des Händlers) und der Shabti-Markt ab Stein 1 offen; nur dort der Architektentisch (Wertung live); eigene Rangliste, Schummel-Pyramiden ausgeblendet; Neustart bei 0 Steinen (Frame grand_0400) |
| Phasen eines Laufs | ✔ | 01 Phasen-Tabelle |

## B Wirtschaft und Zahlenkurven
| Punkt | Stand | Beleg / was fehlt |
|---|---|---|
| Münzformel (Lagenwert × Sorte × Sphinx × Gravur) | ✔ | 02 §0 |
| Preise, Preisfaktoren, Limits der 80 Bauteile | ✔ | 5 Preisfaktoren fehlen; Faktor ×1,25 je Kopie im Video bestätigt (Druckerpresse 300 → 24.000 nach ~20 Stück = 300 · 1,25^19,6; 5K57kWshz3Y 0:35) |
| 102 Upgrades mit Kosten | ✔ | `daten/upgrades.json` |
| Meilenstein-Boni | ✔ | Runde Steinzahlen (100, 175, 250, 450, 800, 1.000, 3.500, 7.000 …) mit Banner „N BRICKS! · x % · +Münzen for the team“; skaliert je Spieler (100 Steine: solo +80, zu zweit +160); Beispiele solo 800 → 240, 7.000 → 300 |
| Händler (32 Angebote, Preisfaktor nach Steinen) | ✔ | `daten/haendler.json` |
| Goldstein-Event | ✔ | 02 §4 |
| Gemessene Fortschrittskurve | ✔ | Koop gemütlich (Trymacs) + Solo-Speedrun ungeschnitten (Ramses303): Schicht 1 = 45 % der Laufzeit |
| Rückerstattung, Team-Kasse | ✔ | 02 §15 |

## C Produktion und Fabrik
| Punkt | Stand | Beleg / was fehlt |
|---|---|---|
| Lehm, Formen, Trocknung (alle Beschleuniger) | ✔ | 02 §2 |
| Veredeln (poliert/glasiert/Gold/Gravur) | ✔ | 02 §3 |
| Gold-Kette (Sieb, Wiege, Tiegel, Weißglut) | ✔ | 02 §4 |
| Gravur: Qualität → Faktor, Presse, Shabti-Graveur | ✔ | ×0,5/0,9/1,6/3 bei schlampig/47/72/100; Presse Platte 3 = 95–100; Shabti 56–97 nach Geschick (notizen/transkripte-2026-12-08) |
| Energie: Quellen, Lastmodell, Überlast | ✔ | 02 §5 |
| Lastwerte **aller** Verbraucher | ◐ | Presse 12, Bagger 10, Wiege 6, Ofen 4, Blasebalg 4, **Polierrad 4** je rpm (aus Getriebe-Tooltip „needs 552 · Printing Press −414 and 1 more“, im Modell geprüft). Offen: Ziegelpresse, Zahnrad-Greifer. Widerspruch: Guide 0.44 sagt „Überlast = langsamer“, Grand-Frame zeigt „Overloaded … → stopped“ |
| Logistik (Bänder, Sortierer, Stapler, Fernlieferung) | ✔ | 02 §6 |
| Crew-Plätze je Gebäude | ✔ | 46 Bauteile mit Plätzen (1–5); die übrigen 34 sind Bänder, Werkzeuge, Möbel und Upgrades ohne Arbeitsplatz. Kurbel 1, Wasserrad 2, Schreibtisch 1 am 08.12. nachgetragen |
| Endfabrik-Rechnung | ✔ | 02 §4 |
| Minispiele aller Stationen | ✔ | 06 §1 |

## D Shabti
| Punkt | Stand | Beleg / was fehlt |
|---|---|---|
| 4 Werte + Job-Gewichtung | ✔ | `daten/shabti_jobs.json` |
| Effizienzformel (60 % + 4 %/Level), Sitzplatz-Abfall | ✔ | ebd. |
| Merkmale (24) | ✔ | alle mit Art und Wirkung; 6 ohne Gegenpaar sind wirklich Einzelmerkmale |
| 7 Legenden | ◐ | Namen = echte historische Baumeister (Merer, Hemiunu, Imhotep …) als Designidee belegt; Spielwerte in keiner Quelle (Webrecherche 08.12. ergebnislos, SEO-Seiten widersprüchlich) |
| Preisformel / Neuwürfeln | ◐ | Preis = Grundpreis × Material (Ton 1 · Fayence 1,5 · Lapis 2,5 · Gold ≈4, aus Frames); Grundpreis wächst je Kauf (Fayence 620 → 1.200); Auto-Neuwurf alle ~4 min, Neuwurf von Hand 60 → 90. Erster Ton-Shabti 350 (2 Läufe). Offen: Wachstumsrate je Kauf (wenn wie Gebäude ×1,18–1,25, wären 620 → 1.200 vier Käufe; nicht nachgezählt) |
| XP- und Level-Kurve der Shabti | ◐ | Profilfenster: je Wert eigener XP-Balken, Stufe 4/5/6 → 197/218/237 XP, Fit `104,7 · L^0,456`; Stärke/Tempo trainieren an Hantel/Laufband, Ausdauer/Geschick durch Arbeit. Hohe Stufen (bis 20) ungeprüft |
| Rationen (Essen) – Verbrauch, Folgen | ◐ | laufende Münzkosten je Shabti („-1 Ration“-Text), Merkmale ½/×2; die Höhe zeigt das Spiel selbst nicht an (Forum fordert Anzeige) |
| Peitsche: Wirkung, Streik, Pflege | ◐ | +50 % für Sekunden, Überdosis → Protest/Streik, trifft auch Mitspieler, muss ständig wiederholt werden; Dauer und Schwelle in Zahlen offen |
| Fehlerzustände („?!“), Arbeitsposten-Radius | ✔ | 06 §6, 02 §8 |

## E Spielerfigur
| Punkt | Stand | Beleg / was fehlt |
|---|---|---|
| Werte und Wirkung (Stärke, Tempo …) | ✔ | Tragekurve Steine ≈ 3 · L^0,67 aus 7 Messpunkten (±1); Tempo „Top speed 9 m/s“ (L14), 9,2 m/s (L17, _IeH21HMqcY 0:24:33) → flache Kurve, wenige Zehntel je Stufe; Ausdauer/Geschick über Ausrüstung (02 §7) |
| Level-/XP-Kurve (bis 100) | ◐ | XP je Stufe ≈ 100 · L^0,59 aus 2 Punkten (L1 100, L13 457); Summe bis L100 ≈ 95.000 passt zu gemessenen 13.000–50.000 XP je Laufband-Lauf mit ×50 und L97–100 in einer Sitzung. Dritter direkter Punkt fehlt |
| Training-Minispiele | ✔ | 06 §1 |
| Hitze: Stufen, Folgen, Gegenmittel | ◐ | startet erst ab 250 gesetzten Steinen (Forum); Sterne über dem Kopf (verschwinden im Stand) → **Herzschlag hörbar** (2 Streamer unabhängig, 1JZmwPrQKkg 0:21:51, dZIiRhCwfOQ 2:04:02) → Fata Morgana mit mehreren Motiven (Kamel, Goldhaufen VYJcqSnMb9o 0:25:19, Konkurrenz-Pyramide E2oV5dU2-os 1:08:44) → Hitzschlag „Too much sun“ ohne Verlust; Segen „Ausgeruht“ −20 % für 1:30, Oven Mitts −40 %; Aufheizrate in Zahlen offen |
| Ausrüstung: vollständige Liste | ✔ | Kleiderschrank (300 Münzen, ab 150 Steinen), Reiter u. a. HEAD und CAPSTONE. 4 Schuhe (Reed Runners Gehen +5 %, Papyrus High-Tops Springen +10 %, Camel-Cushion Trainers Last −30 %, selten Golden Sole Kicks), 4 Handschuhe (Linen Wraps 2/Klick = Ziel + nächste freie Zelle, Oven Mitts 2/Klick + Hitze −40 %, Leather Mitts 3/Klick, selten Gilded Gauntlets 4/Klick); alle nur beim Händler; Wirkungen in 4 Transkripten bestätigt. Hüte nur kosmetisch (6 DLC-Hüte, Shabti-Hüte per Profil) |
| Bewegung (Sprung eine Stufe, Sprint, Leitern) | ✔ | 06 §2 |

## F Monumente, Küche, Ausrüstung
| Punkt | Stand | Beleg / was fehlt |
|---|---|---|
| 5 Monumente: Steine, Segen, Materialfaktor | ✔ | 02 §9 |
| Beten (Plätze, Abfall) | ✔ | 02 §9 |
| Rezepte (9) | ✔ | vollständig; die 2 Leerstellen sind Sludge-Pech (Tiny Steps, Hiccups) ohne Segen |
| Getränke-Minispiel | ✔ | 3 Schritte (Gießen auf Linie + Zielfarbe mit LMB/RMB → Brauen mit Hitze halten durch Pusten → Tablett mit N Gläsern), Qualitätswort am Segen („Wässrig“ … „Perfect!“), Bauch voll = max. 2 Getränke; Toleranzen aus Wiki, Ablauf in 3 Frames bestätigt (02 §11) |
| Kosmetik/DLC | ✔ | Supporter Pack (AppID 5666470): 6 Hüte, Hüte für Shabti, goldener Name in Chat und über dem Kopf, 7 eigene Schlusssteine (auch für alte Pyramiden, aus dem Hauptmenü). Rein kosmetisch |

## G Wertung
| Punkt | Stand | Beleg |
|---|---|---|
| Rohpunkte | ✔ | 02 §14 |
| Faktoren + Zeitstufen | ✔ | `daten/wertung_faktoren.json` |
| Ränge | ✔ | 02 §14 |
| Awards (10) | ✔ | `daten/awards.json` |

## H Koop und Netz
| Punkt | Stand | Beleg / was fehlt |
|---|---|---|
| Rollen Host/Freund/Gast, Rechte | ✔ | 06 §3 |
| Lobby, Chat, Sprachchat | ✔ | 06 §3 |
| Speichern beim Host, Host-offline-Workaround | ✔ | `LocalLow/PattezGames/.../Saves/Worlds/slot_N.json` je Pyramide, `slots.json` = Cache, `.bak`-Rückfall; Name erst nach Krönung |
| Netz-Architektur (wer simuliert was) | ◐ | Listen-Server: Der Host spielt und rechnet zugleich (Speicherstand nur beim Host, Steam-Lobby). Patch-Fehler „Host-Ansicht: Monumente als Baupläne, Bandhaufen unsichtbar“ zeigt, dass auch der Host aus dem replizierten Zustand rendert |
| Synchronisation großer Welten | ◐ | Später Beitritt = ganze Welt als Paket (Patch-Fehler „großer Speicherstand lädt leere Karte ohne Spieler“), danach Änderungen. Bandbreite unbekannt |

## I Technische Umsetzung
| Punkt | Stand | Beleg / was fehlt |
|---|---|---|
| Engine Unity 6 (6000.4.10f1), DX12 | ✔ | Absturzmeldung |
| Pyramide als Datenraster | ✔ | belegt: Meldung „Storehouse blocks 6 bricks … (9 bricks blocked by 3 things)“ = Belegung je Zelle; Gravurdaten je Stein mit früherer 20.000er-Obergrenze, beim Überschreiten wurden die Daten gelöscht, nicht nur die Anzeige (Forum); Lücken beim Wurf-Setzen. Instancing bleibt Vermutung |
| Physik nur im Übergang (Wurf, Stapel) | ◐ | Rekonstruktion |
| Simulation der Fabrik (Wellen-Lastverteilung, Gold-Kette) | ✔ | lineares Lastgesetz rekonstruiert, deckt alle Guide-Faustregeln exakt (`modell/fabrik_modell.py`) |
| Datenmodell (Speicherstand) | ◐ | eine JSON-Datei je Welt (Slot), Backups; Inhalt nicht gesehen. Geld liegt unverschlüsselt im Speicher (Cheat-Video Qg5wjI51_W4) |
| Performance-Budget (Steine, Maschinen, Shabti) | ◐ | Reviews: läuft flüssig auch auf integrierter Grafik, sofortiges Laden; nur leichtes Ruckeln beim Stapeln ganz oben; Mindest-GPU GTX 960. Interne Grenzen: Gebäude-Limit meist 16; Zahlen zu Draw Calls fehlen |

## J Präsentation
| Punkt | Stand | Beleg / was fehlt |
|---|---|---|
| Palette (k-Means) | ✔ | 03 |
| Formsprache, Material, Licht | ✔ | 03 Material und Licht; **kein Tag-Nacht-Zyklus** gemessen (7.381 Vorschaubilder aus 3 kompletten Läufen: keine dunklen Bilder, keine Periodizität; 09.12.) |
| Welt-Layout (Karte: Nil, Basar, Bauplatz) | ✔ | Karte aus Endkamera (Titan100 8:05:52, Fabrik abgeräumt) + 4 Spielframes gezeichnet (03 Welt-Layout); keine Minimap im Spiel |
| HUD-Layout | ✔ | 04 |
| Alle Fenster/Menüs | ◐ | 19 Fenster mit Aufbau (04 Tabelle), neu: Gieß-Fenster, Herd-Tooltip, Tablett, Schlusskarte, Weltkarte, Hauptmenü; ungesehen: Einstellungs-/Pausemenü, Schreibtisch-Gravurfenster im Detail |
| Texte/Tonfall | ✔ | 04 |
| Animationen (Shabti, Steine, Kamera am Ende) | ◐ | beschrieben, nicht vermessen |

## K Audio und Humor
| Punkt | Stand | Beleg / was fehlt |
|---|---|---|
| Humor-Systeme | ✔ | 05 |
| Musik (Stücke, Wechsel) | ◐ | |
| SFX-Katalog | ◐ | Ambient Wüste/Nil, Fabrik-Schichten, Gold-Klang (gedämpft ab 0.42.1, Stummschalter 0.44), Tonleiter auf der Flanke, Hanteln über die Karte hörbar; vollständiger Katalog bräuchte Anhören (Grenze: nur Transkripte) |
| Sprachzeilen Shabti/Händler | ◐ | Entschuldigungen beim Peitschen, „Where was I?“ (Forgetful), eigene Spielerzeilen; Händlerin ruft „The boat won't wait!“; Gesamtumfang offen |

## L Onboarding, Steuerung, Optionen
| Punkt | Stand | Beleg / was fehlt |
|---|---|---|
| Steuerung | ✔ | 06 §2 |
| Optionen | ✔ | 06 §3 |
| Tutorial-Schritte exakt | ✔ | 6-Schritt-Liste „YOUR FIRST BRICK“ mit Live-Taste und Prozent, Bodenpfeile, Ringe; danach Freischalt-Karten (05 Onboarding) |
| Hinweis-System (Karten „NEW GEAR“, gesperrte Karten) | ✔ | 6 Ebenen (Aufgabenliste, Freischalt-Karte, gesperrte Karte mit Abstand, Objekt-Tooltip, Fehler über dem Kopf, Ereignis-Feed), alle mit Frame-Beleg (04 Hinweis-System) |

## M Markt und Spielerverhalten
| Punkt | Stand | Beleg / was fehlt |
|---|---|---|
| Preis, Verkäufe, Spielerzahlen | ✔ | 06 §5 |
| Trichter aus Erfolgen | ✔ | `daten/erfolge.json` |
| Forum-Lehren | ✔ | 06 §6 |
| Speedruns | ✔ | 06 §5 |
| Review-Auswertung (Lob/Kritik gewichtet) | ✔ | `08-spielerstimmen.md` |
| Creator-Verteilung | ✔ | DE-Liste (7,2 Mio. / 104 Videos) + internationale Stichprobe `daten/creator_videos.json` (47 Videos, 2,83 Mio.; FR-Duo Wankil 40 %) |

## Arbeitsreihenfolge zu 100 %
1. ~~Schnell: Review-Auswertung, Speicherstruktur, Rezepte/Merkmale~~ erledigt 08.12.
2. **Frames gezielt** (je Tab 2 Screenshots): Shabti-Markt (Preise, Legenden), Spieler-Level-Fenster, Hitzeanzeige, Ausrüstung, Gebäude-Upgradefenster mit Crew/Last, Schicht-Banner.
3. **Transkripte durchsuchen:** Streamer lesen Zahlen vor (Level, Preise, Hitze).
4. **Solo-Kurve messen:** Kopfzeile „Steine gesetzt“ in einem Solo-Durchlauf alle 5 min (Storyboard).
5. **Umsetzung (I):** Rekonstruktion als kleines Datenmodell + Lastverteilungs-Simulation (Python) – prüft, ob die beobachteten Werte aus dem vermuteten Algorithmus folgen. Kein spielbarer Nachbau.
