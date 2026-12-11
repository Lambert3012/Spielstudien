# Bauplan: 3D-Koop-Incremental mit Monument-Ziel

Aus der Studie `pyramids/` abgeleitete, themenneutrale Vorlage. Wer damit ein eigenes Spiel baut, füllt die Platzhalter mit eigenem Thema, eigenen Figuren und eigener Kunst. Ziel ist Qualität auf dem Niveau des Vorbilds, nicht eine Kopie.

## 1. Fundament (vor jeder Zeile Code entscheiden)

| Frage | Vorbild | Eigenes Spiel |
|---|---|---|
| **Was ist das eine große, sichtbare Ziel?** | Pyramide, 23.426 Steine, 65 m | ______ (muss in der Welt stehen und wachsen) |
| Grundeinheit, die man setzt | Ziegel | ______ |
| Rohstoff → Einheit | Lehm → Form → trocknen | ______ (2–3 Handgriffe) |
| Wertstufen der Einheit | normal → poliert → glasiert → Gold → graviert | ______ (4–5 Stufen, je ×2–×6) |
| Zweite Rohstoffkette (Mitte) | Goldsplitter | ______ |
| Helfer-Figuren | Shabti | ______ (Sammelfiguren mit Werten + Merkmalen) |
| Dauerhafte Multiplikatoren | Monumente, gebaut aus Einheiten | ______ |
| Zeitfenster-Ereignis | Nil-Händler | ______ |
| Pointe am Ende | Aliens | ______ (Titel als Frage, Ende als Antwort) |
| Richtung | aufbauen (Pyramids) ↔ abtragen (Mond, Asteroid, Berg, Haufen) | ______ (Abtragen braucht Plan für verstreute Reste) |
| Frist / Run-Struktur | keine ↔ 90 Tage mit Luft-Timer je Schicht (No Asteroids) | ______ |
| Zweites Ziel, das am ersten zieht | Gold-Ziegel ↔ Handarbeit; Nadeln ↔ Aufträge (Needle) | ______ |
| Rahmen im Nebenmedium | Papier-Comic, Staatsformulare, Nachrichten-TV, Briefe | ______ (wie wird erzählt, ohne das 3D-Spiel zu stören?) |

## 2. Systeme in Bau-Reihenfolge (Vertical Slice zuerst)

1. **Handschleife** (Tag 1 spielbar): Rohstoff holen, verarbeiten, Wartezeit, Einheit nehmen, tragen, setzen, Münzen. HUD-Fortschrittszeile + Geld. Geist-Vorschau + „+N“-Zahl + Klang.
2. **Ziel-Gitter:** Lagen mit Zellen, nächste Lage öffnet erst, wenn die aktuelle voll ist; Außenring markieren; Lagenwert steigt. Formel Zellen je Lage festlegen (Vorbild: (53−2·L)²).
3. **Körper:** 2 Werte (Stärke = Traglast, Tempo = Laufen), Training als Timing-/Tipp-Minispiel mit Combo, Level-Deckel ankündigen.
4. **Upgrades am Objekt + Basar:** persönlich vs. Team getrennt; gesperrte Karten mit Abstand; Taste U am Gebäude.
5. **Baumenü (Hammer):** Kategorien + Suche, Karten, Teamkasse, Feed mit Name + Betrag, 60 s volle Rückgabe, danach 50 %.
6. **Halbautomaten:** je Handgriff eine Maschine (Füllen, Trocknen, Leeren, Tragen).
7. **Helfer-Figuren:** Markt, 4 Werte, Job-Gewichtung (Tabelle wie in `pyramids/02-systeme.md` §8), Merkmal-Gegenpaare, Arbeitsposten mit Radius, Kopfschild „TÄTIGKEIT 62 m“, sagen was sie blockiert.
8. **Logistik:** Band (Stück, Rampe, Zusammenführer, Verteiler, Sortierer, Stapler), Karren, Lager, Wurfmaschine(n), eine lustige Methode (Schleuder).
9. **Energie:** Quellen mit Last, Verbraucher mit Last je Drehzahl, Überlast = langsamer statt kaputt.
10. **Wertstufen-Gebäude** und zweite Rohstoffkette mit Schwellen-Belohnung (Weißglut).
11. **Monumente** aus Einheiten, Materialfaktor des Segens, Beten/Besetzen als Verstärker.
12. **Zeitfenster-Händler** mit Waren-Bezahlung, Segen, exklusiven Figuren.
13. **Komfort-/Humor-Systeme:** Umweltreibung (Hitze), Getränke mit Nebenwirkung, Sprachzeilen, Witz-Gegenstände.
14. **Finale:** Krönung → Wertung mit Rohpunkten + Faktoren → Rang → persönlicher Abspann → Pointe → Aufräumauftrag → Weltkarte → New Game+ mit größerem Ziel und allem frei.
15. **Koop:** Host/Mitglied/Gast, Chat, TAB-Liste, Topverdiener-Ehrung, Awards.

