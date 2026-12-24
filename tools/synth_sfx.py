"""Synthesize a subtle, licence-free SFX track from a cue list (no samples, no network).

Cue list: JSON [{"t": seconds, "kind": "whoosh|riser|pop|tick|hit", "gain": 1.0}, ...] — the
`sfx.json` a storyboard writes next to its composition. Output: 48 kHz stereo WAV of --duration.

Levels are deliberately low (peaks about -20 dBFS for a whoosh, -26 for a tick): the track is meant
to sit under a -14 LUFS voice and only mark graphic transitions.

Usage: python tools/synth_sfx.py sfx.json -o sfx.wav --duration 85
"""
import argparse
import json

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

SR = 48000


def env(n: int, attack: float, decay_pow: float = 2.0) -> np.ndarray:
    t = np.linspace(0, 1, n, endpoint=False)
    a = max(1e-4, attack)
    return np.where(t < a, 0.5 - 0.5 * np.cos(np.pi * t / a), (1 - (t - a) / (1 - a)) ** decay_pow)


def swept_noise(rng, dur: float, f0: float, f1: float, peak_at: float) -> np.ndarray:
    """Band-passed noise whose centre sweeps f0 -> f1 (block-wise filter, cross-faded blocks)."""
    n = int(dur * SR)
    noise = rng.standard_normal(n + SR // 10)
    out = np.zeros(n)
    block, hop = 2048, 1024
    win = np.hanning(block)
    for i in range(0, n - block, hop):
        fc = f0 * (f1 / f0) ** (i / n)
        sos = butter(2, [fc * 0.6, min(fc * 1.7, SR / 2 - 100)], btype="band", fs=SR, output="sos")
        out[i:i + block] += sosfilt(sos, noise[i:i + block]) * win
    out *= env(n, peak_at, 1.6)
    return out / (np.abs(out).max() + 1e-9)


def make(kind: str, rng) -> tuple[np.ndarray, float, float]:
    """-> (mono samples normalised to 1, peak gain, pre-roll seconds so the accent lands on the cue)."""
    if kind == "whoosh":
        return swept_noise(rng, 0.5, 500, 3600, 0.55), 0.10, 0.27
    if kind == "riser":
        return swept_noise(rng, 0.95, 300, 5200, 0.92), 0.085, 0.0
    n = {"pop": 0.09, "tick": 0.035, "hit": 0.55}[kind]
    t = np.arange(int(n * SR)) / SR
    if kind == "pop":
        f = 520 + 380 * np.exp(-t / 0.018)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.04, 2.4)
        return x, 0.06, 0.0
    if kind == "tick":
        x = np.sin(2 * np.pi * 2400 * t) * env(len(t), 0.05, 3.0)
        return x, 0.045, 0.0
    f = 58 + 60 * np.exp(-t / 0.03)                                  # hit: soft low thump + air
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.01, 3.0)
    air = sosfilt(butter(2, [1500, 6000], btype="band", fs=SR, output="sos"), rng.standard_normal(len(t))) * env(len(t), 0.005, 9.0)
    x = body + 0.18 * air / (np.abs(air).max() + 1e-9)
    return x / np.abs(x).max(), 0.13, 0.0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cues")
    ap.add_argument("-o", "--output", required=True)
    ap.add_argument("--duration", type=float, required=True)
    ap.add_argument("--seed", type=int, default=3)
    ap.add_argument("--gain-db", type=float, default=0.0, help="lift (or cut) the whole track by this many dB")
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    out = np.zeros((int(a.duration * SR), 2))
    cues = json.load(open(a.cues))
    for k, cue in enumerate(cues):
        x, gain, pre = make(cue["kind"], rng)
        i0 = max(0, int((cue["t"] - pre) * SR))
        x = x[: len(out) - i0] * gain * cue.get("gain", 1.0)
        pan = 0.5 + (0.12 if k % 2 else -0.12) * (cue["kind"] in ("pop", "tick"))
        out[i0:i0 + len(x), 0] += x * np.sqrt(1 - pan) * 1.414
        out[i0:i0 + len(x), 1] += x * np.sqrt(pan) * 1.414
    out *= 10 ** (a.gain_db / 20)
    sf.write(a.output, out, SR, subtype="PCM_24")
    print(f"{len(cues)} cues -> {a.output}  (peak {20 * np.log10(np.abs(out).max() + 1e-9):.1f} dBFS)")


if __name__ == "__main__":
    main()
