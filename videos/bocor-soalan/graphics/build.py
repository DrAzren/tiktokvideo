"""Generate the HyperFrames composition for the SPM-leak mental-health TikTok (1080x1920 @ 30).

One composition, everything keyed to edit/cut_words.json (so it re-times itself if the cut changes):
  camera     the talking head sits in #cam; each speaker shot has a layout that moves it —
             L (speaker right, caption column left), R (mirror), B/B2 (wide, caption at the bottom,
             headroom graphic allowed), P/P2 (push-in). Jump cuts inside a shot get a small punch.
  inserts    full-screen B-roll (Higgsfield MAGI-2 clips, kinetic labels) and motion-graphic scenes
  stingers   chapter cards 01 / 02 / 03 that wipe across as transitions
  captions   kinetic, one page per phrase; they follow the layout (left column / right column / bottom)
Outputs: public/index.html, sfx_events.json
"""

import html
import json
from pathlib import Path

from PIL import ImageFont

import captions

W = Path(__file__).parent
PUB = W / "public"
FPS = 30
WORDS = captions.WORDS
EDL = json.loads((W.parent / "edit" / "edl.json").read_text())

INK, PAPER, RED, YEL, DEEP, GREY = "#0B0B0F", "#F4EDE0", "#E5262B", "#FFD60A", "#0E0F13", "#8B8D98"

# ---- time helpers ------------------------------------------------------------------------------
CUTS, _t = [], 0.0
for _r in EDL["ranges"]:
    _t += round(_r["end"] * FPS) / FPS - round(_r["start"] * FPS) / FPS
    CUTS.append(round(_t, 4))
DUR = round(_t + EDL.get("tail_hold", 0), 4)


def fq(t: float) -> float:
    return round(round(t * FPS) / FPS, 4)


def T(phrase: str, after: float = 0.0, end: bool = False) -> float:
    """Start (or end) of the first occurrence of `phrase` (aligner tokens) at/after `after`."""
    toks = phrase.split()
    for i in range(len(WORDS) - len(toks) + 1):
        if WORDS[i]["start"] >= after and [w["text"] for w in WORDS[i:i + len(toks)]] == toks:
            return WORDS[i + len(toks) - 1]["end"] if end else WORDS[i]["start"]
    raise KeyError(phrase)


# ---- text measuring (exact, from the same font files the page loads) ----------------------------
_F = {k: ImageFont.truetype(str(W / "fonts_ttf" / f"{v}.ttf"), 200) for k, v in
      {"anton": "Anton-400", "serif": "Serif-400i", "pjs": "PJS-800"}.items()}


def tw(text: str, font: str, size: float) -> float:
    return _F[font].getlength(text) * size / 200


def fit(text: str, font: str, maxw: float, maxsize: float) -> int:
    return int(min(maxsize, maxw / max(tw(text, font, 1), 1e-6)))


# ---- timeline builder ----------------------------------------------------------------------------
J: list[str] = []      # GSAP statements
BODY: list[str] = []   # html
SFX: list[tuple[float, str]] = []


def js(d: dict) -> str:
    return json.dumps(d, separators=(",", ":"))


def ft(sel, frm, to, t, d, ease="power3.out"):
    J.append(f"tl.fromTo('{sel}',{js(frm)},{js({**to, 'duration': round(d, 3), 'ease': ease})},{round(t, 3)});")


def to(sel, props, t, d, ease="power3.out"):
    J.append(f"tl.to('{sel}',{js({**props, 'duration': round(d, 3), 'ease': ease})},{round(t, 3)});")


def st(sel, props, t):
    J.append(f"tl.set('{sel}',{js(props)},{round(t, 3)});")


def A(sel, kind, t):
    """Named entrances. Every element starts hidden (opacity 0 in CSS via .a)."""
    if kind == "pop":
        ft(sel, {"opacity": 0, "scale": 0.5}, {"opacity": 1, "scale": 1}, t, 0.32, "back.out(2)")
    elif kind == "rise":
        ft(sel, {"opacity": 0, "y": 46}, {"opacity": 1, "y": 0}, t, 0.4)
    elif kind == "drop":
        ft(sel, {"opacity": 0, "y": -46}, {"opacity": 1, "y": 0}, t, 0.4)
    elif kind == "left":
        ft(sel, {"opacity": 0, "x": -90}, {"opacity": 1, "x": 0}, t, 0.36)
    elif kind == "right":
        ft(sel, {"opacity": 0, "x": 90}, {"opacity": 1, "x": 0}, t, 0.36)
    elif kind == "fade":
        ft(sel, {"opacity": 0}, {"opacity": 1}, t, 0.3, "power2.out")
    elif kind == "stamp":
        ft(sel, {"opacity": 0, "scale": 2.2}, {"opacity": 1, "scale": 1}, t, 0.24, "power4.out")
        SFX.append((t + 0.2, "hit"))
    elif kind == "growx":
        ft(sel, {"scaleX": 0}, {"scaleX": 1}, t, 0.36, "power3.inOut")
    elif kind == "growy":
        ft(sel, {"scaleY": 0}, {"scaleY": 1}, t, 0.5, "power3.out")
    else:
        raise ValueError(kind)


# ---- shot list -----------------------------------------------------------------------------------
# (start, kind, name)   kind: spk (name = layout) | broll | mg | sting      each shot ends where the next starts
SHOTS = [
    (0.0, "broll", "hall"),
    (T("peperiksaan terbesar") - 0.06, "spk", "P"),
    (T("korang dah rasa lega") - 0.1, "broll", "relief"),
    (T("tapi tiba tiba") - 0.06, "spk", "L"),
    (T("apa agaknya") - 0.08, "spk", "P2"),
    (T("beberapa hari lepas") - 0.08, "broll", "phone"),
    (T("di media sosial") + 0.35, "mg", "kronologi"),
    (T("calon yang terlibat") - 0.08, "spk", "R"),
    (T("tapi pada hari ni") - 0.06, "spk", "B"),
    (T("saya nak kita lihat") - 0.08, "spk", "B2"),
    (T("yang pertama") - 0.08, "sting", "s1"),
    (T("paling terjejas") - 0.06, "spk", "L"),
    (T("bayangkan mereka dah") - 0.08, "spk", "R"),
    (T("dah setiap hari") - 0.08, "broll", "study"),
    (T("dan dah mula") - 0.06, "spk", "P"),
    (T("mende ni memang") - 0.06, "broll", "stress"),
    (T("ataupun hilang") + 0.5, "spk", "R"),
    (T("kalau aku gagal") - 0.06, "mg", "selftalk"),
    (T("kita kena faham") - 0.08, "spk", "B"),
    (T("yang kedua") - 0.1, "sting", "s2"),
    (T("ibu bapa pun") - 0.06, "broll", "mother"),
    (T("rasa buntu") - 0.08, "spk", "L"),
    (T("jadual kerja") - 0.1, "broll", "car"),
    (T("kadang kadang tak") - 0.08, "spk", "B"),
    (T("jadi kita") - 0.06, "spk", "B2"),
    (T("yang ketiga") - 0.08, "sting", "s3"),
    (T("akan terkesan juga") - 0.06, "spk", "L"),
    (T("membantu pelajar") - 0.06, "mg", "beban"),
    (T("dan dalam masa") - 0.06, "broll", "teacher"),
    (T("serten keis") - 0.1, "spk", "B2"),
    (T("jangan lupa") - 0.05, "spk", "P"),
    (T("jadi apa yang") - 0.08, "sting", "s4"),
    (T("ibu bapa jadilah") - 0.06, "broll", "listen"),
    (T("dan cikgu kita") - 0.03, "spk", "B"),
    (T("dan kepada calon") - 0.05, "spk", "R"),
    (T("keputusan peperiksaan") - 0.06, "mg", "value"),
    (T("velyu diri") - 0.08, "broll", "sunrise"),
    (T("kalau anda rasa") - 0.06, "spk", "B"),
    (T("perasaan anda sebenarnya") - 0.06, "spk", "B2"),
    (T("tapi jangan hadapinya") - 0.06, "spk", "P"),
    (T("cakaplah dengan") - 0.06, "spk", "R"),
    (T("apa apa pun") - 0.06, "spk", "B"),
]
SHOTS = [(fq(t), k, n) for t, k, n in SHOTS]
ENDS = [s[0] for s in SHOTS[1:]] + [DUR]
for (t0, k, n), t1 in zip(SHOTS, ENDS):
    assert t1 - t0 >= 1.0, (n, t0, t1)


def shot_at(t: float):
    for (t0, k, n), t1 in zip(SHOTS, ENDS):
        if t0 <= t < t1:
            return t0, t1, k, n
    return SHOTS[-1][0], DUR, SHOTS[-1][1], SHOTS[-1][2]


