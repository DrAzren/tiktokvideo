"""Build <short>/edl.json + cut_words.json from forced-aligned words.

spec.KEEP lists the word runs that survive: (island, first_word, last_word[, {"start"/"end": s}]).
Everything between runs is cut. Inside a run, pauses longer than MAX_PAUSE are shrunk.

spec.DROP is a set of (island, word) inside the runs that are cut out word by word (padding words such as
"sebenarnya", "kan", "lah", "so"); those cuts are never merged back. A spec can also tighten the pace with
MAX_PAUSE / MIN_SAVE / MICRO / MAX_SNAP / TAIL_COMMA / TAIL_STOP / SNAP_FALLBACK (out, in), QUIET_DB and ONSET_GUARD.
After any change, read `hear_cut.py <short>`: it prints what each range actually sounds like.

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

import conf
from align import ROOT, load_spec

CFG = conf.load(ROOT)
FPS = Fraction(CFG["fps"])
SRC = CFG["src_id"]
SRC_PATH = str((ROOT / CFG["source"]).resolve())

# The TV AlHijrah file's audio track carries a 1470-sample (one frame) edit-list skip: decoded from the start
# (edit/audio.wav, which all word times use) it sits 1/30 s earlier than what an ffmpeg seek returns.
# EDL edges are therefore written one frame later, so the rendered cut lands on the analysed audio.
# Per project: pipeline.json "seek_bias_frames" (see conf.py).
SEEK_BIAS = CFG["seek_bias"]
QUIET_RUN = 3                      # 30 ms
TAIL_OUT, LEAD_IN = 0.07, 0.05     # air kept after offset / before onset
TAIL_COMMA, TAIL_STOP = 0.05, 0.13 # extra air after "," and after ". ? !"
MAX_SNAP = 0.35
TIGHT = 0.16
MAX_PAUSE = 0.34
MICRO = 0.6
MIN_SAVE = 0.24                    # a pause-shrink must save at least this much to be worth a cut


def envelope() -> np.ndarray:
    """Energy envelope of the whole source at 10 ms steps, in dB (built once per project)."""
    p = ROOT / "edit" / "env_db.npy"
    if not p.exists():
        import soundfile as sf
        x, sr = sf.read(ROOT / "edit" / "audio.wav", dtype="float32")
        hop = sr // 100
        n = len(x) // hop
        e = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1) + 1e-12)
        np.save(p, (20 * np.log10(e)).astype("float32"))
    return np.load(p)


def main() -> None:
    short = Path(sys.argv[1]).resolve()
    spec = load_spec(short)
    db = envelope()
    dur = len(db) / 100
    quiet_db = getattr(spec, "QUIET_DB", -40.0)
    max_pause, min_save = getattr(spec, "MAX_PAUSE", MAX_PAUSE), getattr(spec, "MIN_SAVE", MIN_SAVE)
    micro, max_snap = getattr(spec, "MICRO", MICRO), getattr(spec, "MAX_SNAP", MAX_SNAP)
    max_snap_in = getattr(spec, "MAX_SNAP_IN", max_snap)     # how much lead-in ("emm", a loud breath) may survive
    strict = getattr(spec, "STRICT_EDGES", False)            # tight pairs: never cut inside the kept word
    tail_comma, tail_stop = getattr(spec, "TAIL_COMMA", TAIL_COMMA), getattr(spec, "TAIL_STOP", TAIL_STOP)
    # when the audio never goes quiet next to a word (a voiced "aaa", a drawn vowel): how far from the
    # word's own edge the cut may sit (it lands on the deepest dip inside that window)
    fb_out, fb_in = getattr(spec, "SNAP_FALLBACK", (max_snap, max_snap))
    onset_guard = getattr(spec, "ONSET_GUARD", 0.0)          # keep at least this much before a word's aligned start
    drop = set(getattr(spec, "DROP", ()))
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
        return TAIL_OUT + (tail_stop if t[-1:] in ".?!" else tail_comma if t[-1:] == "," else 0)

    def snap_out(w, limit):
        t = w["end"]
        hi = min(limit, t + max_snap)
        i, stop = int(t * 100), int(hi * 100)
        while i < stop and not quiet(i):
            i += 1
        if i >= stop:
            hi = max(t, min(limit, t + fb_out))
            if strict:      # a tail that picks up again is a new sound ("yang aaa"): stop before the rise,
                lo_j, j0 = int(t * 100), int(t * 100)          # but leave the word's last vowel 70 ms
                for j in range(j0, int(hi * 100)):
                    if db[j] < db[lo_j]:
                        lo_j = j
                    elif db[j] > db[lo_j] + 4:
                        return min(hi, max(lo_j / 100 + 0.005, t + 0.07))
            return emin(t - 0.02, hi)
        out = min(limit, i / 100 + tail(w))
        if strict:                               # the air after the word ends where the next sound starts
            for j in range(i, int(out * 100)):
                if db[j] > quiet_db + 6:
                    return j / 100
        return out

    def snap_in(t, floor):
        lo = max(floor, t - max_snap_in)
        i, stop = int(t * 100), int(lo * 100)
        while i > stop and not quiet(i - QUIET_RUN):
            i -= 1
        if i <= stop:
            return emin(min(t, max(floor, t - fb_in)), t + 0.02)
        return max(floor, i / 100 - LEAD_IN)

    def between(a, b):
        back = 0.12 if a["text"] == "*" else 0.04
        return emin(a["end"] - back, b["start"] + 0.04)

    def cut_in(k):
        w = flat[k]
        prev = flat[k - 1] if k > 0 else None
        if prev and w["start"] - prev["end"] < TIGHT:
            t = emin(prev["end"] - 0.04, w["start"] + 0.005) if strict else between(prev, w)
        else:
            t = snap_in(w["start"], prev["end"] + 0.02 if prev else 0.0)
        # the renderer fades every range in over 30 ms: a cut on the word's first sample eats its first consonant
        return min(t, w["start"] - onset_guard) if onset_guard else t

    def cut_out(k):
        w = flat[k]
        nxt = flat[k + 1] if k + 1 < len(flat) else None
        if nxt and nxt["start"] - w["end"] < TIGHT:
            return emin(w["end"], nxt["start"] + 0.03) if strict else between(w, nxt)
        return snap_out(w, nxt["start"] - 0.02 if nxt else dur)

    no_shrink = set(getattr(spec, "NO_SHRINK", ()))   # (island, word): keep the pause after this word
    ranges, kept = [], []
    for run_i, (iid, wa, wb, *opt) in enumerate(spec.KEEP):
        opt = opt[0] if opt else {}
        ka, kb = pos[(iid, wa)], pos[(iid, wb)]
        start, end = opt.get("start", cut_in(ka)), opt.get("end", cut_out(kb))
        seg, cur, forced = [], start, []     # forced[i]: the cut after seg[i] removes a dropped word
        keep = [k for k in range(ka, kb + 1) if (flat[k]["iid"], flat[k]["i"]) not in drop]
        assert keep and keep[0] == ka and keep[-1] == kb, f"run {iid} {wa}-{wb} starts or ends on a dropped word"
        for k, k2 in zip(keep, keep[1:]):
            a, b = flat[k], flat[k2]
            if k2 != k + 1:
                seg.append([cur, cut_out(k)])
                cur = cut_in(k2)
                forced.append(True)
            elif b["start"] - a["end"] > max_pause and (a["iid"], a["i"]) not in no_shrink:
                o, i = cut_out(k), cut_in(k2)
                if i - o >= min_save:          # a cut that saves almost nothing is just a jump cut
                    seg.append([cur, o])
                    cur = i
                    forced.append(False)
        seg.append([cur, end])
        while len(seg) > 1:       # undo shrink-cuts that leave a micro range (reads as a stutter)
            cand = [j for j in range(len(seg)) if seg[j][1] - seg[j][0] < micro
                    and ((j > 0 and not forced[j - 1]) or (j + 1 < len(seg) and not forced[j]))]
            if not cand:
                break
            i = min(cand, key=lambda j: seg[j][1] - seg[j][0])
            left = seg[i][0] - seg[i - 1][1] if i > 0 and not forced[i - 1] else float("inf")
            right = seg[i + 1][0] - seg[i][1] if i + 1 < len(seg) and not forced[i] else float("inf")
            j = i - 1 if left <= right else i + 1
            a, b = sorted((i, j))
            seg[a:b + 1] = [[seg[a][0], seg[b][1]]]
            del forced[a]
        for s0, e0 in seg:
            assert e0 - s0 > 0.1, (iid, wa, wb, s0, e0)
            ranges.append({"source": SRC, "start": round(s0, 3), "end": round(e0, 3), "run": run_i,
                           "text": " ".join(flat[k]["text"] for k in keep
                                            if s0 <= (flat[k]["start"] + flat[k]["end"]) / 2 < e0)})
        kept += keep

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
    lost = [f'{flat[k]["iid"]}:{flat[k]["i"]} {flat[k]["text"]}' for k in kept
            if flat[k]["text"] != "*" and f'{flat[k]["iid"]}:{flat[k]["i"]}' not in {w["id"] for w in words}]
    for r in ranges:
        a, b = db[int(r["wav_start"] * 100)], db[min(len(db) - 1, int(r["wav_end"] * 100))]
        flag = ("  IN %.0f dB" % a if a > -30 else "") + ("  OUT %.0f dB" % b if b > -30 else "")
        print(f"  {r['out']:6.2f}  [{r['wav_start']:7.2f}-{r['wav_end']:7.2f}] {r['end'] - r['start']:5.2f}s  {r['text'][:90]}{flag}")
    if lost:
        print("WORDS THAT FELL INTO A CUT:", lost)


if __name__ == "__main__":
    main()
