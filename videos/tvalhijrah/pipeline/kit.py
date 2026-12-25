"""Composition kit for the interview shorts series (1080x1920 at the source frame rate, HyperFrames + GSAP).

One composition per short carries everything: the reframed interview video, the caption
layer and the motion graphics. A short's storyboard.py builds a `Comp`, then calls:

    comp.cam([...])        reframing keyframes: which layout the speaker sits in, and when
    comp.captions([...])   word-synced caption pages, positioned per layout
    comp.add(html, css)    graphics markup;  comp.js("tl....")  their timeline statements
    comp.sfx(t, kind)      logs a sound cue for the audio mix
    comp.write()           -> comp/index.html, sfx.json

Times are seconds on the cut timeline (cut_words.json gives each kept word's exact time).
The video element is the cut pre-upscaled x1.5 (2880x1620), so `s` below is always
"canvas px per source px" and the element scale is s / K.
"""
from __future__ import annotations

import html as _html
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

import conf

# frame rate and seek bias come from the project of the storyboard being run (videos/<project>/shorts/<short>/storyboard.py)
_CFG = conf.load(Path(sys.argv[0]).resolve().parents[2])
FPS = _CFG["fps"]
W, H = 1080, 1920
K = 1.5                                  # cut_up.mp4 is the 1920x1080 cut upscaled by this
SEEK_BIAS = _CFG["seek_bias"]            # see edl.py

# ---- brand ------------------------------------------------------------------------------------
NAVY, INK, DEEP = "#0A1730", "#071226", "#040A18"
WHITE, CYAN, YELLOW, MUTED, RED = "#FFFFFF", "#2DD4F0", "#FFCB45", "#9FB3CC", "#FF6B6B"
SANS, SERIF = '"Plus Jakarta Sans", sans-serif', '"Instrument Serif", serif'

# ---- layouts: window (x, y, w, h, radius) on the canvas; where the face sits in it; scale ---------
LAYOUTS = {
    # full-bleed speaker, captions in the headroom above the head
    "med":   {"win": (0, 0, W, H, 0), "face": (725, 830), "s": 1.55},
    "med2":  {"win": (0, 0, W, H, 0), "face": (720, 846), "s": 1.64},
    "med3":  {"win": (0, 0, W, H, 0), "face": (725, 852), "s": 1.72},
    "close": {"win": (0, 0, W, H, 0), "face": (640, 872), "s": 1.76},
    # speaker in the top window, captions on the seam, infographic panel below
    "split": {"win": (0, 0, W, 850, 0), "face": (560, 470), "s": 1.27},
    "split2": {"win": (0, 0, W, 850, 0), "face": (556, 478), "s": 1.36},
    # the same with the face higher in the window: free hands (no handheld mic) stay above the seam
    "splitb": {"win": (0, 0, W, 850, 0), "face": (560, 425), "s": 1.12},
    "splitb2": {"win": (0, 0, W, 850, 0), "face": (556, 432), "s": 1.2},
    "offsb": {"win": (0, 0, W, 850, 0), "face": (560, 425), "s": 1.12},
    # the split window, invisible: fade the speaker in/out of a full-screen card without a zoom
    "offs":  {"win": (0, 0, W, 850, 0), "face": (560, 470), "s": 1.27},
    # full-screen infographic with the speaker as a small picture-in-picture
    "pip":   {"win": (60, 1130, 440, 400, 36), "face": (220, 185), "s": 0.74},
    # question card: the host in a framed window
    "q":     {"win": (60, 610, 960, 620, 40), "face": (480, 250), "s": 0.92},
    "qh":    {"win": (60, 610, 960, 620, 40), "face": (480, 330), "s": 0.92},     # a closer host single: topic bug stays below the window
    "qwide": {"win": (60, 610, 960, 620, 40), "face": (480, 310), "s": 1.0, "fixed": (750, 430)},
    # the studio wide cropped onto the middle chair (Dr Azren answering before his single comes up)
    "qdr":   {"win": (60, 610, 960, 620, 40), "face": (480, 300), "s": 1.9, "fixed": (975, 395)},
    # the studio wide cropped onto the middle chair in a framed window near the top, infographic panel below
    # (shows source x 728-1198: the host and the second guest stay outside)
    "wdr":   {"win": (140, 210, 800, 600, 40), "face": (420, 215), "s": 1.7, "fixed": (975, 352)},
    "wdr2":  {"win": (140, 210, 800, 600, 40), "face": (420, 222), "s": 1.8, "fixed": (975, 352)},
    # video fully covered by a full-screen card
    "off":   {"win": (0, 0, W, H, 0), "face": (540, 830), "s": 1.0, "fixed": (960, 420)},
}
# chrome per layout: (top scrim, bottom scrim, window rim, seam fade, window opacity)
CHROME = {"med": (1, 1, 0, 0, 1), "med2": (1, 1, 0, 0, 1), "med3": (1, 1, 0, 0, 1), "close": (1, 1, 0, 0, 1), "split": (0, 0, 0, 1, 1),
          "split2": (0, 0, 0, 1, 1), "splitb": (0, 0, 0, 1, 1), "splitb2": (0, 0, 0, 1, 1), "offsb": (0, 0, 0, 0, 0), "qh": (0, 0, 1, 0, 1),
          "pip": (0, 0, 1, 0, 1), "q": (0, 0, 1, 0, 1), "qwide": (0, 0, 1, 0, 1), "qdr": (0, 0, 1, 0, 1), "wdr": (0, 0, 1, 0, 1), "wdr2": (0, 0, 1, 0, 1), "off": (0, 0, 0, 0, 0), "offs": (0, 0, 0, 0, 0)}