def win(kind: str, name: str, nth: int = 0):
    m = [(t0, t1) for (t0, k, n), t1 in zip(SHOTS, ENDS) if k == kind and n == name]
    return m[nth]


# ---- camera --------------------------------------------------------------------------------------
CAM = {"P": (1.16, 0, -20), "P2": (1.32, 12, 6), "L": (1.06, 215, 0), "R": (1.06, -205, 0),
       "B": (1.03, 0, 0), "B2": (1.09, 0, -8)}
PAN_OFF = {"L": -500, "R": 500}


def segments():
    """Runs of consecutive shots that show the speaker in one layout: [start, end, layout, visible_entry, set_at].
    A stinger covers the screen, so the speaker underneath already sits in the next speaker layout — that change
    is made (instantly) once the stinger is fully in, never as a visible move."""
    lay_of = {}
    for i, (t0, k, n) in enumerate(SHOTS):
        if k == "spk":
            lay_of[i] = n
        elif k == "sting":
            lay_of[i] = next(s[2] for s in SHOTS[i + 1:] if s[1] == "spk")
    segs = []
    for i in sorted(lay_of):
        contiguous = (i - 1) in lay_of
        if segs and contiguous and segs[-1][2] == lay_of[i]:
            segs[-1][1] = ENDS[i]
        else:
            t0, sting = SHOTS[i][0], SHOTS[i][1] == "sting"
            segs.append([t0, ENDS[i], lay_of[i], contiguous and not sting, t0 + 0.06 if sting else max(0, t0 - 0.3)])
    return segs


def camera():
    """Layout moves: the speaker slides aside and a caption panel slides in on the free side (L / R)."""
    pan = {"L": False, "R": False}
    for t0, t1, lay, vis, set_at in segments():
        s, x, y = CAM[lay]
        want = {"L": lay == "L", "R": lay == "R"}
        if vis:                                     # visible move between two speaker layouts
            ts = t0 - 0.35
            to("#cam", {"scale": s, "x": x, "y": y}, ts, 0.5, "power3.inOut")
            for side in "LR":
                if want[side] != pan[side]:
                    to(f"#pan{side}", {"x": -PAN_OFF[side] if want[side] else 0}, ts, 0.5, "power3.inOut")
            SFX.append((ts + 0.08, "swish"))
            settle = t0 + 0.15
        else:                                       # hidden behind an insert: just be there
            ts = set_at
            st("#cam", {"scale": s, "x": x, "y": y}, ts)
            for side in "LR":
                if want[side] != pan[side]:
                    st(f"#pan{side}", {"x": -PAN_OFF[side] if want[side] else 0}, ts)
            settle = max(t0, set_at)
        pan = want
        if t1 - settle > 1.0:                       # slow push while the shot holds (never static)
            to("#cam", {"scale": round(s * (1.025 if lay in "LR" else 1.04), 4)}, settle, t1 - settle - 0.4, "sine.inOut")
    # jump cuts inside a speaker shot: alternate a small punch so the head does not just twitch
    z = 0
    for c in CUTS[:-1]:
        t0, t1, k, n = shot_at(c)
        if k != "spk" or c - t0 < 0.45 or t1 - c < 0.45:
            continue
        z ^= 1
        st("#punch", {"scale": 1.05 if z else 1.0}, fq(c))


# ---- captions ------------------------------------------------------------------------------------
COL = {"L": (46, 340), "R": (706, 334)}     # x, width of the side columns (on the panels)


def cap_layout(t: float) -> str:
    _, _, k, n = shot_at(t)
    return n if (k == "spk" and n in ("L", "R")) else "B"


def side_lines(words):
    """Greedy: short neighbours share a line, long/emphasised words get their own."""
    lines, cur = [], []
    for w in words:
        clean = w["text"].strip('".,?!')
        if cur and not w["emph"] and not cur[-1]["emph"] and sum(len(x["text"]) for x in cur) + len(clean) <= 8:
            cur.append(w)
        else:
            if cur:
                lines.append(cur)
            cur = [w]
    lines.append(cur)
    return lines


def wtext(w, lay="B"):
    """Side columns set emphasised words in the italic serif (lower case); everything else is Anton caps."""
    return w["text"] if (w["emph"] and lay != "B") else w["text"].upper()


def captions_layer():
    SEGS = segments()
    pages = captions.pages()
    for i, p in enumerate(pages):
        lay = cap_layout(p["start"] + 0.05)
        nxt = pages[i + 1]["start"] if i + 1 < len(pages) else DUR
        t0 = fq(max(0, p["start"] - 0.08))
        t1 = fq(min(nxt - 0.08, p["end"] + 0.45)) if nxt - p["end"] > 0.5 else fq(nxt - 0.08)
        # a page never hangs across a layout change
        s0, s1, _, _ = shot_at(p["start"] + 0.05)
        if cap_layout(min(t1, DUR - 0.01) - 0.02) != lay:
            t1 = min(t1, s1)
        pid = f"cp{i}"
        ride = None
        if lay in "LR":
            seg_end = next(g[1] for g in SEGS if g[0] <= p["start"] + 0.05 < g[1])
            if any(g[3] and abs(g[0] - seg_end) < 1e-6 for g in SEGS) and t1 > seg_end - 0.4:
                ride, t1 = seg_end - 0.35, fq(seg_end + 0.15)
        rows = []
        if lay in ("L", "R"):
            x, cw = COL[lay]
            sized = []
            for ln in side_lines(p["words"]):
                emph = ln[0]["emph"]
                text = " ".join(wtext(w, lay) for w in ln)
                size = max(46, fit(text, "serif" if emph else "anton", cw, 176 if emph else 150))
                sized.append((ln, size))
            h = sum(sz * (1.02 if ln[0]["emph"] else 1.0) for ln, sz in sized)
            top = int(min(max(690 - h / 2, 400), 1000 - h))
            for ln, sz in sized:
                spans = "".join(word_span(pid, p, w, lay) for w in ln)
                rows.append(f'<div class="ln" style="font-size:{sz}px">{spans}</div>')
            style = f"top:{top}px;" + (f"left:{x}px;width:{cw + 30}px" if lay == "L" else f"right:{1080 - x - cw}px;width:{cw + 30}px")
        else:
            size, maxw = 84, 850
            while True:
                lines, cur, curw = [], [], 0.0
                for w in p["words"]:
                    ww = tw(wtext(w) + " ", "anton", size)
                    if cur and curw + ww > maxw:
                        lines.append(cur)
                        cur, curw = [], 0.0
                    cur.append(w)
                    curw += ww
                lines.append(cur)
                if len(lines) <= 2 or size <= 60:
                    break
                size -= 6
            for ln in lines:
                rows.append(f'<div class="ln" style="font-size:{size}px">{"".join(word_span(pid, p, w, lay) for w in ln)}</div>')
            style = ""
        BODY.append(f'<div class="cap cap-{lay} clip" id="{pid}" data-start="{t0}" data-duration="{round(t1 - t0, 4)}" '
                    f'data-track-index="30"><div class="cap-in" id="{pid}-in" style="{style}">{"".join(rows)}</div></div>')
        for k, w in enumerate(p["words"]):
            sel = f"#{pid}-w{id(w) % 100000}"
            t = max(t0 + 0.02, w["start"] - 0.06)
            if w["emph"]:
                ft(sel, {"opacity": 0, "scale": 1.55, "rotation": -5 if k % 2 else 5}, {"opacity": 1, "scale": 1, "rotation": 0}, t, 0.3, "back.out(2.2)")
            elif lay == "L":
                ft(sel, {"opacity": 0, "x": -70, "skewX": -10}, {"opacity": 1, "x": 0, "skewX": 0}, t, 0.24)
            elif lay == "R":
                ft(sel, {"opacity": 0, "x": 70, "skewX": 10}, {"opacity": 1, "x": 0, "skewX": 0}, t, 0.24)
            else:
                ft(sel, {"opacity": 0, "y": 38, "scale": 0.84}, {"opacity": 1, "y": 0, "scale": 1}, t, 0.24, "back.out(1.9)")
        if ride is not None:
            to(f"#{pid}-in", {"x": PAN_OFF[lay]}, ride, 0.5, "power3.inOut")
            continue
        out = {"L": {"x": -40}, "R": {"x": 40}}.get(lay, {"y": -18})
        to(f"#{pid}-in", {"opacity": 0, **out}, t1 - 0.09, 0.09, "power2.in")


