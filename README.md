# Spielstudien

Analysen von Spielen, die einen Maßstab setzen: Mechaniken mit Zahlen, Pacing, Grafikstil, HUD/UI, Feedback, Audio und Meta-Systeme. Jede Studie endet in wiederverwendbaren Regeln für eigene Spiele.

## Studien

| Ordner | Spiel | Stand |
|---|---|---|
| [`pyramids/`](pyramids/) | How They Built the Pyramids (Pattez Games, 2026) | **Tiefenstudie abgeschlossen – 99,4 % (`07-wissensmatrix.md`, 82 ✔ / 1 ◐ / 0 ✗; Prüfdurchgang 10.12.)**; v0.44, 24 Transkripte, Review-Auswertung, Steam-Forum (164 Themen), 1.289 Steam-Screenshots per OCR, 2 Tonspuren (AudioSet), Video-OCR, FPS-Messung, 43 Frames, 5 Guides, Patchnotes, 11 Datentabellen (80 Bauteile, 102 Upgrades …), 3 Formelmodelle (`modell/`). Gesamtwissen als Gliederung im Obsidian-Vault: `Spielwissen/How They Built the Pyramids` |
| [`genre/`](genre/00-genre-riesenaufgabe.md) | Genre „Riesenaufgabe“ – Vergleich, Formel, Querschnitt | Genre-Formel, Fortschrittskurven, UI-Muster, Enden |
| [`genre/moon-sweepers/`](genre/moon-sweepers/00-studie.md) | Moon Sweepers (DragDrop Games) | 3 Komplettläufe, 31 Frames, Studie |
| [`genre/no-asteroids/`](genre/no-asteroids/00-studie.md) | No Asteroids (Unruled Games) | 4 Läufe, 23 Frames, Studie |
| [`genre/potato-please/`](genre/potato-please/00-studie.md) | Potato Please (Golden Horn Studios) | 3 Läufe inkl. aller Enden, 18 Frames, Studie |
| [`genre/find-the-needle/`](genre/find-the-needle/00-studie.md) | Find The Needle (Needless Games, EA) | Demo + EA-Komplettlauf, 17 Frames, Studie |
| [`genre/markt-ueberblick.md`](genre/markt-ueberblick.md) | Marktüberblick: 21 Spiele des Genres mit Empfehlungen, Preis, Koop, Pitch | Muster + Lücken |
| [`genre/every-last-grain/`](genre/every-last-grain/00-studie.md) | Every Last Grain (Browser, Mana) | 100-%-Lauf, 15 Frames, Studie |
| [`genre/scrapscrap/`](genre/scrapscrap/00-studie.md) | SCRAPSCRAP (Maison Bap) | 100-%-Lauf, 15 Frames, Studie |
| [`genre/chopping-trees/`](genre/chopping-trees/00-studie.md) | A Game About Chopping Trees (Space Raccoon) | 100-%-Lauf, 36 Patchnotes, 10 Frames, Studie |
| [`genre/digging-a-hole/`](genre/digging-a-hole/00-studie.md) | A Game About Digging A Hole (DoubleBee) | 100-%-Lauf + Speedrun, 17 Ankündigungen, 10 Frames, Studie |
| [`genre/one-million-coins/`](genre/one-million-coins/00-studie.md) | One Million Coins (OYU Games) | 100-%-Lauf, 9 Patchnotes, 9 Frames, Studie |
| [`genre/digseum/`](genre/digseum/00-studie.md) | Digseum (Rat Monthly) | 3 Transkripte inkl. Ende, 14 Frames, Studie |
| [`genre/dwarf-eats-mountain/`](genre/dwarf-eats-mountain/00-studie.md) | Dwarf Eats Mountain (Green Wizard) | 4 Transkripte inkl. Finale, 18 Patchnotes, 13 Frames, Studie |
| [`genre/quadrillion-carrots/`](genre/quadrillion-carrots/00-studie.md) | Quadrillion Carrots (TryMyGames) | 3 Transkripte inkl. Ende, Wunschlisten-Kurve, 17 Frames (16 nur 320×180), Studie |
| [`genre/drain-it-all/`](genre/drain-it-all/00-studie.md) | Drain It All (Flygogo Games, Demo) | 2 Transkripte, Preistafel Wasserqualität, 18 Frames (4 scharf), Studie |
| [`genre/trainatic/`](genre/trainatic/00-studie.md) | Trainatic (Ryan Forrester) | 3 Transkripte inkl. Review, 23 Patchnotes, 16 Frames (3 scharf), Studie |
| [`genre/kin-and-quarry/`](genre/kin-and-quarry/00-studie.md) | Kin and Quarry (The Fox Knocks) | 4 Transkripte inkl. Review, 15 Patchnotes, 14 Frames (4 scharf), Studie mit ehrlichem Kenntnisstand |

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
  07-wissensmatrix.md           (nur pyramids) was ist belegt, was fehlt – messbares Kenntnis-%
  08-spielerstimmen.md          (nur pyramids) Steam-Reviews gewichtet: Lob, Kritik, Spielzeit, Käufertypen
  daten/                        maschinenlesbare Tabellen (Bauteile, Werte)
  modell/                       (nur pyramids) Formelmodelle: Fabrik/Wellenlast, Spieler- und Shabti-XP-Fits
  auswertung/                   (nur pyramids) kleine Ergebnisse aus Rohdaten (Musikstücke, Steam-Stand) + Anleitung zum Neuerzeugen
  frames/                       Standbilder aus Videos (JPG), Protokoll in notizen/
  notizen/                      Bildprotokolle je Video, Transkript- und Forum-Befunde
  quellen/                      Steam-Daten, Patchnotes, Community-Guides (Rohtext)
  quellen.md                    alle Videos mit IDs
  transkripte/, audio/          (nicht im Git) Untertitel, Tonspuren
