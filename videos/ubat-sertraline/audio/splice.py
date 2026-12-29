"""v2: put the re-recorded "Sertralin" sentences into the original take. Cuts sit in silences; words.json is re-timed from both takes."""
import json, subprocess, re, shutil, os, numpy as np, soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for a, b in (("vo.wav", "vo_v1.wav"), ("vo16k.wav", "vo16k_v1.wav"), ("words.json", "words_v1.json")):
    if not os.path.exists(b): shutil.copy(a, b)
o, sr = sf.read("vo_v1.wav", dtype="float64", always_2d=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "vo_patch_raw.mp3", "-ac", str(o.shape[1]), "-ar", str(sr), "/tmp/claude-0/s/236214832109/scratchpad/srt/patch48.wav"], check=True)
p, _ = sf.read("/tmp/claude-0/s/236214832109/scratchpad/srt/patch48.wav", dtype="float64", always_2d=True)
# (old in, old out, new in, new out)
SW = [(7.04, 8.75, 0.0, 1.97), (10.72, 14.27, 4.03, 7.47), (20.28, 22.99, 13.56, 16.24)]
new = json.load(open("patch_words.json"))
old = json.load(open("words_v1.json"))["words"]
rms = lambda x: np.sqrt(np.mean(x[np.abs(x) > .01] ** 2))
f = int(.012 * sr); ramp = np.linspace(0, 1, f)[:, None]
def seg(x, a, b):
    y = x[int(a * sr):int(b * sr)].copy(); y[:f] *= ramp; y[-f:] *= ramp[::-1]; return y
parts, words, pos, t = [], [], 0.0, 0.0
def add_old(a, b):
    global t
    parts.append(seg(o, a, b)); words.extend({**w, "start": round(w["start"] - a + t, 3), "end": round(w["end"] - a + t, 3)} for w in old if a <= (w["start"] + w["end"]) / 2 < b); t += len(parts[-1]) / sr
for a, b, c, d in SW:
    add_old(pos, a)
    y = seg(p, c, d); g = rms(o[int(a * sr):int(b * sr)]) / rms(y); print("gain dB", round(20 * np.log10(g), 2)); parts.append(y * g)
    ow = [w for w in old if a <= (w["start"] + w["end"]) / 2 < b]; nw = [w for w in new if c <= (w[1] + w[2]) / 2 < d]
    assert len(ow) == len(nw), (ow, nw)
    words += [{"text": x["text"], "start": round(n[1] - c + t, 3), "end": round(n[2] - c + t, 3)} for x, n in zip(ow, nw)]
    print(round(t, 3), [w["text"] for w in ow]); t += len(y) / sr; pos = b
add_old(pos, len(o) / sr)
y = np.concatenate(parts); y *= .92 / abs(y).max(); print("peak", abs(y).max().round(3), "dur", round(len(y) / sr, 3), "words", len(words), len(old))
sf.write("vo.wav", y, sr, subtype=sf.info("vo_v1.wav").subtype)
json.dump({"language_code": "ms", "words": words}, open("words.json", "w"), ensure_ascii=False, indent=0)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "vo.wav", "-ac", "1", "-ar", "16000", "vo16k.wav"], check=True)
