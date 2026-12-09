# 03 – Art Bible (Grafikstil zum Nachbauen)

## Stil in einem Satz
Weiche, leicht klobige Stylized-Formen mit sauberen, handgemalt wirkenden Texturen, warme Sandwelt mit kühlem Türkis als Gegenpol, und Gold als einzige wirklich leuchtende Farbe – Gold ist die Belohnung, also darf nur Gold glänzen.

## Palette (gemessen per k-Means aus den Frames, `frames/`)

| Rolle | Hex | Wo |
|---|---|---|
| Sand hell | `#d7c082` / `#decb8e` | Boden, Pyramidenflächen in Sonne |
| Sand mittel | `#ba986c` / `#c3a860` | Lehmziegel, Dünen |
| Lehm dunkel | `#906848` / `#764f37` | Schlamm, Formen, Holz |
| Schattenbraun | `#462e1b` / `#3b2e2a` | Fugen, Schatten, Panel-Rahmen |
| Himmel/Dunst | `#c4c3c2` / `#b6b7ae` | Horizont, Ferne (entsättigt, nie knallblau im Bildmittel) |
| Gold satt | `#c29f21` / `#bd9d20` | Goldsteine, Lichtsäule |
| Gold hell | `#e7d140` | Glanzlichter, „+Münzen“-Zahlen |
| Türkis (geschätzt) | `#3fb6b0` | Nil, Glasurblöcke, Shabti-Akzente |
| Ägyptisch Blau (geschätzt) | `#2c5d9a` | Töpfe, Shabti-Bemalung, Bandschienen |
| UI-Papyrus | `#d7ba92` / `#dfc5a3` | HUD-Platten |
| UI-Rand/Text | `#49311a` / `#543517` | Rahmen, Schrift |
| Fenster-Hintergrund | `#352b1d` (abgedunkelt) | Menüs (Basar, Baupläne) |

Verteilung im Bild: ~70 % Sand/Lehm-Töne, ~15 % helles Dunst-Grau, ~10 % Gold (Spätspiel bis 30 %), ~5 % Türkis/Blau. **Regel:** Je weiter das Spiel, desto mehr Gold im Bild – der Bildschirm selbst ist die Fortschrittsanzeige.

## Formen
- **Großblöcke statt Ziegel-Mikroebene:** Ein Pyramidenstein ist ein ~1,25-m-Würfel mit abgerundeten Kanten, Sprenkeln und flachen Rissen. Viele davon ergeben eine ruhige, große Fläche mit sichtbaren dunklen Fugen.
- **Abgerundet, leicht übertrieben:** Palmen mit gebogenen Stämmen, Lehmhaufen als weiche Buckel, Kuppelöfen, dicke Holzbalken. Keine scharfen Kanten außer an Steinen.
- **Figuren:** Spieler als einfache Stylized-Figur (Streamer: „sehen aus wie bei Roblox“), Fäustlings-Hände ohne Finger in Ego-Sicht. Shabti = bemalte Tonfiguren mit großen Cartoon-Augen, Material zeigt Stufe (Ton, Lapis, Gold).
- **Maschinen aus Holz, Seil, Ton, Bronze:** jede Maschine hat ein bewegtes Teil (Rad, Kurbel, Pumpe, Wiege, Fächer) – die Fabrik ist nie still.

## Material und Licht
- Flache, warme Sonne von schräg oben, weiche Schatten, kräftiges Umgebungslicht aus dem Himmel → nirgends schwarze Ecken.
- Leichter atmosphärischer Dunst in der Ferne (Dünen verblassen nach hellgrau); Horizont bleibt ruhig.
- **Gold ist das einzige stark spiegelnde Material**; gravierte Goldsteine bekommen zusätzlich leuchtende Fugen/Gravuren (Emission). Glasur: türkis, glatt, leicht glänzend. Poliert: heller, feiner.
- Ofenglut orange, Tiegel weißglühend – Wärmeschwellen haben eine Farbe (Hitze 85 % = Weißglut).
- **Kein Tag-Nacht-Zyklus, feste Sonne** (gemessen 09.12.: Helligkeit aller 10-s-Vorschaubilder dreier kompletter Läufe, 7.381 Bilder über 4,5–9 h: höchstens 3 Bilder je Lauf unter 60/255, keine Periodizität in der Autokorrelation). Die Helligkeit sinkt über einen Lauf nur leicht (stenwick 152 → 130), weil Pyramide und Fabrik immer mehr Schatten ins Bild bringen. *Absicht: Ein Aufbauspiel mit 3–15 h Laufzeit bleibt immer lesbar; Sonne ist ein Spielsystem (Hitze, Schatten suchen), keine Tageszeit.*