transfer/                       was davon in eigene Projekte übernommen wird
tools/                          Hilfsskripte – Übersicht in tools/README.md
_steamshots/, _video/, _sb/     (nicht im Git) Rohdaten: Steam-Screenshots + OCR, Videoclips, Storyboards
```

## Methode
1. Steam-Seite und Patchnotes per öffentlicher API (`tools/steam_fetch.py <appid> <ordner>`; Review-Endpunkt leitet ohne Browser um) (`store.steampowered.com/api/appdetails`, `ISteamNews/GetNewsForApp`).
2. Community-Guides von Steam als Text (curl `--compressed`, Abschnitte geparst).
3. YouTube-Untertitel mit `tools/fetch_transcripts.py` (youtube-transcript-api) → Stichwortsuche. Bei IP-Sperre: Transkript-Panel im Browser öffnen und Segmente (`transcript-segment-view-model`) per JS minutenweise zusammenfassen und nach Stichworten filtern.
4. Storyboard-Scan (`tools/storyboard.py <video_id> <ordner>`): YouTube-Vorschaubögen laden, Menü-/Kartenbilder per Farbmerkmal finden, dann gezielt springen. Videosuche ohne Browser: `tools/yt_search.py`. Lange Transkripte minutenweise verdichtet: `tools/kompakt.py`.
5. Frames per Claude in Chrome: Theatermodus, Masthead und Player-Chrome per JS ausblenden, `video.currentTime` setzen, Videobereich zoomen und speichern, PNG → JPG.
6. Farben per k-Means (PIL + numpy) aus Bildbereichen ohne Facecam.
7. **Öffentliche Steam-Screenshots** (`tools/steam_screenshots.py`, volle Auflösung `steam_shot_voll.py`) → RapidOCR (`ocr_ordner.py`) → Stichwortsuche (`ocr_suche.py`). Beste Zahlenquelle ohne das Spiel: Tooltips, Profile, Abspann.
8. **Steam-Forum** ohne Login (`steamcommunity.com/app/<id>/discussions/0/?fp=N`, Suche `/discussions/search/?q=`) – Spielregeln, die nirgends sonst stehen; Rohtexte bleiben außerhalb des Repos.
9. **Video vermessen:** Kontaktbögen mit Zeitstempel (`video_bogen.py`), Texterkennung über ganze Videos (`video_ocr.py`), Spiel-FPS aus eindeutigen Bildern/s (`video_fps.py`), Standbilder ohne Volldownload (`yt_standbilder.py`).
10. **Tonspur:** AudioSet-Etiketten je 10 s (`audio_tags.py`), Musikstücke über Tempo/Tonart/Chroma (`audio_stuecke.py`), Sprache per Whisper nur auf Sprachfenstern – jede Etikette per Standbild gegenprüfen.
11. **Formeln fitten und gegenprüfen:** Eine Formel gilt erst, wenn sie angezeigte Endwerte exakt reproduziert (`pyramids/modell/`).
12. **Kenntnis messbar machen:** Wissensmatrix (✔ 1 / ◐ ½ / ✗ 0), Zählung per `tools/matrix_zaehlen.py`.

Alle Skripte: [`tools/README.md`](tools/README.md).

Transkripte und Frames sind Analysematerial für die private Studie; die Rechte an Spiel, Videos und Bildern liegen bei den jeweiligen Urhebern.
