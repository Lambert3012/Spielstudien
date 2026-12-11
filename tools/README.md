# tools/ – Hilfsskripte der Spielstudien

Alle Skripte laufen mit Python 3.13 (`C:/Users/maier/AppData/Local/Programs/Python/Python313/python.exe`, weil `python`
in Git Bash auf den Store-Platzhalter zeigen kann). Rechenintensive Skripte rufen `drossel.an()` auf: Leerlauf-Priorität,
nur Kerne 8–11 – der Nutzer spielt nebenbei. Mit `VOLLGAS=1` wird die Drossel abgeschaltet.
Fremde Downloads (Bilder, Videos) immer in einen eigenen, leeren Ordner legen.

## 1. Steam (öffentlich, ohne Login)
| Skript | Aufruf | Zweck |
|---|---|---|
| `steam_fetch.py` | `<appid> <ordner>` | Store-Daten, Review-Summe, Ankündigungen/Patchnotes, Steckbrief |
| `steam_guides.py` | `<appid> [seiten]` | Community-Guides auflisten (id, Titel, Autor) |
| `steam_guide_text.py` | `<guide_id> <ziel.md>` | einen Guide als Markdown sichern |
| `steam_screenshots.py` | `<appid> <ordner> [max_seiten] [breite]` | öffentliche Spieler-Screenshots + `index.tsv` |
| `steam_shot_voll.py` | `<ordner> <id> …` | einzelne Screenshots in voller Auflösung |

## 2. YouTube
| Skript | Aufruf | Zweck |
|---|---|---|
| `yt_search.py` | `"suchbegriff"` | Suche ohne Browser (id, Titel, Kanal, Länge, Aufrufe) |
| `fetch_transcripts.py` | `<id> …` | automatische Untertitel → `transkripte/<id>.txt` |
| `kompakt.py` | `<datei> [von] [bis]` | Transkript minutenweise verdichten |
| `themen_grep.py` | `<transkript> …` | Stichwort-Themen mit Zeit + Kontext |
| `storyboard.py` | `<id> <ordner> [stufe]` | Vorschaubögen laden, Menü-/Kartenbilder per Farbmerkmal finden |
| `yt_standbilder.py` | `<id> <ordner> <h:mm:ss> …` | je Zeitpunkt nur 2 s laden, Standbild speichern |

## 3. Video vermessen
| Skript | Aufruf | Zweck |
|---|---|---|
| `video_bild.py` | `<video> <s> <ziel> [Ausschnitt] [faktor]` | Einzelbild, optional Ausschnitt vergrößert |
| `video_bilder.py` | `<video> <ziel> x0 y0 x1 y1 <zeit> …` | gleicher Ausschnitt zu vielen Zeiten als Bogen |
| `video_bogen.py` | `<video> <prefix> [fps] [start] [dauer] [breite]` | Kontaktbogen mit Zeitstempel je Feld (Animationen vermessen) |
| `clips_bogen.py` | `<ziel> <n> <clip> …` | mehrere Clips als Zeilen eines Bogens |
| `video_ocr.py` | `<video> <ziel.tsv> [alle_s] [threads]` | Texterkennung je Bild → Menüs/Tooltips per grep finden |
| `video_fps.py` | `<video> [fenster_s]` | Spiel-FPS aus eindeutigen Bildern/s einer 60-fps-Aufnahme |

## 4. Bilder sichten
| Skript | Aufruf | Zweck |
|---|---|---|
| `kontaktbogen.py` | `<ordner> <prefix> [sp] [z] [breite] [ab]` | nummerierte Kontaktbögen |
| `ocr_ordner.py` | `<ordner> <ziel.tsv> [threads]` | RapidOCR über alle Bilder (fortsetzbar) |
| `ocr_suche.py` | `<ocr.tsv> <index.tsv> wort …` | Stichwortsuche in OCR-Texten |