def word_span(pid, p, w, lay):
    cls = "w e" if w["emph"] else "w"
    return f'<span class="{cls}" id="{pid}-w{id(w) % 100000}">{html.escape(wtext(w, lay))}</span> '


# ---- transitions ---------------------------------------------------------------------------------
_sw = 0


def sweep(t, color=RED, direction=1, vertical=False):
    """A bar wipes across; the screen is fully covered at `t` (the cut underneath happens there)."""
    global _sw
    _sw += 1
    sid = f"sw{_sw}"
    BODY.append(f'<div class="sw clip" id="{sid}" data-start="{fq(t - 0.3)}" data-duration="0.7" data-track-index="{24 + _sw % 2}">'
                f'<div class="sw-b{" v" if vertical else ""}" id="{sid}-a" style="background:{color}"></div>'
                f'<div class="sw-b thin{" v" if vertical else ""}" id="{sid}-b" style="background:{YEL if color != YEL else INK}"></div></div>')
    ax = "yPercent" if vertical else "xPercent"
    d = direction
    ft(f"#{sid}-a", {ax: -125 * d}, {ax: 0}, t - 0.3, 0.3, "power3.in")
    to(f"#{sid}-a", {ax: 125 * d}, t + 0.02, 0.36, "power3.out")
    ft(f"#{sid}-b", {ax: -160 * d}, {ax: 160 * d}, t - 0.22, 0.6, "power3.inOut")
    SFX.append((t - 0.26, "whoosh"))


STING = {
    "s1": ("01", "SIAPA PALING TERKESAN?", "PELAJAR", RED, PAPER),
    "s2": ("02", "BUKAN PELAJAR SAHAJA", "IBU BAPA", RED, PAPER),
    "s3": ("03", "DAN JANGAN LUPA", "CIKGU", RED, PAPER),
    "s4": ("?", "JADI SEKARANG", "APA KITA|BOLEH BUAT", YEL, INK),
}


def stinger(name):
    num, kick, word, bg, fg = STING[name]
    t0, t1 = win("sting", name)
    lines = word.split("|")
    size = min(fit(max(lines, key=len), "anton", 900, 330), 330)
    letters = "".join(
        '<div class="st-ln">' + "".join(f'<span class="st-l" id="{name}-l{li}-{k}">{html.escape(ch) if ch != " " else "&nbsp;"}</span>'
                                        for k, ch in enumerate(ln)) + "</div>" for li, ln in enumerate(lines))
    BODY.append(f'<div class="sting clip" id="{name}" data-start="{fq(t0 - 0.3)}" data-duration="{round(t1 - t0 + 0.68, 4)}" data-track-index="22">'
                f'<div class="st-p" id="{name}-p" style="background:{bg};color:{fg}">'
                f'<div class="st-stripes"></div>'
                f'<div class="st-num" id="{name}-n" style="-webkit-text-stroke:5px {fg}">{num}</div>'
                f'<div class="st-k" id="{name}-k">{kick}</div>'
                f'<div class="st-w" style="font-size:{size}px">{letters}</div>'
                f'<div class="st-bar" id="{name}-b" style="background:{YEL if bg != YEL else RED}"></div>'
                f'</div></div>')
    ft(f"#{name}-p", {"xPercent": -112, "skewX": -8}, {"xPercent": 0, "skewX": 0}, t0 - 0.3, 0.34, "power3.inOut")
    ft(f"#{name}-n", {"x": 260, "opacity": 0}, {"x": 0, "opacity": 0.9}, t0 - 0.12, 0.6)
    A(f"#{name}-k", "left", t0 + 0.02)
    k = 0
    for li, ln in enumerate(lines):
        for c in range(len(ln)):
            ft(f"#{name}-l{li}-{c}", {"opacity": 0, "yPercent": 70, "rotation": 6}, {"opacity": 1, "yPercent": 0, "rotation": 0},
               t0 + 0.08 + k * 0.035, 0.34, "back.out(1.7)")
            k += 1
    A(f"#{name}-b", "growx", t0 + 0.3)
    to(f"#{name}-n", {"x": -70}, t0 + 0.5, max(0.3, t1 - t0 - 0.5), "sine.inOut")
    nk = next((k for (t, k, n) in SHOTS if abs(t - t1) < 1e-6), "spk")
    # onto the speaker: be gone by the shot start (its side captions sit above); onto an insert: wipe at the cut
    to(f"#{name}-p", {"xPercent": 112, "skewX": -8}, t1 - (0.3 if nk == "spk" else 0.04), 0.36, "power3.inOut")
    SFX.append((t0 - 0.28, "whoosh"))
    SFX.append((t0 + 0.12, "hit"))
    SFX.append((t1 - 0.02, "whoosh"))


# ---- B-roll --------------------------------------------------------------------------------------
BROLL_LEN = 5.6     # MAGI-2 clips are 5.2 s @ 25 fps; transcoded 1.08x slower to 30 fps
_z = 0


def labels(fid, items, x=64, y=430, size=118, side="left"):
    """Kinetic labels stacked on a B-roll shot: (text, time[, colour])."""
    out, yy = [], y
    for k, it in enumerate(items):
        text, t = it[0], it[1]
        col = it[2] if len(it) > 2 else "#fff"
        sz = fit(text, "anton", 820, size)
        out.append(f'<div class="lb a" id="{fid}-lb{k}" style="{side}:{x}px;top:{yy}px;font-size:{sz}px;color:{col}">'
                   f'<span class="lb-bar" id="{fid}-lbb{k}"></span>{html.escape(text)}</div>')
        A(f"#{fid}-lb{k}", "left" if side == "left" else "right", t - 0.08)
        A(f"#{fid}-lbb{k}", "growy", t - 0.08)
        SFX.append((t - 0.04, "tick"))
        yy += int(sz * 1.12)
    return "".join(out)


def broll(name, src, extra="", media_start=0.0, enter="sweep", nth=0, kb=(1.0, 1.09), tag=True, sw=(RED, 1, False)):
    global _z
    _z += 1
    t0, t1 = win("broll", name, nth)
    fid = f"b-{name}{nth or ''}"
    dur = round(min(t1 - t0, BROLL_LEN - media_start - 0.04), 4)
    assert t1 - t0 <= BROLL_LEN - media_start + 0.02, (name, t1 - t0)
    BODY.append(f'<div class="fs" id="{fid}" style="z-index:{20 + _z}"><div class="fs-in" id="{fid}-in"><div class="kb" id="{fid}-kb">'
                f'<video class="clip" id="{fid}-v" src="broll/{src}.mp4" muted playsinline data-start="{t0}" data-duration="{dur}" '
                f'data-media-start="{media_start}" data-track-index="{10 + _z % 2}"></video></div>'
                f'<div class="fs-shade"></div>{"<div class=ai-tag>Ilustrasi AI</div>" if tag else ""}{extra}</div></div>')
    st(f"#{fid}", {"opacity": 1}, t0)
    ft(f"#{fid}-kb", {"scale": kb[0]}, {"scale": kb[1]}, t0, t1 - t0, "sine.inOut")
    if enter == "sweep":
        sweep(t0, *sw)
    elif enter == "punch":
        ft(f"#{fid}-in", {"scale": 1.22}, {"scale": 1}, t0, 0.38, "power3.out")
        SFX.append((t0, "hit"))
    nk = next((k for (t, k, n) in SHOTS if abs(t - t1) < 1e-6), "spk")
    if nk == "spk" and t1 < DUR - 0.01:
        to(f"#{fid}-in", {"opacity": 0, "scale": 1.06}, t1 - 0.2, 0.2, "power2.in")
    st(f"#{fid}", {"opacity": 0}, t1)
    return fid, t0, t1


# ---- motion-graphic scenes -----------------------------------------------------------------------
def mg(name, body, sw=(INK, 1, False), exit_fade=True):
    global _z
    _z += 1
    t0, t1 = win("mg", name)
    BODY.append(f'<div class="ins clip" id="m-{name}" data-start="{t0}" data-duration="{round(t1 - t0, 4)}" '
                f'data-track-index="{12 + _z % 2}" style="z-index:{20 + _z}"><div class="mg" id="m-{name}-in">'
                f'<div class="mg-grid"></div><div class="mg-glow" id="m-{name}-glow"></div>{body}</div></div>')
    sweep(t0, *sw)
    ft(f"#m-{name}-glow", {"scale": 0.8, "opacity": 0.5}, {"scale": 1.25, "opacity": 1}, t0, t1 - t0, "sine.inOut")
    nk = next((k for (t, k, n) in SHOTS if abs(t - t1) < 1e-6), "spk")
    if exit_fade and nk == "spk":                  # fade back onto the speaker; hard cut into another insert
        to(f"#m-{name}-in", {"opacity": 0, "scale": 1.05}, t1 - 0.2, 0.2, "power2.in")
    return t0, t1


