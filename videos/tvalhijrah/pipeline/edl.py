"""Build <short>/edl.json + cut_words.json from forced-aligned words.

spec.KEEP lists the word runs that survive: (island, first_word, last_word[, {"start"/"end": s}]).
Everything between runs is cut. Inside a run, pauses longer than MAX_PAUSE are shrunk.

Edge rules (CTC word ends run early, so edges snap to real audio energy):
  OUT: first point after the word where energy stays quiet, plus a short tail (longer after
       a sentence end, so the rhythm still breathes); never past the next word. IN mirrors it.
  If the neighbouring (dropped) word is within TIGHT s, cut at the energy minimum between them.

    python edl.py <short_dir>
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

from align import ROOT, load_spec

FPS = Fraction(30)
SRC = "tvah"
SRC_PATH = str((ROOT / "raw" / "interview.mp4").resolve())

# This file's audio track carries a 1470-sample (one frame) edit-list skip: decoded from the start
# (edit/audio.wav, which all word times use) it sits 1/30 s earlier than what an ffmpeg seek returns.
# EDL edges are therefore written one frame later, so the rendered cut lands on the analysed audio.
SEEK_BIAS = 1 / 30
QUIET_RUN = 3                      # 30 ms
TAIL_OUT, LEAD_IN = 0.07, 0.05     # air kept after offset / before onset
TAIL_COMMA, TAIL_STOP = 0.05, 0.13 # extra air after "," and after ". ? !"
MAX_SNAP = 0.35
TIGHT = 0.16
MAX_PAUSE = 0.34
MICRO = 0.6
MIN_SAVE = 0.24                    # a pause-shrink must save at least this much to be worth a cut


def main() -> None:
    short = Path(sys.argv[1]).resolve()
    spec = load_spec(short)
    db = np.load(ROOT / "edit" / "env_db.npy")
    dur = len(db) / 100
    quiet_db = getattr(spec, "QUIET_DB", -40.0)
    al = json.loads((short / "aligned.json").read_text())
    flat = sorted(({"iid": iid, "i": i, **w} for iid, v in al.items() for i, w in enumerate(v["words"])),
                  key=lambda w: w["start"])
    pos = {(w["iid"], w["i"]): k for k, w in enumerate(flat)}

    def emin(lo, hi):
        i0, i1 = int(lo * 100), max(int(lo * 100) + 1, int(hi * 100))
        return (i0 + int(np.argmin(db[i0:i1]))) / 100 + 0.005

    def quiet(i):
        return bool(np.all(db[i:i + QUIET_RUN] < quiet_db))

    def tail(w):
        t = w["text"].rstrip('"”')
        return TAIL_OUT + (TAIL_STOP if t[-1:] in ".?!" else TAIL_COMMA if t[-1:] == "," else 0)

    def snap_out(w, limit):
        t = w["end"]
        hi = min(limit, t + MAX_SNAP)
        i, stop = int(t * 100), int(hi * 100)
        while i < stop and not quiet(i):
            i += 1
        if i >= stop:
            return emin(t - 0.02, hi)
        return min(limit, i / 100 + tail(w))

    def snap_in(t, floor):
        lo = max(floor, t - MAX_SNAP)
        i, stop = int(t * 100), int(lo * 100)
        while i > stop and not quiet(i - QUIET_RUN):
            i -= 1
        if i <= stop:
            return emin(lo, t + 0.02)
        return max(floor, i / 100 - LEAD_IN)

    def between(a, b):
        back = 0.12 if a["text"] == "*" else 0.04
        return emin(a["end"] - back, b["start"] + 0.04)

    def cut_in(k):
        w = flat[k]
        prev = flat[k - 1] if k > 0 else None
        if prev and w["start"] - prev["end"] < TIGHT:
            return between(prev, w)
        return snap_in(w["start"], prev["end"] + 0.02 if prev else 0.0)

    def cut_out(k):
        w = flat[k]
        nxt = flat[k + 1] if k + 1 < len(flat) else None
        if nxt and nxt["start"] - w["end"] < TIGHT:
            return between(w, nxt)
        return snap_out(w, nxt["start"] - 0.02 if nxt else dur)

    no_shrink = set(getattr(spec, "NO_SHRINK", ()))   # (island, word): keep the pause after this word
    ranges, kept = [], []
    for run_i, (iid, wa, wb, *opt) in enumerate(spec.KEEP):
        opt = opt[0] if opt else {}
        ka, kb = pos[(iid, wa)], pos[(iid, wb)]
        start, end = opt.get("start", cut_in(ka)), opt.get("end", cut_out(kb))
        seg, cur = [], start
        for k in range(ka, kb):
            a, b = flat[k], flat[k + 1]
            if b["start"] - a["end"] > MAX_PAUSE and (a["iid"], a["i"]) not in no_shrink:
                o, i = cut_out(k), cut_in(k + 1)
                if i - o >= MIN_SAVE:          # a cut that saves almost nothing is just a jump cut
                    seg.append([cur, o])
                    cur = i
        seg.append([cur, end])
        while len(seg) > 1:       # undo shrink-cuts that leave a micro range (reads as a stutter)
            cand = [j for j in range(len(seg)) if seg[j][1] - seg[j][0] < MICRO]
            if not cand:
                break
            i = min(cand, key=lambda j: seg[j][1] - seg[j][0])
            left = seg[i][0] - seg[i - 1][1] if i > 0 else float("inf")
            right = seg[i + 1][0] - seg[i][1] if i + 1 < len(seg) else float("inf")
            j = i - 1 if left <= right else i + 1
            a, b = sorted((i, j))
            seg[a:b + 1] = [[seg[a][0], seg[b][1]]]
        for s0, e0 in seg:
            assert e0 - s0 > 0.15, (iid, wa, wb, s0, e0)
            ranges.append({"source": SRC, "start": round(s0, 3), "end": round(e0, 3), "run": run_i,
                           "text": " ".join(flat[k]["text"] for k in range(ka, kb + 1)
                                            if s0 <= (flat[k]["start"] + flat[k]["end"]) / 2 < e0)})
        kept += list(range(ka, kb + 1))

    for r in ranges:               # analysed (wav) time -> seek time
        r["wav_start"], r["wav_end"] = r["start"], r["end"]
        r["start"], r["end"] = round(r["start"] + SEEK_BIAS, 4), round(r["end"] + SEEK_BIAS, 4)

    # exact output times: the EDL is a pure time remap on frame-aligned ranges (tools/render_edl.py)
    t, words = 0.0, []
    for ri, r in enumerate(ranges):
        s = float(Fraction(round(r["start"] * FPS)) / FPS) - SEEK_BIAS     # back on the wav timeline
        e = float(Fraction(round(r["end"] * FPS)) / FPS) - SEEK_BIAS
        r["out"] = round(t, 4)
        for k in kept:
            w = flat[k]
            mid = (w["start"] + w["end"]) / 2
            if s <= mid < e and w["text"] != "*":
                words.append({"text": w["text"], "start": round(max(s, w["start"]) - s + t, 3),
                              "end": round(min(e, w["end"]) - s + t, 3), "src": w["start"],
                              "id": f'{w["iid"]}:{w["i"]}', "range": ri})
        t += e - s
    hold = float(getattr(spec, "TAIL_HOLD", 0))
    edl = {"version": 1, "sources": {SRC: SRC_PATH}, "ranges": ranges, "grade": getattr(spec, "GRADE", "none"),
           "tail_hold": hold, "overlays": [], "total_duration_s": round(t + hold, 3)}
    (short / "edl.json").write_text(json.dumps(edl, indent=1, ensure_ascii=False))
    (short / "cut_words.json").write_text(json.dumps(words, indent=1, ensure_ascii=False))
    print(f"{len(spec.KEEP)} runs -> {len(ranges)} ranges, {len(words)} words, {t:.2f}s (+{hold}s hold)")
    for r in ranges:
        print(f"  {r['out']:6.2f}  [{r['wav_start']:7.2f}-{r['wav_end']:7.2f}] {r['end'] - r['start']:5.2f}s  {r['text'][:90]}")


if __name__ == "__main__":
    main()
