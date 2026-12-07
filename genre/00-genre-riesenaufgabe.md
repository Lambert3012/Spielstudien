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
| Pointe/Ende | Aliens („Now You Know“) | – | Erde gerettet, NG+, eigene Asteroiden | Armee satt | „Was passiert am Ende? Das weiß keiner.“ |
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
