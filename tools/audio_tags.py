"""Tonspur in 10-s-Fenstern mit AudioSet-Modell (AST) etikettieren.
python audio_tags.py <audio.webm> <ziel.npz> [hop_s=10]
Speichert: t (Fensterstart s), p (527 Wahrscheinlichkeiten, float16), e (768-d Einbettung, float16), labels."""
import subprocess, sys, time
import numpy as np
import torch
import imageio_ffmpeg
from transformers import ASTFeatureExtractor, ASTForAudioClassification

src, dst = sys.argv[1], sys.argv[2]
hop = float(sys.argv[3]) if len(sys.argv) > 3 else 10.0
SR, WIN, BATCH = 16000, 10.0, 8
name = "MIT/ast-finetuned-audioset-10-10-0.4593"
fe = ASTFeatureExtractor.from_pretrained(name)
model = ASTForAudioClassification.from_pretrained(name).eval()
# Nutzer spielt oft nebenbei: nur 4 Threads und Leerlauf-Priorität (ffmpeg erbt sie)
torch.set_num_threads(4)
if sys.platform == "win32":
    import ctypes
    ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x40)
labels = [model.config.id2label[i] for i in range(model.config.num_labels)]

ff = imageio_ffmpeg.get_ffmpeg_exe()
proc = subprocess.Popen([ff, "-v", "quiet", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                        stdout=subprocess.PIPE)
win_n, hop_n = int(WIN * SR), int(hop * SR)
buf = np.zeros(0, dtype=np.float32)
pos = 0  # Sample-Index des Pufferanfangs
T, P, E, batch, bt = [], [], [], [], []
t0 = time.time()


def run(batch, bt):
    feats = fe(batch, sampling_rate=SR, return_tensors="pt")
    with torch.no_grad():
        out = model(**feats, output_hidden_states=True)
    P.append(torch.sigmoid(out.logits).numpy().astype(np.float16))
    E.append(out.hidden_states[-1].mean(1).numpy().astype(np.float16))
    T.extend(bt)


while True:
    chunk = proc.stdout.read(hop_n * 2 * 30)
    if chunk:
        buf = np.concatenate([buf, np.frombuffer(chunk, dtype=np.int16).astype(np.float32) / 32768.0])
    while len(buf) >= win_n or (not chunk and len(buf) > SR):
        seg = buf[:win_n]
        if len(seg) < win_n:
            seg = np.pad(seg, (0, win_n - len(seg)))
        batch.append(seg); bt.append(pos / SR)
        if len(batch) == BATCH:
            run(batch, bt); batch, bt = [], []
            if len(T) % 400 == 0:
                print(f"{T[-1]/3600:.2f} h  ({time.time()-t0:.0f} s)", flush=True)
        buf = buf[hop_n:]; pos += hop_n
        if not chunk and len(buf) <= SR:
            break
    if not chunk:
        break
if batch:
    run(batch, bt)
np.savez_compressed(dst, t=np.array(T), p=np.concatenate(P), e=np.concatenate(E), labels=np.array(labels))
print("fertig", len(T), "Fenster", f"{time.time()-t0:.0f} s")
