# Neue Fakten aus 10 weiteren Transkripten (08.12.2026)

Quellen (alle in `transkripte/`):
- opBA0sC8-kA – Indie Wishlist „10 Things It Doesn't Tell You“, EN, 6 min, Patch 0.43/0.44
- E2oV5dU2-os – Let's Get Miserable 100 % solo, EN
- HMlOe4Uk3bA – Rizzoli 100 % solo (Transkript automatisch übersetzt)
- TAY5Pn2Ujjs – Golden Pyramid in 11 h
- 03NzRQAt0g0 – Speedrun 2:03 solo
- Qg5wjI51_W4 – „HACKED … World Record“
- 76ohvliLpF4, 1JZmwPrQKkg, YQlSjIETp3E (Titan100, 8 h, DE), NRO195K4lTs (3-Spieler-Rekord 1:40)

Nicht abrufbar, weil die Untertitel abgeschaltet sind: B_KuVIJZvTo (Solo 1:22:59) und die Wyzcorn-Kurzvideos.

## Gravur (Scribe's Bench) – Multiplikator nach Qualität
| Qualität | Münzfaktor |
|---|---|
| schlampig | ×0,5 |
| 47 % | ×0,9 |
| 72 % | ×1,6 |
| 100 | ×3 |

- Die Kurve ist nicht linear: unter ~50 % kostet die Gravur sogar Wert, darüber steigt sie steil. Der Bildschirm zeigt den Faktor live, und der Balken zeigt, welche Linie noch fehlt.
- Warntext beim Goldstein: Gravur macht ihn zum Schatz, eine schlampige verschwendet ihn.
- Werkzeuge: breiter und feiner Meißel, gewechselt per Mausrad. Tipp: lange Randlinien in einem Zug.
- Shabti als Graveur: 50 s je Stein bei Geschick 1, 20 s bei Höchstwert. Qualität seit 0.44 ≈ 56 / 77 / 86 / 94 bei Geschick 1 / 10 / 15 / 20, höchstens 97. Damit ist Geschick 20 der Höchstwert für Shabti.
- Seit 0.43 behalten gravierte Steine die Gravur in Taubenschlag, Tribok und Schlittenaufzug. Die alte Grenze von 20.000 gezählten Gravuren soll entfallen sein (nur ein Guide nennt das, unbestätigt).
- Monumente übernehmen keine Gravur in den Segen. Seit 0.44 ist sie dort nur noch Optik.

