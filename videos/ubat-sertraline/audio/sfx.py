"""Synthesize original SFX (tablet taps, thuds, sun shimmer, wind, slats, hits, pops, dings) at the cue times in
graphics/sfx_cues.json and lay them on one track: audio/sfx.wav (48 kHz mono)."""
import json, sys
import numpy as np, soundfile as sf

SR = 48000
rng = np.random.default_rng(7)
DUR = float(sys.argv[1])


def env(n, a, r):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    e[:na] = np.linspace(0, 1, na) ** 2
    e[-nr:] *= np.linspace(1, 0, nr) ** 2
    return e


def sweep_lp(x, f0, f1):  # one-pole low-pass whose cutoff glides f0 -> f1
    f = np.geomspace(f0, f1, len(x))
    a = np.exp(-2 * np.pi * f / SR)
    y = np.zeros_like(x); s = 0.0
    for i in range(len(x)):
        s = (1 - a[i]) * x[i] + a[i] * s; y[i] = s
    return y


def tone(f0, f1, d):
    f = np.geomspace(f0, f1, int(d * SR))
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def whoosh(d=0.5, f0=300, f1=5000):
    n = int(d * SR); x = rng.standard_normal(n)
    up = sweep_lp(x[: n // 2], f0, f1); dn = sweep_lp(x[n // 2:], f1, f0)
    y = np.concatenate([up, dn]) * np.hanning(n)
    return y / np.abs(y).max()


def grain(d, rate, hp):   # paper / tearing / marker texture: high-passed noise chopped at `rate` Hz
    n = int(d * SR); x = rng.standard_normal(n); a = np.exp(-2 * np.pi * hp / SR); y = np.zeros(n); s = 0.0
    for i in range(n):
        s = (1 - a) * x[i] + a * s; y[i] = x[i] - s
    k = int(d * rate) + 2; g = np.interp(np.arange(n) / n * (k - 1), np.arange(k), rng.uniform(0.15, 1, k))
    y = y * g * np.sin(np.pi * np.linspace(0, 1, n)) ** 0.8
    return y / np.abs(y).max()


def ring(parts, d, k):   # struck metal / ceramic: decaying inharmonic partials (hz, gain)
    q = np.arange(int(d * SR)) / SR
    y = sum(g * np.sin(2 * np.pi * f * q) * np.exp(-q * k * (1 + f / 4000)) for f, g in parts)
    return y / np.abs(y).max()


S = {
    "tap": lambda: 0.26 * ring([(980, 1), (1960, .5), (3300, .3)], 0.16, 26),
    "thud": lambda: 0.42 * tone(190, 70, 0.3) * np.exp(-np.linspace(0, 8, int(0.3 * SR))),
    "shimmer": lambda: 0.12 * ring([(1046, 1), (1318, .8), (1568, .7), (2093, .5), (3136, .3)], 1.4, 2.4) * np.minimum(1, np.arange(int(1.4 * SR)) / (0.35 * SR)),
    "bloom": lambda: 0.42 * whoosh(0.8, 140, 1900) + 0.12 * tone(180, 540, 0.8) * np.hanning(int(0.8 * SR)),
    "wind": lambda: 0.4 * whoosh(0.85, 260, 3200),
    "slats": lambda: 0.3 * whoosh(0.42, 500, 6000) + 0.12 * np.pad(np.concatenate([np.r_[np.hanning(300) * rng.standard_normal(300), np.zeros(1300)] for _ in range(9)]), (0, 20160 - 14400)),
    "clink": lambda: 0.2 * ring([(2310, 1), (3890, .7), (5620, .45), (7480, .25)], 0.45, 9),
    "bell": lambda: 0.34 * ring([(1760, 1), (2637, .5), (4700, .5), (7300, .2)], 1.3, 3),
    "print": lambda: 0.3 * grain(0.5, 42, 2200),
    "cloth": lambda: 0.4 * whoosh(0.5, 200, 2600) + 0.12 * grain(0.5, 18, 1500),
    "whoosh": lambda: 0.45 * whoosh(0.5),
    "swish": lambda: 0.35 * whoosh(0.28, 800, 9000),
    "hit": lambda: 0.6 * (tone(110, 45, 0.45) * np.exp(-np.linspace(0, 9, int(0.45 * SR)))
                          + 0.5 * np.pad(rng.standard_normal(int(0.03 * SR)) * np.linspace(1, 0, int(0.03 * SR)), (0, int(0.42 * SR)))),
    "boom": lambda: 0.7 * (tone(90, 32, 1.2) * np.exp(-np.linspace(0, 5, int(1.2 * SR)))
                           + 0.25 * sweep_lp(rng.standard_normal(int(1.2 * SR)), 2000, 200) * np.exp(-np.linspace(0, 6, int(1.2 * SR)))),
    "pop": lambda: 0.3 * tone(1100, 520, 0.07) * np.exp(-np.linspace(0, 6, int(0.07 * SR))),
    "rise": lambda: 0.16 * tone(260, 900, 0.9) * env(int(0.9 * SR), 0.6, 0.1),
    "paper": lambda: 0.34 * grain(0.42, 26, 2600),
    "tear": lambda: 0.4 * grain(0.5, 95, 1800),
    "pen": lambda: 0.16 * grain(0.45, 11, 3200),
    "ding": lambda: 0.22 * (np.sin(2 * np.pi * 1568 * np.arange(int(0.7 * SR)) / SR)
                            + 0.4 * np.sin(2 * np.pi * 3136 * np.arange(int(0.7 * SR)) / SR)) * np.exp(-np.linspace(0, 7, int(0.7 * SR))),
}

cues = json.load(open(sys.argv[2]))
out = np.zeros(int(DUR * SR) + SR)
last = {}
for t, k in cues:
    if t - last.get(k, -9) < 0.12:  # no machine-gun repeats
        continue
    last[k] = t
    s = S[k](); i = int(t * SR)
    out[i:i + len(s)] += s[: len(out) - i]
out = out[: int(DUR * SR)]
peak = np.abs(out).max()
if peak > 0.89:
    out *= 0.89 / peak
sf.write(sys.argv[3], out.astype(np.float32), SR)
print(len(cues), "cues, peak", round(float(np.abs(out).max()), 3))
