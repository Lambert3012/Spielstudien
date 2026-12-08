# Genre „Riesenaufgabe“ (Herbst 2026): absurder Auftrag, winziges Werkzeug, sichtbarer Berg

Zwischen Oktober und Dezember 2026 erschienen auf Steam mindestens fünf erfolgreiche Spiele nach **derselben Formel**. „How They Built the Pyramids“ (Studie in `../pyramids/`) ist einer davon. Dieses Dokument fasst das Muster zusammen; Rohdaten je Spiel liegen in den Unterordnern (`steckbrief.md`, `steam_patchnotes.md`, `steam_appdetails.json`, abgerufen mit `tools/steam_fetch.py`).

## 1. Die fünf Spiele im Vergleich

| | Pyramids | Moon Sweepers | No Asteroids | Potato Please | Find The Needle |
|---|---|---|---|---|---|
| Release | 13.11. | 23.10. | 24.11. | 3.11. | 6.11. (Early Access) |
| Preis | 5,99 $ | 8,99 € | 6,23 € | 9,69 € | 14,49 € |
| Steam-Empfehlungen (7.12.) | ~1.700 | **18.444** | 3.684 | 4.909 | 1.341 |
| Team | 1 Person (TR) | **2 Personen** | Unruled Games | Golden Horn Studios | Needless Games |
| Ziel | Pyramide bauen (23.426 Steine) | ganzen Mond putzen | Asteroid abtragen (5 Mio. m³, 90 Tage) | Kartoffelberg schälen | 24 Nadeln im Heuhaufen finden (bis 76 m, 1 Mrd. Halme) |
| Richtung | **aufbauen** | abtragen (Fläche) | abtragen (Volumen) | abtragen (Stückzahl) | abtragen + suchen |
| Startwerkzeug | bloße Hände, Lehmtopf | **Zahnbürste** | eigene Spitzhacke | Messer + Eimer | bloße Hände |
| Endwerkzeug | goldene Fabrik, Trebuchets, Tauben | Reinigungsfahrzeuge, J.O.O.N.A.S-Roboter | Lenkraketen-Schwarm, Schwarzes-Loch-Kanone | Maschinen-Straße | Bagger, Roboterarme, Drohnen, Seilkran |
| Koop | 1–8 (Grand 16) | **bis 16** | bis 8, Crossplay | nur Solo | nur Solo |
| Weiterverarbeitung | Lehm → poliert → glasiert → Gold → graviert | (Fabrik ab 1.1 ausgebaut) | Erz verkaufen, Minerale | schälen → Wasser | 5 Stufen: Ballen → Papier → Bioplastik → Carbon |
| Pointe/Ende | Aliens („Now You Know“) | Erde zerbricht | Urkunde mit Statistik, Vertragswahl Jahr 2 (Würfel, Burger, Gummiente) | 3 Enden je nach Moral (Widerstand / Rettung durch Sohn / loyal) | man ist Versuchsobjekt unter vielen, Fabrik wird abgerissen, Kreislauf |
| Ton | Ironie (Ränge „Mud Hut“) | Bürosatire (Behörde „LSD“) | Politsatire (Regierung streitet, Wetten auf dich) | Sowjet-Satire („Genosse“) | Mystery (Lagerhaus, Türen zu) |

Moon Sweepers: **600.000 Spieler in der ersten Woche, Spitze 70.000 gleichzeitig** (Entwickler-Post 30.10.). Find The Needle war vor Release **die meistgespielte Demo weltweit**. No Asteroids sammelte vor Release 100.000 Wunschlisten und brachte in 10 Tagen 15 Updates.

## 2. Die gemeinsame Formel (7 Bausteine)

