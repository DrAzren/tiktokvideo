"""CTC forced alignment (torchaudio MMS_FA) of corrected text per speech island.

Whisper word times drift, so every cut edge and caption time in this series comes from
here. Each island is (start, end, [hypotheses]); the best-scoring hypothesis wins.
'*' = unknown sound (breath, unclear syllable).

    python align.py <short_dir>          # reads <short_dir>/spec.py: ISLANDS, writes aligned.json
"""
from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
import torch
import torchaudio

# the project folder: two levels above the short given on the command line (videos/<project>/shorts/<short>)
ROOT = Path(sys.argv[1]).resolve().parents[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
AUDIO = ROOT / "edit" / "audio.wav"


def load_spec(short_dir: Path):
    spec = importlib.util.spec_from_file_location("spec", short_dir / "spec.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def norm(word: str) -> str:
    """Display word -> aligner token ('*' stays; digits must be spelled out in the spec)."""
    if word == "*":
        return word
    w = re.sub(r"[^a-z']", "", word.lower().replace("-", ""))
    return w or "*"


def main() -> None:
    short = Path(sys.argv[1]).resolve()
    only = set(sys.argv[2:])
    spec = load_spec(short)
    bundle = torchaudio.pipelines.MMS_FA
    model = bundle.get_model(with_star=True).eval()
    tokenizer, aligner = bundle.get_tokenizer(), bundle.get_aligner()
    audio, sr = sf.read(AUDIO, dtype="float32")
    assert sr == bundle.sample_rate

    dest = short / "aligned.json"
    out = json.loads(dest.read_text()) if only and dest.exists() else {}
    for iid, (a, b, hyps) in spec.ISLANDS.items():
        if only and iid not in only:
            continue
        wav = torch.from_numpy(audio[int(a * sr):int(b * sr)]).unsqueeze(0)
        with torch.inference_mode():
            emission, _ = model(wav)
        ratio = wav.shape[1] / emission.shape[1] / sr
        best = None
        for h in hyps:
            # "shown|spoken": caption text vs what the aligner hears; "shown|#" glues a spoken-only
            # token onto the previous shown word (e.g. "2022|dua ribu|# dua|# puluh|# dua|#")
            raw = [w.split("|") if "|" in w else [w, w] for w in h.split()]
            disp = [r[0] for r in raw]
            toks = [norm(r[0]) if r[1] == "#" else norm(r[1]) for r in raw]
            glue = [r[1] == "#" for r in raw]
            spans = aligner(emission[0], tokenizer(toks))
            score = float(np.mean([s.score for ws in spans for s in ws]))
            if best is None or score > best[0]:
                best = (score, h, disp, spans, glue)
        score, h, disp, spans, glue = best
        words = []
        for w, ws, g in zip(disp, spans, glue):
            if g and words:                      # spoken-only token: extend the previous shown word
                words[-1]["end"] = round(a + ws[-1].end * ratio, 3)
                continue
            words.append({"text": w, "start": round(a + ws[0].start * ratio, 3), "end": round(a + ws[-1].end * ratio, 3),
                          "score": round(float(np.mean([s.score for s in ws])), 3)})
        out[iid] = {"hyp": h, "score": round(score, 3), "words": words}
        alts = "" if len(hyps) == 1 else f"  (picked {hyps.index(h) + 1}/{len(hyps)})"
        low = [f"{w['text']}@{w['start']:.2f}={w['score']:.2f}" for w in out[iid]["words"] if w["score"] < 0.35 and w["text"] != "*"]
        print(f"{iid} score={score:.3f}{alts}" + (f"  low: {' '.join(low)}" if low else ""))
    out = dict(sorted(out.items(), key=lambda kv: kv[1]["words"][0]["start"]))
    dest.write_text(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
