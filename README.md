# Spielstudien

Analysen von Spielen, die einen Maßstab setzen: Mechaniken mit Zahlen, Pacing, Grafikstil, HUD/UI, Feedback, Audio und Meta-Systeme. Jede Studie endet in wiederverwendbaren Regeln für eigene Spiele.

## Studien

| Ordner | Spiel | Stand |
|---|---|---|
| [`pyramids/`](pyramids/) | How They Built the Pyramids (Pattez Games, 2026) | v0.44, 9 Videos (~20 h), 43 Frames, Steam-Guide, Patchnotes, 10 Datentabellen (80 Bauteile, 102 Upgrades …) |

| [`genre/`](genre/00-genre-riesenaufgabe.md) | Genre „Riesenaufgabe“: Moon Sweepers, No Asteroids, Potato Please, Find The Needle (+ Pyramids) | Genre-Formel, Vergleich, Steam-Rohdaten je Spiel |

## Allgemeine Baupläne
- [`BAUPLAN-3D-Incremental.md`](BAUPLAN-3D-Incremental.md) – themenneutrale Vorlage für 3D-Koop-Incrementals mit Monument-Ziel.

## Aufbau einer Studie
```
<spiel>/
  01-ueberblick-und-pacing.md   Steckbrief, Kernschleifen, Phasen, Freischaltungen, Geldkurve
  02-systeme.md                 jedes System mit Regeln, Zahlen und Designabsicht
  03-art-bible.md               Palette (gemessen), Formen, Material, Licht, Layout
  04-ui-hud.md                  Layout, Fenster, Texte, Regeln
  05-feedback-audio-humor.md    Juice-Katalog, Audio, Humor, Onboarding, Meta, Schwächen
  06-technik-steuerung-markt.md Minispiele, Steuerung, Technik, Markt/Trichter, Forum-Lehren
  daten/                        maschinenlesbare Tabellen (Bauteile, Werte)
  frames/                       Standbilder aus Videos (JPG), Protokoll in notizen/
  notizen/                      Bildprotokolle je Video
  quellen/                      Steam-Daten, Patchnotes, Community-Guides (Rohtext)
  quellen.md                    alle Videos mit IDs
  transkripte/                  (nicht im Git) automatische YouTube-Untertitel
transfer/                       was davon in eigene Projekte übernommen wird
tools/                          Hilfsskripte
```

## Methode
1. Steam-Seite und Patchnotes per öffentlicher API (`tools/steam_fetch.py <appid> <ordner>`; Review-Endpunkt leitet ohne Browser um) (`store.steampowered.com/api/appdetails`, `ISteamNews/GetNewsForApp`).
2. Community-Guides von Steam als Text (curl `--compressed`, Abschnitte geparst).
3. YouTube-Untertitel mit `tools/fetch_transcripts.py` (youtube-transcript-api) → Stichwortsuche.
4. Frames per Claude in Chrome: Theatermodus, Masthead und Player-Chrome per JS ausblenden, `video.currentTime` setzen, Videobereich zoomen und speichern, PNG → JPG.
5. Farben per k-Means (PIL + numpy) aus Bildbereichen ohne Facecam.

Transkripte und Frames sind Analysematerial für die private Studie; die Rechte an Spiel, Videos und Bildern liegen bei den jeweiligen Urhebern.
