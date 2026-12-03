"""Synthesize the transition/impact sound effects named in sfx_events.json (numpy only, licence-free).

Usage: sfx.py <duration_s> -o sfx.wav
"""

import argparse
import json
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 48000
W = Path(__file__).parent
rng = np.random.default_rng(7)


def svf_bandpass(x: np.ndarray, fc: np.ndarray, q: float) -> np.ndarray:
    """Time-varying state-variable band-pass (Chamberlin)."""
    low = band = 0.0
    out = np.empty_like(x)
    f = 2 * np.sin(np.pi * np.minimum(fc, SR / 6.5) / SR)
    for i in range(len(x)):
        low += f[i] * band
        high = x[i] - low - band / q
        band += f[i] * high
        out[i] = band
    return out


def env(n: int, peak: float, a: float = 2.0, r: float = 2.0) -> np.ndarray:
    t = np.linspace(0, 1, n)
    return np.where(t < peak, (t / peak) ** a, ((1 - t) / (1 - peak)) ** r)


def whoosh(d=0.56, f0=300, f1=5200, peak=0.48, gain=0.5):
    n = int(d * SR)
    t = np.linspace(0, 1, n)
    fc = f0 * (f1 / f0) ** np.sin(np.pi * np.clip(t / (2 * peak), 0, 1) if peak else t)
    y = svf_bandpass(rng.standard_normal(n), fc, 1.6) * env(n, peak, 2.2, 1.8)
    return gain * y / np.abs(y).max()


def thump(d=0.3, f0=95, f1=42, gain=0.8, click=0.25):
    n = int(d * SR)
    t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t / 0.045)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (d / 4.2))
    c = rng.standard_normal(n) * np.exp(-t / 0.006) * click
    y = y + c
    return gain * y / np.abs(y).max()


def boom(d=1.3, gain=0.95):
    n = int(d * SR)
    t = np.arange(n) / SR
    f = 34 + 70 * np.exp(-t / 0.07)
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.33)
    nz = svf_bandpass(rng.standard_normal(n), np.full(n, 900.0) * np.exp(-t / 0.25) + 120, 0.9) * np.exp(-t / 0.16)
    y = sub + 0.5 * nz / np.abs(nz).max()
    return gain * np.tanh(1.6 * y) / np.tanh(1.6)


def tick(gain=0.22):
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    return gain * np.sin(2 * np.pi * 2300 * t) * np.exp(-t / 0.007)


def pop(gain=0.3):
    n = int(0.11 * SR)
    t = np.arange(n) / SR
    f = 420 + 620 * (t / t[-1])
    return gain * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.03)


def riser(d=0.5, gain=0.42):
    n = int(d * SR)
    t = np.linspace(0, 1, n)
    y = svf_bandpass(rng.standard_normal(n), 400 * (9000 / 400) ** t, 2.2) * t ** 2.5
    return gain * y / np.abs(y).max()


MAKE = {
    "whoosh": lambda: whoosh(),
    "swish": lambda: whoosh(d=0.34, f0=700, f1=3800, gain=0.2),
    "hit": lambda: thump(),
    "boom": lambda: boom(),
    "tick": lambda: tick(),
    "pop": lambda: pop(),
    "riser0": lambda: riser(),
}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("duration", type=float)
    ap.add_argument("-o", default=str(W / "sfx.wav"))
    a = ap.parse_args()
    events = json.loads((W / "sfx_events.json").read_text())
    out = np.zeros((int(a.duration * SR) + SR, 2))
    for k, (t, kind) in enumerate(events):
        y = MAKE[kind]()
        i = int(max(t, 0) * SR)
        pan = 0.5 + (0.22 if k % 2 else -0.22) * (kind in ("whoosh", "swish", "tick", "pop"))
        seg = out[i:i + len(y)]
        seg[:, 0] += y[:len(seg)] * np.cos(pan * np.pi / 2) * 1.2
        seg[:, 1] += y[:len(seg)] * np.sin(pan * np.pi / 2) * 1.2
    out = out[:int(a.duration * SR)]
    peak = np.abs(out).max()
    if peak > 0.95:
        out *= 0.95 / peak
    sf.write(a.o, out.astype(np.float32), SR)
    print(f"{len(events)} events -> {a.o}  peak {20 * np.log10(np.abs(out).max()):.1f} dBFS")


if __name__ == "__main__":
    main()