1. **Ein Ziel, das man in einem Satz erklärt und für absurd hält.** „Putz den Mond mit einer Zahnbürste.“ Der Satz ist zugleich Trailer, Thumbnail und Witz. Je größer der Kontrast zwischen Werkzeug und Aufgabe, desto stärker der Haken.
2. **Das Ziel ist ein physischer Ort, den man die ganze Zeit sieht.** Pyramide, Mondoberfläche, Asteroid, Kartoffelberg, Heuhaufen. Fortschritt = sichtbare Veränderung dieses Ortes + **ein großer Zähler** („wie viele m³ noch übrig“, „20.939 / 23.426 Ziegel“).
3. **Start mit lächerlichem Handwerkzeug, Ende mit absurder Maschinerie.** Die Werkzeugleiter ist die eigentliche Progression und der Videoinhalt („von der Zahnbürste zum Putzfahrzeug“).
4. **Material verkaufen → Werkzeug kaufen.** Einfache Wirtschaft, eine Währung, Lieferung als Ritual (Mondstaub wird ins All geschossen, Erz auf dem Schiff verkauft, Lastwagen holt Aufträge ab).
5. **Handarbeit wird schrittweise automatisiert** (Bänder, Splitter, Merger, Roboter, Drohnen). Alle fünf führen später Förderbänder ein. Ohne Automatisierung gab es Kritik (Moon Sweepers: „lack of automation“ war Launch-Beschwerde Nr. 1).
6. **Koop mit gemeinsamer Kasse** (bis 8–16 Spieler), Host-Rechte über Ausgaben; Chaos-Interaktionen als Witz (Freund aus der Luke werfen, Shabti in den Nil wählen). Solo-Spiele (Potato, Needle) ersetzen das durch Ruhe/ASMR bzw. Mystery.
7. **Satirischer Rahmen + Pointe.** Eine Behörde/Regierung/Nation gibt den sinnlosen Auftrag; Fundstücke und Nebentexte erzählen den Witz weiter (No Asteroids: leerer Tresor „Budget für Asteroidenabwehr“, Menschenmenge mit KEEP WORKING-Schildern).

## 3. Was die Spiele unterscheidet (Gestaltungshebel)

| Hebel | Varianten |
|---|---|
| Richtung | aufbauen (Pyramids) ↔ abtragen (alle anderen). Aufbauen endet als Sprint (obere Schichten klein), Abtragen braucht Hilfe am Ende (Reste verstreut). |
| Frist | keine (Pyramids: Zeitbonus) ↔ harte Frist (No Asteroids: 90 Tage, jeder Tag = ein Ausflug, „solange die Luft reicht“). |
| Tiefe der Fabrik | flach (Moon Sweepers 1.0) ↔ 5 Produktionsstufen (Needle) ↔ Veredelung pro Stück (Pyramids). |
| Suchziel | Needle: 24 Nadeln = Schlüssel; Aufträge warten, bis genug Nadeln im Schrank sind → **Suche und Fabrik ziehen aneinander**. |
| Auftragsstruktur | Needle: 20 Aufträge in 5 Stufen, jede Stufe endet mit Großkunde, Unterschrift = Freischaltung „mit Konfetti“. |
| Run-Struktur | No Asteroids: Tag für Tag (Sauerstoff = Zeitbudget pro Ausflug), Schiff als Hub mit Shop, Museum, Teleskop. |
| Wahl der Größe | Needle: Haufen von 5 m bis 76 m wählbar; Pyramids: Classic/Grand; No Asteroids: eigene Asteroiden (Beta). |

## 4. Was nach dem Release gefordert wurde (alle fünf)
- **Koop-Stabilität und Host-Rechte** (kick/ban, wer darf Geld ausgeben) – bei allen Koop-Titeln in der ersten Woche.
- **Geteilte Upgrades** im Koop (Moon Sweepers machte Upgrades sofort crew-weit).
- **Performance** bei großen Fabriken (Needle „First Optimization Update“, Moon Sweepers FPS-Fixes).
- **Automatisierung zuverlässiger und tiefer** (Bänder, Splitter, Merger; Roboter, die stehen bleiben, wenn Spieler weggehen).
- **Mehr vom Gleichen, größer:** NG+, größere/eigene Ziele, neue Materialien, mehr Maschinen.
- **Steuerung:** Tastenbelegung, Controller (No Asteroids patchte beides vor/zum Release).

## 5. Marketing-Muster
- **Demo zuerst** (Needle: Demo-Charts Platz 1 → Early Access; No Asteroids: Demo zwei Wochen vor Release; Potato: 59.000 Wunschlisten vor Start).
- Wunschlisten-Meilensteine als Ankündigungen (10k/25k/50k/100k) halten die Seite aktiv.
- Reichweite über Streamer: das Ziel ist ein Stream-Format („Wir putzen den ganzen Mond“, „Pyramide 100 % von Hand“).
- Niedriger Preis (6–15 €) + Koop → Freunde kaufen mit.
- Tägliche Patches in Woche 1 mit Entschuldigung und offenem Fahrplan („A Message From the Developers“).

