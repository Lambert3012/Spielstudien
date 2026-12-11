# 04 – HUD und UI (Layout, Elemente, Texte)

## Bildschirm-Layout (Ego-Sicht, 16:9)

```
┌──────────────────────────────────────────────────────────────────────────┐
│ [Feed: "X hat Y gebaut (−3.000)"]   [ Schicht 2 von 26 · 292/2.401 ·  ]   [💰 166K]│
│ [Buffs: Segen · −30 % · 2:10  ]     [ Ziegel im Wert von 1 · 2,5 m up ]   [IM SCHATTEN]│
│ [Spielerliste mit Avataren    ]     [ (rote Warnzeile mit Lösung)     ]   [Lieferauftrag 5:25]│
│                                                                          │
│                         (Welt, Fadenkreuz-Punkt)                         │
│                  [Tooltip am Objekt: Name · Wert · Aktionen]             │
│                                                                          │
│ [Aufgaben-Liste]            [Kontext-Panel: Trage-/Mess-Anzeige]          │
│ [ ☑ Schritt 1   ]           [  1 Hand | 2 Eimer | 3 Werkzeug   ]          │
└──────────────────────────────────────────────────────────────────────────┘
```

- **Oben Mitte – Fortschritt:** immer „Schicht X von 26 · gesetzt/Schichtgröße · Ziegel im Wert von N · Höhe m up“. Darunter bei Bedarf eine rote Zeile mit konkretem Problem *und* Lösung („Royal Trolley blockiert 3 Ziegel auf Schicht 3 – E halten, um es aufzuheben“).
- **Oben rechts – Geld:** Plakette mit Münzsymbol, Kurzformat (166K, 11,4M), darunter Umweltstatus („IM SCHATTEN“) und aktive Aufträge mit Timer.
- **Oben links:** Event-Feed (Name + Tat + Betrag), Buffs mit Restzeit, Spielerliste.
- **Unten Mitte:** 3-Slot-Hotbar (Hand, Eimer, Werkzeug/Hammer) + darüber kontextabhängiges Panel (Trageanzeige „Ziegel · 7 poliert · 7/19 · +14 Münzen“, Laufband-Tacho, Hantel-Timing).
- **Unten links:** Aufgabenliste (Onboarding), später „NEW BLUEPRINT – HAMMER [B]“-Karten.
- **Mitte:** Tooltip direkt am anvisierten Objekt, nie in einer Ecke.

## Panel-Stil
- Cremefarbene Papyrus-Platten (`#d7ba92`), dunkelbrauner Rahmen (`#49311a`), abgerundete Ecken, leichter Schatten. Kleine, gut lesbare Serifenlose in Dunkelbraun; Zahlen fett.
- Große Fenster (Basar, Baupläne, Shabti-Profil, Händler): Hintergrund abgedunkelt, Kartenraster auf Papyrus, Titel in Versalien mit ägyptischer Zierleiste.
- Gold-Akzent nur für Kauf-Knöpfe und Belohnungen. Gesperrtes = grau + Fortschrittsbalken.

## Fenster und ihre Struktur