CAP_POS = {      # caption block: centre x, top y, max width, font px
    "top":  (540, 172, 940, 66),
    "seam": (540, 872, 960, 62),
    "q":    (540, 1262, 940, 58),
    "low":  (540, 1300, 900, 62),
}

BASE_CSS = f"""
@font-face{{font-family:"Plus Jakarta Sans";src:url("PlusJakartaSans-800.woff2") format("woff2");font-weight:200 800;font-style:normal;font-display:block;}}
@font-face{{font-family:"Instrument Serif";src:url("InstrumentSerif-400.woff2") format("woff2");font-weight:400;font-style:normal;font-display:block;}}
@font-face{{font-family:"Instrument Serif";src:url("InstrumentSerif-400-italic.woff2") format("woff2");font-weight:400;font-style:italic;font-display:block;}}
*{{box-sizing:border-box;}}
html,body{{margin:0;padding:0;width:100%;height:100%;overflow:hidden;background:{INK};font-family:{SANS};}}
#stage{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:{INK};color:{WHITE};}}
#bg{{position:absolute;inset:0;background:
  radial-gradient(900px 700px at 12% 8%, rgba(45,212,240,.13), transparent 62%),
  radial-gradient(900px 800px at 96% 92%, rgba(255,203,69,.07), transparent 60%),
  linear-gradient(180deg,{NAVY} 0%,{INK} 55%,{DEEP} 100%);}}
#bg .dots{{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.07) 1.6px, transparent 1.7px);background-size:44px 44px;}}
#net{{position:absolute;inset:0;opacity:.5;}}
#win{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:hidden;background:{INK};}}
#cam{{position:absolute;left:0;top:0;width:{int(1920 * K)}px;height:{int(1080 * K)}px;transform-origin:0 0;}}
#cam video{{width:100%;height:100%;display:block;}}
#win .rim{{position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 0 0 3px rgba(255,255,255,.14);opacity:0;pointer-events:none;}}
.scrim{{position:absolute;left:0;width:{W}px;pointer-events:none;}}
#scrimTop{{top:0;height:640px;background:linear-gradient(180deg,{INK} 0%,{INK} 48.5%,rgba(7,18,38,.8) 56%,rgba(7,18,38,.35) 66%,rgba(7,18,38,0) 76%);}}
#scrimBot{{top:1420px;height:500px;background:linear-gradient(180deg,rgba(7,18,38,0) 0%,rgba(7,18,38,.6) 44%,{INK} 76%,{INK} 100%);}}
#seam{{position:absolute;left:0;top:652px;width:{W}px;height:200px;background:linear-gradient(180deg,rgba(7,18,38,0) 0%,{INK} 78%);opacity:0;pointer-events:none;}}
.layer{{position:absolute;inset:0;pointer-events:none;}}
.abs{{position:absolute;}}
.cap{{position:absolute;text-align:center;font-weight:800;letter-spacing:-.012em;line-height:1.16;color:{WHITE};visibility:hidden;
  text-shadow:0 3px 14px rgba(3,8,20,.75),0 1px 2px rgba(3,8,20,.7);}}
.cap .ln{{display:block;white-space:nowrap;}}
.cap .w{{display:inline-block;margin:0 .13em;opacity:0;position:relative;}}
.cap .w.y{{color:{YELLOW};}} .cap .w.c{{color:{CYAN};}}
.cap .w.bar{{color:{INK};text-shadow:none;padding:0 .16em;margin:0 .05em;z-index:0;}}
.cap .w.bar::before{{content:"";position:absolute;inset:.06em 0 .02em 0;background:{YELLOW};border-radius:.14em;z-index:-1;transform:scaleX(var(--bar,0));transform-origin:left center;}}
.cap .w.u::after{{content:"";position:absolute;left:0;right:0;bottom:-.02em;height:.09em;border-radius:.05em;background:{CYAN};transform:scaleX(var(--ul,0));transform-origin:left center;}}
.chip{{display:inline-block;font-weight:800;font-size:27px;letter-spacing:.14em;text-transform:uppercase;padding:9px 18px 8px;border-radius:999px;
  background:rgba(45,212,240,.14);color:{CYAN};border:2px solid rgba(45,212,240,.55);white-space:nowrap;}}
.chip.y{{background:rgba(255,203,69,.14);color:{YELLOW};border-color:rgba(255,203,69,.6);}}
.chip.solid{{background:rgba(7,18,38,.9);box-shadow:0 8px 24px rgba(2,6,16,.35);}}
.glass{{background:rgba(7,18,38,.84);border:1.5px solid rgba(255,255,255,.14);border-radius:28px;box-shadow:0 18px 50px rgba(2,6,16,.45);}}
.serif{{font-family:{SERIF};font-weight:400;font-style:italic;letter-spacing:-.01em;}}
"""