## 6. Regeln für ein eigenes Spiel dieses Genres
1. Satz-Test: Das Ziel muss in **einem Satz** absurd und klar sein. Werkzeug klein, Aufgabe riesig.
2. Der Zielort ist immer sichtbar und verändert sich mit jedem Handgriff; dazu ein großer Zähler oben in der Mitte.
3. Werkzeugleiter mit 6–10 sichtbar unterschiedlichen Stufen, jede ein „Wow“-Moment (Thumbnail-tauglich).
4. Automatisierung ab etwa 20–40 % der Spielzeit, aber Handarbeit bleibt belohnt (Bonus, Wertung, Seltenes nur von Hand).
5. Koop mit gemeinsamer Kasse, Host-Rechten und geteilten Upgrades **ab Release**.
6. Ein zweites Ziel, das am ersten zieht (Nadeln ↔ Aufträge, Gold ↔ Hand-Made, Frist ↔ Werkzeug).
7. Satirischer Rahmen mit Fundstücken, Nebentexten und einer Pointe am Ende.
8. Demo vor Release, Patch-Takt in Woche 1 täglich, NG+ / größeres Ziel als erstes großes Update.

## 7. Querschnitt aus den Einzelstudien (07.12.2026)

Grundlage: `moon-sweepers/`, `no-asteroids/`, `potato-please/`, `find-the-needle/` (je `00-studie.md`, `frames-log.md`, `notizen-transkripte.md`) und `../pyramids/`.

### 7.1 Fortschrittskurve: Die letzten ~50 % fallen in die letzten ~15 % der Zeit
| Spiel | Messpunkte (Spielzeit → Anteil) |
|---|---|
| Moon Sweepers | 8:17 h → 2 % · 10:50 → 13 % · 13:59 → 80 % · 15:35 → 100 % |
| No Asteroids | Tag 25 → 3 % · Tag 37 → 10 % · Tag 52 → 48 % · Tag 59 → 100 % |
| Potato Please | 2:47 h → 14 % · 3:12 → 45 % · 3:25 → 71 % · 3:40 → 100 % |
| Find The Needle | Standard 13,6 Mio.: erst nach Stunden unter 10 Mio., Rest per Arm-Kreis in der letzten Stunde (9:34 h gesamt) |
| Pyramids | Schichten werden oben kleiner → Endspurt eingebaut |
| SCRAPSCRAP | 0:40 h → 0,3 % · 1:32 → 2,7 % · 2:14 → 16 % · 2:52 → 70 % · 3:07 → 100 % |
| Every Last Grain | 1,6 Bio. Körner: bis ~45 min praktisch 1,6T, dann Sand Barge/Desert Eater → 0 in ~25 min |
| Chopping Trees | Gegenbeispiel: je Hain linear (13 → 56 → 85 → 100 % in 15 min), Kapitel statt Explosion |
**Regel:** Die Hand-Phase bewegt das Ziel kaum (< 5 %), sie lehrt nur. Der Zähler explodiert erst mit Zinseszins-Automation. Das ist gewollt: Das Finale fühlt sich wie ein Rausch an. Damit die frühe Phase nicht frustriert, braucht sie **eigene kleine Zähler** (Sektor-Ring, Tagesauftrag, Rang, Kapitel, $/min).

### 7.2 Drei Zähler-Ebenen (alle fünf Spiele)
1. **Großzähler des Ziels** (m³ left, HAY LEFT, Quota %, Ziegel x/23.426, Mond-%) – oben Mitte/rechts, oft Rollziffern.
2. **Rate** ($/min, m³ this shift, Kartoffeln pro Minute) – zeigt Automation.
3. **Kurzziel** (Order of the Day, Kapitelkarte, Auftrag x/24, Sektor 99 %, „Next Tool – $X to go“).

### 7.3 Ein Ziel, ein Weg, mehrere Phasen
| Phase | Moon Sweepers | No Asteroids | Potato Please | Find The Needle |
|---|---|---|---|---|
| Hand | Zahnbürste → Besen | Spitzhacke → Bohrer | Messer, Rang D–S | Hand → Schubkarre |
| Fabrik/Werkzeug | Bänder, Veredelung, Solar | Laser, Plasma, Ladungen | Schältrommeln, Säcke | 5 Produktionsstufen, Strom, Wasser |
| Agenten | Roboter J.O.O.N.A.S (815) | Schiffswaffen + Drohnen (57 % der Masse) | Kran-Autopilot | Arme, Bagger, Skyline-Kran |
| Endspurt-Problem | verstreute Restsektoren | Reste/lose Brocken | Berg-Bögen, Säcke | Arme erreichen Rest nicht |

### 7.4 Rahmen-Varianten (Ton)
- **Satire der Behörde** (Moon Sweepers: Vertrag; No Asteroids: UN-Rat vertagt; Potato: Ministerium) – billig zu bauen, über Texte/Zettel/Nachrichten.
- **Mystery** (Needle: verschlossene Türen, Countdown, Experiment-Enthüllung).
- **Emotionale Fallhöhe** (Potato: Briefe des Sohnes, Moralwahlen, 3 Enden) – stärkste Bindung pro Aufwand.
Allen gemeinsam: Präsentation in einem **Nebenmedium** (Papier-Comic, Staatsformulare, Nachrichten-TV, Tafeln), das sich vom 3D-Spiel abhebt.