## 3. Zahlen-Startwerte (Vorbild als Kalibrierung)

| Größe | Vorbild | Faustregel |
|---|---|---|
| Ziel-Einheiten | 23.426 (Classic), 105.995 (NG+) | NG+ ≈ 4,5× |
| Lagen | 26 / 43 | ~47 % der Einheiten in den unteren 20 % der Lagen |
| Erste Belohnung | 2 Münzen nach < 60 s | erstes Upgrade nach 10–30 Einheiten |
| Freischaltdichte | alle 50–100 Einheiten bis 600, dann alle 500–1.000 | an Lagengrenzen koppeln |
| Preisfaktor je Exemplar | 1,05–1,5 (Spaß-Objekte bis 2,0) | Limit pro Gebäude 16 |
| Wertstufen | ×1, ×2, ×5, ×30 | letzte Stufe ≥ 10× der vorletzten |
| Monument-Segen | normal +12–25 %, Topmaterial ×11 | Material des Monuments = Fabrikstand |
| Ereignis-Takt | Goldstein alle 150–300 s, 90 s Zeit | erst ab ~1 % Fortschritt |
| Händler-Fenster | ~6–10 min Liegezeit, 3–5 Karten | Bezahlung teils in Waren |
| Laufzeit | 4–10 h Classic, 11–15 h NG+ | Zeitbonus-Faktor für schnelle Läufe |
| Wertungsfaktoren | ×2 / ×1,5 / ×1,15 / ×1,15 / ×1,1 | Faktoren widersprechen sich teilweise (Tempo vs. Handarbeit) |

## 4. Pflicht-Qualitätsmerkmale (Checkliste vor Release)

- [ ] Das Ziel ist von fast überall in der Welt sichtbar und wächst sichtbar.
- [ ] Fortschrittszeile oben Mitte: Lage X von N · gesetzt/Lagengröße · Wert pro Einheit · Höhe.
- [ ] Jede Handlung: Bild + Zahl + Ton am Ort; große Ereignisse: Banner + Feed.
- [ ] Jede Maschine hat ein bewegtes Teil und einen Dashboard-Tooltip mit Durchsatz und „[U] (n bezahlbar)“.
- [ ] Jede Fehlermeldung nennt die Lösung.
- [ ] Gesperrtes ist sichtbar mit Abstand in Zahlen.
- [ ] Jede Automatisierung ersetzt einen Handgriff, den der Spieler vorher selbst gemacht hat.
- [ ] Mindestens drei verschiedene, körperlich-lustige Wege, eine Einheit ans Ziel zu bringen.
- [ ] Helfer haben Namen, Persönlichkeit, Stimmen, Witzzeile im Abspann.
- [ ] Mittelphase-Tal entschärft (neue Wertstufe oder Ereignis genau dort, wo das Tempo einbricht).
- [ ] Ende mit Abspann, Rang, Pointe; danach NG+ mit Rangliste.
- [ ] Belohnungsklang variiert und dämpft sich bei hoher Frequenz.
- [ ] Gast-Rechte, Rückgabefrist und Sammelbehälter von Anfang an.
- [ ] Läuft auf schwacher Hardware (Stil statt Polygone).

## 5. Übertragung auf andere Themen (Ideen, alle eigenständig)
- **Leuchtturm/Turm** aus Steinen an einer Steilküste (Wertstufen: Bruchstein → behauen → Marmor → Kristall).
- **Riesiges Schiff** in einer Werft (Planken → geteert → Kupferbeschlag → Gold).
- **Staudamm** in einem Bergtal, **Kathedrale**, **Weltraumaufzug**, **Riesenstatue**.
- Bei Kieselwerk: siehe `transfer/kieselwerk.md` (Archiv, Kieselwerk derzeit nicht anfassen).

## 6. Ergänzungen aus dem Genre „Riesenaufgabe“ (`genre/`, 07.12.2026)