| Fenster | Öffnen | Aufbau |
|---|---|---|
| Ziegelbasar | E am Stand | 2 Gruppen (Team / Persönlich), Karten: Icon, Name, Typ+Stufe, 1 Satz, Preis-Knopf; gesperrt: „Freigeschaltet bei 100 Ziegeln · 88/100“ |
| Baupläne (Hammer) | B | links 11 Kategorien + Suche [F], rechts nummerierte Karten (Icon, Name, 1 Satz, „BAUEN 20“), unten Tasten „LMB bauen · R drehen · G abreißen“, Untertitel „paid from the team wallet“ |
| Gebäude-Tooltip | anvisieren | Mini-Dashboard: Zustand (Hitze %, Füllstand), Durchsatz (/s), Bonus durch Crew mit Namen, Schwellen-Tipp („White-hot at 95 % saves 25 % gold“), Aktionen, „[U] Upgrades (1 bezahlbar)“ |
| Upgrades je Gebäude | U/F | Titel + „LEVEL 3/5 · paid from the team wallet“ + Kontostand; je Achse eine dunkle Karte: Stufenbalken, Erklärsatz, **Vorher → Nachher grün** („×1.5 → ×2.2“), Kaufknopf gold oder grau mit „Team wallet short (312 more)“; Fuß „Each stat levels up on its own · [F] or [Esc] closes“ (Bild `borg_2320_upgrade_presse`) |
| Shabti-Profil | an Figur | Porträt, Name, „TON SCHABTI · IM ANGEBOT“, Zustandssatz („Auf der Theke …, voller Hoffnung.“), 4 Werte mit XP-Balken und Herkunft („trainiert an der Hantelbank“), Eigenschaften farbig, **„AM BESTEN IN: Pusten 83 % · Schüren 78 %“**, KAUFEN/SCHLIESSEN (Bild `trymacs1_1253_shabtiprofil`). Über den Köpfen am Markt: Name, Material + Preis, Merkmale grün/rot |
| Bau-Modus (Hammer) | B, Karte wählen | Geist am Zielort (orange = Bauteil, grün = getragenes Gebäude), Bodenpfeile für Richtung, Leiste unten: Kategorie, Icon, Name, „90 each“, eine Zeile mit allen Tasten (LMB, R, Ctrl+R, Mausrad = Ebene, Q halten = entfernen) |
| Mittagsherd („Die Mittagessen-Feuerstelle“) | E am Herd | Titel + Status („Bereit zum Brühen“); links **Team-Vorratskammer** 2×4 Karten (Zutat-Icon + Name, „frei“ bzw. grau + „Händler“ wenn gesperrt); Mitte **2 Zutat-Slots mit +**, darunter Ergebnis-Schale mit „???“ und „??? – ein neues Rezept!“, Knopf BRAUEN; rechts **Rezeptbuch**: bekannte Rezepte mit Zutaten und Wirkung, unbekannte als „???“ → Rezepte werden durch Ausprobieren entdeckt (Bild `theorien_5690_herd_fenster`) |
| Kleiderschrank | E am Schrank | Spielfigur steht in 3rd-Person vor dem Schrank (Vorschau am eigenen Körper), Fenster rechts mit Reitern SCHUHE / HÄNDE / KOPF, Pfeile ◀ ▶ blättern, Teil-Vorschau mittig (Bild `theorien_5664_kleiderschrank`, teils von Facecam verdeckt) |
| Händler | am Kai | Kopf „THE NILE TRADER · Auntie Meritamun · leaves in 6:10“, 3–5 Karten, Status „DELIVERING… 0/300 glazed · ACCEPTED by X“, Erklärsatz in einer Zeile |
| Sortierer | F | 3 Ausgänge, je eine Regel |
| Architect's Table | E | Live-Wertung Zeile für Zeile + Abstand zu jedem Faktor |
| TAB „Arbeitskollegen“ | Tab halten | Kopf „Arbeitskollegen · 6 Arbeiter · 29.083/105.995 Ziegel“; Tabelle je Spieler mit Farbstreifen + Lautsprecher-Symbol (stummschalten): **Spieler · Titel · verdient · Ziegel · Lehm (kg) · Formen · Stapel · Tempo** (z. B. „1,25M · 7.296 · 1.842 kg · 82 · 75 · 26,4 m/s“). Titel sind Live-Awards („Ziegelmaschine“, „Lehmflüsterer“, „Formenmeister“). Fuß: „[Tab] halten · Maus zeigen: Spieler stummschalten“; dazu Rollen/befördern (Steam-Screenshot 3851721797) |
| Shabti-Profil (gekauft) | F an Figur | wie oben, zusätzlich: „Ton-Shabti · **#13**“ + Kaufzeile „‹Spieler› hat 2.550 bezahlt“, Abschnitt JETZT („arbeitet am Nil-Schlammrad · 66 %“), je Wert „0/237 XP · trainiert an der Hantelbank“ bzw. „wird mit der Arbeit besser“, Merkmal mit Wirkung („Vergesslich – hält alle paar Minuten an (‚Wo war ich?‘); Maschinen −8 %“), AM BESTEN IN (Tragen 78 % · Lehm 78 % · Bauen 78 %), **Zeile STIMME mit rotem Aufnahmeknopf** (eigene Sprachzeile je Shabti), Fuß „Name anklicken zum Umbenennen · [F]/[Esc]“ (3852745431) |
| Shabti-Markt (Theke) | anschauen | drei Figuren auf Sockeln, darüber **groß** Name, „MATERIAL · Preis“ in Materialfarbe, Merkmale +grün/−rot; Tooltip „[LMB] Buy ‹Name› · Fayence · 1.415 / [F] Profil“, Restzeit bis Neuwurf am Rand (3853166205) |
| Gebäude-Upgrade mit Crew | F | unter den Achsenkarten eine Crew-Leiste „Crew 1/2 · Leerlauf +77 % · 1“ mit Shabti-Karte und Bonus „+77 %“ (3852745458) |
| Gieß-Fenster (Herd) | nach BRAUEN | Rezeptname groß („TAVŞAN KANI“), Untertitel als Auftrag („Geheimnisbrühe – bis zur Linie gießen, in der Farbe des Gläschens“), links/rechts die zwei Kannen mit [LMB]/[RMB], Mitte Glas mit gelber LINIE, rechts Farbprobe „DIESE FARBE“, darunter „Farbe x % · Füllung y %“, Knopf FERTIG / [SPACE] |
| Herd-Tooltip beim Brauen | anvisieren | „Brewing … 6 % · Perfect! (98 %) · Hitze 82 %“ + Aktionen (E brauen, E halten aufheben, Maus „Ins Feuer pusten“) |
| Teetablett | anvisieren | „4 glasses of …“, Qualitätswort, Wirkung, Zustand „Dein Bauch ist voll“, „Drink a … (4 übrig)“ |
| Hantelbank/Laufband | E | Timing-Balken mit Goldzone, „PERFECT! +12“, „COMBO ×11“, „×4 XP“, Tastenzeile |
| Namensdialog | beim Setzen des Schlusssteins | „Gib deiner Pyramide einen Namen · Alle werden ihn sehen, für immer. Wähle mit Bedacht.“, Eingabefeld + **Würfeln** (Zufallsname), Knöpfe „Noch nicht“ / **„Krönen!“** in Gold; im Hintergrund die Gipfel-Karte „2/2“ (Steam-Screenshot 3844045152) |
| Trage-Leiste | beim Tragen von Ziegeln | „Ziegel · 14 Goldziegel · graviert 14 · 14/14 · ≈ 108K Münzen“, darunter **„Oben: gravierter Goldziegel 100 %“** und alle Tasten: [LMB] setzen · [Mausrad] obersten Ziegel wechseln · [Q] einen fallen lassen · [Q] halten alle (3844045152) |
| Schlusskarte | nach dem Schlussstein | „THE PYRAMID OF ‹Name›“, PRESTIGE groß, Zeilen je Faktor („Masonry +234,000“), Untertitel mit Witz („every one honest plain stone“), [Space] schneller |
| Weltkarte | nach dem Finale | drehbarer Globus mit allen Spieler-Pyramiden, „Klick irgendein Land an, um ‹Name› zu platzieren“, Zoom, Platz weltweit |
| Hauptmenü | Start | Wüste unscharf im Hintergrund, Karten „Neue Pyramide · Leerer Bauplatz“, Weiterspielen-Slots, CAPSTONE-Knopf (DLC); Knopfspalte links unten: STEAM-SPIEL HOSTEN · SPIEL SUCHEN · EINZELSPIELER · WELTGLOBUS · EINSTELLUNGEN | BEENDEN; rechts oben ausklappbare **PATCHNOTES**-Karte (Version + Datum + Spiegelstriche), darunter „IDEEN ODER FEEDBACK? Komm auf unseren Discord“; rechts unten **Spielstand-Karussell** ◀ ▶ „1/2“: Name, Status-Plakette „Abgereist“, „22h 5m gespielt · zuletzt 7 Dec 2026“, Prestige + Rangname, Team, „Weltweit Platz 8.034 · 56.426. schnellste Zeit“, Ort („bei Ushuaia, Argentinien“), Knopf AUF DEM GLOBUS ANSEHEN. Fertige Welten sind **schreibgeschützt**: „Diese Crew hat die Erde verlassen – ihre Pyramide kann nur angesehen werden.“ Hintergrund = die gewählte Pyramide unscharf (Steam-Screenshot 3852525399, v0.44.0) |

