"""Sprachzeilen aus Spielton (ohne Kommentar) transkribieren.
python audio_sprache.py <audio.webm> <tags.npz> <ziel.txt> [schwelle=0.3]
Nimmt nur 10-s-Fenster, in denen AST 'Speech' (oder Lachen/Rufen/Murmeln) >= schwelle sieht,
schneidet sie aus und lässt faster-whisper (small, CPU) darüber laufen."""
import subprocess, sys
import numpy as np
import imageio_ffmpeg
from faster_whisper import WhisperModel

sys.stdout.reconfigure(encoding="utf-8")
src, tags, dst = sys.argv[1], sys.argv[2], sys.argv[3]
schw = float(sys.argv[4]) if len(sys.argv) > 4 else 0.3
d = np.load(tags)
L = list(d["labels"]); p = d["p"].astype(np.float32); t = d["t"]
idx = [L.index(k) for k in ("Speech", "Male speech, man speaking", "Female speech, woman speaking",
                             "Child speech, kid speaking", "Conversation", "Babbling", "Shout", "Yell",
                             "Laughter", "Chatter", "Whispering", "Narration, monologue") if k in L]
score = p[:, idx].max(1)
wahl = np.where(score >= schw)[0]
# benachbarte Fenster zusammenfassen
spans = []
for i in wahl:
    a, b = t[i], t[i] + 10
    if spans and a <= spans[-1][1] + 0.1: spans[-1][1] = b
    else: spans.append([a, b])
print(len(wahl), "Fenster ->", len(spans), "Abschnitte,", sum(b - a for a, b in spans) / 60, "min")
ff = imageio_ffmpeg.get_ffmpeg_exe()
import drossel  # Nutzer spielt oft nebenbei: Leerlauf, nur Kerne 8–11, wenige Threads
drossel.an(0xF00, threads=3)
model = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=int(__import__("os").environ.get("WHISPER_THREADS", "3")))
with open(dst, "w", encoding="utf-8") as out:
    for a, b in spans:
        raw = subprocess.run([ff, "-v", "quiet", "-ss", str(a), "-t", str(b - a), "-i", src, "-ac", "1", "-ar", "16000",
                              "-f", "s16le", "-"], capture_output=True).stdout
        audio = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
        segs, info = model.transcribe(audio, beam_size=3, vad_filter=__import__("os").environ.get("WHISPER_VAD", "1") == "1", language=__import__("os").environ.get("WHISPER_LANG") or None, condition_on_previous_text=False)
        for s in segs:
            if s.no_speech_prob > 0.6 or not s.text.strip():
                continue
            z = a + s.start
            line = f"[{int(z)//3600}:{int(z)%3600//60:02d}:{int(z)%60:02d}] ({info.language} {s.avg_logprob:.2f}) {s.text.strip()}"
            out.write(line + "\n"); out.flush()
            print(line)