**Zähler-Ebenen (Pflicht):** Großzähler des Ziels (Rollziffern, oben) · Rate ($/min oder Einheiten/Schicht) · Kurzziel (Tagesauftrag, Kapitelkarte, „Next Tool – $X to go“). Die frühe Phase bewegt den Großzähler kaum (< 5 % in der ersten Hälfte der Spielzeit in allen gemessenen Spielen) – sie lebt von Kurzzielen.

**Phasenplan:** Hand (lehrt, Minispiel mit Qualitätswertung) → Werkzeug/Fabrik (Breite × Kapazität × Tempo; Veredelung) → Agenten mit Zinseszins (Roboter, Schiffswaffen, Kran-Autopilot). Phase 3 bewusst explosiv: ~50 % des Ziels in den letzten ~15 % der Zeit. Automation sichtbar machen (Anteil im Tagesbericht/Endbericht), sonst wirkt sie wertlos (No Asteroids).

**Zusätzliche Checkliste:**
- [ ] Drei Zähler-Ebenen (Ziel, Rate, Kurzziel) jederzeit im HUD.
- [ ] Immer sichtbares nächstes Kaufziel („$X to go“, „CAN AFFORD“-Badge, „Pin as goal“).
- [ ] Menüs am Ort in der Welt (Werkzeugwand, Terminal, Tafel), ein einheitliches Fensterlayout (Liste links, NOW → NEXT rechts).
- [ ] Endbericht als Urkunde mit Produktions- **und** Charakter-Statistik (Treffer, von Hand vs. Maschine, Moralwerte) → Thumbnail.
- [ ] Weiterspielen nach dem Ende ab Release (größeres/absurderes Ziel, Vertragswahl, neuer Haufen).
- [ ] Sammelziele immer mit Detektor/Hinweis; Fundstücke als Popkultur-Gags mit Set-Boni.
- [ ] Hub-Rituale mit kleinen Boni (Kaffee, Pflanze, Dusche, Haustier füttern) statt reiner Menüs.
- [ ] Physik-Massen: Notfall-Werkzeuge (Unstuck, Restapeln, Sammelbehälter) und Entity-Budget (Agenten als leichte Simulation).
- [ ] Keine Zähl-Erfolge, die gegen die Automation arbeiten („1.000 von Hand“, „Depot 10.000×“).
- [ ] Woche 1 einplanen: tägliche Balance-Patches der Geldkurve, Tutorial für das unklarste System, Koop-Rechte + geteilte Upgrades.

**Rahmen-Baukasten:** Behörden-Satire (billig: Texte, Zettel, Ticker) · Mystery (Countdown, verschlossene Türen, Enthüllung) · Emotionale Fallhöhe (Briefe, Wahlen, mehrere Enden). Präsentation in einem Nebenmedium, das sich vom 3D-Look abhebt.

## 7. Ergänzungen aus Digseum, Dwarf Eats Mountain, One Million Coins, Digging A Hole (08.12.2026)

**Aktiv/Passiv trennen:** Eine kurze aktive Tätigkeit (graben, greifen, Rakete lenken) und ein Ertrag, der währenddessen sichtbar weiterläuft (Museum, Armee, Pumpe). Die passive Seite zeigt sich als **wachsende Menge in der Welt**, nicht nur als Zahl.

**Zusätzliche Checkliste:**
- [ ] Ein Bild, das mit dem Fortschritt voller wird (Besucher, Edelsteinhaufen, Münzmeer) – ohne Zahl lesbar.
- [ ] Jedes frühe Upgrade ändert das Handgefühl sichtbar (Fläche, Reichweite, Tempo) – lieber 4 starke als 40 Prozent-Knöpfe.
- [ ] Doppelte Funde/Aktionen zahlen weiter ein (Level, Sammlungsstufe).
- [ ] Eine Gegenkraft, die aus dem eigenen Fortschritt wächst (Kalamität, Verschmutzung, Lärm), plus eine Klick-Rettung.
- [ ] Engpässe sind in der Welt sichtbar (liegengebliebene Ware) und im HUD als Balken je Einheitentyp.
- [ ] Gesperrtes zeigt Bedingung im Klartext, Inhalt verschlüsselt (Fantasieschrift / Silhouette).
- [ ] Schwellen-Multiplikatoren (×100 bei Level 100) als konkrete Zwischenziele mit sichtbarem Sprung.
- [ ] Endliche, exakte Zielzahl + Endzeit im Endbericht ⇒ Speedrun-Erfolge (< 60 / < 30 min).
- [ ] Ab Release: Quick-Restart, Halten-zum-Kaufen, Shift-Mehrfachkauf, Speicher-Backup, kein erzwungener Reset.
- [ ] Jedes Gebäude/Menü mit eigenem Witz-Satz; Abspann als persönlicher Brief.

