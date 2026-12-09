"""Standbilder an Zeitpunkten eines YouTube-Videos holen, ohne das ganze Video zu laden.
python yt_standbilder.py <video_id> <zielordner> <h:mm:ss> ...
Lädt je Zeitpunkt 2 s (480p) und speichert das Bild in der Mitte als <zielordner>/<h_mm_ss>.png."""
import os, subprocess, sys
import imageio_ffmpeg
ff = imageio_ffmpeg.get_ffmpeg_exe()
vid, ziel = sys.argv[1], sys.argv[2]
os.makedirs(ziel, exist_ok=True)
def sek(s):
    h, m, x = (int(v) for v in s.split(":")); return h * 3600 + m * 60 + x
def hms(t):
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}"
for z in sys.argv[3:]:
    t = sek(z); name = z.replace(":", "_")
    clip = os.path.join(ziel, name + ".mp4")
    subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--ffmpeg-location", ff, "-f", "bv*[height<=480][ext=mp4]",
                    "--download-sections", f"*{hms(t)}-{hms(t + 2)}", "-o", clip, f"https://www.youtube.com/watch?v={vid}"],
                   capture_output=True)
    if os.path.exists(clip):
        subprocess.run([ff, "-v", "quiet", "-y", "-ss", "1", "-i", clip, "-frames:v", "1", os.path.join(ziel, name + ".png")])
        os.remove(clip)
    print(z, "ok" if os.path.exists(os.path.join(ziel, name + ".png")) else "FEHLT", flush=True)