### 7.5 Wiederkehrende UI-Bausteine
- Liste links + Detailkarte rechts mit NOW → NEXT und großem Kaufknopf (alle).
- Menüs am Ort im 3D-Raum (No Asteroids Werkstattwand, Needle Hammer-Display, Potato Werkbank-Leiste).
- „Next Tool – $X to go“ / „CAN AFFORD“ / „Pin as goal“ / „3 cards ready to buy“: ständiger Hinweis auf das nächste Kaufziel.
- Warnbanner oben Mitte für Störungen (Strom, Area Cleanup, Sturm).
- **Endbericht als Urkunde** (No Asteroids Certificate, Potato Shift Report, Needle Run-Sheet, Pyramids Awards) → teilbares Bild für Videos.

### 7.6 Was Woche 1 nach Release immer brauchte
Balancing der Geldkurve (Needle +25–70 % Preise, −40 % Aufträge), Tutorial für das unklarste System (Needle: Strom/Depot), Notfall-Werkzeuge für Physik (Potato: Unstuck/Repile), Koop-Rechte und geteilte Upgrades (Moon Sweepers, No Asteroids), Performance (alle), **Weiterspielen nach dem Ende** (Potato neuer Berg, No Asteroids Jahr 2, Needle größere Haufen, Pyramids Grand).

### 7.7 Neu aufgenommen (07.12. abends): drei weitere Spiele
| | Every Last Grain | SCRAPSCRAP | A Game About Chopping Trees |
|---|---|---|---|
| Ziel | 1,6 Bio. Sandkörner einer Wüste | Müll eines ganzen Planeten (Planet cleanup %) | Haine zu 100 % fällen (3 → 6 Gebiete) |
| Format | **Gratis-Browserspiel** (Mana), 1–4 Koop, 60–90 min | Steam 6 €, 1–3 Koop, ~3 h | Steam 6,5 €, 1–2 Koop, ~1 h (vor Update) |
| Leiter | Finger → Teelöffel → Kelle → Schaufel → Sauger → Buggy → Dune Sucker → Sand Barge → Desert Eater | Fäuste → Magnet → Energiestoß → Schwarzes Loch + Bots, Kran, Pressen | Axt → Kettensäge, Draisine, Chain fall |
| Besonderheit | ein Material, ein Ofen, ein Shop; Funde werden mit sinkendem Sand größer bis zum Tempel; Sandwurm | Müllturm = Fortschritt **und** Funkmast für den nächsten Akt (Scrap OS v1–v7); Welt wird grün | Gebiets-Prozent unter der Minimap, Domino-Upgrade, Ausdauer mit Geldventil, Fototafel aus Community-Screenshots |
| Ende | „Take the last grain to the furnace“, Tempel | HUD-Glitch, Blumenwiese, Overcharged-NG+ | 3 Öfen füllen (Update), Boss im Geheimgebiet |
| Schwäche | alles gekauft vor dem Ende | Mittelphase „never-ending“ | alles maxed 10 min vor Schluss |

**Neue Regeln daraus:**
- Das Endprodukt kann die Infrastruktur für den nächsten Akt sein (Turm → Signal), dann ist Fortschritt doppelt spürbar.
- Freilegen als Belohnung: Je weiter das Material sinkt, desto größer die Funde (Spielzeug → Truhe → Tempel).
- Weltfarbe als Fortschritt (grau/staubig → grün/blühend, ungeputzt → sauber, Wald → Stümpfe).
- **Die letzten Käufe müssen das Ende tragen** – drei von drei Spielen hatten „alles gekauft, Geld sinnlos“ vor dem Abschluss.
- Ein Gratis-Browserspiel von 60–90 min erreicht dieselben YouTuber (1,7 Mio. Aufrufe) – gutes Format zum Testen eines Konzepts.