**Formatwahl:** Kleines Spiel (2,5–3 €, 2–3 h, 100 % schaffbar) für Reichweite über Komplettvideos; großes Spiel (10 €, 15 h) nur mit Synergie-Bau, Artefakten und Endlosmodus.

**Ergänzt aus Quadrillion Carrots, Drain It All, Trainatic (08.12.):**
- [ ] Welt in Abschnitte mit x/N-Zähler; 100 % = Prozent-Bonus + Schlüssel für das nächste Tor.
- [ ] Wertstufen der Ware als Preistafel am Verkaufsort (z. B. roh 10 ¢ → veredelt 1 $) + Zuschläge für Form (abgefüllt, gefroren).
- [ ] Meilenstein-Tafel je Werkzeug/Einheit mit Belohnung (Spielen statt Kaufen).
- [ ] Mindestens ein Helfer-Typ wird in der Welt gefunden; Sammelbefehl für alle Helfer.
- [ ] Ein Budget-System (Strom, Platz) mit Störung (Wetter) für die Fabrikphase; Recyceln erstattet Kosten.
- [ ] Endspurt-Hilfe: Reste hervorheben (Röntgen-/Karottensicht).
- [ ] Letztes Gebiet höchstens so schwer, wie die Kurve trägt – Probe: Kann ein Spieler mit dem Stand des vorletzten Gebiets nach ≤ 2 Läufen/30 min Fortschritt sehen?
- [ ] Endstatistik mit Prozent aller Sammel-Kategorien (x/N) → lädt zu NG+/100 % ein.


## 8. Minispiel- und Kurven-Bausteine (aus der Pyramids-Vermessung, 11.12.2026)

Gemessene Formeln als Startwerte für eigene Spiele. Werte frei verändern; die *Bauart* ist das Übertragbare.

| Baustein | Vorbild-Formel / Wert | Warum es sich gut anfühlt |
|---|---|---|
| Timing-Minispiel (Stärke) | Nadel pendelt 1,4–2,4 Balken/s; 3 Zonen OK/GOOD/PERFECT (≈ 29 / 19 / 9 % Breite); **Breite × (1 − Combo/16)**; Zone springt nach Treffer an neue Stelle (≈ 0,3 s Pause) | wird mit der Serie schwerer, Fehler kostet nur die Serie |
| Timing-XP | Round(Basis × (1 + 0,1 × Combo)), Basis 1/2/3 | Serie lohnt sich sichtbar (×1,4 XP im Panel) |
| Tipp-Minispiel (Tempo) | Band 3 → 14 m/s, 0,26–0,38 m/s² (leicht steigend), Rückfall = runterfallen; **XP = 1 je gelaufenem Meter** | Leistung = Belohnung, keine versteckte Formel |
| Nachzeichnen (Qualität) | Faktor = **3^(2q − 1)** (0 % ×⅓, 50 % ×1, 100 % ×3); Live-Wortstufen sloppy/honest/good/fine/masterful | unter 50 % schadet es → Sorgfalt zählt; Wort statt Zahl beim Zeichnen |
| XP je Stufe | Wurzelkurve **ceil(40 · √(1 + 2,25·L))** (Tempo) bzw. ≈ 96 · (L + 0,5)^0,6 (Stärke) | frühe Stufen schnell, Stufe 999 noch erreichbar |
| Höchsttempo | 6,5 + 5 · L/(L + 15) m/s | sättigt; halber Bonus bei L15 |
| Boni stapeln | verschiedene Quellen **addieren** (×1 + 3,0 + 0,25), gleiche Quelle mehrfach abgeschwächt (Crew ×1 / +0,6 / +0,4 / +0,3) | Tooltip kann die Rechnung zeigen |
| Hitze-Reibung | Skala 0–100, Schwellen 55 (Effekt) / 80 (langsamer) / 99,5 (≈ 4 s Ohnmacht, kein Verlust); Zuwachs ≈ 0,3–0,4/s, Schatten −0,45/s | erzwingt kleine Pausen, Strafe als Witz |
| Einstellungen | Sichtfeld 74° (60–100), Maus 1.00x, Head bob/Kamerawackeln 0–100 %, UI 50–150 % | Standard für Ego-Koop |

Quellen und Messwege: `pyramids/02-systeme.md` §7, `pyramids/modell/spieler_fit.py`, `pyramids/TODO-nachbau.md`.
