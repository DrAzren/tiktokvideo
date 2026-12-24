"""Check a cut by ear-proxy: assemble the cut audio from edit/audio.wav per <short>/edl.json (30 ms fades)
and transcribe it with large-v3, no prompt (a vocabulary prompt would hide fillers). Read the printout
against the intended text before rendering picture: padding words and "emm" residue show up here.

    python verify_cut.py <short_dir>      # writes <short_dir>/cut16k.wav and cut16k.words.json
"""
import json
import sys
import wave
from fractions import Fraction
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel

short = Path(sys.argv[1]).resolve()
ROOT = short.parents[1]                       # videos/<project>
sys.path.insert(0, str(Path(__file__).resolve().parent))
import conf  # noqa: E402

CFG = conf.load(ROOT)
FPS, BIAS = CFG["fps"], CFG["seek_bias"]
w = wave.open(str(ROOT / "edit" / "audio.wav"))
sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
out, f = [], int(0.03 * sr)
ramp = np.linspace(0, 1, f)
for r in json.loads((short / "edl.json").read_text())["ranges"]:
    # EDL edges carry the one-frame seek bias (see edl.py): take it off to index the analysed audio
    s = float(Fraction(round(r["start"] * FPS), FPS)) - BIAS
    t = float(Fraction(round(r["end"] * FPS), FPS)) - BIAS
    seg = x[int(round(s * sr)):int(round(t * sr))].copy()
    seg[:f] *= ramp
    seg[-f:] *= ramp[::-1]
    out.append(seg)
y = np.concatenate(out)
ww = wave.open(str(short / "cut16k.wav"), "wb")
ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(sr)
ww.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
ww.close()
model = WhisperModel("large-v3", device="cpu", compute_type="int8")
segs, _ = model.transcribe(y, language="ms", word_timestamps=True, condition_on_previous_text=False, vad_filter=False)
words = []
for sg in segs:
    print(f"{sg.start:6.2f}-{sg.end:6.2f} {sg.text}", flush=True)
    words += [dict(t=q.word, s=q.start, e=q.end, p=q.probability) for q in sg.words]
(short / "cut16k.words.json").write_text(json.dumps(words, ensure_ascii=False))
