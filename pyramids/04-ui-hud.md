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
| TAB | Tab | Spieler, Rollen (Gast/Mitglied), befördern |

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
