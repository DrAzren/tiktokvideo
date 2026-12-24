"""What does each join actually sound like? Greedy CTC decode (torchaudio MMS_FA, the aligner's own acoustic
model) of the source audio around every cut edge, printed as letters with '|' at the cut point.

A forced aligner places the words it is given; this prints what is *there*, so it catches what a transcript
cannot: a word whose last syllable fell into the cut ("eidiec|di" for "ADHD"), a hesitation that survived
next to a word ("|em jadi"), a dropped word whose first sound leaked in.

    python hear_joins.py <short_dir>      # one line per range: ...kept tail|cut away   cut away|kept head...
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import soundfile as sf
import torch
import torchaudio

short = Path(sys.argv[1]).resolve()
ROOT = short.parents[1]                       # videos/<project>
bundle = torchaudio.pipelines.MMS_FA
model = bundle.get_model(with_star=False).eval()
labels = bundle.get_labels(star=None)
audio, sr = sf.read(ROOT / "edit" / "audio.wav", dtype="float32")


def decode(a: float, b: float) -> list[tuple[float, str]]:
    """Greedy decode of source [a, b): (time, letter) per emitted letter; ' ' marks a pause > 0.14 s."""
    wav = torch.from_numpy(audio[int(a * sr):int(b * sr)]).unsqueeze(0)
    with torch.inference_mode():
        em, _ = model(wav)
    ids = em[0].argmax(-1).tolist()
    step = (b - a) / len(ids)
    out, prev, last_t = [], 0, None
    for n, i in enumerate(ids):
        if i != 0 and i != prev:
            t = a + n * step
            if last_t is not None and t - last_t > 0.14:
                out.append((t - 0.01, " "))
            out.append((t, labels[i]))
            last_t = t
        if i != 0:
            last_t = a + n * step
        prev = i
    return out


def show(a: float, cut: float, b: float) -> str:
    d = decode(a, b)
    return "".join(c for t, c in d if t < cut) + "|" + "".join(c for t, c in d if t >= cut)


ranges = json.loads((short / "edl.json").read_text())["ranges"]
for n, r in enumerate(ranges):
    s, e = r["wav_start"], r["wav_end"]
    head = show(max(0, s - 0.45), s, min(e, s + 0.9))
    tail = show(max(s, e - 0.9), e, e + 0.45)
    print(f"{n:2d} {r['out']:6.2f}  {head:>30}  ...  {tail:<30}  # {r['text']}")
