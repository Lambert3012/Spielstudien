import sys, json
from youtube_transcript_api import YouTubeTranscriptApi
api = YouTubeTranscriptApi()
out = sys.argv[1]
ids = sys.argv[2:]
pref = ['de', 'en']
if ids and ids[0] == "--en":  # Original englisch bevorzugen (viele Videos haben Übersetzungs-Spuren)
    ids, pref = ids[1:], ['en', 'de']
for vid in ids:
    try:
        tl = api.list(vid)
        langs = [t.language_code for t in tl]
        tr = api.fetch(vid, languages=pref + langs)
        lines = [f"[{int(s.start)//3600}:{int(s.start)%3600//60:02d}:{int(s.start)%60:02d}] {s.text}" for s in tr]
        open(f"{out}/{vid}.txt","w",encoding="utf-8").write("\n".join(lines))
        print(vid, "ok", len(lines), langs)
    except Exception as e:
        print(vid, "FAIL", type(e).__name__, str(e)[:150])
