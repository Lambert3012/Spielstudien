# auswertung/ – kleine Ergebnisdateien aus den Rohdaten

Die Rohdaten (Tonspuren, Videos, Steam-Screenshots) liegen nur lokal und sind per `.gitignore` ausgeschlossen
(Größe + fremde Inhalte). Was daraus **selbst errechnet** wurde und klein ist, liegt hier, damit die Befunde in
`05`, `07` und im Obsidian-Wissensbaum nachprüfbar bleiben.

| Datei | Entstehung | Inhalt | genutzt in |
|---|---|---|---|
| `stenwick_stuecke.txt` | `tools/audio_stuecke.py` über Stenwick `_LsNi_iQdlE` (4:30 h, ohne Kommentar) | 46 Musikabschnitte: Zeit, Dauer, Tempo (BPM), Tonart, Gruppierung | 07 K „Musik“ |
| `chiizuu_stuecke.txt` | dasselbe über chiizuu `5ANbyKNE4mE` (6:51 h) | 97 Musikabschnitte – Gegenprobe | 07 K „Musik“ |
| `stenwick_sprache_whisper.txt` | `tools/audio_sprache.py` (faster-whisper small) auf allen „Speech“-Fenstern | **Phantomsätze** („Thank you for watching“) – Beleg, dass das Spiel praktisch keine eingebaute Sprache hat | 07 K „Sprachzeilen“ |
| `steam_stand_2026-12-10.md` | Steam-API (öffentlich, ohne Schlüssel) | Spielerzahl, Erfolgsquoten, Reviewzahl, Preis am 10.12. | 06 §5, Wissensbaum |

## Lokale Rohdaten (nicht im Git) und wie man sie neu erzeugt

| Ordner | Inhalt | neu erzeugen |
|---|---|---|
| `pyramids/transkripte/` | YouTube-Untertitel je Video-ID | `tools/fetch_transcripts.py <id>` |
| `pyramids/audio/` | Tonspuren (.webm), AudioSet-Etiketten (.npz) | `yt-dlp -x` + `tools/audio_tags.py` |
| `_steamshots/` | 1.289 öffentliche Steam-Screenshots + `index.tsv` + `ocr.tsv` | `tools/steam_screenshots.py 5458210 _steamshots` → `tools/ocr_ordner.py` |
| `_steamshots_kb/` | Kontaktbögen 5×4 zum Sichten | `tools/kontaktbogen.py _steamshots _steamshots_kb/kb 5 4` |
| `_video/` | kurze Clips, Bögen, FPS-Proben | `tools/video_bogen.py`, `video_fps.py`, `yt_standbilder.py` |
| `_sb/` | YouTube-Storyboards (Vorschaubögen) | `tools/storyboard.py <id> _sb/<id>` |

Suche in den Screenshot-Texten: `python tools/ocr_suche.py _steamshots/ocr.tsv _steamshots/index.tsv wort …`