## Shabti-Markt
- Materialstufen am Markt: **Ton, Fayence, Lapis, Gold** (Rizzoli sieht „Faience“ und „Lapis“ nebeneinander).
- Der Markt würfelt alle paar Minuten von selbst neu (Anzeige „in 4 Minuten“). Ein Neuwurf von Hand wird teurer: 60 → 90 → … (×1,5 je Wurf, aus zwei Werten geschlossen).
- Preise eines Solo-Laufs: Ox-Shoulders-Shabti ~1.220, **Gold-Shabti 3.205** (Werte 10/11/12/8, drei Merkmale: Work-Song Leader, Fine Hands, Scribe-Taught). Der Kauf löst den Erfolg „Worth Its Weight“ aus.
- **Zwei scharfe Bilder (Chrome, Rizzoli HMlOe4Uk3bA):**
  - 15:06, bei 815 Steinen: drei Sockel mit Namen in Großschrift darüber, darunter MATERIAL · Preis und die Merkmale (+ grün, − rot). **Clay 415** (−Sun-Dozer, −Afraid of Heights) · **Faience 620** (+Eye of Horus) · **Lapis 1.035** (+Work-Song Leader, −Afraid of Heights). Verhältnis 1 : 1,5 : 2,5, also ein Grundpreis × Materialfaktor. Farben: Ton rotbraun, Fayence türkis, Lapis kräftiges Blau, Gold glänzend. Tooltip: „[LMB] Buy Kahotep · Faience · 620“ und „[F] Profile“.
  - 38:18, bei 4.544 Steinen: **Gold 3.205** (+Work-Song Leader, +Fine Hands, +Scribe-Taught), Faience 1.200 (+Fine Hands, −Heavy-Boned). Rote Tooltip-Zeile „Not enough coins — 100 more needed.“ Schwebetext **„New faces in 3:58“** = Auto-Neuwurf alle ~4 min. Fayence ist von 620 auf 1.200 gestiegen (nach mehreren Käufen) → Grundpreis wächst je Kauf; Gold ≈ 2,7 × Fayence → **Materialfaktoren ≈ Ton 1 · Fayence 1,5 · Lapis 2,5 · Gold 4**.
  - Gute-Fehlermeldung-Beispiel im selben Bild, rot unter der Kopfzeile: „Storehouse blocks 6 bricks on layer 2 — hold E to pick it up and move it (9 bricks blocked by 3 things)“. Sie nennt Ursache, Anzahl und Lösung samt Taste.
  - Kopfzeile: „Layer 2 of 26 · 1,943 / 2,401 · bricks worth 1 · 2.5 m up“.
  - **10:14 – Fenster „SHABTI PROFILE“** (Iset, bei 479 Steinen): Porträt, Name, „CLAY SHABTI · ON OFFER“, „Waiting for a buyer at the Shabti Market — 350 coins.“
    - Block **NOW**: „On the Shabti Market's counter, looking hopeful.“ Die Tätigkeit wird als Satz mit Charakter beschrieben.
    - Block **STATS** mit einem XP-Balken je Wert: Strength 6 (0/237 XP, „trains on the Weight Bench“), Speed 6 (0/237, „trains on the Treadmill“), Stamina 5 (0/218, „grows with work“), Skill 4 (0/197, „grows with work“). **Shabti trainieren also selbst an Hantelbank und Laufband**, Ausdauer und Geschick wachsen nur durch Arbeit.
    - Block **TRAITS** mit Wirkung im Klartext, Block **BEST AT** mit Prozent: „Mud running 95 % · Running 95 % · Tending 94 %“.
    - Fuß: „On offer at the Shabti Market · [Esc] closes“, Knöpfe BUY 350 / CLOSE.
    - **XP-Kurve je Wert:** Stufe 4 → 197, 5 → 218, 6 → 237 XP. Die Potenzfunktion `XP(L) ≈ 104,7 · L^0,456` trifft alle drei Punkte auf ±0,3. Sie wächst also deutlich langsamer als linear: Hohe Stufen bleiben erreichbar, sodass ein Shabti mit der Zeit wirklich besser wird. Die Spielerfigur hat eine steilere Kurve (Stufe 13 → 457 XP).
  - 38:26 (Fehlversuch, Profil schon zu): Blick über den Bauplatz mit Wasserrad, Marktstand, Schild „CLAY PIT“ und Nil am Horizont. Der Geldzähler oben rechts zeigt 3.352, die Kopfzeile „4,594 / 23,426 bricks · 19 %“. Segen-Liste links: „Blessing of Ra – Drying +60 %“, „Swiftness of Anubis – Walk & climb +30 %“.
- Das Profil zeigt die Effizienz am Platz als Prozent („+81 %“, Tempo ×0,81) und eine „best at“-Liste.
- Merkmal-Texte im Spiel (wörtlich sinngemäß):
  - Bread-Belly: „isst doppelte Rationen“
  - Gun-Shy: „geht nicht an Tribok oder Katapult“
  - Butterfingers: „stolpert dreimal so oft, der Korb fällt“
  - Forgetful: „hält alle paar Minuten an“
  - Ox Shoulders (Rizzoli): „trägt doppelt so viel, isst halbe Ration“. Das passt nicht zur Datentabelle (+2 Steine); es ist wohl eine Verwechslung mit „Eats Like a Sparrow“, die Tabelle bleibt.

## Spielerfigur
- Stärke: Start 3 Steine, **Stärke 10 → 14 Steine** tragen. Später 60, 81 und 90 Steine (mit Basar-Upgrades, Koloss und Ausrüstung).
- Tempo: Stufe 14 → **9 m/s** Höchsttempo auf dem Laufband.
- **XP-Kurve (zwei Messpunkte):** Stufe 1→2 braucht etwa 100 XP („oder weniger“), Stufe 13→14 braucht **457 XP**. Mit Schweißband (Trainings-XP ×2) bringt ein Hantel-Druck 2,6–2,8 XP. Ob die Kurve geometrisch (~×1,135 je Stufe) oder linear (~+30 je Stufe) wächst, lassen zwei Punkte nicht entscheiden.
- Training hat keine Tagesgrenze und keine Ausdauer. Ein Spieler trainiert am Start 30 min auf Stufe 10–14, was die frühe Pyramide stark verkürzt. Das wirkt wie ein Loch in der Balance; auf dem Laufband reicht abwechselnd W/S, um die Höchstgeschwindigkeit zu halten.
- Segen **„Ausgeruht“: Hitzeaufnahme −20 % für 1:30 min**. Er erscheint links oben nach einer Pause im Schatten bzw. nach der Durchsage „Lunchbreak“ (Titan100 1:04:41, JeromeACE 0:41:56).
- Ohnmacht durch Hitze passiert auch Profis: 44,4 % aller Spieler holen den versteckten Erfolg „Too Much Sun“.

