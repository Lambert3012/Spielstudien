# 05 – Feedback („Juice“), Audio, Humor, Onboarding, Meta

## Feedback-Katalog (jede Handlung, ihre Rückmeldung)

| Handlung | Bild | Zahl/Text | Ton (aus Videos) |
|---|---|---|---|
| Stein setzen | Geist-Block vorher, Staubfunken | „+2“ steigt auf, „−2“/„+2“ am Geldzähler | dumpfes Klacken, bei Gold Glockenklang (so beliebt, dass es später eine Option zum Leiserstellen gab) |
| Mehrere Steine (Band/Tribok) | Salve, Steine fliegen | Feed „+5.114 – 6 GOLDENE ZIEGEL gesetzt! (Tribok von X)“ | Rumpeln |
| Training Hantel | Nadel im Goldbereich, Sterne | „PERFECT! +12“, „COMBO ×11“, „×4 XP“ | Takt-Klick, Combo-Ton |
| Laufband | Band beschleunigt, Tacho | „7,9 m/s“, „+25 XP“ | Trampeln |
| Goldstein erscheint | Lichtsäule weit sichtbar | Ereigniszeile | Horn („Ich hör ein Horn und seh überall Gold“) |
| Monument fertig | bildschirmbreites Gold-Banner | „COLOSSUS OF RAMESSES COMPLETE · Tragen +33, für immer“ | Fanfare |
| Schicht fertig | Banner | „TALLER THAN THE PALMS!“ | Fanfare |
| Tiegel Weißglut | Farbe → weiß | „PERFEKTER GUSS −25 % Gold“ schwebt | Zischen |
| Peitsche | Shabti zuckt | Sprachzeile | Knall + Stimme |
| Händler kommt | Boot auf dem Nil | „Das Boot eines Händlers segelt den Nil herauf!“ | Ruf |
| Pyramide fertig | Goldregen, Kamerafahrt, UFO | Wertung zählt hoch, Rang | Musik-Höhepunkt |

**Regel:** jede Handlung hat drei Kanäle (Bild am Ort, Zahl am Ort + am Zähler, Ton). Große Ereignisse bekommen zusätzlich ein Banner und eine Zeile im Feed mit Namen.

## Audio-Hinweise
- Ruhige Ambient-Wüste (Wind, Vögel, Wasser am Nil); die Fabrik füllt die Klangwelt mit der Zeit (Wasserräder knarren, Bänder rattern, Öfen fauchen).
- Gold hat einen eigenen, hellen Belohnungsklang – in Masse wird er zu viel (Patch 0.42.1: leiser, 0.44: Stummschalter). Lehre: **Belohnungsklang variieren und bei hoher Frequenz dämpfen.**
- Shabti mit Sprachzeilen; Spieler können eigene Zeilen setzen/aufnehmen → riesige Streamer-Momente. (Trymacs hielt „Leck meine Eier, Trymacs“ zuerst für eine offizielle Zeile der Entwickler. Die Grenze zwischen Spiel- und Spielerinhalt ist absichtlich unsichtbar, und genau das macht den Witz.)
- **Tonleiter auf der Pyramide:** Wer über Bänder/Rampen die Flanke hoch- oder herunterfährt, hört eine steigende bzw. fallende Tonfolge („lovely little descending scale“, „Ich liebe das Geräusch, wenn man die Pyramide hochfährt“). Höhe wird hörbar, so wie die Banner sie in Alltagsvergleichen lesbar machen.
- Mitspieler sind über die Karte hörbar (Hanteln klirren: „Was ist das für ein Geräusch? Dann sehe ich Luke Gewichte stemmen“). Das stiftet Koop-Bewusstsein ohne UI.
- Schwäche: Manche Meldetöne sind mehrdeutig („klingt wie eine Türklingel – habe ich Besuch?“). Die Reviews nennen Ton und Musik bei Dauerbetrieb nervig (Gewicht 0,08) und raten, den Ton leiser zu stellen.

### SFX-Katalog aus der Tonspur (09.12.)
Methode: Tonspur eines Longplays **ohne Kommentar** (Stenwick _LsNi_iQdlE, 4,5 h) in 1.624 Fenstern à 10 s mit dem AudioSet-Modell AST etikettiert (`tools/audio_tags.py`, Auswertung `audio_auswertung.py`, Einzelklasse `audio_klasse.py`). Rätselhafte Etiketten wurden per 10-s-Bildausschnitt einem Spielobjekt zugeordnet (`tools/clips_bogen.py`). Häufigkeit = Fenster mit der Klasse unter den Top 4.

| Etikett (Anzahl) | Was es im Spiel ist | Beleg |
|---|---|---|
| Thunk (291), Whack/Thwack (64) | Ziegel setzen / ablegen, Stapel aufnehmen – das häufigste Geräusch überhaupt | Ziegel-Bögen 0:02–0:03 |
| Walk, footsteps (229) | Schritte im Sand (eigene Klangfarbe auf Holz/Stein) | durchgehend |
| Ding (90), Clang (61), Chink (24) | Münz-/Belohnungsklang beim Setzen, Gold-Klang | gleiche Fenster wie Thunk |
| Oink (48), Frog (27), Clip-clop (14), Horse (9), Grunt (9), Croak (8) | **Rattern und Quietschen der Holzräder am Königswagen** – das Modell hält es für Tiere | Bildcheck 0:45:10, 0:45:30, 1:17:50, 2:00:00: jedes Mal Karren-Schieben |
| Ding-dong (14) | **zwei Glöckchen vorn am Königswagen** | Bildcheck 0:46:00 (die drei Treffer genau 45 min auseinander sind Zufall) |
| Printer (34), Shuffle (34), Engine (51), Shatter (14), Sawing/Wood/Rub (~60) | **Schleifen am Polierstein** (Maustaste halten) – kratzendes Dauergeräusch | Bildcheck 0:23:40, 0:25:40, 0:35:20 |
| Gunshot (21), Machine gun (12) | harte Einzelschläge: Lehm stechen, Form klatschen, Hammer | Bildcheck 0:07:30 (Tonstecher am Nil) |
| Boat/Rowboat (49) | Händlerboot auf dem Nil (Ankunft/Abfahrt) | 0:39:00, 0:51:10 |
| Pigeon/Bird/Coo (62), Wind (24), Liquid/Gurgling (15) | Ambient: Tauben an der Oase, Wind, Nilwasser | 0:05–0:13 |
| Speech (130) | Shabti-Sprachzeilen und Händlerin (der Uploader spricht nicht) | ab 0:30 |
| Stomach rumble (23) | tiefes Brummen/Knurren beim Lehm (Schlammgrube) | 0:00:10, 0:11:00 |

