# 02 – Alle Systeme mit Regeln und Zahlen

Stand: Version 0.44 (2. Dez. 2026). Zahlen aus Community-Guide (`quellen/g_3841867248.md`), Patchnotes, Fan-Wiki und Videobildern. Zu jedem System steht dabei, **warum** es so gebaut ist; das ist der Teil, den man für eigene Spiele braucht.

---

## 0. Ressourcen und Warenfluss (Übersicht)

```
Nilufer ──Schöpfen──> LEHM (g/kg) ──Form 600 g──> NASSE FORM ──Trocknen (Zeit)──> ZIEGEL (normal, Wert ×1)
                         │                                                         │
                         └──Sieb/Wiege──> GOLDSPLITTER                              ├─Polieren──> POLIERT (×2)
                                              │                                     │                │
                                              └──────────Tiegel (+Ziegel)───────────┤  Glasurofen───> GLASIERT (×5)
                                                                                    │                │
                                                                                    └──Tiegel + 9–20 Splitter──> GOLD (×30)
                                                                                                     │
                                                                                         Presse/Schreibtisch──> GRAVIERT (Qualität 85–100)
                                                                                                     │
                                         Tragen / Werfen / Karren / Band / Katapult / Tauben ──> PYRAMIDE (Münzen + Prestige)
```

- **Eine Währung:** Münzen. Nur durch **Setzen in die Pyramide** (plus Meilenstein-Boni, Goldstein-Event, Händler). **Meilenstein-Bonus** (10.12. aus Banner-Scan): Steine seit letztem Meilenstein × Schichtwert × 1,6 in Schicht 1, danach × 0,6; Crew-Faktor je Spieler m(n) = 2 / 1,33 / 1 / … / 0,24 (≈ 4/(n+1)), Team erhält n × ⌈… × m(n)⌉ mit Basis 0,8 bzw. 0,3 je Stein. **Schicht-Abschluss:** n × ⌈0,4 × Steine der Schicht × Schichtwert × m(n)⌉. Über eine ganze Classic-Pyramide solo: 36.839 (Schichten) + 29.300 (Meilensteine) Bonus gegenüber 46.038 Münzen, wenn alle Steine einfache Lehmsteine wären – der Bonus ist also im Frühspiel die Haupteinnahme und wird erst durch Veredelung (Gold ×30) klein (Grand: 164.444 + 128.800 zu 205.535). Man verkauft keine Ziegel – jeder verdiente Taler ist sichtbarer Baufortschritt. *Designabsicht: Geld und Ziel sind dasselbe; es gibt keine Nebenwirtschaft, die vom Bauwerk ablenkt.*
- **Münzen pro gesetztem Stein** = Lagenwert × Sortenfaktor × Sphinx × Gravur. Lagenwert: 1 (Lage 1–5), 2 (6–10), 3 (11–14), dann alle zwei Lagen +1 bis 10 (Lage 25), Schlussstein 100. Sortenfaktor: normal 1, poliert 2, glasiert 5, Gold 30.
- **Zweite Größe:** Prestige (Rohpunkte × Faktoren) nur am Ende – die Bewertung des Bauwerks, nicht des Kontostands.
- **Team-Kasse:** Gebäude zahlt das Team („paid from the team wallet“), persönliche Upgrades zahlt jeder selbst. Jede Ausgabe erscheint im Feed mit Name und Betrag.

## 1. Die Pyramide (Ziel, Bauplatz, Fortschrittsanzeige)

- **Classic:** 26 Lagen, Grundriss 51 × 51, jede Lage 2 Steine schmaler, 23.426 Steine, 65 m (2,5 m je Lage). Formel Steine je Lage: (53 − 2·Lage)².
- **Grand (New Game+):** 43 Lagen, 85 × 85, 105.995 Steine, bis 16 Spieler, eigene Rangliste, alles ab Stein 1 frei.
- **Regeln:** Ganze Lage offen, die nächste öffnet erst, wenn die aktuelle voll ist. Platzieren überall auf der Lage (Spieler wählen Rand oder Mitte selbst – erzeugt Planungsgespräche: „erst Gang lassen, sonst klettern wir“). Blockierte Zellen werden erst rot, wenn sie die letzten der Lage sind.
- **Außenring** jeder Lage zählt extra (Golden Skin, Mirror Finish, Fries).
- **Meißel** (seit 0.43 gratis): Steine wieder herausbrechen, solange die Lage unfertig ist und nichts darauf liegt; in fertigen Lagen nur Außenring. Ein Stein ins Meißelloch zahlt keine Münzen (kein Farmen), zählt aber fürs Prestige. *Absicht: frühe Fehler sind reparierbar; Perfektionisten können alte Lehmsteine gegen Gold tauschen.*
- **Höhenmarken als Banner:** „THE FOUNDATION IS LAID!“ (L1), „TALLER THAN A GIRAFFE!“ (L2), „TALLER THAN THE PALMS!“ (L5), „ABOVE THE DUNES!“ (L9), „HALFWAY TO THE SKY!“ (L13), „FORTY METRES UP!“ (L17), „THE CAPSTONE!“ (L26). *Absicht: Höhe in Alltagsvergleichen statt Zahlen.*
- **Mathematische Pointe:** 47 % der Steine stecken in Lage 1–5, die letzten 10 Lagen sind nur 4 %. Das Ende beschleunigt sich von allein – das Spiel fühlt sich zum Schluss immer schneller an.