## 5. Audio
| Skript | Aufruf | Zweck |
|---|---|---|
| `audio_tags.py` | `<audio> <ziel.npz> [hop_s]` | AudioSet-Modell (AST) je 10-s-Fenster: 527 Klassen + Einbettung |
| `audio_auswertung.py` | `<a.npz> …` | Musikanteil, Abschnitte, Stück-Cluster, SFX-Katalog |
| `audio_klasse.py` | `<npz> <klasse> [schwelle]` | Zeitstellen einer Klasse |
| `audio_musik.py` | `<npz> [schwelle]` | Instrument-/Stilprofil je Musikabschnitt |
| `audio_stuecke.py` | `<audio> <npz> [schwelle]` | Tempo + Tonart + Chroma-Fingerabdruck → gleiche Stücke |
| `audio_sprache.py` | `<audio> <npz> <ziel> [schwelle]` | Whisper nur auf Sprachfenstern |

## 6. Auswertung
| Skript | Aufruf | Zweck |
|---|---|---|
| `matrix_zaehlen.py` | `<07-wissensmatrix.md>` | ✔/◐/✗ je Bereich zählen (Tabellenkopf nie von Hand) |
| `drossel.py` | `import drossel; drossel.an()` | Prozess schonend (Idle + Kernmaske), mit Gegenprobe |
| `obsidian_daten.py` | `<daten_ordner> <ziel.md>` | Datentabellen (`daten/*.json`) als Obsidian-Gliederung → Vault `Spielwissen/… – Datentabellen.md` |
| `obsidian_baum.py` | `genre <ziel_ordner>` | alle Genre-Studien (Studie, Steckbrief, Transkript-Notizen, Bildprotokoll) + Querschnitt/Markt verlustfrei als Gliederung → Vault `Spielwissen/Genre Riesenaufgabe/` (Tabellen → Punkte, Kopf-lose Fortsetzungstabellen erkannt) |
| `banner_scan.py` | `<video_id> <ziel.tsv> <arbeitsordner>` | ganzes YouTube-Video (480p) Bild für Bild nach orangen Spiel-Bannern durchsuchen, Titel + 3× vergrößerte Unterzeile per OCR, Ausschnitte speichern; gedrosselt (4 Threads, Idle) – Quelle der Meilenstein-/Schichtbonus- und Trageformeln |
| `wiki_bauteile.py` | `<html_ordner> <ziel.json>` | Bauteilseiten von howtheybuilt.wiki → `daten/bauteile_stufen.json` (Spezifikation, Antrieb, alle Upgrade-Stufen mit Einzelpreisen) |
| `tooltip_scan.py` | `<video_id> <ziel.tsv> "<regex>" <arbeitsordner>` | ganzes Video (720p) je Sekunde: dunkle Tooltip-Fläche in der Bildmitte → OCR, Zeilen mit Regex-Treffer behalten (Trocknungsketten, Hitze …) |
| `ui_strings.py` | – | englische UI-Texte aus allen OCR-Tabellen sammeln (≥ 2 Quellen), mit Vault abgleichen → `pyramids/auswertung/ui_strings_kandidaten.tsv` |
| `abspann_zeilen.py` | – | Shabti-Witzzeilen des Abspanns aus `_steamshots/ocr.tsv` (Spracherkennung, Stufen-Muster) → `pyramids/auswertung/abspann_zeilen.tsv` |
| `hitze_verlauf.py` | `<video.mp4> <start_s> <ende_s> <ziel.tsv>` | je Sekunde „IN SHADE“-Marke (OCR oben rechts) + Orangeanteil Rand/Mitte → Schatten-/Sonnensekunden |
| `hitze_rate.py` | `<hitze.tsv> <ohnmacht_s>` | Obergrenze der Hitzerate aus Sonne/Schatten bis zur Ohnmacht |

Formelmodelle des Spiels liegen nicht hier, sondern bei der Studie: `pyramids/modell/` (`fabrik_modell.py`,
`spieler_fit.py`, `shabti_xp_fit.py`).