def esc(s: str) -> str:
    return _html.escape(s, quote=False)


def r4(x: float) -> float:
    return round(float(x), 4)


def qf(t: float) -> float:
    """Quantise to the frame grid, rounding the 4-decimal value DOWN: 467/30 printed as 15.5667 lies after
    the renderer's frame time 15.56666..., so a tl.set() there would fire one frame late."""
    return math.floor(round(t * FPS) / FPS * 1e4 + 1e-6) / 1e4


class Comp:
    def __init__(self, short: Path, comp_id: str):
        self.short = Path(short)
        self.id = comp_id
        self.edl = json.loads((self.short / "edl.json").read_text())
        self.words = json.loads((self.short / "cut_words.json").read_text())
        self.dur = float(self.edl["total_duration_s"])
        self.speech_end = self.words[-1]["end"]
        self._html: list[str] = []
        self._css: list[str] = [BASE_CSS]
        self._js: list[str] = []
        self._sfx: list[dict] = []
        self._faces: list[dict] = []
        self._cam_js: list[str] = []
        self._cap_html: list[str] = []
        self._net = ""

    # ---- words ----------------------------------------------------------------------------------
    def w(self, wid: str) -> dict:
        """Word by its source id 'ISLAND:index' (stable when the cut changes)."""
        return next(x for x in self.words if x["id"] == wid)

    def t(self, wid: str, lead: float = 0.0) -> float:
        return r4(max(0.0, self.w(wid)["start"] - lead))

    def te(self, wid: str) -> float:
        return r4(self.w(wid)["end"])

    # ---- source <-> cut time ------------------------------------------------------------------------
    def src_time(self, t: float) -> float | None:
        """Cut time -> source (wav) time; None on the tail hold."""
        t += 2e-4                                    # frame-grid times are rounded down (see qf)
        for r in self.edl["ranges"]:
            d = r["end"] - r["start"]
            if r["out"] <= t < r["out"] + d + 1e-6:
                return r["wav_start"] + (t - r["out"])
        last = self.edl["ranges"][-1]
        return last["wav_end"] - 1 / FPS if t >= last["out"] else None

    def out_time(self, src_wav: float) -> float:
        """Source (wav) time -> cut time, for a moment that survives the cut."""
        for r in self.edl["ranges"]:
            if r["wav_start"] - 1e-3 <= src_wav <= r["wav_end"] + 1e-3:
                return qf(r["out"] + src_wav - r["wav_start"])
        raise ValueError(f"{src_wav} is not in the cut")

    def cut_times(self) -> list[float]:
        return [qf(r["out"]) for r in self.edl["ranges"]][1:]

    # ---- face tracks ----------------------------------------------------------------------------------
    def face_track(self, path: str, sigma: float = 0.9) -> None:
        d = json.loads((self.short / path).read_text())
        t = np.array([s["t"] for s in d["samples"]]) - SEEK_BIAS       # frame pts -> wav timeline
        step = float(np.median(np.diff(t)))
        k = np.arange(-int(3 * sigma / step), int(3 * sigma / step) + 1)
        g = np.exp(-0.5 * (k * step / sigma) ** 2)
        g /= g.sum()
        sm = {}
        for c in ("cx", "cy"):
            v = np.array([s[c] for s in d["samples"]])
            sm[c] = np.convolve(np.pad(v, len(k) // 2, mode="edge"), g, "valid")
        self._faces.append({"t0": t[0], "t1": t[-1], "t": t, **sm})

    def face(self, t_cut: float) -> tuple[float, float] | None:
        ts = self.src_time(t_cut)
        if ts is None:
            return None
        for f in self._faces:
            if f["t0"] - 0.3 <= ts <= f["t1"] + 0.3:
                return float(np.interp(ts, f["t"], f["cx"])), float(np.interp(ts, f["t"], f["cy"]))
        return None

    # ---- reframing ------------------------------------------------------------------------------------
    def _state(self, name: str, t: float, t0: float, t1: float, push: float) -> dict:
        L = LAYOUTS[name]
        fx, fy = L.get("fixed") or self.face(t) or (960, 420)
        grow = 1 + push * (t - t0) / max(t1 - t0, 1e-3)
        s = L["s"] * grow
        px, py = L["face"]
        return {"x": r4(px - fx * s), "y": r4(py - fy * s), "scale": r4(s / K)}

    def cam(self, keys: list[tuple], push: float = 0.035, step: float = 0.5) -> None:
        """keys: (t, layout[, "cut"|"glide"[, duration]]) sorted by t. Between keys the speaker is
        followed (smoothed face track) with a slow push-in; "glide" moves smoothly into the layout,
        "cut" switches on that frame (use it on jump cuts)."""
        keys = [(qf(k[0]), k[1], (k[2] if len(k) > 2 else "cut"), (k[3] if len(k) > 3 else 0.7)) for k in keys]
        self._keys, self._push = keys, push
        js = self._cam_js
        for i, (t0, name, mode, d) in enumerate(keys):
            t1 = keys[i + 1][0] if i + 1 < len(keys) else self.dur
            L = LAYOUTS[name]
            x, y, w, h, rad = L["win"]
            win = f"{{x:{x}, y:{y}, width:{w}, height:{h}, borderRadius:{rad}}}"
            hold_from = t0
            chrome = dict(zip(("#scrimTop", "#scrimBot", "#rim", "#seam", "#win"), CHROME[name]))
            if i == 0 or mode == "cut":
                js += [f"tl.set('{sel}', {{opacity:{v}}}, {t0});" for sel, v in chrome.items()]
                js.append(f"tl.set('#win', {win}, {t0});")
                js.append(f"tl.set('#cam', {json.dumps(self._state(name, t0, t0, t1, push))}, {t0});")
            else:
                d = qf(min(d, t1 - t0))
                js += [f"tl.to('{sel}', {{opacity:{v}, duration:{d}, ease:'power2.inOut'}}, {t0});" for sel, v in chrome.items()]
                st = self._state(name, t0 + d, t0, t1, push)
                js.append(f"tl.to('#win', {{x:{x}, y:{y}, width:{w}, height:{h}, borderRadius:{rad}, duration:{d}, ease:'power3.inOut'}}, {t0});")
                js.append(f"tl.to('#cam', {{x:{st['x']}, y:{st['y']}, scale:{st['scale']}, duration:{d}, ease:'power3.inOut'}}, {t0});")
                hold_from = qf(t0 + d)
            # follow + push: the smoothed track sampled every `step` (piecewise-linear on a smooth path),
            # re-anchored on every jump cut inside the hold
            cuts = [c for c in self.cut_times() if hold_from < c < t1]
            marks = sorted(set([hold_from, t1] + cuts + [qf(v) for v in np.arange(hold_from + step, t1, step)]))
            for a, b in zip(marks, marks[1:]):
                if b - a < 1 / FPS - 1e-6:
                    continue
                if a in cuts:
                    js.append(f"tl.set('#cam', {json.dumps(self._state(name, a, t0, t1, push))}, {a});")
                end = b - (1 / FPS if b in cuts else 0)          # land before the cut frame, then set()
                if end - a < 1 / FPS - 1e-6:
                    continue
                st = self._state(name, end, t0, t1, push)
                js.append(f"tl.to('#cam', {{x:{st['x']}, y:{st['y']}, scale:{st['scale']}, duration:{r4(end - a)}, ease:'none'}}, {a});")

    def screen_y(self, t: float, src_y: float) -> float:
        """Canvas y of a source row at cut time t (call after cam(); ignores glides in progress)."""
        i = max(n for n, key in enumerate(self._keys) if key[0] <= t + 1e-6)
        t0, name = self._keys[i][0], self._keys[i][1]
        t1 = self._keys[i + 1][0] if i + 1 < len(self._keys) else self.dur
        st = self._state(name, t, t0, t1, self._push)
        return LAYOUTS[name]["win"][1] + st["y"] + src_y * st["scale"] * K

    # ---- captions -----------------------------------------------------------------------------------
    def captions(self, spans: list[tuple], marks: dict | None = None, breaks: set | None = None,
                 max_chars: int = 21, max_lines: int = 2, no_start: set | None = None) -> list[dict]:
        """spans: (t_from, t_to, pos|None) — where captions sit while each layout is up (None hides them:
        the kinetic card on screen is the subtitle). marks: word id -> 'y'|'c'|'bar'|'u' (space-joined).
        breaks: word ids that must start a new page. no_start: word ids that never open the second line
        (particles such as "ni"/"je", the "laku" of "tingkah laku", the unit after a number)."""
        marks, breaks, no_start = marks or {}, breaks or set(), no_start or set()

        def pos_at(t):
            for a, b, p in spans:
                if a - 1e-6 <= t < b:
                    return p
            return None

        def clean(txt):
            return re.sub(r"[,.]+$", "", txt)

        pages, cur = [], []

        def flush():
            nonlocal cur
            if cur:
                pages.append(cur)
            cur = []

        prev = None
        for wd in self.words:
            p = pos_at(wd["start"])
            if p is None:
                flush()
                prev = None
                continue
            txt = clean(wd["text"])
            new = False
            if cur:
                chars = sum(len(clean(x["text"])) for x in cur) + len(cur) + len(txt)
                if (p != pos_at(cur[0]["start"]) or wd["id"] in breaks or prev["text"][-1:] in ".?!"
                        or wd["start"] - prev["end"] > 0.7 or chars > max_chars * max_lines
                        or (prev["text"][-1:] == "," and chars > max_chars * 1.25)):
                    new = True
            if new:
                flush()
            cur.append(wd)
            prev = wd
        flush()
        # no orphans: a 1-word page joins its neighbour when they are close in time and it fits
        merged = []
        for pg in pages:
            if (merged and len(pg) == 1 and pg[0]["id"] not in breaks and pg[0]["start"] - merged[-1][-1]["end"] < 0.35
                    and merged[-1][-1]["text"][-1:] not in ".?!"
                    and pos_at(pg[0]["start"]) == pos_at(merged[-1][0]["start"])
                    and sum(len(clean(x["text"])) + 1 for x in merged[-1] + pg) <= max_chars * max_lines + 6):
                merged[-1] = merged[-1] + pg
            else:
                merged.append(pg)
        pages = merged

        out = []
        for n, pg in enumerate(pages):
            pos = pos_at(pg[0]["start"])
            cx, top, maxw, fs = CAP_POS[pos]
            texts = [clean(x["text"]) for x in pg]
            total = sum(len(x) for x in texts) + len(texts) - 1
            lines = [list(range(len(pg)))]
            if total > max_chars and len(pg) > 1:          # balance two lines
                best, acc = None, 0
                allowed = [i for i in range(1, len(pg)) if pg[i]["id"] not in no_start] or list(range(1, len(pg)))
                for i in allowed:
                    acc = sum(len(x) for x in texts[:i]) + i - 1
                    diff = abs(acc - (total - acc - 1))
                    if best is None or diff < best[0]:
                        best = (diff, i)
                lines = [list(range(best[1])), list(range(best[1], len(pg)))]
            pid = f"cap{n}"
            spans_html = []
            for ln in lines:
                ws = "".join(f'<span class="w {marks.get(pg[i]["id"], "")}" id="{pid}w{i}">{esc(texts[i])}</span>' for i in ln)
                spans_html.append(f'<span class="ln">{ws}</span>')
            self._cap_html.append(
                f'<div class="cap" id="{pid}" style="left:{cx - maxw // 2}px;top:{top}px;width:{maxw}px;font-size:{fs}px">{"".join(spans_html)}</div>')
            t0 = qf(max(0, pg[0]["start"] - 0.04))
            nxt = pages[n + 1][0]["start"] if n + 1 < len(pages) else None
            t_out = pg[-1]["end"] + 0.55
            if nxt is not None:
                t_out = min(t_out, nxt - 0.14)
            for a, b, p in spans:                          # never linger into a span that hides captions
                if p != pos and a > pg[0]["start"]:
                    t_out = min(t_out, a - 0.12)
                    break
            t_out = qf(max(t_out, pg[-1]["start"] + 0.12))
            if nxt is not None:                            # fast speech: never still up when the next page starts
                t_out = min(t_out, qf(max(0, nxt - 0.04)))
            js = self._js
            js.append(f"tl.set('#{pid}', {{visibility:'visible'}}, {t0});")
            for i, wd in enumerate(pg):
                tw = qf(max(t0, wd["start"] - 0.04))
                mk = marks.get(wd["id"], "")
                if tw <= 0.001:                            # first frame is the thumbnail: already built
                    js.append(f"tl.set('#{pid}w{i}', {{opacity:1}}, 0);")
                    if "bar" in mk:
                        js.append(f"tl.set('#{pid}w{i}', {{'--bar':1}}, 0);")
                    continue
                if "y" in mk.split() or "c" in mk.split():
                    js.append(f"tl.fromTo('#{pid}w{i}', {{opacity:0, y:18, scale:0.82}}, {{opacity:1, y:0, scale:1, duration:0.26, ease:'back.out(2.2)'}}, {tw});")
                else:
                    js.append(f"tl.fromTo('#{pid}w{i}', {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.18, ease:'power3.out'}}, {tw});")
                if "bar" in mk:
                    js.append(f"tl.fromTo('#{pid}w{i}', {{'--bar':0}}, {{'--bar':1, duration:0.24, ease:'power3.out'}}, {tw});")
                if "u" in mk.split():
                    js.append(f"tl.fromTo('#{pid}w{i}', {{'--ul':0}}, {{'--ul':1, duration:0.3, ease:'power3.out'}}, {qf(tw + 0.08)});")
            js.append(f"tl.to('#{pid}', {{opacity:0, y:-12, duration:0.12, ease:'power2.in'}}, {qf(t_out - 0.12)});")
            js.append(f"tl.set('#{pid}', {{visibility:'hidden'}}, {t_out});")
            out.append({"id": pid, "pos": pos, "start": t0, "end": t_out, "text": " / ".join(" ".join(texts[i] for i in ln) for ln in lines)})
        return out

    # ---- generic building blocks ------------------------------------------------------------------------
    def add(self, html: str = "", css: str = "") -> None:
        if html:
            self._html.append(html)
        if css:
            self._css.append(css)

    def js(self, *lines: str) -> None:
        self._js += list(lines)

    def sfx(self, t: float, kind: str, gain: float = 1.0) -> None:
        self._sfx.append({"t": r4(t), "kind": kind, "gain": gain})

    def show(self, sel: str, t0: float, t1: float | None, fade_in: float = 0.0, fade_out: float = 0.25) -> None:
        """Visibility window for a graphic container (hidden outside it)."""
        t0 = qf(t0)
        if t0 <= 0.001:
            self.js(f"tl.set('{sel}', {{visibility:'visible', opacity:1}}, 0);")
        elif fade_in:
            self.js(f"tl.set('{sel}', {{visibility:'visible', opacity:0}}, {t0});",
                    f"tl.to('{sel}', {{opacity:1, duration:{fade_in}, ease:'power2.out'}}, {t0});")
        else:
            self.js(f"tl.set('{sel}', {{visibility:'visible', opacity:1}}, {t0});")
        if t1 is not None:
            t1 = qf(t1)
            if fade_out:
                self.js(f"tl.to('{sel}', {{opacity:0, duration:{fade_out}, ease:'power2.in'}}, {qf(t1 - fade_out)});")
            self.js(f"tl.set('{sel}', {{visibility:'hidden'}}, {t1});")

    def network(self, seed: int = 7, n: int = 26) -> None:
        """Slow neural-constellation backdrop behind the full-screen cards (deterministic)."""
        rng = np.random.default_rng(seed)
        pts = np.column_stack([rng.uniform(40, W - 40, n), rng.uniform(120, H - 120, n)])
        segs = []
        for i in range(n):
            d = np.hypot(*(pts - pts[i]).T)
            for j in np.argsort(d)[1:3]:
                if i < j:
                    segs.append((i, j))
        lines = "".join(f'<line x1="{pts[i][0]:.0f}" y1="{pts[i][1]:.0f}" x2="{pts[j][0]:.0f}" y2="{pts[j][1]:.0f}" />' for i, j in segs)
        dots = "".join(f'<circle class="nd" cx="{x:.0f}" cy="{y:.0f}" r="{rng.uniform(3, 6):.1f}" />' for x, y in pts)
        self._net = (f'<svg id="net" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><g id="netg" stroke="rgba(45,212,240,.22)" stroke-width="1.5">'
                     f'{lines}</g><g id="netd" fill="rgba(45,212,240,.5)">{dots}</g></svg>')
        self.js(f"tl.fromTo('#net', {{y:30, scale:1.0}}, {{y:-30, scale:1.06, duration:{self.dur}, ease:'sine.inOut', transformOrigin:'50% 50%'}}, 0);")
        self.js(f"tl.fromTo('#netd .nd', {{opacity:0.35}}, {{opacity:1, duration:2.5, ease:'sine.inOut', stagger:{{each:0.21, repeat:{int(self.dur / 5)}, yoyo:true}}}}, 0);")

    # ---- output -----------------------------------------------------------------------------------------
    def write(self) -> None:
        out = self.short / "comp"
        out.mkdir(exist_ok=True)
        # a zero-duration tl.set at 0 does not paint while the playhead rests on 0: apply those immediately too
        init = [re.sub(r"^tl\.set\((.*), 0\);$", r"gsap.set(\1);", ln) for ln in self._cam_js + self._js
                if re.match(r"^tl\.set\(.*, 0\);$", ln)]
        page = f"""<!doctype html>
<html lang="ms">
<head>
<meta charset="utf-8" />
<style>
{''.join(self._css)}
</style>
</head>
<body>
<div id="stage" data-composition-id="{self.id}" data-start="0" data-duration="{self.dur}" data-fps="{FPS}" data-width="{W}" data-height="{H}">
  <div id="bg"><div class="dots"></div>{self._net}</div>
  <div id="win"><div id="cam"><video id="cutv" src="cut_up.mp4" muted playsinline data-start="0" data-duration="{self.dur}" data-track-index="1"></video></div><div class="rim" id="rim"></div></div>
  <div id="scrimTop" class="scrim"></div><div id="scrimBot" class="scrim"></div><div id="seam"></div>
  <div class="layer" id="gfx">
  {chr(10).join(self._html)}
  </div>
  <div class="layer" id="caps">
  {chr(10).join(self._cap_html)}
  </div>
  <script src="vendor/gsap.min.js"></script>
  <script>
  (function () {{
    const tl = window.gsap.timeline({{ paused: true }});
    {(chr(10) + '    ').join(init + self._cam_js + self._js)}
    window.__timelines = window.__timelines || {{}};
    window.__timelines["{self.id}"] = tl;
  }})();
  </script>
</div>
</body>
</html>
"""
        (out / "index.html").write_text(page)
        (self.short / "sfx.json").write_text(json.dumps(sorted(self._sfx, key=lambda e: e["t"]), indent=1))
        print(f"{self.id}: {self.dur:.2f}s, {len(self._cam_js)} cam + {len(self._js)} timeline statements, {len(self._sfx)} sfx cues")
