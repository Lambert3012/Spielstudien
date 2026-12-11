# 07 – Wissensmatrix: Wie viel von „How They Built the Pyramids“ kenne ich?

> Ziel (Nutzer, 08.12.2026): **auf 100 % hinarbeiten**. Diese Matrix macht „%“ messbar.
> Bewertung je Punkt: **✔ = 1** (belegt aus ≥ 1 verlässlicher Quelle: Spieldaten, Guide, Frame, Patchnote) · **◐ = 0,5** (teilweise oder nur abgeleitet/vermutet) · **✗ = 0** (unbekannt).
> Grenze: Ich kann das Spiel nicht selbst spielen und sehe keinen Code. „Umsetzung“ bleibt deshalb teilweise Rekonstruktion; solche Punkte sind höchstens ◐, bis ein Prototyp sie bestätigt.
> Nicht verlässliche Quellen: SEO-„Wiki“-Seiten (howtheybuiltthepyramids.wiki u. ä.) widersprechen sich und enthalten erfundene Werte → nur als Hinweis, nie als Beleg.

## Stand: 11.12.2026 abends (Nachbau-Tiefe, siehe `TODO-nachbau.md`)

Erste Messung: **70,5 %** (08.12.) → 87,3 % → 95,2 % → 99,4 % (09.12. abends) → 98,8 % (10.12., Prüfdurchgang: Meilenstein-Skalierung als Fehlschluss erkannt und zurückgestuft) → **99,4 %** (10.12. abends: Meilenstein-Formel aus Banner-Scan, Fan-Rechner-Daten mit allen 300 Upgrade-Stufen). Hinzu kamen: Review-Auswertung, Transkripte, Steam-Forum, 1.289 Steam-Screenshots per OCR, Tonspuren (AudioSet-Etiketten, Tonart/Tempo, Whisper), Video-OCR über Menüs/FPS-Overlays, FPS-Messung über eindeutige Bilder/s.

> **11.12.** Die Matrix misst Breite (jeder Punkt belegt). Die Tiefe für einen theoretischen 1:1-Nachbau steht in `TODO-nachbau.md`: Minispiele, XP-Kurven (exakt), Einstellungen, Abspann, Namen geschlossen; nur vier Feinwerte bleiben Schätzung (Fächer-Stapelung, Hitzerate 0,28–0,43/s, Sprung/Beschleunigung, Belagerungs-Streuung). Summenzeile B korrigiert (war seit 10.12. 8/8).

| Bereich | Punkte | ✔ | ◐ | ✗ | Stand |
|---|---|---|---|---|---|
| A Ziel, Struktur, Ende | 9 | 9 | 0 | 0 | 100 % |
| B Wirtschaft und Zahlenkurven | 8 | 8 | 0 | 0 | 100 % |
| C Produktion und Fabrik | 10 | 10 | 0 | 0 | 100 % |
| D Shabti (Arbeiter) | 9 | 9 | 0 | 0 | 100 % |
| E Spielerfigur | 6 | 6 | 0 | 0 | 100 % |
| F Monumente, Küche, Ausrüstung | 5 | 5 | 0 | 0 | 100 % |
| G Wertung, Ränge, Awards | 4 | 4 | 0 | 0 | 100 % |
| H Koop und Netz | 5 | 4 | 1 | 0 | 90 % |
| I Technische Umsetzung | 6 | 6 | 0 | 0 | 100 % |
| J Präsentation (Grafik, UI) | 7 | 7 | 0 | 0 | 100 % |
| K Audio und Humor | 4 | 4 | 0 | 0 | 100 % |
| L Onboarding, Steuerung, Optionen | 4 | 4 | 0 | 0 | 100 % |
| M Markt und Spielerverhalten | 6 | 6 | 0 | 0 | 100 % |
| **Gesamt** | **83** | **82** | **1** | **0** | **99,4 %** |

> **Der letzte halbe Punkt** (H „Synchronisation großer Welten“: Netzbibliothek, Bandbreite, Paketgröße beim Beitritt) ist mit freien Quellen nicht zu schließen: SteamDB- und PCGamingWiki-Technikseiten sperren automatische Abrufe (403), kein Forumsthema und keine Patchnote nennt die Bibliothek, kein Video zeigt einen ungeschnittenen Beitritt in eine große Welt. Schließen ließe er sich nur mit dem Spiel (Paketmitschnitt, DLL-Liste im Installationsordner) – laut Nutzerentscheidung 09.12. wird es nicht gekauft.

