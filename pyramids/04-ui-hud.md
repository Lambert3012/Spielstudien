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