## Hinweis-System (wer sagt dem Spieler was, wann)

Sechs Ebenen, jede an der Stelle, an der der Spieler gerade schaut:

| Ebene | Wo | Beispiel | Auslöser |
|---|---|---|---|
| 1. Aufgabenliste | links unten | „YOUR FIRST BRICK“, 6 Schritte, Live-Taste + % | Spielstart, verschwindet nach Schritt 6 |
| 2. Freischalt-Karte | Mitte oben, kurz | „NEW BLUEPRINT – HAMMER [B]“, „NEW GEAR – Build a Wardrobe with the hammer [B] to wear your new Leather Mitts …“ | Schwelle erreicht oder Gegenstand erhalten; nennt immer Taste + nächsten Schritt |
| 3. Gesperrte Karte | im Basar/Baumenü | „Freigeschaltet bei 100 Ziegeln · 88/100“ | dauerhaft, zeigt Abstand in Zahlen |
| 4. Objekt-Tooltip | am anvisierten Objekt | Zustand + Schwellen-Tipp + alle Tasten („White-hot at 95 % saves 25 % gold“) | Blick |
| 5. Fehlermeldung über dem Kopf | über Shabti/Gebäude | „?!“ bzw. „Storehouse blocks 6 bricks on layer 2 – hold E …“ | Regel verletzt; nennt die Lösung |
| 6. Ereignis-Feed | links oben | „Das Boot eines Händlers segelt den Nil herauf!“, „+3,115 · 9 GOLDENE ZIEGEL gesetzt! (Name)“, Teamausgaben | Ereignis |

