"""Ear-proxy for a cut: assemble the cut audio per <short>/edl.json and print, range by range, the letters a
greedy CTC decode (torchaudio MMS_FA, the aligner's acoustic model) hears in it, next to the intended words.

Unlike a Whisper transcript, which silently repairs a clipped word and drops hesitations, this prints what is
audible: "edihec" where "ADHD" lost its last syllable, a stray "a"/"em" next to a word, a doubled "ya yang".
Read every line before rendering picture.  '_' marks a pause longer than 0.12 s inside a range.

    python hear_cut.py <short_dir>
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
import soundfile as sf
import torch
import torchaudio

short = Path(sys.argv[1]).resolve()
ROOT = short.parents[1]                       # videos/<project>
sys.path.insert(0, str(Path(__file__).resolve().parent))
import conf  # noqa: E402

CFG = conf.load(ROOT)
FPS, BIAS = CFG["fps"], CFG["seek_bias"]
audio, sr = sf.read(ROOT / "edit" / "audio.wav", dtype="float32")
ranges = json.loads((short / "edl.json").read_text())["ranges"]
f = int(0.03 * sr)
ramp = np.linspace(0, 1, f, dtype=np.float32)
parts, bounds, t = [], [], 0.0
for r in ranges:
    # EDL edges carry the one-frame seek bias (see edl.py): take it off to index the analysed audio
    s = float(Fraction(round(r["start"] * FPS), FPS)) - BIAS
    e = float(Fraction(round(r["end"] * FPS), FPS)) - BIAS
    seg = audio[int(round(s * sr)):int(round(e * sr))].copy()
    seg[:f] *= ramp
    seg[-f:] *= ramp[::-1]
    parts.append(seg)
    bounds.append((t, t + len(seg) / sr))
    t += len(seg) / sr
y = np.concatenate(parts)
sf.write(short / "cut16k.wav", y, sr)

bundle = torchaudio.pipelines.MMS_FA
model = bundle.get_model(with_star=False).eval()
labels = bundle.get_labels(star=None)
letters = []                                   # (time, letter)
CH, OV = 30.0, 2.0                             # decode in overlapping chunks, keep each chunk's middle
a = 0.0
while a < t:
    b = min(t, a + CH + OV)
    lo = max(0.0, a - OV)
    with torch.inference_mode():
        em, _ = model(torch.from_numpy(y[int(lo * sr):int(b * sr)]).unsqueeze(0))
    ids = em[0].argmax(-1).tolist()
    step = (b - lo) / len(ids)
    prev = 0
    for n, i in enumerate(ids):
        tt = lo + n * step
        if i != 0 and i != prev and a <= tt < a + CH:
            letters.append((tt, labels[i]))
        prev = i
    a += CH
for n, (r, (a, b)) in enumerate(zip(ranges, bounds)):
    out, last = "", None
    for tt, ch in letters:
        if a <= tt < b:
            if last is not None and tt - last > 0.16:
                out += "_"
            out += ch
            last = tt
    print(f"{n:2d} {r['out']:6.2f} {b - a:5.2f}s  {out:<58} # {r['text']}")
