import sys, json
from youtube_transcript_api import YouTubeTranscriptApi
api = YouTubeTranscriptApi()
out = sys.argv[1]
for vid in sys.argv[2:]:
    try:
        tl = api.list(vid)
        langs = [t.language_code for t in tl]
        tr = api.fetch(vid, languages=['de','en'] + langs)
        lines = [f"[{int(s.start)//3600}:{int(s.start)%3600//60:02d}:{int(s.start)%60:02d}] {s.text}" for s in tr]
        open(f"{out}/{vid}.txt","w",encoding="utf-8").write("\n".join(lines))
        print(vid, "ok", len(lines), langs)
    except Exception as e:
        print(vid, "FAIL", type(e).__name__, str(e)[:150])