Dazu kommen Banner (Steinzahl/Höhe) als Belohnung, nicht als Hinweis. Es gibt **kein** Hilfe-Menü, kein Lexikon und keine Minimap; was fehlt, merkt die Community (Rationen-Höhe, verstecktes Händler-Rezept, Bauregel „Boden darunter“).

## Texte (Tonfall)
- Kurz, konkret, mit Zahl: „Formen davor trocknen doppelt so schnell“.
- Jede Taste als Symbol im Text („[U]“, „E halten“).
- Witz in Namen und Nebensätzen, nie in Bedienhinweisen: „Pharaoh's Golden Urn“, „Professional Napper“, „Hat nie ein Nickerchen gemacht. Äußerst verdächtig.“
- Meilensteine mit Vergleich statt Zahl („TALLER THAN A GIRAFFE!“).

## Regeln für eigene Spiele
1. Fortschritt zum Hauptziel ist **immer** sichtbar, oben Mitte, in einer Zeile.
2. Info gehört ans Objekt (Tooltip/Schild in der Welt), Menüs nur für Kauf-Entscheidungen.
3. Jede Fehlermeldung nennt die Lösung.
4. Gesperrtes zeigen, mit Abstand in Zahlen.
5. Teamausgaben öffentlich im Feed (Name + Betrag).
6. Maschinen erklären sich selbst: Durchsatz, Engpass, nächstes sinnvolles Upgrade.

## Wörtliche Texte (aus dem Vault übernommen, 11.12.2026)

Quelle: Vault-Baum „How They Built the Pyramids“; gleicher Wortlaut, damit Repo und Vault vollständig übereinstimmen.