### Hitzesystem in Stufen (aus 6 Videos rekonstruiert)
1. **Schwindel:** Das Bild wackelt („Ist bei euch auch alles so wackelig?“), die Figur sagt „Es ist zu heiß“.
2. **Halluzinationen:** Ein Kamel steht in der Wüste, winkt und verschwindet, wenn man hingeht. Im Koop sieht nur der Betroffene es, was zu Gesprächen wie „Ich habe Steves Kamel gesehen“ führt. Reviews vergleichen das mit der Wahnsinnsanzeige aus *Eternal Darkness*.
3. **Hitzschlag:** Meldung „Zu viel Sonne“, die Figur fällt um und steht **fast sofort an Ort und Stelle** wieder auf. Kein Verlust an Steinen oder Geld (Rizzoli: „Das war's schon? Ich bin einfach wieder da?“).
- Gegenmittel: Schatten (Sonnensegel), Wasserkrug (E = „kühler Schluck“, beendet die Halluzinationen eine Weile), Ayran, Çay (keine Ohnmacht), Segen „Ausgeruht“.
- *Absicht:* Die Strafe ist fast null, der Witz ist groß. Hitze ist ein **Humor- und Rhythmus-System** (kleine Pausen erzwingen, Koop-Geschichten erzeugen), keine echte Gefahr. Darum holen 44 % den Ohnmacht-Erfolg, und niemand beschwert sich darüber in den Reviews.

### Peitsche des Aufsehers (aus 6 Stellen, Rumathandrial, Titan100)
- Beschreibung im Shop: „Lass sie über deine Crew knallen. **+50 % Arbeit**. Übertreib es → sie **protestieren**.“ Freischaltung bei 100 Steinen.
- Ein gepeitschter Shabti rennt sichtbar und entschuldigt sich mit Sprachzeile („Entschuldigung“, „Ich arbeite, jawohl, Aufseher“). Zu oft gepeitscht → Schild **Protest/Streik**, er arbeitet eine Weile nicht.
- Die Peitsche trifft auch **Mitspieler** („Peitsch deine Freunde, um sie zu motivieren“). Ob das einen echten Boost gibt, finden die Spieler nicht heraus; es ist vor allem ein Koop-Witz („bitte peitsch mich“).
- Pflege-Aufwand: Der Boost hält nur Sekunden, also müssen alle immer wieder gepeitscht werden. „Es ist voll anstrengend, alle auszupeitschen.“ Ein Spieler sieht mit regelmäßigem Peitschen „alle 10 Sekunden 100 Gold“. Die Peitsche ist damit eine **aktive Fähigkeit mit Überdosis-Strafe**: Sie belohnt Aufmerksamkeit, und die Strafe ist lustig statt hart.
- Dauer und Streik-Schwelle in Zahlen sind weiter unbekannt.

### Frühe Shabti lohnen sich kaum
- Ein billiger Shabti am Bauplatz bringt laut Anzeige **1 Münze pro Minute**; bei ~400 Kaufpreis heißt das 400 min Amortisation (JeromeACE 0:24:50). Die Anzeige rechnet den Ertrag also offen vor, und Spieler ziehen daraus sofort Schlüsse. Das passt zur Review-Kritik „Arbeiter werden zu teuer“.
- Ofenhandschuhe („oven mitts“) im Kleiderschrank: 5.600 Münzen. Kleiderschrank-Plätze stehen zuerst als „coming soon“ da und sind in Wahrheit Kaufware (Spieler empfindet das als irreführend).

## Ende
- Der Schlussstein muss nicht golden sein; Spieler holen dafür trotzdem einen Goldstein.
- Das Mutterschiff hat einen Countdown („4 Minuten entfernt“). Es nimmt die ganze Anlage mit, die Pyramide bleibt stehen. Danach der Sternenhimmel mit Sternbildern.
- Erfolg „Now You Know“ (Erde verlassen) 60,2 % gegenüber Capstone 61,4 %: **98 % der Spieler, die krönen, sehen auch das Ende.**
- Solo 100 % in 10,5 h: Rang S „Literally Visible From Space“.
- Kritik der Ersteller: Der Tribok macht das Spiel früh kaputt („way unbalanced“). Das deckt sich mit der Review-Kritik „Katapult zu stark“ (08-spielerstimmen.md).

## Händler und Upgrades (0.43/0.44)
- Händler-Karten als Team-Upgrades: Leinenbinden (jeder Klick setzt 2 Steine), Gewichte des Montu (Gym Gear).
- Seit 0.43 gehen dem Händler Segen und Shabti nicht mehr aus.
- Zeichentisch des Architekten („architect's table“): zeigt die Wertung schon **vor** dem Krönen Zeile für Zeile, dazu den Abstand zu Golden Skin, Mirror Finish und Golden Tip.