def chip(text, eid, cls=""):
    return f'<div class="chip a {cls}" id="{eid}">{html.escape(text)}</div>'


def scene_kronologi():
    t0, t1 = win("mg", "kronologi")
    subj = [("Matematik", "matematik"), ("Sejarah", "sejarah"), ("Biologi", "biologi"),
            ("Perniagaan", "perniagaan"), ("Sains", "sains"), ("Fizik", "fizik")]
    tiles = "".join(f'<div class="tile a" id="kr-t{i}" style="left:{80 + (i % 3) * 315}px;top:{985 + (i // 3) * 138}px">'
                    f'<span class="tnum">{i + 1}</span>{s}</div>' for i, (s, _) in enumerate(subj))
    body = f"""
      <div class="head">{chip("Kronologi", "kr-c")}<div class="h1 a" id="kr-h">APA YANG BERLAKU?</div></div>
      <svg class="abs" style="left:136px;top:470px" width="20" height="330" viewBox="0 0 20 330">
        <path id="kr-rail" d="M10 0V330" stroke="{RED}" stroke-width="8" stroke-linecap="round" fill="none" stroke-dasharray="330" stroke-dashoffset="330"/></svg>
      <div class="node a" id="kr-n1" style="top:440px"><div class="date"><b>1</b><i>DIS</i></div>
        <div class="ntext"><span class="who">Kementerian Pendidikan</span><span class="what">Sahkan siasatan<br/>sedang dijalankan</span></div></div>
      <div class="node a" id="kr-n2" style="top:660px"><div class="date"><b>2</b><i>DIS</i></div>
        <div class="ntext"><span class="who">Lembaga Peperiksaan</span><span class="what">Umum subjek<br/>yang terjejas</span></div></div>
      <div class="six a" id="kr-six"><div class="odo"><div class="odo-s" id="kr-odo">0<br/>1<br/>2<br/>3<br/>4<br/>5<br/>6</div></div>
        <span>SUBJEK<br/>TERJEJAS</span></div>
      {tiles}"""
    mg("kronologi", body)
    A("#kr-c", "pop", t0 + 0.12)
    A("#kr-h", "rise", t0 + 0.18)
    s1, s2 = T("pada satu disember"), T("pada dua disember")
    A("#kr-n1", "left", s1 - 0.1)
    SFX.append((s1, "hit"))
    ft("#kr-rail", {"strokeDashoffset": 330}, {"strokeDashoffset": 0}, s1 + 0.3, s2 - s1 - 0.3, "power2.inOut")
    A("#kr-n2", "left", s2 - 0.1)
    SFX.append((s2, "hit"))
    A("#kr-six", "rise", T("enam subjek") - 0.12)
    for i, (_, tok) in enumerate(subj):
        t = T(tok, after=s2) - 0.1
        A(f"#kr-t{i}", "pop", t)
        to("#kr-odo", {"y": -(i + 1) * 150}, t, 0.28, "power3.out")
        SFX.append((t + 0.04, "tick"))


def scene_selftalk():
    t0, t1 = win("mg", "selftalk")
    b = [("Kalau aku <em>gagal</em> yang seterusnya ni… macam mana?", "kalau aku gagal", "l", 330),
         ("Aku dah buat yang <em>terbaik</em> dah hari tu.", "aku dah buat", "r", 690),
         ("Kenapa <em>aku</em> pula yang kena tanggung semua ni?", "kenapa aku pula", "l", 965)]
    body = f'<div class="head">{chip("Dalam kepala mereka", "st-c")}</div>'
    body += '<div class="rings">' + "".join(f'<i id="st-r{i}"></i>' for i in range(6)) + '</div>'
    for i, (txt, _, side, y) in enumerate(b):
        body += f'<div class="bub {side}{" hot" if i == 2 else ""} a" id="st-b{i}" style="top:{y}px"><span>{txt}</span><u></u></div>'
    mg("selftalk", body)
    A("#st-c", "pop", t0 + 0.1)
    for i in range(6):
        ft(f"#st-r{i}", {"scale": 0.2, "opacity": 0.55}, {"scale": 1.5, "opacity": 0}, t0 + 0.3 + i * 0.85, 3.0, "power1.out")
    for i, (_, tok, side, _) in enumerate(b):
        t = max(T(tok) - 0.1, t0 + 0.2)
        ft(f"#st-b{i}", {"opacity": 0, "scale": 0.6, "rotation": -6 if side == "l" else 6, "y": 40},
           {"opacity": 1, "scale": 1, "rotation": -2 if side == "l" else 2, "y": 0}, t, 0.4, "back.out(1.8)")
        SFX.append((t + 0.05, "pop"))
        if i:
            to(f"#st-b{i - 1}", {"opacity": 0.45, "scale": 0.94}, t, 0.35, "power2.out")


def scene_beban():
    t0, t1 = win("mg", "beban")
    rows = [("Bantu pelajar ulang persediaan", "membantu pelajar"), ("Buat kelas tambahan", "buat kelas tambahan"),
            ("Urus emosi pelajar", "urus emosi pelajar"), ("Jawab persoalan ibu bapa", "berhadapan dengan")]
    body = f'<div class="head">{chip("Beban cikgu", "bb-c")}<div class="h1 a" id="bb-h">CIKGU<br/>PERLU…</div></div>'
    for i, (txt, _) in enumerate(rows):
        body += (f'<div class="row a" id="bb-r{i}" style="top:{520 + i * 162}px"><span class="tick" id="bb-k{i}">'
                 f'<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="{PAPER}" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'
                 f'<span>{txt}</span></div>')
    body += '<div class="load"><span class="load-l">BEBAN</span><div class="load-t"><div class="load-f" id="bb-f"></div></div></div>'
    mg("beban", body, sw=(INK, -1, False))
    A("#bb-c", "pop", t0 + 0.1)
    A("#bb-h", "rise", t0 + 0.15)
    for i, (_, tok) in enumerate(rows):
        t = max(T(tok, after=t0 - 0.2) - 0.1, t0 + 0.3)
        A(f"#bb-r{i}", "right", t)
        A(f"#bb-k{i}", "pop", t + 0.18)
        to("#bb-f", {"scaleX": (i + 1) / 4, "backgroundColor": [YEL, "#FFB000", "#FF6A1A", RED][i]}, t, 0.5, "power3.out")
        SFX.append((t + 0.05, "tick"))


def scene_value():
    t0, t1 = win("mg", "value")
    body = f"""
      <div class="vl a" id="vl-1" style="top:250px">KEPUTUSAN</div>
      <div class="vl a" id="vl-2" style="top:420px">PEPERIKSAAN</div>
      <div class="vl-tag a" id="vl-3" style="top:640px"><span>MEMANG PENTING.</span></div>
      <div class="vl-neq a" id="vl-4">≠</div>
      <div class="vl sm a" id="vl-5" style="top:880px">TAPI BUKAN</div>
      <div class="vl red a" id="vl-6" style="top:1000px">UKURAN</div>
      <div class="vl sm a" id="vl-7" style="top:1215px">KESELURUHAN…</div>"""
    mg("value", body, sw=(YEL, 1, True), exit_fade=False)
    A("#vl-1", "left", t0 + 0.08)
    A("#vl-2", "right", T("peperiksaan", after=t0) - 0.08)
    A("#vl-3", "stamp", T("penting", after=t0) - 0.1)
    tb = T("tapi ia bukanlah")
    A("#vl-4", "pop", tb - 0.05)
    A("#vl-5", "rise", tb - 0.05)
    A("#vl-6", "stamp", T("ukuran", after=tb) - 0.08)
    A("#vl-7", "rise", T("keseluruhan", after=tb) - 0.08)
    to("#vl-1, #vl-2, #vl-3", {"opacity": 0.35}, tb, 0.4, "power2.out")


# ---- headroom overlays on the speaker (wide layouts only) ----------------------------------------
_ov = 0


def overlay(t0, t1, body, hold=False):
    """Headroom graphic. Ends with a short fade unless `hold` (last card) or something covers it first."""
    global _ov
    _ov += 1
    oid = f"ov{_ov}"
    BODY.append(f'<div class="ov clip" id="{oid}" data-start="{fq(t0)}" data-duration="{round(fq(t1) - fq(t0), 4)}" '
                f'data-track-index="{4 + _ov % 2}"><div class="ov-in" id="{oid}-in">{body}</div></div>')
    if not hold:
        to(f"#{oid}-in", {"opacity": 0, "y": -24}, fq(t1) - 0.2, 0.2, "power2.in")
    return oid