### 7.8 Neu aufgenommen (08.12.): vier kleine Nachbarn des Genres
| | Digging A Hole | One Million Coins | Digseum | Dwarf Eats Mountain |
|---|---|---|---|---|
| Ziel | Truhe ganz unten (Tiefe) | exakt 1.000.000 Münzen aus dem Tresor | größtes Museum (Rahmen: Traum) | 100 benannte Berge → World Spire |
| Format | 2,49 €, 20–60 min, 3D | 2,41 €, ~2 h, 3D | 2,99 €, ~2,5 h, 2D-Pixel | 9,99 €, ~15 h, 2D-Pixel-Diorama |
| Aktiv | graben + Batterie-Rückweg | greifen, Beutel, Einzahlen | Raster freiklopfen mit Ausdauer | Klick-Schaden, Läufer wachohrfeigen, gelenkte Rakete |
| Passiv | – | Pumpe, Rutschen | Museum verdient im Hintergrund | ganze Zwergenarmee |
| Fortschrittsbild | Lochtiefe | Münzmeer sinkt | **Besuchergewimmel** wächst | Turm aus Gebäuden + Edelsteinberg |
| Meta | Speedrun-Erfolge | Skilltree 7 Pfade, Bestenliste | Prestige „Dream Tree“ ~7× | PP-Tiers 1–6, Ascension, Artefakte |
| Ende | Pointe im Fundstück | Tresortür + Endzeit | Aufwachen, 3 echte Besucher | „Hohle Erde“ → Endlosmodus |

**Neue Regeln daraus:**
- **Ergebnis als Menge in der Welt** – Besucher, Edelsteinhaufen, Münzmeer: Das Bild wird voller, ohne dass man eine Zahl lesen muss.
- **Wenige Upgrades, die das Handgefühl ändern** (Digseum: nur 4 – Fläche, Stärke, Ausdauer, Marketing) reichen für 2,5 h, wenn Prestige-Knoten neue Mechaniken bringen (Ghost Digger, Wishes, Schwellen-×100).
- **Doppelfunde zählen** (Relikt-Level) – keine Aktion ist wertlos, auch spät.
- **Gegenkraft aus dem eigenen Fortschritt** (Kalamitäts-Balken wächst mit Schaden) und eine Klick-Rettung halten Idle-Spiele aktiv.
- **Engpass sichtbar machen:** liegengebliebene Erze = zu wenige Läufer; Live-Balken je Einheit (DPM) statt Wiki.
- **Gesperrtes in Fantasieschrift + Bedingung im Klartext** – Neugier ohne Spoiler.
- Exakte, endliche Zahl + Endzeit ⇒ Speedrun eingebaut (One Million Coins).
- Woche 1 auch hier: Quick-Restart, Halten-zum-Kaufen, Shift/Strg-Mehrfachkauf, Speicher-Backups, keine Zwangs-Resets.
- Preisband: 2,5–3 € + 2 h + schaffbare 100 % ⇒ Titel „I 100%ed …“ – Millionen-Aufrufe ohne Marketingbudget.

### 7.9 Neu aufgenommen (08.12. nachmittags): Quadrillion Carrots, Drain It All, Trainatic
| | Quadrillion Carrots | Drain It All (Demo) | Trainatic |
|---|---|---|---|
| Ziel | „eine Billiarde“ Karotten (Witz, real Tausende je Feld) | Stausee 10.240 t leeren | Orb durch 5 Gebiete jagen |
| Format | 4,66 €, Ego-3D, ~2–8 h | Ego-3D, Koop 4, Release 20.01.2027 | 5,89 €, 2D-Draufsicht, Runs |
| Kurzziel | Feld x/N → +5 % + Schlüssel | Behälter → Pumpe → Anlage | Meilenstein-Tafel je Waggon |
| Neue Schicht | gefundene Roboter-Crew + Beacon | Strom/Wetter, Filter-Verschleiß, Wasser-Reinheit 10 ¢ → 1 $ | Crafting-Warteschlange, Waggon-Reihenfolge |
| Ende | Verwandlung + „THE END“-Statistik 98,9 % + NG+ | (Demo) Funde am Grund | Weltraum-Grind – **Negativbeispiel** |

**Neue Regeln daraus:**
- **Feld-/Abschnittsziele mit Schlüssel** (Quadrillion Carrots) sind die stärkste Form des Kurzziels: Zähler x/N, Belohnung, öffnet sichtbar ein Tor.
- **Veredelung als Preistafel in der Welt** (Wasser-Reinheit) – zweite Achse neben Menge.
- **Meilensteine je Einheit** (zerstöre 500 / 7.500 / 30.000 / 100.000) belohnen Spielen statt Kaufen.
- Helfer **finden** statt nur kaufen; Sammelbefehl (Beacon) für die Crew.
- Demo + 2–5 Demo-Patches in der ersten Woche + YouTuber ⇒ 2.000 → 50.000 Wunschlisten in 6 Wochen (Quadrillion Carrots); Trainatic 10.000 nach Next Fest.
- **Finale nie als Schwierigkeitswand:** Trainatic verliert die Kritiker im letzten Gebiet; das Ende muss der Rausch sein (7.1).