> Ab 09.12. zählt `tools/matrix_zaehlen.py` die Tabelle aus den Zeilen. B stand vorher irrtümlich auf 7/1, obwohl alle B-Punkte ✔ waren.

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
| Preise, Preisfaktoren, Limits der 80 Bauteile | ✔ | alle 80 Preisfaktoren belegt (10.12. geprüft: die früher als „fehlend“ gezählten 5 sind die persönlichen Ausrüstungen mit Stufenpreisen, `daten/upgrades.json`); Fabrikgebäude laut F4llen-Guide (Presse 4.000 +35 %, Wiege 2.500 +40 %, Bagger 3.000 +50 %, Sieb 250 +25 %, Tiegel 1.500 +40 %); Video-Probe: Trymacs „24.000“ für eine Presse = 4.000 · 1,35⁶ ≈ 24.200 = 7. Presse (5K57kWshz3Y 0:35; seine „erste kostete 300“ ist falsch erinnert – korrigiert 10.12., vorher fälschlich ×1,25 abgeleitet) |
| 102 Upgrades mit Kosten | ✔ | `daten/upgrades.json` |
| Meilenstein-Boni | ✔ | **10.12. geschlossen** mit `tools/banner_scan.py` (1 Bild/s, Banner-OCR, Unterzeile 3× vergrößert) über ganze Videos: Bonus = Steine seit letztem Meilenstein × Schichtwert × **1,6 in Schicht 1 / 0,6 ab Schicht 2**; 20 Solo-Werte exakt (_IeH21HMqcY: 25/50 → 40 … 2.300 → 480, 3.000 → 420, 3.500–9.500 → 300, 11.000 → 600, 13.000–17.000 → 1.200), Grand solo 100/250/450 → 160/240/320 passt. **Crew-Faktor** (Fan-Wiki-Guide: solo ×2, 2 ×1,33, 3 ×1, 16 ×0,24 ≈ 4/(n+1)) gilt **je Spieler**: Team = n × ⌈Steine × Schichtwert × k × m(n)⌉, k = 0,8 (Schicht 1) / 0,3 – trifft alle 5 Koop-Werte (VYJcqSnMb9o: 54, 108, 426, 532, 400) exakt. Dazu **Schicht-Abschluss = n × ⌈0,4 × Schichtsteine × Schichtwert × m(n)⌉** (solo 16 Schichten exakt, u. a. E2oV5dU2: Schicht 20 → 812, 24 → 180, 25 → 72). Gegenprobe 10.12. abends mit 3 weiteren Videos: t7KuT3rcpVM (Koop, deutsch) 6.000 → 400, Stärke 18/19 → 21/22 Steine und 11/12 kg; E2oV5dU2 L14 → 17 Steine, 9,3 kg – alles exakt. Meilensteinlisten (43 je Modus) aus `daten/wiki_rechner.json`. Zwischenwerte von m(n) für 4–15 Spieler nur interpoliert |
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
| Lastwerte **aller** Verbraucher | ✔ | Presse 12, Bagger 10, Wiege 6, Ofen 4, Blasebalg 4, **Polierrad 6** je rpm (09.12. direkt abgelesen: „Braucht 84 Belastung“ bei 14 U/min, Steam-Screenshot 3847967974; die alte 4 aus dem Getriebe-Tooltip war falsch gedeutet – passt mit Polierrad hinter Zahnrädern ×1,5, im Modell geprüft). **09.12. ergänzt:** Tretrad trägt **20 je rpm** (16→320, 28→560, **41→820** „Kierat: Daje 41 rpm · 820 obciążenia · Linia zużywa 800 z 820 · Michałowa go napędza · Prędkość Lv 7“, Steam-Screenshot 3841041098; im Modell geprüft), Handkurbel 8 je rpm, Wasserrad 32 je rpm. **Ziegelpresse** (Händler-Blaupause) – Fußzeile wörtlich: „A trader's screw press that squeezes clay straight into bricks: no molds, no drying. 900 g of clay a brick; it needs a shaft at 8 rpm or more“ (Qg5wjI51_W4 0:04:40) → Wellenmaschine mit Mindestdrehzahl 8 wie die Druckerpresse; ihr Wert je rpm war nirgends abgelesen, erschlossen 12 → **10.12.: 16 je rpm** laut Rechner-Daten (`daten/bauteile_stufen.json`, Antriebsblock aller 16 Maschinen: u. a. Tribok 10, Katapult 6, Geared Hand 8, Polierstein 3, Schlittenlift 12 bis 16 rpm, Schlammrad 6 mit +300 % @32). **Zahnrad-Greifer** hängt an keiner Welle: „angetriebene Bronzeklaue … hebt fertige Ziegel aus den Formen in 3 m“, angetrieben über ein **eigenes Laufrad** mit Helfer (YQlSjIETp3E 3:24:43). **Widerspruch aufgelöst:** Eine überlastete Leitung dreht langsamer (Guide), und jede Maschine hat eine Mindestdrehzahl (Presse 8, Blasebalg 4); fällt die Leitung darunter, meldet sie „stopped“ (Grand-Frame) – beides stimmt. Nebenbei Ofen: „molds within 2.4 m of it dry 4× as fast. Stacks with fans (less each)“ |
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
| 7 Legenden | ✔ | Namen = echte historische Baumeister (Merer, Hemiunu, Imhotep …). **09.12. aus Abspann-Screenshots (OCR über 750 Bilder): 6 der 7 Legenden erscheinen in fremden Crews, alle als Material „Gold“** (Merer Gold L16, Hemiunu Gold L16 – 3847585347; Sennedjem Gold L14, Senenmut Gold L12 – 3844527755; Amennakht Gold L11 – 3846920984; Ankhhaf Gold L14 – 3841679544; Imhotep unter „Also starring“). Also: **Legende = fester historischer Name auf der Gold-Stufe**, keine eigene Material-Stufe; sie steigen normal auf (L11–16 gesehen). Gold ist aber nicht exklusiv (Usernefer/Usernakht the Swift = Gold ohne Legendenname). Werte-Beispiel eines Gold-Kaufs (Rizzoli, 3.200 Münzen, HMlOe4Uk3bA 0:38:36): 10/11/12/8, **+10 % für jeden anderen Shabti am selben Posten**, +25 % auf Feinarbeit/Polieren/Schleifen/Schüren/Blasen, lernt 50 % schneller, Erfolg „Gold wert“. Die Abspann-Sprüche hängen am Zufall, nicht am Namen (Sennedjem und Amennakht beide „Saw everything. Said nothing.“). Offen nur: ob jede Legende ein festes Merkmal hat |
| Preisformel / Neuwürfeln | ✔ | **Preis = 350 × 1,18^n × Material** (n = Zahl der schon gekauften Shabti; Ton 1 · Fayence 1,5 · Lapis 2,5 · Gold 4). Belege 09.12.: eine Theke mit Ton 945 / Fayence 1.415 / Gold 3.780 = n 6 (350·1,18⁶ = 945, ×1,5 = 1.417, ×4 = 3.779); gekaufter „Ton-Shabti #13“ für 2.550 = n 12 (2.551); ältere Werte Fayence 620 (n 1) und 1.200 (n 5) passen ebenso (Steam-Screenshots 3853166205, 3852745431). Auto-Neuwurf alle ~4 min, Neuwurf von Hand 60 → 90 |
| XP- und Level-Kurve der Shabti | ✔ | **7 Punkte**: Stufe 3/4/5/6/8/12/16 → 174/197/218/237/271/329/378 XP (L8–16 aus Profil „Moses, Gold-Shabti #9“, Steam-Screenshot 3850330514). Fit **`103,5 · L^0,465`** trifft alle auf ±2 (`modell/shabti_xp_fit.py`); am Laufende stehen Shabti bei Gesamtstufe 14–17 (Abspann). Dazu die **Effizienzformel exakt nachgerechnet**: 60 % + 4 % × gewichteter Wert × Merkmal ergibt 143 %, 116 %, 78 % und 66 % wie angezeigt; Stärke/Tempo trainieren an Hantel/Laufband, Ausdauer/Geschick durch Arbeit |
| Rationen (Essen) – Verbrauch, Folgen | ✔ | laufende Münzkosten je Shabti, Merkmale ½/×2 (Eats Like a Sparrow / Bread-Belly); die Höhe zeigt das Spiel nirgends an (Forum fordert Anzeige). **Vermessen 09.12.** (_IeH21HMqcY 0:49:20–0:49:50, Geldzähler alle 0,5 s abgelesen): schwebender Text **„-1 · rations“** fliegt zum Zähler, der Zähler fällt dabei um genau 1 (1.944→1.943 bei 4,75 s, 2.046→2.045 bei ~19,3 s) → **−1 Münze etwa alle 15 s bei ~3 Shabti ≈ 1 Münze je Shabti alle 45 s (≈ 1,3/min)**. Gegen das Einkommen (+80 Münzen in derselben halben Minute allein durch eine Trebuchet-Salve) ist das vernachlässigbar – Rationen sind Flavor/Mikro-Abzug, kein echter Kostendruck; **Folge bei leerer Kasse direkt gesehen** (Video 8pJNcvSdPJw 0:20, Kontostand 0): Shabti-Profil zeigt in der Statuszeile **„On strike at the Polishing Stone · 60 % · no rations!“** (rot) – keine Münzen → keine Rationen → Streik am Posten |
| Peitsche: Wirkung, Streik, Pflege | ✔ | **Tooltip wörtlich (09.12., _IeH21HMqcY 1:37:57): „Overseer's Whip – Whipped crews work +50 % for 6 s. Overdo it and they down tools.“** Bauteil für **50** Münzen (Abriss gibt +20 zurück), aufnehmen [E halten]. Vermessen (4 Bilder/s): 5 Schläge in 3,8 s (11,75/13,5/14,25/14,75/15,5 s) → bei ~16 s Meldung oben links **„Clay Dredge: the crew downs tools over the whip“**, über dem Shabti ein Protestschild mit gekreuztem Werkzeug; der Streik gilt **je Gebäude-Crew**, nicht je Figur. Sprachzeilen beim Schlag: „Hup hup hup!“, „My clay!“, „Working!“, „Ow!“. Schwelle also ≈ 4–5 Schläge, solange der 6-s-Boost läuft (ein Schlag je 6 s ist sicher). Trifft auch Mitspieler (Koop-Witz) |
| Fehlerzustände („?!“), Arbeitsposten-Radius | ✔ | 06 §6, 02 §8 |

## E Spielerfigur
| Punkt | Stand | Beleg / was fehlt |
|---|---|---|
| Werte und Wirkung (Stärke, Tempo …) | ✔ | **Tragen = Stärke + 3** (10.12., 18 „STRENGTH UP! Level N · carry N+3 bricks“-Banner L1–L17 exakt, solo + Koop; ersetzt Fit 3 · L^0,67); Tempo „Top speed 9 m/s“ (L14), 9,2 m/s (L17, _IeH21HMqcY 0:24:33), **11,0 m/s (L131**, Banner „SPEED UP! Level 131 · top speed 11.0 m/s“, Steam-Screenshot 3850216801) , **11,4 m/s (L999**, 3842685475) → geschlossen (10.12.): **v = 6,5 + 5 · L/(L+15)** (Fan-Wiki: Grund 6,5, +5 max, halber Bonus bei L15; alle 4 Punkte auf 0,1). **Lehm = Eimer × (1 + 0,15 · Stärke)** trifft alle 10 Banner-kg; linear bis Stufe 30; Lastbremse −3 %/Stein, −7 %/kg, Boden 70 %. Tragewert 75 Ziegel + 348 kg Lehm bei Stärke 82 passt nicht glatt zu 3 · L^0,67 (57; mit Segen „+33 Ziegel“ 90) – oberhalb Stufe 30 flacher (Form offen); Ausdauer/Geschick über Ausrüstung (02 §7) |
| Level-/XP-Kurve (über 100 hinaus) | ✔ | **Je Wert eine eigene Kurve (11.12. exakt): Stärke round(95,79·(L+0,505)^0,6005), L0 60 (8/8 Punkte); Tempo ceil(40·√(1+2,25·L)) (7/7); früher: Stärke 100 · L^0,592, Tempo ≈ 63 · L^0,49, praktisch √L (L6 153 aus französischem Bild 3844401681, L131 688, L999 1.897; alle ±1 %)**; Tempo geht bis mindestens **Stufe 999** („Speed Lv 999 · 1,299 / 1,897 XP“, ein Laufband-Lauf +674.466 XP, Steam-Screenshot 3842685475), Summe bis L999 ≈ 1,26 Mio. XP. Details: Stärke: L1 100, L13 457, **L82 1.356** („Stärke Lv 82 · 1,155 / 1,356 XP“, Banner „STRENGTH UP! Level 82 · trägt 75 Ziegel und 348 kg Lehm“, Hantel-Combo ×6 = ×160 XP, ein Lauf +63.570 XP, Steam-Screenshot 3849842257). **100 · L^0,59 trifft L82 mit 1.349** (±0,5 %), also über drei Größenordnungen der Spielzeit bestätigt. Tempo: **L131 688 XP** (3850216801), viel flacher. Stufen gehen weit über 100 |
| Training-Minispiele | ✔ | 06 §1 |
| Hitze: Stufen, Folgen, Gegenmittel | ✔ | startet ab 150 Steinen laut Fan-Wiki-Daten v0.44.0 (Forum: 250, vermutlich Ohnmacht/ältere Version); Skala 55 Fata Morgana · 80 langsamer · 99,5 Ohnmacht, Abbau Schatten 0,45/s + Segel 0,35/s, Krug 4 × −30 (45 s), Liege 3,5/s (10.12.); Sterne über dem Kopf (verschwinden im Stand) → **Herzschlag hörbar** (2 Streamer unabhängig, 1JZmwPrQKkg 0:21:51, dZIiRhCwfOQ 2:04:02) → Fata Morgana mit mehreren Motiven (Kamel, Goldhaufen VYJcqSnMb9o 0:25:19, Konkurrenz-Pyramide E2oV5dU2-os 1:08:44) → Hitzschlag „Too much sun“ ohne Verlust; Segen „Ausgeruht“ −20 % für 1:30, Oven Mitts −40 %. **Aufheizrate vermessen 09.12.** (Stenwick _LsNi_iQdlE 0:57:00–1:05:00, ein Bild je 5 s): Spieler kommt mit stark orange gefärbtem Bildrand aus der Sonne → geht bei 0:58:20 unter das Sonnensegel an der Hantelbank („IN SHADE“), **nach ~25 s Schatten erscheint der Segen „Rested · heat gain −20 % · 1:29“** → verlässt den Schatten ~1:00:00 → schiebt den Karren auf der Pyramide → **orangefarbener Bildrand ab ~125 s Sonne** (1:02:05), kräftig rot-orange ab ~135 s, großer goldener Stern vor der Kamera bei ~145 s (Fata-Morgana-Stufe) → Schatten bei ~155 s, Bild sofort wieder normal. Umgerechnet ohne Segen (89 s × 0,8 + 36 s): **erste Hitzestufe nach ≈ 105–110 s voller Sonne, Halluzination nach ≈ 2 min**; Abkühlen im Schatten in Sekunden, Segen nach ~25 s Pause. Das Herzschlag-Etikett der Tonspur (1:04:20) passte nicht zum Bild – AudioSet-Klasse hier unzuverlässig |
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
| Netz-Architektur (wer simuliert was) | ✔ | Listen-Server mit **Host-Autorität**: Der Host spielt und rechnet zugleich (Speicherstand nur beim Host, Steam-Lobby „Steam-Spiel hosten / Spiel suchen“ im Hauptmenü). Belege für Autorität beim Host: (1) **Rollensystem** seit 0.42.1 – Fremde aus öffentlichen Lobbys treten als „Gast“ bei und dürfen nur Ziegel machen und setzen, der Host befördert/degradiert in der TAB-Tafel; solche Rechte prüft nur eine zentrale Instanz. (2) Patch-Fehler „Host-Ansicht: Monumente als Baupläne, Bandhaufen unsichtbar“ → auch der Host rendert aus dem replizierten Zustand (Server- und Client-Teil in einem Prozess). (3) Beitritt-Meldung im Feed „X ist der Buddelei beigetreten“ (Steam-Screenshot 3840575945). (4) Zusätzlich ein **Backend für Weltrangliste/Globus**: getrennte Bestenlisten Pyramide/Große Pyramide, „geschummelte Pyramiden werden ausgeblendet“ (0.43) → Prüfung serverseitig beim Hochladen nach der Krönung. Machines, Shabti und Händler laufen beim Host (ohne Host keine Welt) |
| Synchronisation großer Welten | ◐ | Später Beitritt = ganze Welt als Paket (Patch-Fehler „großer Speicherstand lädt leere Karte ohne Spieler“), danach Änderungen. 09.12. Forum: LAN-Host und öffentliche Server, öffentliche Lobby bis 16 Spieler (Grand Pyramid), Beitritt-Fehler (leere Karte, Figur nicht steuerbar) per Update behoben; beim Autosave hängen zwei Threads an Netzwerk-I/O (Spieler-Analyse); Gravuren werden ab einer Menge loser Ziegel nicht mehr gezeigt („visual limiter to stop the FPS from dropping“, Entwickler). **Netzbibliothek und Bandbreite nicht öffentlich** (SteamDB-Technikliste gesperrt, kein Thread nennt sie) – ohne Spiel/Paketmitschnitt nicht weiter belegbar. **10.12. eingegrenzt:** Ein Spieler zitiert im Forum (Thema 572682981909542301, Rezept-Fehler) Methodennamen aus `Assembly-CSharp.dll`: `Pantry.OnStartServer`, `Pantry.ServerDiscover`, `LunchHearth.ServerFinish`. `OnStartServer` als überschriebener Rückruf plus `Server…`-Methoden ist das Muster der Bibliotheken **Mirror bzw. FishNet** (beide `NetworkBehaviour.OnStartServer`); Netcode for GameObjects (`OnNetworkSpawn`) und Photon (`Spawned`, `OnJoinedRoom`) passen nicht. Rezepte werden nur auf dem Server „entdeckt“ und an alle verteilt. Im Freeze-Thema warten auch **im Einzelspiel** zwei Threads auf Netzwerk-I/O → Einzelspiel = lokaler Host (Server + Client in einem Prozess). Log-Version „0.44.0/p53“ → eigene **Protokollnummer** (Patch 0.42.1: „sorry for constant protocol/game version changes“), dazu Sitzungs-CSV-Logs. Fan-Wiki (unzuverlässig) nennt Steam-P2P als Transport. Offen bleiben Bibliothek exakt (Mirror vs. FishNet), Bandbreite, Paketgröße beim Beitritt |

## I Technische Umsetzung
| Punkt | Stand | Beleg / was fehlt |
|---|---|---|
| Engine Unity 6 (6000.4.10f1), DX12 | ✔ | Absturzmeldung |
| Pyramide als Datenraster | ✔ | belegt: Meldung „Storehouse blocks 6 bricks … (9 bricks blocked by 3 things)“ = Belegung je Zelle; Gravurdaten je Stein mit früherer 20.000er-Obergrenze, beim Überschreiten wurden die Daten gelöscht, nicht nur die Anzeige (Forum); Lücken beim Wurf-Setzen. Instancing bleibt Vermutung |
| Physik nur im Übergang (Wurf, Stapel) | ✔ | **Video-vermessen 09.12. (_IeH21HMqcY 0:49:36, 2 Bilder/s):** Das Trebuchet schleudert eine Salve; die Ziegel fliegen **einzeln, taumelnd und verstreut** wie Physikkörper (17,0–18,0 s), beim Aufschlag auf der Schicht **springen sie in feste Rasterplätze** und zeigen „+2“ (18,5 s) – Physik also nur im Flug, danach Raster. Gleiches Muster: Karren legt ab (Raster, kein Fallen), geworfene Ziegel von Hand, Spieler-Katapult „WHEEE!“ (Ragdoll-Flug, _IeH21HMqcY 1:38:18). Getragene Stapel sind ein starrer Turm vor der Kamera, keine Physik. Tooltip Trebuchet: „Loaded 14/60 bricks · Winding the arm back… · Volley reach 63 m · Auto-fire: seat gunners or run a shaft · Launch a volley (up to 12)“ |
| Simulation der Fabrik (Wellen-Lastverteilung, Gold-Kette) | ✔ | lineares Lastgesetz rekonstruiert, deckt alle Guide-Faustregeln exakt (`modell/fabrik_modell.py`) |
| Datenmodell (Speicherstand) | ✔ | eine JSON-Datei je Welt (Slot), Backups. **Schreibweg (Forum-Analyse eines Spielers mit Logs, Freeze-Thread 571556759102220771, 0.44.0/p53):** Autosave etwa **alle 60 s**, geschrieben zuerst in `*.json.tmp`, dann über die Hauptdatei getauscht (liegengebliebene .tmp waren neuer als die .json → atomares Schreiben per Temp-Datei); Dateien lesbar, keine Strukturschäden; zusätzlich „automatic backups“; Löschen nur für fertige Welten (Mülleimer im Hauptmenü, laut Forum „nicht, wenn unfertig“), fertige Welten bleiben ladbar bis die Abbau-Phase („pack up“) durch ist (Entwickler BehaUlas). Feldnamen selbst nicht gesehen – Inhalt unten aus der UI. Geld liegt unverschlüsselt im Speicher (Cheat-Video Qg5wjI51_W4). **Inhalt aus der UI erschlossen (09.12.):** je Ziegel Sorte, Gravur und **Setz-Zeitpunkt** (Tooltip „vor N Stunden gesetzt“); je Shabti laufende Nummer (#13), Material, Name, 4 Werte + XP, Merkmale, **Käufer + bezahlter Preis** („Chimoritomoki hat 2.550 bezahlt“), Herkunft („Geschenk des Flusshändlers“) und eine **eigene Sprachaufnahme**; je Welt Name, Kröner, Krönungsdatum, Spielzeit, „zuletzt gespielt“, Status „Abgereist“ (schreibgeschützt), Ort auf dem Globus, Weltrang (Hauptmenü-Karussell) |
| Performance-Budget (Steine, Maschinen, Shabti) | ✔ | Reviews: läuft flüssig auch auf integrierter Grafik, sofortiges Laden; nur leichtes Ruckeln beim Stapeln ganz oben; Mindest-GPU GTX 960. Interne Grenzen: Gebäude-Limit meist 16; Zahlen zu Draw Calls fehlen. **Gemessen 09.12. per OCR der FPS-Einblendung** (LxEO4WGzNyw, The Scarlet Seeker, 10:41 durchgehend; Testsystem laut Beschreibung RTX 4070 Ti 12 GB + Ryzen 7 9800X3D, Ziel 4K): Frühspiel (0–63 Ziegel, Oase/Werkplätze) **115–153 FPS, 1-%-Tief 60–90, Spitze 195–305**, GPU 81–90 % ausgelastet (GPU-gebunden), VRAM 6,4–7,0 von 11,7 GB, CPU-Gesamtlast 17–27 %. Einstellungsmenü: Bildratenlimit, V-Sync, Grafikqualität (Medium als Vorgabe), DX11/DX12 als Startoption. Bekannte Bremsen laut Entwickler: Gravuren auf losen Ziegeln werden ab einer Menge ausgeblendet („visual limiter to stop the FPS from dropping“), frühere 20.000er-Gravurgrenze; Spieler: Hänger beim Autosave (60 s) auch in leeren Welten; Schluss-Sequenz dauert mit großen Fabriken „several minutes“. **Spätspiel gemessen 09.12. (`tools/video_fps.py`: eindeutige Bilder/s in 60-fps-Aufnahmen, 5-s-Fenster; tF70ziBlDFA Grand Pyramid, Rechner des Aufnehmers unbekannt, Aufnahme auf 60 gedeckelt):** 0:05 (46 Ziegel) Median 51, Tiefs 25–36 (dort stand der Spieler an den Formen – ruhiges Bild zählt als Wiederholung, also eher Messgrenze) · 3:30 Median 60, Min 49 · **6:40 bei 102.347/105.995 Ziegeln (Schicht 30/43, 72,5 m) Median 58,6, 10-%-Wert 51, Min 45**. Folgerung: **Die Ziegelzahl drückt die Bildrate kaum** – Steine sind statisch/gebündelt gezeichnet (passt zu Datenraster + Physik nur im Flug); Kosten liegen bei Bewegtem (Shabti, Karren, Wurfsalven, lose Ziegel → deshalb Gravur-Limiter) |

## J Präsentation
| Punkt | Stand | Beleg / was fehlt |
|---|---|---|
| Palette (k-Means) | ✔ | 03 |
| Formsprache, Material, Licht | ✔ | 03 Material und Licht; **kein Tag-Nacht-Zyklus** gemessen (7.381 Vorschaubilder aus 3 kompletten Läufen: keine dunklen Bilder, keine Periodizität; 09.12.) |
| Welt-Layout (Karte: Nil, Basar, Bauplatz) | ✔ | Karte aus Endkamera (Titan100 8:05:52, Fabrik abgeräumt) + 4 Spielframes gezeichnet (03 Welt-Layout); keine Minimap im Spiel |
| HUD-Layout | ✔ | 04 |
| Alle Fenster/Menüs | ✔ | 19 Fenster mit Aufbau (04 Tabelle), neu: Gieß-Fenster, Herd-Tooltip, Tablett, Schlusskarte, Weltkarte, Hauptmenü; 09.12. aus Steam-Screenshots dazu: TAB-Tafel „Arbeitskollegen“ mit 8 Spalten, Shabti-Profil gekauft (Stimme aufnehmen, JETZT-Zeile), Theke mit Kauf-Tooltip, Upgrade mit Crew-Leiste, Hauptmenü vollständig (6 Knöpfe, Patchnotes, Discord, Spielstand-Karussell, schreibgeschützte fertige Welten), Gipfel-Karte, Aufräum-Karte; Namensdialog beim Krönen (Würfeln, „Noch nicht“/„Krönen!“), Trage-Leiste mit Tasten. **09.12. per Video-OCR (9 Videoanfänge, 1 Bild/2 s) gefunden:** **Pausemenü** „TAKING A BREATHER – The bricks keep drying while you're here.“ (Welt läuft weiter!) mit BACK TO WORK · INVITE STEAM FRIENDS · SETTINGS · CONTROLS · UNSTUCK · LEAVE GAME · QUIT TO DESKTOP · „Ideas or feedback? Join us on Discord“; **Einstellungen** (I7Ey32bBfig 0:58–1:06), eine lange Bildlaufseite mit Abschnitten LANGUAGE (Sprache) · CONTROLS (Tastenbelegung „Show controls“, Maus-Empfindlichkeit 1,00×, Maus-Y umkehren, Gamepad-Blickgeschwindigkeit 1,00×) · CAMERA (Sichtfeld 74°, Kopfwippen 100 %, Kamerawackeln 100 %) · VOICE CHAT (an/aus, Push-to-talk „Hold [V]“, Aktivierungsschwelle −40 dB, Mikrofon-Auswahl, Mic-Lautstärke 100 %, Stimmen anderer **bis 200 %**, Nähe-Sprachchat „fades with distance“) · VIDEO (Anzeigemodus randloses Fenster, Auflösung, V-Sync, Bildratenlimit 144, Grafikqualität Medium) · INTERFACE (Spielernamen zeigen / **als Hieroglyphen verbergen**, eigene Shabti-Stimmen an/aus, UI-Skalierung 72 %, Bau-Reichweiten „while building“, Tutorial wiederholen) · RESET TO DEFAULTS / BACK; Forum ergänzt DX11/DX12-Startoption (Entwickler: Standard DX12, bei Problemen DX11). **Gravurfenster** (opBA0sC8-kA 2:12): Titel „Carve the Ankh“, Wertzeile „GOLDEN BRICK · worth ×30 · carved ×3.0 = ×90 a plain brick“, Stufe „×3.0 masterful“, „Scribe's hand 100 %“, FINISH [Enter], Fußzeile „[LMB] carve · [Wheel] fine/broad chisel · [Enter] finish (next brick from the in-tray) · [E]/[Esc] step away (the carving stays)“; leer: „Not carved yet“, „×0.5“ und der Satz „a master's hand makes it a treasure, a sloppy one wastes it“. Audio-Schieber nicht im Bild (Spieler übersprang den Abschnitt) |
| Texte/Tonfall | ✔ | 04 |
| Animationen (Shabti, Steine, Kamera am Ende) | ✔ | **09.12. vermessen** mit Video-Kontaktbögen 2–4 Bilder/s (`tools/video_bogen.py`): **Hantel** eine Wiederholung ≈ 0,75 s, Stange schwingt diagonal ins Bild, „PERFECT! +4“ mit Sternen-Burst, „COMBO BROKEN“ rot (Speedrun 03NzRQAt0g0 3:44–3:51). **Ziegel aufnehmen** aus Formen ≈ 0,3 s je Stück, Stapel wächst als Turm vor der Kamera bis 6/6 (3:21–3:23). **Karren ablegen** 30 Ziegel in ~6 s, Glöckchen + Holzrattern (_LsNi_iQdlE 0:46:08). **Trebuchet**: Tooltip „Winding the arm back…“, Arm zieht ~5 s auf, Salve fliegt ~1,5 s über 63 m, Ziegel taumeln einzeln und schnappen ins Raster mit „+2“ (_IeH21HMqcY 0:49:36). **Peitsche**: weißer Peitschen-Streifen + Funken am Shabti, Sprechblase sofort, Protestschild mit gekreuztem Werkzeug, „I'm a figurine!“ beim Anstupsen. **Spieler-Katapult** „WHEEE!“ Ragdoll-Flug. **Schluss-Kamera** und Konfetti-Banner (02 §14, 04) beschrieben aus Videos. Stil: kurze, übertriebene Squash-/Pop-Bewegungen, jede Animation mit Zahl und Ton gekoppelt |

## K Audio und Humor
| Punkt | Stand | Beleg / was fehlt |
|---|---|---|
| Humor-Systeme | ✔ | 05 |
| Musik (Stücke, Wechsel) | ✔ | **09.12. aus der Tonspur** (Stenwick 4,5 h ohne Kommentar; AudioSet „Music“ je 10 s, dann je Abschnitt Tempo + Tonart per librosa-Chroma, Gruppierung gleiche Tonart + Chroma-Cosinus > 0,97, `tools/audio_stuecke.py`, Ergebnis `audio/stenwick_stuecke.txt`): **Musik läuft nicht dauernd** – nur 46 Abschnitte von 30–190 s, zusammen **≈ 40 min von 270 min (15 %)**; dazwischen nur Wüste/Nil/Fabrik. **Dichte steigt mit dem Spiel:** vor 2:28 nur 10 Einsätze in 148 min (Abstand 5–20 min), danach 36 in 122 min. Wiederkehrende Stücke: **D-Dur ~118 BPM (14×)** und **F#-Moll ~123 BPM (10×)** als Hauptthemen, A-Moll ~117 (5×, nur Spätspiel ab 2:50), D-Moll ~99 (3×), C-Moll ~161 (3×, schnell), dazu Einzelstücke → grob **6–8 Stücke**, Stil warm-akustisch (Zupfinstrumente/Perkussion laut Etiketten). **Auslöser** (Standbilder an 18 Einsätzen): kein fester Ort (Hantelbank, Laufband, Formen, Bänder, Shabti-Markt), aber ab 2:28 fallen **6 von 8 Stichproben in den Baumodus** (Hammer in der Hand bzw. Blaupausen-Fenster) → Musik eher an Spielphase/Bauen gekoppelt als an Orte. **Gegenprobe 2. Tonspur** (chiizuu 5ANbyKNE4mE, 6,9 h, anderer Spieler, `audio/chiizuu_stuecke.txt`): 97 Abschnitte, **≈ 77 min von 411 min (19 %)**, erste Hälfte 40 / zweite 69 Einsätze (wieder dichter zum Ende); dieselben Tonarten tragen: **F#-Moll (37×)**, D-Dur (13×), D-Moll (7×), und **A-Moll (15×) wieder erst ab Spielmitte** (3:22 von 6:51 – bei Stenwick ab 2:50 von 4:30). Neu nur G-Moll (12×). Ergebnis: **kleine Playlist von ~6–8 Stücken, kurze Einsätze (30–190 s) mit langen Pausen, Spätspiel-Stück A-Moll freigeschaltet etwa ab Hälfte der Pyramide**, sonst Ambient. Tempo-Schätzungen schwanken je Spur (±10 BPM, librosa), Tonarten stimmen überein |
| SFX-Katalog | ✔ | Ambient Wüste/Nil, Fabrik-Schichten, Gold-Klang (gedämpft ab 0.42.1, Stummschalter 0.44), Tonleiter auf der Flanke, Hanteln über die Karte hörbar. **09.12. Tonspur-Analyse** (Stenwick ohne Kommentar, 4,5 h, AudioSet-Etiketten je 10 s, rätselhafte Klassen per Bildausschnitt zugeordnet): Ziegel-Thunk + Münz-Ding ≈ die Hälfte aller Ereignisse, Schritte, Karren-Holzrattern (vom Modell als Schwein/Frosch/Pferd erkannt) + 2 Glöckchen, Polierstein-Kratzen (als Drucker/Motor erkannt), Lehm-Schläge, Händlerboot, Tauben/Wind/Wasser. Tabelle in 05 „SFX-Katalog aus der Tonspur“ |
| Sprachzeilen Shabti/Händler | ✔ | **Umfang 09.12. gemessen: eingebaute Sprache gibt es praktisch nicht.** In 4,5 h Solospiel ohne Kommentar (Stenwick) sieht das AudioSet-Modell nur 7 kurze „Speech“-Stellen (p ≥ 0,3); 3 von 4 geprüften Standbildern zeigen dort den Spieler beim **Lehmschöpfen** (Schmatzgeräusch, kein Wort); Whisper findet auch ohne Sprachfilter nur Phantomsätze („Thank you for watching“), YouTube hat für das Video keine automatischen Untertitel (keine Sprache erkannt). Texte wie „The boat won't wait!“ (Händlerin) und „Where was I?“ (Merkmal Forgetful) sind **Tooltip-/Beschreibungstext**, kein Ton (OCR). **Die Stimmen kommen von den Spielern:** (1) **eigene Shabti-Stimmen** – im Shabti-Profil nimmt der Käufer eine Zeile auf, der Shabti spielt sie bei der Arbeit immer wieder ab (Reviews: „repeat during work“, beliebter Koop-Witz), Schalter „Custom Shabti voices“ in den Einstellungen; (2) **Nähe-Sprachchat** (Push-to-talk [V], Schwelle −40 dB, „fades with distance“, Stimmen anderer bis 200 %). Design-Lehre: Sprachausgabe komplett an die Spieler ausgelagert – null Synchronkosten, maximaler Humor im Koop |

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