def overlays():
    # o1 — not about law or blame
    t0, t1 = SHOTS[8][0], SHOTS[9][0]
    overlay(t0, t1, f"""<div class="kick a" id="o1-k" style="left:70px;top:170px">HARI NI BUKAN PASAL</div>
      <div class="big a" id="o1-a" style="left:66px;top:222px;font-size:128px">UNDANG-UNDANG<s id="o1-as"></s></div>
      <div class="big a" id="o1-b" style="left:66px;top:356px;font-size:128px">SIAPA SALAH<s id="o1-bs"></s></div>""")
    A("#o1-k", "left", T("saya tak nak cakap") - 0.05)
    A("#o1-a", "left", T("undang undang") - 0.1)
    A("#o1-as", "growx", T("undang undang", end=True) + 0.05)
    A("#o1-b", "left", T("siapa yang patut") - 0.1)
    A("#o1-bs", "growx", T("dipersalahkan", end=True) - 0.1)
    # o2 — the thesis
    t0, t1 = SHOTS[9][0], SHOTS[10][0]
    overlay(t0 + 0.4, t1 + 0.26, f"""<div class="kick a" id="o2-k" style="left:70px;top:150px">KESAN TERHADAP</div>
      <div class="big a" id="o2-a" style="left:66px;top:196px;font-size:150px">KESIHATAN</div>
      <div class="big a" id="o2-b" style="left:66px;top:336px;font-size:150px;color:{PAPER}"><span class="hl" id="o2-h" style="background:{RED}"></span><span class="rel">MENTAL</span></div>""")
    A("#o2-k", "left", T("kesannya terhadap") - 0.05)
    A("#o2-a", "rise", T("kesihatan mental") - 0.1)
    A("#o2-b", "fade", T("mental", after=T("kesihatan mental")) - 0.1)
    A("#o2-h", "growx", T("mental", after=T("kesihatan mental")) - 0.1)
    SFX.append((T("mental", after=T("kesihatan mental")), "hit"))
    # stamp on the push-in: "ULANG BALIK"
    t0, t1 = win("spk", "P", 1)
    overlay(T("tiba tiba kena") - 0.1, t1, f'<div class="stampbox a" id="o3-s" style="left:170px;top:190px">ULANG BALIK</div>')
    A("#o3-s", "stamp", T("ulang balik") - 0.08)
    # o4 — resilience differs
    t0, t1 = win("spk", "B", 1)
    hs = [110, 250, 170, 300, 70]
    bars = "".join(f'<i class="bar a" id="o4-b{i}" style="left:{74 + i * 92}px;height:{h}px;background:{RED if i == 4 else INK}"></i>' for i, h in enumerate(hs))
    overlay(t0 + 0.3, t1 + 0.26, f"""<div class="kick a" id="o4-k" style="left:560px;top:190px">DAYA TAHAN EMOSI</div>
      <div class="barbox">{bars}</div>
      <div class="big a" id="o4-t" style="left:556px;top:236px;font-size:128px;color:{RED}">TAK<br/>SAMA.</div>""")
    tb = T("daya tahan emosi")
    A("#o4-k", "right", tb - 0.1)
    for i in range(5):
        A(f"#o4-b{i}", "growy", tb + i * 0.09)
    A("#o4-t", "stamp", T("yang sama", after=tb) - 0.08)
    # o5 — parents' pressure becomes the child's
    t0, t1 = win("spk", "B", 2)
    overlay(t0 + 0.3, t1 - 0.2, f"""<div class="pill a" id="o5-a" style="left:66px;top:200px;background:{INK};color:{PAPER}">TEKANAN<br/>IBU BAPA</div>
      <svg class="abs" style="left:470px;top:262px" width="150" height="80" viewBox="0 0 150 80"><path id="o5-ar" d="M6 40H130M100 12l34 28-34 28" stroke="{RED}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="230" stroke-dashoffset="230"/></svg>
      <div class="pill a" id="o5-b" style="left:636px;top:200px;background:{RED};color:{PAPER}">TEKANAN<br/>ANAK</div>""")
    A("#o5-a", "pop", T("tekanan ibu bapa") - 0.1)
    ft("#o5-ar", {"strokeDashoffset": 230}, {"strokeDashoffset": 0}, T("menambahkan lagi") - 0.05, 0.6, "power3.inOut")
    A("#o5-b", "stamp", T("tekanan", after=T("menambahkan lagi")) - 0.08)
    # o6 — avoid
    t0, t1 = win("spk", "B2", 1)
    cross = f'<svg class="x" viewBox="0 0 24 24"><path d="M5 5l14 14M19 5L5 19" stroke="{RED}" stroke-width="4.5" stroke-linecap="round"/></svg>'
    overlay(t0 + 0.3, t1 + 0.26, f"""<div class="chipd a" id="o6-k" style="left:70px;top:150px">ELAKKAN</div>
      <div class="big a" id="o6-a" style="left:66px;top:226px;font-size:112px">{cross}TERLALU MENDESAK</div>
      <div class="big a" id="o6-b" style="left:66px;top:344px;font-size:100px">{cross}MEMBANDING-BANDING</div>""")
    A("#o6-k", "pop", T("elakkan") - 0.1)
    A("#o6-a", "left", T("terlalu mendesak") - 0.1)
    A("#o6-b", "left", T("membandingkan") - 0.1)
    # o7 — burnout
    t0, t1 = win("spk", "B2", 2)
    overlay(t0 + 0.15, t1 + 0.55, f"""<div class="kick a" id="o7-k" style="left:70px;top:118px">BOLEH SAMPAI TAHAP</div>
      <div class="big a" id="o7-a" style="left:66px;top:166px;font-size:236px;color:{RED}">BURNOUT</div>
      <div class="batt a" id="o7-bt"><i id="o7-f"></i></div>""")
    A("#o7-k", "left", T("boleh sampai tahap") - 0.05)
    A("#o7-bt", "pop", T("boleh sampai tahap") + 0.05)
    to("#o7-f", {"scaleX": 0.08, "backgroundColor": RED}, T("boleh sampai tahap") + 0.1, 0.7, "power2.inOut")
    A("#o7-a", "stamp", T("bernaut") - 0.08)
    # o8 — teachers: support + space
    t0, t1 = win("spk", "B", 3)
    overlay(t0 + 0.25, t1 - 0.2, f"""<div class="chipd a" id="o8-k" style="left:70px;top:150px">CIKGU</div>
      <div class="big a" id="o8-a" style="left:66px;top:220px;font-size:150px">SOKONGAN</div>
      <div class="big a" id="o8-b" style="left:66px;top:362px;font-size:150px;color:{RED}">+ RUANG</div>""")
    A("#o8-k", "pop", T("dan cikgu kita") + 0.05)
    A("#o8-a", "left", T("sokongan") - 0.1)
    A("#o8-b", "left", T("ruang", after=T("sokongan")) - 0.1)
    # o9 — these feelings are normal
    t0, t1 = win("spk", "B", 4)
    feel = [("KECEWA", "kecewa"), ("PENAT", "penat"), ("MARAH", "marah")]
    xs, fs = 66, []
    for i, (txt, _) in enumerate(feel):
        w = tw(txt, "anton", 92) + 56
        fs.append(f'<div class="tag a" id="o9-t{i}" style="left:{int(xs)}px;top:190px">{txt}</div>')
        xs += w + 18
    overlay(t0 + 0.25, t1 - 0.2, "".join(fs) + f'<div class="big a" id="o9-n" style="left:66px;top:328px;font-size:150px">'
            f'<span class="hl" id="o9-h" style="background:{YEL}"></span><span class="rel">= NORMAL</span></div>')
    for i, (_, tok) in enumerate(feel):
        A(f"#o9-t{i}", "pop", T(tok, after=t0) - 0.1)
        SFX.append((T(tok, after=t0), "tick"))
    A("#o9-n", "fade", T("normal") - 0.1)
    A("#o9-h", "growx", T("normal") - 0.1)
    # o10 — valid
    t0, t1 = win("spk", "B2", 3)
    overlay(t0 + 0.1, t1 + 0.5, f"""<div class="kick a" id="o10-k" style="left:70px;top:116px">PERASAAN ANDA</div>
      <div class="big a" id="o10-a" style="left:66px;top:166px;font-size:250px;color:{RED}">VALID.</div>""")
    A("#o10-k", "left", T("perasaan anda sebenarnya") - 0.02)
    A("#o10-a", "stamp", T("valid") - 0.08)
    # end lockup
    t0, t1 = win("spk", "B", 5)
    overlay(t0 + 0.3, DUR, f"""<div class="big a" id="oe-a" style="left:66px;top:130px;font-size:200px">TAKE <span style="color:{RED}">CARE.</span></div>
      <div class="endsub a" id="oe-b" style="left:0;width:1080px;top:1400px;text-align:center"><span class="endpill"><span class="hl" id="oe-h" style="background:{YEL}"></span><span class="rel">Kongsi pada yang perlukan.</span></span></div>""", hold=True)
    A("#oe-a", "stamp", T("teik ker") - 0.08)
    A("#oe-b", "fade", T("teik ker", end=True) + 0.6)
    A("#oe-h", "growx", T("teik ker", end=True) + 0.6)