### UI-Strings
- **UI-Strings (englisch, wörtlich; Stichprobe 11.12.)** – aus allen OCR-Quellen per `tools/ui_strings.py` gesammelt (nur Texte, die in ≥ 2 unabhängigen Bildern/Videos stehen; 1.000 Kandidaten, Rohliste `pyramids/auswertung/ui_strings_kandidaten.tsv`), OCR-Fehler von Hand bereinigt. Platzhalter in ‹ ›.
    - **HUD oben**: „‹n› / 23,426 bricks · ‹p›%“ · „Layer ‹n› of 26 · ‹a› / ‹b› · bricks worth ‹w› · ground level“ (später „· ‹h› m up“) · „BLESSINGS“ · „IN SHADE“ · „Rested“.
    - **Erste-Schritte-Liste** „YOUR FIRST BRICK“: „Pour it into a mold“ · „Blow on it to dry faster“ · „Collect the brick“ · „Place it on the pyramid“ · „Train once at the gym“.
    - **Kontext-Hinweise am Werkzeug/Ziel** (jeweils mit Taste)
        - „Take out your clay bowl to scoop clay“ · „Take out your clay bowl to pour“ · „Your clay bowl is out“ · „Your clay bowl is full – pour it into a mold“ (mit Eimer: „clay bucket“).
        - „Scoop clay from a clay pile [LMB] ‹g› g / ‹max› g“ · „Scoop clay ‹a› / ‹b› kg“ · „Needs clay – scoop it at the river“ · „Needs clay“.
        - „Pour it into a mold [LMB]“ · „Pour ‹g› g → mold ‹a› g / 600 g“ · „Clay ‹a› g / 600 g“.
        - „Blow on it to dry faster [hold RMB] ‹p›%“ · „Here: no drying help“ · „Ready · 1 brick“ · „Collect brick“ · „Pick up ‹n› bricks“ · „Pick up ‹i› of ‹n› bricks“.
        - „Place it on the pyramid's current layer [LMB]“ · „Place (‹n› left)“ · „Place from the trolley (‹n› left)“ · „place on the pyramid · drop one · hold: drop all“ · „Stack full (‹a› / ‹b›) – place bricks first“.
        - „HOLD Pick up“ · „Put down“ · „Something's in the way“ · „Carrying · ‹Objekt›“.
        - „Starter clay mold: it can be taken down once …“ · „‹Name› is training here“.
    - **Gym**: „Strength ‹L› +1: carry ‹n› bricks · ‹kg› kg clay“ · „Speed ‹L› +1: top speed ‹v› m/s“ · „Carry 3 kg of clay, scoop 375 g“ · „SPEED UP!“ · „GOOD SET!“ · „Speed Lv ‹L› · ‹a› / ‹b› XP“.
    - **Bau-Modus (Hammer)**: Kopf „THE BUILDER'S HAMMER · BUILT WHERE YOU AIM · PAID FROM THE TEAM WALLET“ · „pick a blueprint“ · Fußzeile „RMB blueprints · MMB pick · hold Q demolish · hold E move“ (Taste als Tastenkappe, OCR liest meist „O“, einmal „Q“; deutsches Bild älterer Version: „G abreißen“) · beim Setzen „[LMB] place · [R] rotate · hold [Q] pack up“ · Karten „Unlocks at ‹n› bricks“ · Basar-Kopf „… paid from the team wallet. Hover a card to read about it.“ · „Talk before you spend!“.
    - **TAB**: „Hold [Tab] to see who's carrying the team (and …)“.
    - **Druckerpresse/Gravur**: „Drawn by the Printing Press · ‹n› min ago“ · „quality ‹p›%“.
    - **Ende**: „THE GREAT PYRAMID IS COMPLETE!“ · „PACK UP THE CAMP“ · „‹n› things left“ · „Crown the pyramid“ · „TO THE SUMMIT · ‹a›/‹b›“ · Karte „Crowned by“ · „Crowned on“ · „Built in“ · „‹n› bricks · ‹h› h ‹m› min of building“ · „#‹n› in the world · #‹m› fastest“ · „Grand Pyramid: #‹n› in the world · #‹m› fastest“ · „[F12] Save card“ · „Combos“ · „Carvings“ · „(They never came back for the receipt.)“.
    - Lücke: Lobby-Texte fehlen; Einstellungsfenster seit 11.12. vollständig wörtlich (Abschnitt 18), Hauptmenü-Knöpfe in Abschnitt 18.

### Einstellungsfenster
- **Fenster wörtlich (11.12., `_video/menue/einst.jpg`)**: Titel „SETTINGS“, eine Bildlaufliste, unten „RESET TO DEFAULTS“ | „BACK“ (gold). Pausemenü-Knopf „SETTINGS“ neben „CONTROLS“.
    - LANGUAGE: „Language“ (Aufklappliste).
    - CONTROLS: „Keys and buttons“ [SHOW CONTROLS] · „Mouse sensitivity“ **1.00x** · „Invert mouse Y“ (Kästchen, aus) · „Gamepad look speed“ **1.00x**.
    - CAMERA: „Field of view“ **74°** · „Head bob“ **100 %** · „Camera shake“ **100 %**.
    - VOICE CHAT: „Voice chat“ (Off …) · „Push-to-talk key“ „Hold [V] to talk“ · „Activation sensitivity“ **−40 dB** · „Your microphone“ (Pegel; aus: „Voice chat is off (Settings → VOICE CHAT)“) · „Microphone“ · „Mic volume“ 100 % · „Voice volume (others)“ bis 200 % · „Proximity voice (fades with distance)“ ✓.
    - VIDEO: „Display mode“ (Borderless window …) · „Resolution“ · „V-Sync“ ✓ · „Frame rate limit“ (144, ausgegraut bei V-Sync) · „Graphics quality“ (Medium …).
    - INTERFACE: „Show player names“ ✓ · „Hide player names (hieroglyphs)“ · „Custom Shabti voices“ ✓ · „UI scale“ · „Show building ranges“ (While building …) · „Tutorial“ [REPLAY TUTORIAL].
    - **Reglerbereiche aus der Knopfposition geschätzt** (Regler 182 px): Sichtfeld 74° bei 36 % → **60–100°** · Maus 1.00x bei 32 % → etwa 0,1–3,0x · UI-Skalierung 72 % bei 23 % → **50–150 %** · Mikro 100 % bei 49 % → 0–200 % · Aktivierung −40 dB bei 34 % → **−60…0 dB** · Head bob und Kamerawackeln stehen am Anschlag → 0–100 %.