## 2. Lehm und Ziegel (Grundschleife)

- **Schöpfen:** Schale/Topf/Eimer am Nilufer oder Lehmhaufen. Hand: 250 g alle 0,15 s. Eimer-Stufen 3 kg → 50 kg (Pharaoh's Golden Urn, gesamt 297.000 Münzen). Stärke erhöht die Eimerkapazität.
- **Form (Clay Mold):** 600 g = 1 Ziegel, 25 s Trocknung. Mold Rack = 4 Formen in einer (2,4 kg). Fertige Form → Steine herausnehmen (Q halten = mehrere). Formen können erst nachgefüllt werden, wenn sie leer sind.
- **Trocknung beschleunigen:** Fächer (×2, stapeln abnehmend), Ofen (×4 in 2,4 m), Papyrus-Handfächer (Spieler fächelt ×2,5/×3,5), Bellows (+80 % im Kegel), Sonnenobelisk (+60 % in 7 m), Tempelkatze (+50 % beim Streicheln), Pharaonenhorn (+60 % Team, 45 s), Obelisk-Monument (+25 %/golden +279 %).
  - **Stapelregel, direkt abgelesen** (Steam-Screenshot 3849289734): Formen-Tooltip „Trocknen ×4,25 – Standfächer +300 %, Bastet +25 % (summiert)“. Boni werden also **addiert** (1 + 3,0 + 0,25), nicht multipliziert. Die Katze zeigt „+50 %“, zählt hier aber nur +25 %: Der zweite Bonus derselben Form wird abgeschwächt. Die Katze schnurrt 30 s („Purring · 0:30 left“, grüner Balken) und ignoriert dich danach eine Weile („Ignoring you · 0:09“) – eine Abklingzeit mit Charakter statt einer Zahl.
  - **Nachgeprüft 11.12.:** „+300 %“ = ein Standfächer mit Fan power IV (+100/150/200/300 %), kein Stapel. Alle 30 übrigen Tooltip-Belege zeigen nur „Drying ×2 – Standing Fan +100 %“ (beim Platzieren als Vorschau: „Here: drying ×2 Standing Fan +100 %“). Grundtempo 4 %/s (25 s) im Tooltip bestätigt. Mehrere Fächer: Abschwächung nirgends beziffert → Nachbau-Annahme Crew-Abfallkurve ×1, +0,6, +0,4, +0,3.
- **Automatisierung der Grundschleife:** Lehmtrichter (wirft Lehm in leere Formen in 3,5 m), Schlammrad (15 kg/min, Laufrad mit Spieler/Shabti), Lehmbagger (72 kg/min, Welle), Ziegelpresse (900 g → Ziegel ohne Trocknen), Zahnrad-Greifer (hebt fertige Ziegel heraus), Ziegelkiste (Formen werfen fertige Steine hinein).
- *Absicht:* Die erste Minute ist reine Handarbeit mit 3 Tasten; jede Verbesserung ersetzt genau **einen** Handgriff. Man versteht jede Maschine, weil man ihren Job vorher selbst gemacht hat.

## 3. Veredeln (Wertstufen)

| Stufe | Wie | Münzen | Rohpunkte |
|---|---|---|---|
| Normal | Form | ×1 | 10 |
| Poliert | Polierstein (Maus schrubben, Minispiel) / Polierrad | ×2 | 25 |
| Glasiert | Glasurofen 3 s/Stein (Stufe 4: 0,9 s) | ×5 | 60 |
| Gold | Tiegel: Ziegel + 20/16/12 Splitter (normal/poliert/glasiert), Weißglut ab 85 %: 15/12/9 | ×30 | 300 |
| Graviert | Schreibtisch (Hieroglyphe nachzeichnen; Faktor schlampig ×0,5 · 47 % ×0,9 · 72 % ×1,6 · 100 ×3; **11.12. gefittet: Faktor = 3^(2·Qualität − 1)**, 9 von 10 Punkten exakt auf 0,1 – Live-Wortstufen sloppy/honest/good/fine/masterful, Ablauf in Vault §4) oder Druckerpresse (Qualität zufällig zwischen Plattenwert und 100) | ×0,5 bis 3 | 3 × Qualität |

- *Absicht:* Jede Stufe **multipliziert** den Wert, sodass Qualität irgendwann wichtiger als Menge wird. Wechsel von „mehr Steine“ zu „bessere Steine“ ist der zweite Spielabschnitt.
- Gold-Tipp (Spielerwissen): immer glasierte Steine vergolden und Ofen auf Weißglut – senkt Splitter von 20 auf 9.

## 4. Gold (zweite Rohstoffkette)

- **Goldstein-Event:** ab 200 gesetzten Steinen alle 150–300 s ein einzelner Goldstein in einer Form, 90 s Zeit, 30-facher Münzwert, Lichtsäule weithin sichtbar. 91,6 % aller Spieler setzen einen. *Absicht: früher Vorgeschmack auf das Endprodukt.*
- **Splitter:** Sieb (Spieler schwenkt mit A/D im Takt, ~0,6 Splitter/s; Shabti 0,3–0,4), Wiege (selbst mit 2 Shabti oder Welle; voll ausgebaut + goldener Tempel ~4,3/s; gemessen bis 9/s an 32 rpm). 4 Splitter je kg Lehm am Sieb, 3–3,8 an der Wiege.
- **Tiegel:** Hitze (Blasebalg erreicht 100 %, Shabti nur 75 %), Schmelztempo 3 Splitter/s × Gieß-Upgrade (×2) × Tempel (×1,25 / golden ×3,8) × Besatzung (×1,4–1,6), höchstens ×6 (18/s = 7.200 Goldsteine/h).
- **Volle Endfabrik (berechnet):** 16 Pressen Tempo 3 ≈ 25.400 gravierte Goldsteine/h ← 63 Splitter/s ← 15 Wiegen + 4 Tiegel am Limit ← 2 Glasuröfen Stufe 4 + 3 Lehmbagger an 32 rpm.

## 5. Energie (Wellen)

- **Quellen:** Handkurbel (64 Last bei 8 rpm), Tretrad (6–28 rpm, bis 560 Last; Shabti ~320 bei 16 rpm), Wasserrad (256 Last bei 8 rpm, 2 Shabti bis ~360, läuft immer).
- **Verbraucher:** Last je rpm, z. B. Presse 12/rpm (steht unter 8 rpm), Blasebalg 4/rpm (steht unter 4 rpm). Über 32 rpm bringt eine Presse nichts.
- **Polierrad (direkt abgelesen, Steam-Screenshot 3847967974):** Tooltip „Welle 14 U/min → ×1.88 Tempo · Durch Zahnräder ×1.75: 8 → 14 U/min · Alle 16 U/min bringen ×1 Tempo · Braucht 84 Belastung · Leitung nutzt 224 von 512“. Daraus: **6 Last je rpm**, gezählt mit der Drehzahl *hinter* den Zahnrädern; **Tempo = 1 + rpm/16** (Handbetrieb ×1 plus Welle). Der Tooltip zeigt jede Rechengröße der Kette: Drehzahl, Übersetzung, Tempoformel, eigene Last, Auslastung der ganzen Leitung.
- **Bauteile:** Welle (4 Münzen), Getriebe (Ecke/Verzweigung), Wellen-Heber (Stufen), Übersetzung ÷2 bis ×3 (Upgrade ×8; doppelte Drehzahl = doppelte Last).
- **Überlast:** Welle läuft weiter, nur langsamer. *Absicht: kein harter Fehlerzustand, sondern sichtbare Verlangsamung – man versteht das Problem, ohne dass etwas kaputtgeht.*
- Faustregel: 2 Pressen @ 32 rpm brauchen 3 Wasserräder; 16 Wasserräder tragen 10 Pressen @ 32 rpm.

## 6. Logistik (Steine bewegen)

- **Von Hand:** tragen (Stapel; Stärke + Koloss erhöhen: +3 / golden +33), werfen (G, Grundweite 9 m, Fangwinkel ±70°; „Long Reach“ je Stufe +3 m / +25° / +1,5 m Ablegen → IV: 21 m, ±170°, +6 m), Leitern, Rampen, Gerüste, Laufband für Menschen (+4 m/s).
- **Karren (Royal Trolley):** 30 Steine (bis 240, ein Streamer schätzt ~260 voll ausgebaut), fährt Rampen hoch, zählt für Hand-Made-Bonus. Schieben über der Baufläche **legt die Ladung von selbst ab: 30 Ziegel in ~6 s (≈ 5/s)**, Zähler 30/30 → 0/30 im HUD, Geld läuft dabei mit (Stenwick _LsNi_iQdlE 0:46:08–0:46:15). Eigenes Tempo, unabhängig vom Spieler-Tempo; das Upgrade „zwei Ziegel gleichzeitig“ wirkt beim Karren nicht (76ohvliLpF4 0:31:53). Zwei **Glöckchen** vorne bimmeln beim Schieben (AudioSet „Ding-dong“). Erfolg „Trolley Captain“.
- **Bänder:** 2 m Stück, Rampe 1,2 m hoch, Zusammenführer, Verteiler, Sortierer (Regel je Ausgang, Taste F), Stapler (füllt Haufen bis 10–100 %, lässt bei anderem Gut sofort los). „In eine Maschine zeigend füttert, weg zeigend zieht.“ Bänder laufen sichtbar die Pyramidenflanke hoch.
- **Fernlieferung:** Katapult (Lehm in Formen), Tribok (Salven bis 12 Steine, 63 m, höchstens 3 Stufen über sich), Palmenschleuder (wirft den Spieler samt Steinen), Taubenschlag (setzt alle 0,4 s einen Stein in jeder Höhe in 42 m), Schlittenaufzug an der Flanke.
- *Absicht:* viele Wege, die alle **komisch und körperlich** sind. „Es gibt einfachere Wege. Aber wo bleibt da der Spaß?“ (Steam-Seite). Wer setzt, entscheidet den Hand-Made-Bonus – Logistik ist eine Wertungsentscheidung, nicht nur Tempo.

## 7. Spielerkörper (Werte, Training, Hitze)

- **Werte:** Stärke (Tragen, Eimer, Meißel), Tempo (Laufen), weitere über Ausrüstung. Stufen gehen weit über 100 (Tempo Stufe 131 und 999 belegt, Steam-Screenshots 3850216801, 3842685475 – korrigiert 10.12., früher „Level bis 100“). Messpunkte: Stärke 10 → 14 Steine (Start 3), Tempo 14 → 9 m/s. **Tragen = Stärke + 3 Steine** (10.12. aus 18 „STRENGTH UP!“-Bannern, L1 → 4 … L17 → 20 exakt; früherer Fit 3 · L^0,67 damit ersetzt; linear bis Stufe 30, darüber flacher: Stärke 82 trägt mit Boni 75). **Lehm = Eimer × (1 + 0,15 · Stärke)**; **Tempo = 6,5 + 5 · L/(L+15) m/s**; Lastbremse −3 % je Stein, −7 % je kg, nie unter 70 % (10.12., Fan-Wiki-Guide + Banner). Das ist eine Wurzel-ähnliche Kurve: Jede Stufe bringt weniger, deshalb lohnen später Basar-Hände, Karren (30/60/90) und Bänder mehr als Training. **XP je Stufe** (11.12. exakt, siehe unten): Stärke = round(95,79 · (L + 0,505)^0,6005), L0 = 60 (122 bei L1, 457 bei L13, 1.356 bei L82); Tempo = ceil(40 · √(1 + 2,25·L)) (L999: 1.897 XP je Stufe, Summe L0–L998 = 1.263.414). Ein Laufband-Lauf mit Gym Gear ×50 bringt 13.000 bis 674.000 XP (je nach Stufe und Boni), Spieler erreichen so in einer Sitzung L97–100 und mehr (`modell/spieler_fit.py`). Training kennt keine Tagesgrenze; wer am Anfang 30 min trainiert, überspringt einen Teil der frühen Schleife.
- **Training als Minispiel:** Laufband (W schnell tippen, Band beschleunigt, Ziel ~14 m/s), Hantelbank (LMB wenn Nadel im Goldbereich, Leertaste einrasten, Combo-Zähler, „PERFECT! +12“, ×4 XP). Pharaonen-Laufband 2,5× XP. Team-Upgrade „Gym Gear“ bis ×50 Trainings-XP.
  - **Hantelbank vermessen 11.12.** (03NzRQAt0g0 3:43–3:55, 1080p/60 fps, Nadel/Zonen je Bild, OCR je 0,1 s, 15 Treffer + 2 Brüche): Zielzone aus 5 Bändern orange | gold | creme | gold | orange = OK | GOOD | PERFECT; bei Combo 0 orange ≈ 28,6 %, gold ≈ 18,7 %, creme ≈ 9 % der Leiste. **Breite = Start × (1 − Combo/16)** (alle 17 Abschnitte ±2 px). Nach jedem Treffer springt die Zone an eine zufällige Stelle (Mitte 26–87 % der Leiste), Fehlschlag setzt Combo und Breite zurück. Nadel pendelt Rand–Rand mit ≈ 1,4–2,4 Leisten/s (Median 1,8), ohne klaren Combo-Bezug. **XP je Treffer = Rundung(Basis × (1 + 0,1 × Combo vor dem Treffer))**, Basis OK 1 / GOOD 2 / PERFECT 3, Banker-Rundung (4,5 → 4) – alle 15 Treffer exakt. Neuer Kurvenpunkt: Stärke L4 braucht 237 XP (Potenzfit sagt 227 → Kurve wird mit mehr Punkten neu gefittet).
  - **Laufband vermessen 11.12.** (E2oV5dU2-os 6:16–7:26, Panel-OCR je 0,5 s, 4 Läufe): Band 3,0 → Deckel 14,0 m/s, Beschleunigung ≈ 0,26 m/s² (3–4 m/s) / 0,32 (4–6) / 0,38 (10–12) → ≈ 35 s bis zum Deckel. **XP = 1 je gelaufenem Meter** (XP/s = Bandtempo). Texte „BELT“, „TAP W FAST! (or W/S)“, „SLIPPING! TAP FASTER!“, „[Space] / [Q] hop off“, Banner „SPEED UP! · Level 14 · top speed 8.9 m/s“ (= 6,5 + 5·14/29 exakt). Tempo-XP: L0 40, L6 153, L7 164, L8 175, L14 229.
  - **XP-Formeln 11.12.** (`modell/spieler_fit.py`, alle Punkte exakt): Tempo = ceil(40·√(1 + 2,25·L)); Stärke = round(95,79·(L + 0,505)^0,6005) für L ≥ 1, L0 = 60. Alter Punkt „Stärke L1 100“ (Transkript) widerlegt – OCR zeigt zweimal 122.
- **Hitze:** Sonne heizt auf; Schatten, Sonnensegel, Wasserkrug, Liege, Getränke kühlen. Zu heiß → drei Stufen: Bild wackelt + **Herzschlag hörbar** → **Halluzination** (Fata Morgana mit wechselnden Motiven: winkendes Kamel, **Goldhaufen**, eine **„Konkurrenz-Pyramide“** gleich nebenan, die wackelt und verschwindet; alles verschwindet beim Näherkommen, nur der Betroffene sieht es) → Hitzschlag „Zu viel Sonne“: umfallen, fast sofort wieder aufstehen, ohne Verlust (versteckter Erfolg „Too Much Sun“, 44 % aller Spieler). Segen „Ausgeruht“ nach einer Pause: Hitzeaufnahme −20 % für 1:30. Statusmarke „IM SCHATTEN“ unter dem Geld.
  - **Hitzerate gemessen 11.12.:** Ohnmacht bei _IeH21HMqcY 43:13 nach 403 s Sonne / 30 s Schatten (Schatten-OCR je Sekunde) → Zuwachs ≤ 0,28–0,31/s; frühere Schätzung (Fata Morgana nach 127 s) ≈ 0,43/s. Widerspruch → Zuwachs nicht konstant (Rested −20 %? Tätigkeit?). Nachbau-Annahme 0,35/s. Ohnmacht dauert ≈ 4 s, Erfolg „Too Much Sun – Faint from the desert heat.“
- *Absicht:* Wartezeiten (Trocknen) werden mit eigener Verbesserung gefüllt; Hitze erzwingt kleine Pausen und gibt Gebäuden wie Sonnensegel einen Sinn. Spieler finden das nervig-lustig („Wieso muss ich aus der Sonne raus?“) – bewusst leichte Reibung.

## 8. Shabti (Arbeiter)

- **Markt:** Figuren auf Sockeln, Name, Material-Stufe (Ton → Fayence → Lapis → Gold; „Legende“ selten), Stufe, Preis, 1–3 Merkmale. Preis = Grundpreis × Material (≈ 1 / 1,5 / 2,5 / 4; z. B. 415 / 620 / 1.035 bei 815 Steinen, Gold 3.205 bei 4.544). Die Materialfarbe zeigt den Wert schon von Weitem (rotbraun, türkis, blau, gold). „New faces in 3:58“: Auto-Neuwurf alle ~4 min; Neuwurf von Hand kostet und steigt (60 → 90; die ersten 10 min gratis). Der Grundpreis steigt mit jedem Kauf („die werden dumm teuer“): **Grundpreis = 350 × 1,18^n**, n = schon gekaufte Shabti (n 1 → 413/620/1.032, n 5 → Gold 3.204, n 6 → 945/1.417/3.779, n 12 → Ton 2.551 – alle Messwerte ±2). Gleiche Rate ×1,18 wie bei Gebäuden: eine einzige Teuerungsregel fürs ganze Spiel.
- **Legenden (7):** Merer, Hemiunu, Imhotep, Amennakht, Sennedjem, Ankhhaf, Senenmut. Das sind **echte historische Baumeister und Handwerker** (Merer schrieb das älteste erhaltene Logbuch eines Steintransports nach Giza, Hemiunu gilt als Architekt der Cheops-Pyramide, Imhotep baute die Stufenpyramide, Senenmut war Hatschepsuts Baumeister). Der seltene Fund ist damit zugleich ein Stück echter Geschichte, während normale Shabti Fantasienamen und Witzmerkmale tragen. Im Abspann fremder Welten tauchen 6 der 7 auf, **alle in Gold** und mit normalen Stufen (L11–16): Eine Legende ist also ein fester historischer Name auf der Gold-Stufe, keine eigene Material-Stufe. Ein gekaufter Gold-Shabti (3.200 Münzen) hatte 10/11/12/8, eine Crew-Aura (+10 % für jeden anderen am selben Posten), +25 % Feinarbeit und 50 % schnelleres Lernen.
- **Profilfenster** (Taste F am Shabti): Block NOW (Tätigkeit als Satz mit Charakter, „On the Shabti Market's counter, looking hopeful.“), STATS mit XP-Balken je Wert, TRAITS mit Wirkung im Klartext, BEST AT mit Prozent je Arbeit. **Wachstum:** Stärke trainiert an der Hantelbank, Tempo auf dem Laufband (Shabti gehen selbst ins Gym), Ausdauer und Geschick wachsen durch Arbeit. XP je Stufe: L4 197 · L5 218 · L6 237 ≈ `105 · L^0,46`, also flacher als die Kurve der Spielerfigur.
- **Vier Werte:** Stärke, Tempo, Ausdauer, Geschick. Jede Arbeit nutzt eine feste Mischung:

| Arbeit | Stärke | Tempo | Ausdauer | Geschick |
|---|---|---|---|---|
| Beten | – | – | 40 | 60 |
| Wiege schaukeln | 70 | – | 30 | – |
| Sieben | 70 | – | – | 30 |
| Glasurofen schüren | 20 | – | 20 | 60 |
| Tiegel blasen | – | – | 70 | 30 |
| Polieren | 30 | – | – | 70 |
| Kurbeln | 70 | – | 30 | – |
| Tragen, Lehm schleppen | 50 | 50 | – | – |
| Laufrad, Schlammrad | – | 70 | 30 | – |

- **Merkmale (Auszug, Gegenpaare):** Ox Shoulders (+2 Steine), Swift Feet ↔ Short Legs (±30/25 % Gehen), Tireless ↔ Sun-Dozer, Eats Like a Sparrow ↔ Bread-Belly (Ration ½ / ×2), Eye of Horus ↔ Gun-Shy (Belagerungswaffen), Scarab-Kissed (+20 % Splitter), Fine Hands (+25 % Polieren/Schüren), Sure-Footed ↔ Butterfingers (stolpert, Korb fällt), Scribe-Taught ↔ Thick-Headed (Lernen), Work-Song Leader ↔ Grumbler (±10 % für alle am selben Platz), Thoth's Hand (graviert doppelt), Forgetful („Where was I?“), Afraid of Heights (nicht über 3. Rampe), Hates Getting Wet (−40 % an Wasser), Pharaoh's Favourite (+20 %, isst nichts; nur Händler).
- **Einsatz:** Arbeitsposten (Jobs Haul / Mud / Build im Radius) oder Besatzungsplätze an Gebäuden. Schild über dem Kopf: Tätigkeit + Entfernung („BAUEN 62 m“). Sagen, was sie blockiert.
- **Peitsche (Overseer's Whip, 50 Münzen):** „Whipped crews work +50 % for 6 s. Overdo it and they down tools.“ Im Video brachten 5 Schläge in 3,8 s die ganze Crew eines Baggers zum Streik („Clay Dredge: the crew downs tools over the whip“, Protestschild). Faustregel: höchstens ein Schlag je 6 s. Sprachzeilen „Hup hup hup!“, „My clay!“, „Working!“, „Ow!“. **Pharaonen-Sänfte:** Spieler setzt sich hinein [E] und treibt die Träger mit der Peitsche [LMB]; Tooltip „Träger 3/4 · 5,0 m/s · Gepeitscht! +50 %“, Träger rufen „Op! Op!“ (Steam-Screenshot 3840572727) – ein Fahrzeug, dessen Motor Shabti sind. **Conga-Trommel:** in der Nähe von Shabti am Boden spielen → sie tanzen in einer Conga-Reihe hinter dir her. Der Tooltip vereint getragenes Objekt (Trommel-Erklärung, [LMB] aufhören, [E] ablegen) und anvisiertes Gebäude (Polierrad-Wellenwerte, [F] Verbesserungen · Polierrad) in **einem** Kasten (3847967974). **Notfall-Gong:** „EMERGENCY MEETING“, einer wird rausgewählt (Among-Us-Zitat).
- **Sprachzeilen:** Shabti haben Stimmen und reagieren auf Peitsche; Spieler können eigene Sprachzeilen einstellen/aufnehmen („Leck meine Eier, Trymacs“ wurde von Mitspieler Rumathra eingestellt). *Riesiger Streamer-Moment.* Ort der Aufnahme: Zeile **STIMME** mit rotem Aufnahmeknopf im Shabti-Profil (Steam-Screenshot 3852745431) – jede Figur bekommt ihre eigene Sprachaufnahme.
- **Abspann:** jeder Shabti bekommt eine Witzzeile („Hat nie ein Nickerchen gemacht. Äußerst verdächtig.“), dazu Material und **Niveau** („Neferi – Fayence · Niveau 17“, „Hesy – Ton · Niveau 14“, „Ankhhaf – Gold · Niveau 14“ nach 24 h 37 min Bauzeit, Steam-Screenshot 3841679544). Die Gesamtstufe eines Shabti am Ende eines vollen Laufs liegt also bei etwa 14–17.
- *Absicht:* Arbeiter sind **Sammelfiguren mit Persönlichkeit**, keine Zahl. Merkmale erzeugen Zuordnungs-Rätsel (wer passt wohin), Gegenpaare machen billige Shabti interessant („kurze Beine, kurbelt kräftiger, kostet nur 50“).

## 9. Monumente und Beten (dauerhafte Multiplikatoren)

| Monument | Steine | Segen normal | golden |
|---|---|---|---|
| Obelisk of Ra | 151 | Trocknen +25 % | +279 % |
| Statue of Anubis | 228 | Gehen/Klettern +12 % | +134 % |
| Temple of Ptah | 407 | Veredeln +25 % | +279 % |
| Great Sphinx | 460 | Münzen je Pyramidenstein +15 % | +167 % |
| Colossus of Ramesses | 755 | Tragen +3 | +33 |

- Man **baut** sie Stein für Stein wie eine kleine Pyramide (Bauplatz mit Plaza). Materialfaktor des Segens: normal 1, poliert 1,35, glasiert 2,4, golden 11,15. Neu in Gold = abreißen und neu bezahlen.
- Beten: 2 Plätze (Upgrade bis 4), bis +40 % auf den Segen (2./3./4. Beter zählen 60/40/30 %).
- *Absicht:* Multiplikatoren zum Anfassen: ein Bauwerk statt einer Zahl im Menü; das Material des Monuments spiegelt den Fortschritt der Fabrik.

## 10. Händler am Nil (Zeitfenster-Ereignis)

- Nil-Kai bauen (2.000 frei, 1.500 Münzen) → Boot einer benannten Händlerin („Auntie Meritamun“) kommt, „leaves in 6:10“. 3 Karten (Upgrade bis 5), Preise wechseln jeden Besuch. Karte annehmen → Waren per Band oder Hand zum Kai bringen („The boat won't wait!“). Event-Zeile „Das Boot eines Händlers segelt den Nil herauf!“.
- **Angebote:** Blaupausen (Sonnenobelisk, Pharaonen-Laufband, Ziegelpresse), Segen 10 min (Nil-Segen Trocknen +25 %, Händlergunst gratis Würfe, Sonne Ra Öfen ×1,25, Schnelle Strömung Bänder +25 %, Thoths Weisheit Shabti-XP ×2, Hapis Flut Schöpfen +50 %), Schuhe/Handschuhe (Last −30 %, 2–4 Steine pro Klick), Gold-/Königs-Shabti, Shabti-Tausch, Team-Upgrade-Stufen, Proviant (Teeblätter, Gerste, Ziegenmilch …).
- Bezahlt wird oft in **Waren** („600 Lehmsteine + 2.500“, „12 Gold + 1.500“) – zwingt die Fabrik, Nebenprodukte zu liefern.
- *Absicht:* Kurzziel mit Uhr, das die Logistik testet; bringt Gegenstände, die es sonst nicht gibt.

## 11. Küche und Getränke (Buffs mit Nebenwirkung)

| Getränk | Zutaten | Wirkung | Nebenwirkung |
|---|---|---|---|
| Çay | Wasser + Tee | keine Ohnmacht, Setzen +15 % | kurz zu heiß |
| Payday Beer | Gerste + Datteln | +1 Stein tragen | beschwipst |
| Ayran | Wasser + Ziegenmilch | sofort kühl, Hitze ×0,5 | döst ein |
| Herodotus Lunch | Zwiebeln + Datteln | Shabti in 8 m +20 % | du stinkst |
| Ra Bull | Honig + Sirup | Springen +35 %, Gehen +10 % | Einbruch danach |
| Mystery Sludge | ? | 50 % Glück | Trippelschritte / Schluckauf |

- **Minispiel am Herd in drei Schritten** (Frames Titan100 YQlSjIETp3E 5:59:26–6:00:16):
  1. *Gießen:* Fenster mit Glas, gelber „LINIE“ und Farbprobe „DIESE FARBE“. LMB gießt Zutat 1, RMB gießt Zutat 2, SPACE = fertig. Anzeige „Farbe x % · Füllung y %“. Ziel: Mischfarbe treffen und bis zur Linie füllen (Wiki: Linie 80 %, Toleranz ±20 % Farbe / ±18 % Füllung, 25 s).
  2. *Brauen:* Tooltip am Herd „Brewing … 6 % · Perfect! (98 %) · Hitze 82 %“; man hält die Hitze durch **Ins-Feuer-Pusten** (gleiche Geste wie beim Trocknen).
  3. *Tablett:* „4 glasses of …“, Qualität, Wirkung; „E“ trinkt, gedrückt halten trägt das Tablett. Ein Glas pro Spieler, Rest für das Team.
- **Qualität** wird als Wort an den Segen gehängt („Zahltagsbier · **Wässrig**“, „Perfect!“) und skaliert Stärke ×0,5–1,25 und Dauer ×0,7–1,3.
- **„Dein Bauch ist voll“**: höchstens 2 Getränke-Segen gleichzeitig.
- Unbekannte Mischungen bekommen beim Gießen einen Fantasie-Titel mit dem Untertitel „Geheimnisbrühe“ (z. B. „TAVŞAN KANI“ für Ziegenmilch + Tee) und werden zu Mystery Sludge. Das ist kein eigenes Rezept.
- **Sechstes Rezept nicht entdeckbar (Fehler, v0.44):** Sarı Kola gibt es nur fertig beim Händler (Kiste 700, „buyOnly“). Laut einem Spieler, der `Assembly-CSharp.dll` las, wird ein Rezept nur in `LunchHearth.ServerFinish` (nach dem Brauen) und `Pantry.OnStartServer` freigeschaltet, nicht beim Kauf oder Trinken → im Rezeptbuch bleibt ein „???“ für immer (Forum 572682981909542301, 10.12.).
- Tee servieren ist eine Award-Kategorie („Best Çaycı“). *Absicht: Koop-Rolle für Spieler, die nicht bauen wollen; jeder Buff hat einen Witz als Preis.*

## 12. Ausrüstung und Kleiderschrank

- Schuhe (Gehen/Springen/Last), Handschuhe (Steine pro Klick, Hitze), Hüte, eigene Schlusssteine (DLC kosmetisch). Anprobieren am Kleiderschrank gratis. „NEW GEAR“-Karte erklärt, wo man es anzieht.
- **Vollständige Liste** (`daten/haendler.json`, Wirkungen in Transkripten bestätigt): Schuhe Reed Runners (Gehen +5 %), Papyrus High-Tops (Springen +10 %), Camel-Cushion Trainers (Last −30 %), selten Golden Sole Kicks (alle drei schwächer kombiniert). Handschuhe Linen Wraps (2 pro Klick: Zielzelle + nächste freie), Oven Mitts (2 pro Klick, Hitze −40 %), Leather Mitts (3 pro Klick), selten Gilded Gauntlets (4 pro Klick). Ausrüstung gibt es **nur beim Händler**, nicht im Basar. Das macht jeden Händlerbesuch zum kleinen Glücksmoment.
- **Hüte sind reine Kosmetik** (Supporter Pack vom 02.12.2026, 1,70 €): 6 Hüte (Double Crown, Pith Helmet, Tinfoil Hat, Anubis Ears, Sun Disk of Ra, Tarboosh), Hüte je Shabti über die Hut-Taste im Profil, goldener Name, 7 Schlusssteine (Reiter CAPSTONE, gilt für die ganze Welt). Jeder darf am Schrank gratis anprobieren, nur Tragen braucht den Kauf. *Absicht: Unterstützer werden sichtbar, ohne Vorteil; der Witz steckt im Beschreibungstext.*

## 13. Upgrades (Basar + je Gebäude)

- **Ziegelbasar:** Team-Verbesserungen (Schweißband/Gym Gear Training ×50, Sonnentrocknungs-Wissen +100 %, Shabti-Zauber +75 %, Geschmierte Rollen Bänder +75 %, Weite Reichweite +12 m) und persönliche (Handfächer, Toneimer, Lange Arme bis 30 m, Zusätzliche Hände bis 5 Steine pro Klick). Gesperrte Karten zeigen „Freigeschaltet bei 100 Ziegeln · 88/100“.
- **Je Gebäude** 1–5 Stufen auf 2–5 Achsen (Kapazität, Tempo, Reichweite, Besatzung, Qualität), Taste U am Gebäude, Tooltip zeigt „(1 bezahlbar)“. 102 Upgrades insgesamt (`daten/` und Artefakt).
- *Absicht:* Upgrades hängen **am Objekt**, nicht in einem großen Baum. Man steht vor der Maschine, sieht ihr Problem und kauft genau die Lösung.

## 14. Wertung (Prestige) und Ende

- **Rohpunkte:** normal 10, poliert 25, glasiert 60, Gold 300, Gravur 3 × Qualität, Außenring 15/45/160 (+500 je fertigem Ring), gravierter Außenring 120 (Fries 180), Frieze Master 250 je Block der längsten Fries-Reihe, goldener Schlussstein 7.500, Awards zusammen 15.001.
- **Faktoren (multiplizieren sich, max. ×4,36):** Golden Skin ×2 (jeder Außenblock Gold), Zeit bis ×1,5 (abhängig von Spielern beim Krönen; solo Classic ×1,5 unter 8 h), Golden Tip ×1,15 (oberste 5 Lagen Gold), Hand-Made ×1,15 (≥ 90 % von Hand oder Karren), Mirror Finish ×1,1 (kein normaler Block außen). Ersatzboni: Katapult ab 25 % ×1,10, Shabti ab 70 % ×1,05, Tauben ab 15 % ×1,05.
- **Ränge:** D Mud Hut, C Respectable Tomb (300k), B Pharaoh-Approved (450k), A Wonder of the World (700k), S Literally Visible From Space (1,5 Mio.; Grand ×4,52).
- **Vor dem Schlussstein:** bei „Schicht 26/26 · 0/1 · Ziegel 100 wert · 62,5 m“ erscheint rechts oben die Karte **„ZUM GIPFEL · 4/4“** mit allen Spielernamen (grüner Punkt = oben angekommen) – die Mannschaft versammelt sich für das gemeinsame Foto/Finale. Daneben ein TIPP-Kasten für den häufigsten Endspiel-Hänger: „Schicht hängt? Auf den letzten Ziegeln steht etwas. Gebäude: [E] halten zum Tragen; Hammer [B] raus: [E] Rampe/Plattform/Aufzug tragen, [Q] halten Band abbauen“ (Steam-Screenshot 3851489754).
- **Ablauf am Ende:** Schlussstein → Goldregen, Kamera fährt zurück, „65 m · 23,426 blocks · all placed by you“ → Wertungsliste zählt Zeile für Zeile hoch („[Space] schneller“) → Rang → persönlicher Abspann (Mannschaft, Awards, Shabti-Rollen) → Mutterschiff landet, Traktorstrahl, Auftrag „Lager abbrechen“ (Karte rechts: „19 Sachen übrig · Das Mutterschiff mag keine Unordnung“, Fortschrittsbalken, [B] abreißen · [Q halten] beamen, gedrückt halten zum Fegen; Welt grün eingefärbt; Steam-Screenshot 3839632149) → Weltkarte „Wo steht sie?“ (Ort vorschlagen, Host entscheidet) → Rangliste (Platz weltweit, schnellste Zeit) → Grand freigeschaltet.
- **Awards:** Chief Architect (meiste von Hand), Midas (meiste Gold), The Scribe (beste Gravur), Mudslinger, Middle Manager (meiste Shabti), Trebuchet Enthusiast, Best Çaycı (Tee), Bazaar Tycoon, Trolley Captain, Professional Napper (wenigste gesetzt, 1 Punkt).
- *Absicht:* **Zielkonflikt** zwischen Tempo (Automatisierung) und Wertung (Hand-Made, Gold, Zeitlimit). Das macht den Wiederholungslauf interessant und erzeugt die Speedrun-Szene.

## 15. Koop-Regeln

- 1–8 Spieler (Grand 16). Öffentliche Lobbys: Fremde sind „Gäste“ (nur Ziegel machen und setzen), Host befördert über TAB. Gebäude-Limit meist 16. Rückerstattung 100 % in der ersten Minute, danach 50 %.
- Textchat (Enter), Spielerliste mit Avatar links, Event-Feed mit Namen, Topverdiener-Sphinx ehrt den Besten in seiner Farbe.
- *Absicht:* Arbeitsteilung entsteht von selbst (einer trainiert, einer setzt, einer kocht Tee). Griefing-Schutz kam nach 3 Tagen per Patch.

## 16. Erfolge (18) mit Abschlussquoten

Stand Steam-API 08.12.2026: Brick One 99,4 % · Touched by Ra 91,6 % · Foundations 87,0 % · Brick by Brick 83,1 % · Reed Highway 78,0 % · Hired Help 75,2 % · Blessed 74,1 % · Ten Courses Up 64,5 % · Above the Palms 61,9 % · Capstone 61,4 % · versteckt Now You Know (Mutterschiff) 60,2 % · Spin Doctor 56,0 % · Gold Fever 55,2 % · Worth Its Weight 53,9 % · Down the Nile 52,0 % · Scribe 47,8 % · versteckt Too Much Sun (Ohnmacht) 44,4 % · Steady Chisel 18,4 %.
→ 61 % aller Käufer beenden das Spiel, für ein Incremental extrem hoch. 98 % der Krönenden sehen auch das Ende mit dem Mutterschiff. Fast jeder Zweite fällt einmal in Ohnmacht: Die Hitze ist spürbar, aber nicht tödlich.