# ---- hook, "BOCOR" hit ---------------------------------------------------------------------------
def hook():
    t1 = SHOTS[1][0]
    BODY.append(f"""<div class="hook clip" id="hook" data-start="0" data-duration="{t1 + 0.1}" data-track-index="20"><div class="hook-in" id="hook-in">
      <div class="hk-k" id="hk-k">SPM · DISEMBER</div>
      <div class="hk-1" id="hk-1">SOALAN</div>
      <div class="hk-2" id="hk-2">SPM</div>
      <div class="hk-3 a" id="hk-3">BOCOR.</div>
      <div class="hk-4 a" id="hk-4">KENA ULANG</div>
      <div class="hk-5 a" id="hk-5">Apa jadi pada <b>mental</b> pelajar?</div>
    </div></div>""")
    ft("#hk-1", {"x": -40}, {"x": 0}, 0, 0.5)
    ft("#hk-2", {"x": 40}, {"x": 0}, 0, 0.5)
    ft("#hk-3", {"opacity": 0, "scale": 2.6, "rotation": -12}, {"opacity": 1, "scale": 1, "rotation": -4}, 0.3, 0.26, "power4.out")
    SFX.append((0.0, "riser0"))
    SFX.append((0.5, "boom"))
    ft("#hook-in", {"x": -14}, {"x": 0}, 0.55, 0.3, "elastic.out(1.4,0.25)")
    ft("#hk-4", {"opacity": 0, "scale": 2.0, "rotation": 14}, {"opacity": 1, "scale": 1, "rotation": 5}, 1.25, 0.24, "power4.out")
    SFX.append((1.45, "hit"))
    A("#hk-5", "rise", 1.75)
    to("#hook-in", {"scale": 1.25, "opacity": 0}, t1 - 0.16, 0.2, "power3.in")


def bocor_hit():
    t = T("bocor") - 0.02
    BODY.append(f'<div class="flash clip" id="fl1" data-start="{fq(t - 0.05)}" data-duration="0.6" data-track-index="26"><div class="flash-in" id="fl1-in"></div></div>')
    ft("#fl1-in", {"opacity": 0.75}, {"opacity": 0}, t, 0.45, "power2.out")
    for k, dx in enumerate([-16, 14, -10, 7, -3, 0]):
        to("#shake", {"x": dx}, t + k * 0.045, 0.045, "power1.inOut")
    tape = " ".join(["SOALAN BOCOR ·"] * 8)
    t1 = SHOTS[4][0]
    BODY.append(f'<div class="tapes clip" id="tp" data-start="{fq(t - 0.1)}" data-duration="{round(t1 - t + 0.1, 3)}" data-track-index="6">'
                f'<div class="tape" id="tp-a" style="top:150px;transform:rotate(-5deg)"><span id="tp-as">{tape}</span></div>'
                f'<div class="tape y" id="tp-b" style="top:300px;transform:rotate(3deg)"><span id="tp-bs">{tape}</span></div></div>')
    ft("#tp-a", {"xPercent": -110}, {"xPercent": 0}, t - 0.05, 0.4, "power3.out")
    ft("#tp-b", {"xPercent": 110}, {"xPercent": 0}, t + 0.05, 0.4, "power3.out")
    ft("#tp-as", {"x": 0}, {"x": -260}, t, t1 - t, "sine.inOut")
    ft("#tp-bs", {"x": -260}, {"x": 0}, t, t1 - t, "sine.inOut")
    to("#tp-a", {"xPercent": 110}, t1 - 0.3, 0.3, "power3.in")
    to("#tp-b", {"xPercent": -110}, t1 - 0.3, 0.3, "power3.in")
    SFX.append((t, "boom"))


# ---- assemble ------------------------------------------------------------------------------------
def build():
    camera()
    hook()
    # B-roll
    broll("hall", "01_hall", enter="none", kb=(1.04, 1.16), tag=True)
    fid, t0, t1 = "b-relief", *win("broll", "relief")
    broll("relief", "02_relief", media_start=2.6, sw=(PAPER, -1, False),
          extra=labels("b-relief", [("LEGA.", T("lega"))], y=520, size=260))
    bocor_hit()
    tb = win("broll", "phone")[0]
    broll("phone", "03_phone", sw=(RED, 1, True),
          extra=labels("b-phone", [("DAKWAAN", T("dakwaan"), YEL), ("KEBOCORAN", T("kebocoran")), ("SOALAN SPM", T("soalan es pi em", after=tb)),
                                   ("TULAR", T("tu lah"), RED)], y=330, size=150))
    scene_kronologi()
    stinger("s1")
    broll("study", "04_study", sw=(INK, 1, False),
          extra=labels("b-study", [("SETIAP HARI", T("setiap hari")), ("STAY UP", T("stei ap"), YEL), ("STUDY", T("stadi"))], y=250, size=150))
    ts = win("broll", "stress")[0]
    broll("stress", "05_stress", sw=(RED, -1, False),
          extra=labels("b-stress", [("TEKANAN", T("tekanan", after=ts)), ("KECEWA", T("kekecewaan", after=ts)),
                                    ("ANXIOUS", T("engshes"), YEL), ("HILANG MOTIVASI", T("hilang motivasi"), RED)], y=250, size=150))
    scene_selftalk()
    stinger("s2")
    tm = win("broll", "mother")[0]
    broll("mother", "06_mother", enter="none",
          extra=labels("b-mother", [("RISAU", T("risau")), ("KECEWA", T("kecewa", after=tm), YEL)], y=270, size=170))
    tc = win("broll", "car")[0]
    broll("car", "07_car", sw=(INK, 1, True),
          extra=labels("b-car", [("JADUAL KERJA", T("jadual kerja")), ("TRANSPORT", T("transport"), YEL), ("KEWANGAN", T("kewangan"))], y=250, size=140))
    stinger("s3")
    scene_beban()
    tt = win("broll", "teacher")[0]
    broll("teacher", "08_teacher", enter="punch",
          extra=labels("b-teacher", [("TEKANAN", T("tekanan", after=tt)), ("KELETIHAN", T("keletihan"), YEL), ("KECEWA", T("kecewaan", after=tt))], y=250, size=150))
    stinger("s4")
    tl = win("broll", "listen")[0]
    broll("listen", "09_listen", enter="none",
          extra=labels("b-listen", [("TEMPAT ANAK", T("jadilah tempat")), ("BERCERITA", T("bercerita"), YEL)], y=250, size=150)
          + f'<div class="lb neg a" id="b-listen-neg" style="left:64px;top:640px;font-size:92px">BUKAN TEMPAT TERTEKAN<s id="b-listen-negs"></s></div>')
    A("#b-listen-neg", "left", T("bukan tempat") - 0.08)
    A("#b-listen-negs", "growx", T("tertekan", after=tl) - 0.05)
    scene_value()
    tv = win("broll", "sunrise")[0]
    broll("sunrise", "10_sunrise", enter="none", kb=(1.08, 1.0),
          extra=f'<div class="neq a" id="b-sun-neq">≠</div>'
          + labels("b-sunrise", [("NILAI DIRI ANDA", T("velyu diri")), ("MASA DEPAN ANDA", T("masa depan", after=tv), YEL)], x=64, y=560, size=128))
    A("#b-sun-neq", "pop", tv + 0.05)
    overlays()
    captions_layer()

    fonts = "".join(f'@font-face{{font-family:"{fam}";src:url("fonts/{f}.woff2") format("woff2");font-weight:{w};font-style:{s};font-display:block;}}'
                    for fam, f, w, s in [("Anton", "Anton-400", 400, "normal"), ("Plus Jakarta Sans", "PlusJakartaSans-500", 500, "normal"),
                                         ("Plus Jakarta Sans", "PlusJakartaSans-700", 700, "normal"), ("Plus Jakarta Sans", "PlusJakartaSans-800", 800, "normal"),
                                         ("Instrument Serif", "InstrumentSerif-400i", 400, "italic")])
    css = CSS
    for k, v in {"$INK": INK, "$PAPER": PAPER, "$RED": RED, "$YEL": YEL, "$DEEP": DEEP, "$GREY": GREY}.items():
        css = css.replace(k, v)
    page = f"""<!doctype html>
<html lang="ms">
<head>
<meta charset="utf-8" />
<style>
{fonts}
{css}
</style>
</head>
<body>
<div id="stage" data-composition-id="bocor-soalan" data-start="0" data-duration="{round(DUR - 0.0005, 4)}" data-fps="{FPS}" data-width="1080" data-height="1920">
  <div id="cam"><div id="shake"><div id="punch">
    <video id="bg-video" src="input-video.mp4" muted playsinline data-start="0" data-duration="{DUR}" data-track-index="1"></video>
  </div></div></div>
  <audio id="source-audio" src="input-video.mp4" data-start="0" data-duration="{DUR}" data-track-index="40" data-volume="1"></audio>
  <div class="vig"></div>
  <div class="pan" id="panL"><i></i><b></b></div>
  <div class="pan" id="panR"><i></i><b></b></div>
  {chr(10).join(BODY)}
  <script src="vendor/gsap.min.js"></script>
  <script>
  (function () {{
    const tl = window.gsap.timeline({{ paused: true }});
    {(chr(10) + '    ').join(J)}
    window.__timelines = window.__timelines || {{}};
    window.__timelines["bocor-soalan"] = tl;
  }})();
  </script>
</div>
</body>
</html>
"""
    (PUB / "index.html").write_text(page)
    (W / "sfx_events.json").write_text(json.dumps(sorted((round(t, 3), k) for t, k in SFX), indent=0))
    (W / "shots.json").write_text(json.dumps([{"start": t0, "end": t1, "kind": k, "name": n} for (t0, k, n), t1 in zip(SHOTS, ENDS)], indent=1))
    print(f"DUR {DUR}s · {len(SHOTS)} shots · {len(J)} timeline statements · {len(SFX)} sfx events")