**Lehre:** Die Klangwelt besteht zu fast der Hälfte aus **Bau-Rückmeldung** (Thunk + Ding je Ziegel). Jedes Werkzeug hat ein Dauergeräusch mit eigener Textur (Karren = Holzrattern + Glöckchen, Polierstein = Kratzen), sodass man **hört, was man gerade tut**. Die „Türklingel“, die ein Streamer für Besuch hielt, sind sehr wahrscheinlich die Karren-Glöckchen.

## Humor-Systeme (machen das Spiel teilbar)
- Physik-Slapstick: Palmenschleuder, Freunde durch die Pyramide schleudern, Steine fallen auf Köpfe („Passt nur auf, dass ihr nicht darunter steht“).
- Zitate aus Popkultur: EMERGENCY MEETING (Among Us), Conga-Trommel, Sänfte.
- Getränke mit Nebenwirkungen (stinken, beschwipst, Schluckauf).
- Awards für Fauleit („Professional Napper“, 1 Punkt).
- Merkmale mit Witz (Butterfingers, Afraid of Heights, Hates Getting Wet).
- Der Titel ist eine Frage, die Antwort ist die Pointe am Ende (Aliens / „Now You Know“). **Vorausdeutung:** Schon in Schicht 1 fliegt etwas über den Himmel („Ist das ein UFO oder was ist das?“, dZIiRhCwfOQ 2:03:08, kurz vor einem Hitzeanfall, also evtl. Teil der Fata Morgana). Die Pointe wird gepflanzt, ohne sie zu erklären.
- Fata Morgana als Witzträger: Die Hitze-Halluzination zeigt wechselnde Motive (Kamel, Goldhaufen, „Konkurrenz-Pyramide“ nebenan). Spieler laufen hin, und das Bild verschwindet. Der Witz kommt aus dem System selbst, nicht aus Text.

## Onboarding
1. Aufgabenliste „YOUR FIRST BRICK“ links unten mit **6 Schritten** (Frame chiizuu 5ANbyKNE4mE, 0:52): *Take out your clay bowl [2]* → *Pour it into a mold* → *Blow on it to dry faster* → *Collect the brick* → *Place it on the pyramid* → *Train once at the gym*. Der aktive Schritt ist weiß, die Taste steht gelb in Klammern, und der Text wechselt mit dem Fortschritt (aus „Take out your clay bowl [2]“ wird „Scoop clay from a clay pile“; beim Pusten „[hold RMB] 69 %“ mit Live-Prozent). Erledigte Schritte werden grün und durchgestrichen. Tooltip am Fadenkreuz: „Blowing… point at a drying mold“.
2. Gelbe Chevron-Pfeile am Boden + leuchtende Ringe über dem Zielobjekt.
3. Ein Werkzeug nach dem anderen (Schale → Form → nehmen → setzen → trainieren).
4. Danach Freischalt-Karten („NEW BLUEPRINT – HAMMER [B]“, „NEW GEAR – Kleiderschrank bauen …“) erklären genau den nächsten Schritt.
5. Kein Text-Tutorial, keine Pause. Erste Münze nach < 60 s.

## Meta und Soziales
- Persönlicher Abspann (Mannschaft, Pyramidenname, Prestige, Rang, Bauzeit, Awards, Shabti-Witzzeilen).
- Weltkarte: alle fertigen Pyramiden aller Spieler auf einer Inselwelt; Ort vorschlagen, Host entscheidet; Platz weltweit, schnellste Zeit.
- Getrennte Ranglisten (Classic/Grand), geschummelte Pyramiden ausgeblendet.
- Erfolge (18) inkl. zwei versteckter Witz-Erfolge.
- Kosmetik-DLC (Hüte, Schlusssteine, goldener Name) – rein kosmetisch, gratis anprobierbar.

## Was Spieler in den Videos störte (aus Fehlern lernen)
| Problem | Lehre |
|---|---|
| Polierte Steine einzeln aufheben | Sammelbehälter früh anbieten |
| Shabti-Preise steigen steil | Preiskurve am Anfang flacher |
| Bänder verstopfen bei Mischware | Sortierer/Stapler früher, Mischware sichtbar machen |
| Sonne zwingt in den Schatten | Hitze als Reibung gut, aber nicht im Endspurt |
| Formen nur leer nachfüllbar | kleine Bedienregeln klar erklären |
| frühe Vermutung „Training bei Stufe 100 gedeckelt“ – widerlegt (Tempo Stufe 999 belegt), aber Spieler rechneten mit einem Deckel | Grenzen oder Endlosigkeit klar anzeigen |
| Verkauf nach 60 s nur 50 % | Rückgabefrist (eingeführt) gut sichtbar |
| Fremde zerstören Bauten | Gast-Rolle (nachgeliefert) – Rechte von Tag 1 planen |