### Abspann
- **Aufbau „STARRING (your Shabti)“** (11.12., 26 Abspann-Screenshots in 6 Sprachen, `tools/abspann_zeilen.py` → `pyramids/auswertung/abspann_zeilen.tsv`)
    - Bis zu 5 Shabti, sortiert nach Stufe (höchste zuerst): „Name – Sorte · Level N“ und darunter **eine** Witzzeile.
    - Danach „ALSO STARRING“ mit den übrigen Namen in einer Zeile, getrennt durch „·“.
    - Ohne viele Shabti: Statistikzeile „1 Shabti on the crew · 1 hired at the market“.
    - Schlusszeilen wörtlich: „Built by hand. Mostly.“ · „No pharaohs were consulted.“ · „The Shabti have been returned to their packaging.“ · Spieltitel.

### Gravur-Ablauf
- **Ablauf vermessen** (_IeH21HMqcY 39:52–40:15, 2 Bilder/s): Fenster „Carve the ‹Motiv›“ (Sun of Ra, Nile Water, Ankh …), Startzeile „Not carved yet · Scribe's hand 0 %“; Zusatzaufgabe „Also cut the two long border lines along the TOP and BOTTOM edge, edge to edge“ → danach „Still to cut: the long border line along the BOTTOM edge“. Live-Wertung wechselt beim Zeichnen: „×0.8 · sloppy work“ → „×0.9 · honest work“ → „×1.2 · good work“ → „×1.8 · fine work“ → „×2.9 · masterful“. Abschluss „CARVED! · Scribe's hand 99 % · masterful“, sofort nächstes Motiv aus dem Eingangskorb („Next brick from the in-tray – a new glyph to trace“). Erste Gravur löst Erfolg „Scribe – Carve your first engraving at a Scribe's Bench.“ aus. Ein Motiv dauert ≈ 20 s.

### Laufband-Panel
- **Vermessen 11.12.** (E2oV5dU2-os 6:16–7:26, 1080p, Panel-OCR alle 0,5 s, 4 Läufe)
    - Band startet bei **3,0 m/s**, Deckel **14,0 m/s**; Beschleunigung steigt leicht mit dem Tempo: ≈ 0,26 m/s² bei 3–4 m/s, ≈ 0,32 bei 4–6 m/s, ≈ 0,38 bei 10–12 m/s → von 3 auf 14 m/s in ≈ 35 s.
    - **XP = 1 je gelaufenem Meter** (XP/s = Bandtempo: 30 XP in 6 s bei Ø 5,05 m/s, 14 XP/s bei 14 m/s); Trainingsverstärker multiplizieren.
    - Panel: „BELT · ‹v› m/s“, Leiste mit Positionsmarke (rot am rechten Ende = Absturz), „[Space] / [Q] hop off“, „TAP W FAST! (or W/S)“, Warnung rot „SLIPPING! TAP FASTER!“, unten „Speed Lv ‹L› · ‹a› / ‹b› XP“, rechts Sitzungssumme „+‹n› XP“. Großes Uhr-Tachometer vor der Kamera.
    - Stufenaufstieg: Banner „SPEED UP!“ + „Level 14 · top speed 8.9 m/s“ – bestätigt Tempo = 6,5 + 5·L/(L+15) exakt.
    - Tempo-XP je Stufe neu belegt: L0 **40**, L6 153, L7 164, L8 175, L14 229 – alle exakt nach ceil(40 · √(1 + 2,25·L)) (siehe XP-Kurven).