CSS = """
* { box-sizing:border-box; }
html, body { margin:0; padding:0; width:100%; height:100%; overflow:hidden; background:#000; font-family:"Plus Jakarta Sans", sans-serif; }
#stage { position:relative; width:1080px; height:1920px; overflow:hidden; background:$INK; }
#cam, #shake, #punch { position:absolute; left:0; top:0; width:1080px; height:1920px; transform-origin:540px 864px; }
#bg-video { position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; }
.vig { position:absolute; inset:0; pointer-events:none;
  background:linear-gradient(180deg, rgba(0,0,0,0) 0%, rgba(0,0,0,0) 62%, rgba(0,0,0,.38) 80%, rgba(0,0,0,.55) 100%); }
.a { opacity:0; }
.abs { position:absolute; }
.rel { position:relative; }

/* ---------- captions ---------- */
.cap { position:absolute; left:0; top:0; width:1080px; height:1920px; z-index:90; pointer-events:none; }
.cap-in { position:absolute; }
.cap .ln { font-family:"Anton", sans-serif; line-height:1.0; white-space:nowrap; letter-spacing:.005em; }
.cap .w { display:inline-block; opacity:0; transform-origin:50% 60%; }
.cap .w.e { font-family:"Instrument Serif", serif; font-style:italic; letter-spacing:-.01em; }
.cap-L .ln, .cap-R .ln { color:$PAPER; margin-bottom:6px; -webkit-text-stroke:10px $INK; paint-order:stroke fill; }
.cap-L .w.e, .cap-R .w.e { color:$YEL; }
.pan { position:absolute; top:0; width:470px; height:1920px; z-index:8; pointer-events:none; }
.pan i, .pan b { position:absolute; inset:0; display:block; }
.pan i { background:$RED; }
.pan b { background:$INK; background-image:repeating-linear-gradient(0deg, rgba(255,255,255,.04) 0 2px, transparent 2px 96px); }
#panL { left:-500px; }   /* parked off-screen; GSAP x:+500 brings it in */
#panL b { clip-path:polygon(0 0, 440px 0, 400px 100%, 0 100%); }
#panL i { clip-path:polygon(0 0, 454px 0, 414px 100%, 0 100%); }
#panR { right:-500px; }
#panR b { clip-path:polygon(30px 0, 100% 0, 100% 100%, 70px 100%); }
#panR i { clip-path:polygon(16px 0, 100% 0, 100% 100%, 56px 100%); }
.cap-R .cap-in { text-align:right; }
.cap-R .ln { direction:ltr; }
.cap-B .cap-in { left:95px; width:850px; bottom:420px; text-align:center; }
.cap-B .ln { color:#fff; -webkit-text-stroke:12px $INK; paint-order:stroke fill; margin-top:2px;
  text-shadow:0 6px 0 rgba(0,0,0,.55); }
.cap-B .w.e { color:$YEL; font-family:"Anton", sans-serif; font-style:normal; letter-spacing:.005em; }

/* ---------- transitions ---------- */
.sw { position:absolute; inset:0; z-index:70; overflow:hidden; pointer-events:none; }
.sw-b { position:absolute; left:-240px; top:-60px; width:1560px; height:2040px; transform:skewX(-9deg); }
.sw-b.thin { width:130px; left:475px; }
.sw-b.v { left:-60px; top:-240px; width:1200px; height:2400px; transform:skewY(-5deg); }
.sw-b.thin.v { height:150px; top:885px; width:1200px; }
.sting { position:absolute; inset:0; z-index:60; overflow:hidden; pointer-events:none; }
.st-p { position:absolute; left:-140px; top:0; width:1360px; height:1920px; }
.st-stripes { position:absolute; inset:0; opacity:.13;
  background:repeating-linear-gradient(-45deg, rgba(0,0,0,.9) 0 26px, transparent 26px 78px); }
.st-num { position:absolute; left:190px; top:230px; font:400 560px/0.9 "Anton"; color:transparent; opacity:.9; }
.st-k { position:absolute; left:204px; top:800px; font:800 46px/1 "Plus Jakarta Sans"; letter-spacing:.14em; opacity:0; }
.st-w { position:absolute; left:196px; top:860px; font-family:"Anton"; line-height:.98; white-space:nowrap; }
.st-ln { display:block; }
.st-l { display:inline-block; opacity:0; transform-origin:50% 100%; }
.st-bar { position:absolute; left:204px; top:1240px; width:520px; height:22px; transform-origin:left center; transform:scaleX(0); }
#s4 .st-bar { top:1330px; }
#s4 .st-num { left:700px; top:120px; }
.flash { position:absolute; inset:0; z-index:75; pointer-events:none; }
.flash-in { position:absolute; inset:0; background:$RED; opacity:0; mix-blend-mode:screen; }
.tapes { position:absolute; inset:0; z-index:12; overflow:hidden; pointer-events:none; }
.tape { position:absolute; left:-200px; width:1500px; height:96px; background:$RED; color:$PAPER; overflow:hidden; white-space:nowrap;
  font:400 66px/100px "Anton"; letter-spacing:.06em; box-shadow:0 10px 30px rgba(0,0,0,.35); }
.tape.y { background:$YEL; color:$INK; }
.tape span { display:inline-block; padding-left:40px; }

/* ---------- hook ---------- */
.hook { position:absolute; inset:0; z-index:50; pointer-events:none; }
.hook-in { position:absolute; inset:0; transform-origin:50% 40%; }
.hk-k { position:absolute; left:70px; top:250px; font:800 40px/1 "Plus Jakarta Sans"; letter-spacing:.2em; color:$YEL; }
.hk-1 { position:absolute; left:62px; top:300px; font:400 296px/1 "Anton"; color:#fff; text-shadow:0 10px 0 rgba(0,0,0,.45); }
.hk-2 { position:absolute; left:62px; top:570px; font:400 296px/1 "Anton"; color:#fff; text-shadow:0 10px 0 rgba(0,0,0,.45); }
.hk-3 { position:absolute; left:50px; top:850px; font:400 330px/1 "Anton"; color:$PAPER; background:$RED; padding:6px 34px 0; transform-origin:30% 50%;
  box-shadow:0 26px 60px rgba(0,0,0,.5); }
.hk-4 { position:absolute; right:34px; top:612px; font:400 84px/1 "Anton"; color:$YEL; border:10px solid $YEL; padding:14px 26px 6px; border-radius:14px;
  background:rgba(11,11,15,.72); }
.hk-5 { position:absolute; left:70px; top:1215px; font:800 50px/1.1 "Plus Jakarta Sans"; color:#fff; background:$INK; padding:14px 22px; }
.hk-5 b { color:$YEL; }

/* ---------- full-screen inserts ---------- */
.fs { position:absolute; inset:0; opacity:0; overflow:hidden; pointer-events:none; }
.fs-in, .kb { position:absolute; inset:0; overflow:hidden; transform-origin:50% 45%; }
.kb video { position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; }
.fs-shade { position:absolute; inset:0; background:linear-gradient(180deg, rgba(0,0,0,.42) 0%, rgba(0,0,0,.12) 30%, rgba(0,0,0,.05) 55%, rgba(0,0,0,.55) 80%, rgba(0,0,0,.7) 100%),
  linear-gradient(90deg, rgba(0,0,0,.4) 0%, rgba(0,0,0,0) 60%); }
.ai-tag { position:absolute; right:40px; top:150px; font:700 24px/1 "Plus Jakarta Sans"; letter-spacing:.1em; text-transform:uppercase;
  color:rgba(255,255,255,.92); background:rgba(0,0,0,.45); padding:9px 14px 8px; border-radius:8px; }
.lb { position:absolute; font-family:"Anton"; line-height:1.05; white-space:nowrap; padding-left:30px; text-shadow:0 6px 0 rgba(0,0,0,.5), 0 0 30px rgba(0,0,0,.45); }
.lb-bar { position:absolute; left:0; top:8%; width:12px; height:80%; background:$RED; transform-origin:top center; transform:scaleY(0); }
.lb.neg { color:rgba(255,255,255,.82); padding-left:30px; }
.lb.neg s, .big s { position:absolute; left:-1%; top:50%; width:102%; height:14px; background:$RED; transform-origin:left center; transform:scaleX(0); text-decoration:none; }
.neq { position:absolute; left:64px; top:330px; font:400 260px/0.8 "Anton"; color:$RED; text-shadow:0 8px 0 rgba(0,0,0,.4); }
.ins { position:absolute; inset:0; overflow:hidden; pointer-events:none; }
.mg { position:absolute; inset:0; background:$DEEP; color:$PAPER; transform-origin:50% 45%; overflow:hidden; }
.mg-grid { position:absolute; inset:0; opacity:.5; background:
  repeating-linear-gradient(0deg, rgba(255,255,255,.045) 0 2px, transparent 2px 96px),
  repeating-linear-gradient(90deg, rgba(255,255,255,.045) 0 2px, transparent 2px 96px); }
.mg-glow { position:absolute; left:340px; top:-260px; width:1100px; height:1100px; border-radius:50%;
  background:radial-gradient(closest-side, rgba(229,38,43,.38), rgba(229,38,43,0)); }
.head { position:absolute; left:80px; top:170px; width:920px; }
.chip { display:inline-block; font:800 32px/1 "Plus Jakarta Sans"; letter-spacing:.14em; text-transform:uppercase; background:$RED; color:$PAPER; padding:13px 22px 11px; }
.h1 { font:400 118px/0.98 "Anton"; margin-top:22px; letter-spacing:.005em; }
.node { position:absolute; left:80px; width:920px; display:flex; align-items:center; gap:34px; }
.date { flex:none; width:150px; height:170px; background:$RED; color:$PAPER; display:flex; flex-direction:column; align-items:center; justify-content:center; }
.date b { font:400 108px/0.9 "Anton"; }
.date i { font:800 30px/1 "Plus Jakarta Sans"; font-style:normal; letter-spacing:.16em; margin-top:4px; }
.ntext { display:flex; flex-direction:column; gap:8px; }
.who { font:800 30px/1 "Plus Jakarta Sans"; letter-spacing:.1em; text-transform:uppercase; color:$YEL; }
.what { font:800 50px/1.08 "Plus Jakarta Sans"; }
.six { position:absolute; left:80px; top:850px; display:flex; align-items:center; gap:22px; font:400 50px/1 "Anton"; letter-spacing:.03em; color:$YEL; }
.odo { width:92px; height:150px; overflow:hidden; background:$YEL; color:$INK; }
.odo-s { font:400 150px/150px "Anton"; text-align:center; }
.tile { position:absolute; width:292px; height:120px; background:$PAPER; color:$INK; font:800 37px/1 "Plus Jakarta Sans"; display:flex; align-items:center; gap:14px; padding:0 18px; }
.tnum { flex:none; width:46px; height:46px; background:$RED; color:$PAPER; font:400 32px/46px "Anton"; text-align:center; }
.rings { position:absolute; left:540px; top:800px; }
.rings i { position:absolute; left:-520px; top:-520px; width:1040px; height:1040px; border-radius:50%; border:5px solid rgba(229,38,43,.6); opacity:0; }
.bub { position:absolute; max-width:860px; background:$PAPER; color:$INK; font:800 66px/1.14 "Plus Jakarta Sans"; padding:38px 44px; border-radius:40px; }
.bub.l { left:70px; transform-origin:0% 100%; border-bottom-left-radius:6px; }
.bub.r { right:70px; transform-origin:100% 100%; border-bottom-right-radius:6px; }
.bub.hot { background:$RED; color:$PAPER; }
.bub em { font-family:"Instrument Serif"; font-style:italic; font-weight:400; font-size:1.25em; line-height:.8; color:$RED; }
.bub.hot em { color:$YEL; }
.row { position:absolute; left:80px; width:920px; height:136px; background:$PAPER; color:$INK; display:flex; align-items:center; gap:24px; padding:0 26px;
  font:800 46px/1.1 "Plus Jakarta Sans"; }
.tick { flex:none; width:66px; height:66px; background:$RED; display:inline-flex; align-items:center; justify-content:center; opacity:0; }
.tick svg { width:46px; height:46px; }
.load { position:absolute; left:80px; top:1200px; width:920px; display:flex; align-items:center; gap:24px; }
.load-l { font:400 54px/1 "Anton"; letter-spacing:.06em; color:$PAPER; }
.load-t { flex:1; height:44px; background:rgba(255,255,255,.14); overflow:hidden; }
.load-f { width:100%; height:100%; background:$YEL; transform-origin:left center; transform:scaleX(0); }
.vl { position:absolute; left:70px; font:400 176px/1 "Anton"; white-space:nowrap; }
.vl.sm { font-size:104px; color:rgba(244,237,224,.85); }
.vl.red { font-size:176px; color:$PAPER; background:$RED; padding:4px 26px 0; }
.vl-tag { position:absolute; left:70px; }
.vl-tag span { display:inline-block; font:400 100px/1 "Anton"; color:$INK; background:$YEL; padding:10px 24px 2px; transform:rotate(-3deg); }
.vl-neq { position:absolute; right:70px; top:830px; font:400 420px/0.8 "Anton"; color:$RED; }

/* ---------- headroom overlays ---------- */
.ov { position:absolute; inset:0; z-index:10; pointer-events:none; }
.ov-in { position:absolute; inset:0; }
.kick { position:absolute; font:800 34px/1 "Plus Jakarta Sans"; letter-spacing:.16em; color:$INK; white-space:nowrap; }
.big { position:absolute; font-family:"Anton"; line-height:1.0; color:$INK; white-space:nowrap; }
.big .x { width:.7em; height:.7em; margin-right:.12em; vertical-align:-.04em; }
.hl { position:absolute; left:-14px; right:-14px; top:6%; bottom:2%; transform-origin:left center; transform:scaleX(0); }
.stampbox { position:absolute; font:400 132px/1 "Anton"; color:$RED; border:12px solid $RED; padding:16px 30px 4px; border-radius:16px; transform:rotate(-6deg);
  background:rgba(244,237,224,.9); white-space:nowrap; }
.barbox { position:absolute; left:0; top:190px; width:540px; height:300px; }
.bar { position:absolute; bottom:0; width:70px; transform-origin:bottom center; transform:scaleY(0); opacity:1; }
.pill { position:absolute; width:392px; font:400 76px/1.0 "Anton"; padding:26px 28px 16px; }
.chipd { position:absolute; font:800 34px/1 "Plus Jakarta Sans"; letter-spacing:.16em; background:$RED; color:$PAPER; padding:13px 22px 11px; }
.batt { position:absolute; left:590px; top:104px; width:124px; height:56px; border:8px solid $INK; border-radius:10px; padding:6px; }
.batt::after { content:""; position:absolute; right:-20px; top:9px; width:10px; height:22px; background:$INK; border-radius:0 6px 6px 0; }
.batt i { display:block; width:100%; height:100%; background:#2FBF71; transform-origin:left center; }
.tag { position:absolute; font:400 92px/1 "Anton"; background:$INK; color:$PAPER; padding:14px 28px 4px; }
.endsub { position:absolute; font:800 50px/1.2 "Plus Jakarta Sans"; color:$INK; white-space:nowrap; }
.endpill { position:relative; display:inline-block; padding:6px 10px; }
"""

if __name__ == "__main__":
    build()