## Welt-Layout
- Riesige leere Bauplatte (Grundriss 51 × 51 Steine) in der Mitte, Nil an einer Seite (Lehm, Wasserräder, Kai), Basar/Markt/Werkstätten am Rand.
- Ferne: Dünen, Palmengruppen, Geier/Möwen am Himmel – wenig, aber lebendig.
- Spieler bauen die Fabrik selbst um die Pyramide; die Welt wird dadurch von allein dicht.

**Karte, rekonstruiert** aus der Endkamera (Titan100 8:05:52: Fabrik schon abgeräumt, nur Pyramide und Gelände) und Spielframes (Trymacs 61:30, Rizzoli 38:26, Titan 5:59, Grand-Start):

```
        Dünen · Tafelberge (schwebend wirkende Felsplatten) · tote Bäume
   ┌────────────────────────────────────────────────────────────────┐
   │  N  Palmen    Händler-Kai (Boot legt an, 4 min)                 │
   │  I  ════ Wasserräder ════   Lehmhaufen + Schild „CLAY PIT“      │
   │  L  Liegestühle/Markisen                                        │
   │     (gerader Kanal,         ┌──────────────────────┐            │
   │  K   schräg an einer        │  Bauplatte 51 × 51    │   freie    │
   │  A   Seite der Platte)      │  (gold umrandet)      │   Wüste =  │
   │  N                          │  Pyramide 26 Schichten│   Bauland  │
   │  A  Ziegelbasar, Shabti-    │  65 m hoch            │   für die  │
   │  L   Markt, Gym („GYM“-     └──────────────────────┘   Fabrik    │
   │      Wegweiser, Hantel, Laufband) nah am Start                  │
   └────────────────────────────────────────────────────────────────┘
        Kornkreise draußen in der Wüste (Vorbote des Endes)
```
- **Es gibt keine Minimap und keine Kartenansicht** („Die Map ist nur falsch rum“ ist ein Streamer-Witz). Orientierung läuft über die Pyramide selbst (sichtbar von überall, Lichtsäule zur aktuellen Schicht) und die Wegweiser. Das funktioniert, weil die Welt im Grunde ein Platz mit einem Fluss ist.
- Alle Rohstoffe außer Lehm entstehen in Gebäuden, die der Spieler setzt. Der Nil ist die einzige feste Ressourcen-Kante: Wasser, Lehm, Wasserkraft, Händler. Darum wächst jede Fabrik als Band **vom Nil zur Pyramide**.
- Nach dem Finale räumt das Mutterschiff alles ab („Lager abbrechen · noch 300 Gegenstände“). Das letzte Bild zeigt nur die Pyramide in leerer Wüste, also genau das Motiv aus dem Spieltitel.

## Wiederverwendbare Regeln (Stil auf eigene Themen übertragen)
1. Eine dominante Materialfamilie (hier Sand/Lehm) + eine kühle Gegenfarbe (Wasser) + eine einzige „Belohnungsfarbe“ (Gold).
2. Fortschritt verändert die Farbe der Welt (Lehm → Türkis-Muster → Gold).
3. Große ruhige Flächen mit klaren Fugen, Details an Rändern und Maschinen.
4. Jedes Gerät hat Bewegung; jedes Endprodukt hat Glanz.
5. Low-Spec freundlich: wenige Shader, Stil statt Polygone.
