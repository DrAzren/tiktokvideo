"""ASTROAWANI_SHORT_04 storyboard — builds comp/index.html.

"Sejauh mana peluang pemulihan itu, daripada segi tempoh rawatan, keperluan ubat dan juga risiko penyakit?":
semua orang yang ada penyakit mental ada illness trajectory dia -> 01 kemurungan (mild: tak bagi ubat pun;
moderate to severe: antidepressant, 2 hingga 6 minggu) -> 02 anxiety (terapi) -> 03 bipolar (mania / kemurungan,
mood stabilizer) -> 04 skizofrenia (antipsikotik, jangka masa sangat panjang; WHO: 1 daripada 3 pulih sepenuhnya).
Every graphic is anchored to the word it illustrates (ids are 'ISLAND:index' from aligned.json).

Source (AWANI Pagi, 1920x1080 @ 25; source frames are pts*25):
  host single ............ to 12409     wide two-shot .......... 12410-12718   (question; the answer's first words)
  Dr Azren single ........ 12719-       station wipe ........... 12963-12984   (inside a dropped phrase: never in the cut)
  station split screen ... 12985-14397  (Dr Azren in a window at source x 109-602, y 207-856, archive footage right)
  station wipe ........... 14398-14419  (under the kinetic card "mungkin lebih lama dia punya pemulihan tu,")
  wide two-shot .......... 14420-14570  Dr Azren single ........ 14571-15846
  wide two-shot .......... 15847-16247  Dr Azren single ........ 16248-
In the split screen and in the two-shots only Dr Azren is shown, in a framed window with the graphics panel below;
the archive footage, the strap (source y 878-950) and the logo (x 1530-1762, y 90-202) stay out of frame throughout.

    python storyboard.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tvalhijrah" / "pipeline"))
import kit  # noqa: E402
from kit import CYAN, FPS, INK, MUTED, RED, SERIF, WHITE, YELLOW, Comp, qf  # noqa: E402

# ---- layouts for this source -------------------------------------------------------------------------------
QWIN = (60, 610, 960, 620, 40)
SWIN = (140, 44, 800, 806, 40)
kit.LAYOUTS.update({
    "aw_med":    {"win": (0, 0, 1080, 1920, 0), "face": (395, 880), "s": 1.60},
    "aw_med2":   {"win": (0, 0, 1080, 1920, 0), "face": (400, 912), "s": 1.72},
    "aw_split":  {"win": (0, 0, 1080, 850, 0), "face": (590, 362), "s": 1.05},
    "aw_split2": {"win": (0, 0, 1080, 850, 0), "face": (585, 372), "s": 1.12},
    # question card window: the host in his single (shows source x 410-1370, y 35-655) ...
    "aw_qhs":    {"win": QWIN, "face": (520, 265), "s": 1.0, "fixed": (930, 300)},
    # ... the host out of the wide two-shot (source x 1122-1722, y 278-666) ...
    "aw_qh":     {"win": QWIN, "face": (528, 270), "s": 1.6, "fixed": (1452, 447)},
    # ... and Dr Azren out of the same two-shot as the answer starts (source x 189-789, y 243-631)
    "aw_qd":     {"win": QWIN, "face": (440, 280), "s": 1.6, "fixed": (464, 418)},
    # the station's split screen cropped onto Dr Azren's window (source x 116-596, y 214-697 / x 131-581, y 218-671)
    "aw_st":     {"win": SWIN, "face": (400, 330), "s": 1.667, "fixed": (356, 412)},
    "aw_st2":    {"win": SWIN, "face": (400, 345), "s": 1.78, "fixed": (356, 412)},
    # Dr Azren out of the wide two-shot, same framed window (source x 231-696, y 226-695 / x 247-681, y 230-668)
    "aw_tw":     {"win": SWIN, "face": (400, 330), "s": 1.72, "fixed": (464, 418)},
    "aw_tw2":    {"win": SWIN, "face": (400, 345), "s": 1.84, "fixed": (464, 418)},
})
kit.CHROME.update({"aw_med": (1, 1, 0, 0, 1), "aw_med2": (1, 1, 0, 0, 1), "aw_split": (0, 0, 0, 1, 1), "aw_split2": (0, 0, 0, 1, 1),
                   **{k: (0, 0, 1, 0, 1) for k in ("aw_qhs", "aw_qh", "aw_qd", "aw_st", "aw_st2", "aw_tw", "aw_tw2")}})

c = Comp(HERE, "awani-s04")
for f in ("face_dr0.json", "face_dr1.json", "face_dr2.json"):       # his three single shots, tracked on the source
    c.face_track(f)
c.network(seed=41)
T, TE = c.t, c.te
LEAD = 0.10                                  # graphics start this early so the motion lands on the word
# scrims for this source: solid a little further down at the top (the source's top edge sits at y ~290-330),
# and opaque from y 1650 at the foot (the strap lands at y 1660+ in the full-bleed layouts)
c.add("", f"""
#scrimTop{{background:linear-gradient(180deg,{INK} 0%,{INK} 54%,rgba(7,18,38,.8) 60%,rgba(7,18,38,.35) 69%,rgba(7,18,38,0) 78%);}}
#scrimBot{{top:1440px;height:480px;background:linear-gradient(180deg,rgba(7,18,38,0) 0%,rgba(7,18,38,.7) 28%,{INK} 43%,{INK} 100%);}}
""")


def rng_out(wid: str) -> float:
    """Cut time of the first frame of the range a word sits in (a cut frame)."""
    return qf(c.edl["ranges"][c.w(wid)["range"]]["out"])


def src_frame(f: int) -> float:
    """Cut time at which source frame f (a camera change in the source) is first on screen; a change that
    falls inside a cut lands on the next range's first frame."""
    for r in c.edl["ranges"]:
        a, b = round(r["start"] * FPS), round(r["end"] * FPS)
        if f < b:
            return qf((round(r["out"] * FPS) + max(0, f - a)) / FPS)
    raise ValueError(f)


def pop(sel: str, t: float) -> str:
    return f"tl.fromTo('{sel}', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.34, ease:'back.out(2)', transformOrigin:'0% 50%'}}, {qf(t)});"


def rise(sel: str, t: float, y: int = 30, d: float = 0.4) -> str:
    return f"tl.fromTo('{sel}', {{opacity:0, y:{y}}}, {{opacity:1, y:0, duration:{d}, ease:'power3.out'}}, {qf(t)});"


def slide(sel: str, t: float, x: int = 36) -> str:
    return f"tl.fromTo('{sel}', {{opacity:0, x:{x}}}, {{opacity:1, x:0, duration:0.38, ease:'power3.out'}}, {qf(t)});"


def punch(sel: str, t: float) -> str:
    return f"tl.fromTo('{sel}', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.3, ease:'back.out(2.2)'}}, {qf(t)});"


# ---- beats (cut time). Camera changes are the first frame of the new shot in cut.mp4. ----------------
t_win = qf(1.1)                              # the hook title holds the first second on its own
t_h2 = src_frame(12410)                      # host: his single -> the wide two-shot ("daripada segi tempoh rawatan")
t_ans = rng_out("D1:2")                      # "kalau kita tengok ..."  the answer starts, still in the card window
t_dr = src_frame(12719)                      # -> Dr Azren's single                                   -> full
t_st = rng_out("D1b:3")                      # "ada dia punya illness trajectory"  -> station split screen: framed window
t_d3 = rng_out("D3:0")                       # "Contoh macam kemurungan."
t_d4 = rng_out("D4:0")                       # "Kalau mild itu ringan ..."
t_d5 = rng_out("D5:2")                       # "Kalau macam moderate to severe tu ..."
t_d6 = rng_out("D6:0")                       # "Sebab ubat antidepressant ni ..."
t_d7 = rng_out("D7:0")                       # "Dan kalau macam severe tu,"
t_ins = rng_out("D7:5")                      # "mungkin lebih lama dia punya pemulihan tu,"  -> kinetic card (covers the wipe)
t_tw = rng_out("D7:16")                      # "kalau kemurungan."                  -> the wide two-shot: framed window
t_ax = rng_out("D8:0")                       # "Kalau anxiety pula ..."
t_dr2 = src_frame(14571)                     # -> Dr Azren's single (inside "kepada terapi.")          -> split
t_d9 = rng_out("D9:0")                       # "Dan ada juga patient-patient anxiety ..."
t_d10 = rng_out("D10:2")                     # "Kalau macam bipolar ni pula ..."                       -> full
t_d11 = rng_out("D11:1")                     # "di mana dia gembira yang berlebih-lebihan ..."         -> split
t_d12 = rng_out("D12:0")                     # "Lepas tu bila dah sampai tahap tu ..."
t_d13 = rng_out("D13:5")                     # "Kita kena bagi ubat mood stabilizer"
t_tw2 = src_frame(15847)                     # -> the wide two-shot (inside "mood stabilizer")         -> framed window
t_d15 = rng_out("D15:0")                     # "Kalau skizofrenia pula,"
t_dr3 = src_frame(16248)                     # -> Dr Azren's single (inside "psikosis,")               -> full
t_d16 = rng_out("D16:0")                     # "Antipsikotik untuk kita bantu mereka ..."              -> split
t_d17 = rng_out("D17:0")                     # "Dan selalunya kalau skizofrenia ni ..."                -> full
t_d18 = rng_out("D18:0")                     # "Tapi kalau kita tengok data dan statistik ..."         -> split
# end card over the held last frame; never later than the last speech frame + 1 (the hold frames are not retouched)
t_fin = min(qf(c.speech_end + 0.12), qf(c.edl["ranges"][-1]["out"] + c.edl["ranges"][-1]["end"] - c.edl["ranges"][-1]["start"]))
END = c.dur
# the second wipe (source frames 14398-14419) must sit wholly under the kinetic card; the first is never in the cut
assert t_ins <= src_frame(14398) and src_frame(14420) <= t_tw, (t_ins, src_frame(14398), src_frame(14420), t_tw)
assert not any(round(r["start"] * FPS) < 12985 and round(r["end"] * FPS) > 12963 for r in c.edl["ranges"]), "wipe 1 in the cut"


def alternate(keys: list, t_a: float, t_b: float, a: str, b: str) -> None:
    """Jump cuts inside (t_a, t_b): alternate two framings, but never twice inside 2.5 s (reads as a twitch)."""
    last, name = t_a, a
    for r0, r1 in zip(c.edl["ranges"], c.edl["ranges"][1:]):
        t = qf(r1["out"])
        if not (t_a < t < t_b) or abs(r1["wav_start"] - r0["wav_end"]) < 0.05 or t - last < 2.5 or t_b - t < 1.6:
            continue
        name = b if name == a else a
        keys.append((t, name, "cut"))
        last = t


keys = [(0, "off", "cut"), (t_win, "aw_qhs", "cut"), (t_h2, "aw_qh", "cut"), (t_ans, "aw_qd", "cut"), (t_dr, "aw_med", "cut")]
alternate(keys, t_dr, t_st, "aw_med", "aw_med2")
keys.append((t_st, "aw_st", "cut"))
alternate(keys, t_st, t_ins, "aw_st", "aw_st2")
keys += [(t_ins, "off", "cut"), (t_tw, "aw_tw", "cut"), (t_dr2, "aw_split", "cut")]
alternate(keys, t_dr2, t_d10, "aw_split", "aw_split2")
keys.append((t_d10, "aw_med", "cut"))
alternate(keys, t_d10, t_d11, "aw_med", "aw_med2")
keys.append((t_d11, "aw_split", "cut"))
alternate(keys, t_d11, t_tw2, "aw_split", "aw_split2")
keys.append((t_tw2, "aw_tw", "cut"))
alternate(keys, t_tw2, t_dr3, "aw_tw", "aw_tw2")
keys.append((t_dr3, "aw_med2", "cut"))
alternate(keys, t_dr3, t_d16, "aw_med2", "aw_med")
keys.append((t_d16, "aw_split", "cut"))
alternate(keys, t_d16, t_d17, "aw_split", "aw_split2")
keys.append((t_d17, "aw_med", "cut"))
alternate(keys, t_d17, t_d18, "aw_med", "aw_med2")
keys.append((t_d18, "aw_split2", "cut"))
alternate(keys, t_d18, t_fin, "aw_split2", "aw_split")
keys.append((t_fin, "off", "cut"))
keys.sort(key=lambda k: k[0])
c.cam(keys)
c.js(f"tl.fromTo('#win', {{opacity:0}}, {{opacity:1, duration:0.35, ease:'power2.out'}}, {t_win});")

# where do the source's top edge, the strap and the station logo land while each layout is up?
top, strap, logo = -9999.0, 9999.0, 9999.0
for i, k in enumerate(keys):
    L = kit.LAYOUTS[k[1]]
    if "fixed" in L:
        continue
    t1 = keys[i + 1][0] if i + 1 < len(keys) else END
    t = k[0]
    while t < t1:
        f = c.face(t)
        if f is None:                        # a sample that falls between two ranges' frame-rounded edges
            t += 0.1
            continue
        fx, fy = f
        s = L["s"] * (1 + 0.035 * (t - k[0]) / max(t1 - k[0], 1e-3))
        if k[1].startswith("aw_med"):
            top, strap = max(top, L["face"][1] - fy * s), min(strap, L["face"][1] + (878 - fy) * s)
        else:
            top, strap = max(top, 290 + L["face"][1] - fy * s), min(strap, 1650 + L["face"][1] + (878 - fy) * s - 850)
        logo = min(logo, L["face"][0] + (1530 - fx) * s - L["win"][2])
        t += 0.1
print(f"full-bleed: source top edge at most y={top:.0f} (scrim solid to 346); strap/window margin {strap - 1650:.0f} px; "
      f"logo {logo:.0f} px outside the right edge")

# ---- captions -------------------------------------------------------------------------------------------
Y, C = "y", "c"
marks = {
    "H1:8": C, "H1:11": Y, "H1:12": Y, "H2:6": C, "H2:7": C, "H2:8": C, "H2:9": C, "H2:12": Y, "H2:13": Y,
    "D1:11": C, "D1:12": C, "D1:13": C, "D1:14": C, "D1:16": Y, "D1:20": Y, "D1:21": Y,
    "D1b:6": Y, "D1b:7": Y, "D2:1": C, "D2:4": Y, "D2:8": C,
    "D3:2": Y, "D3:11": C, "D3:17": Y, "D3:25": C, "D3:26": C, "D3:28": C,
    "D4:1": C, "D4:3": Y, "D4:7": Y, "D4:8": Y, "D4:9": Y, "D4:14": C, "D4:15": C, "D4:16": C, "D4:17": C, "D4:20": C,
    "D5:4": C, "D5:6": C, "D5:12": Y, "D5:16": C, "D5:21": Y,
    "D6:2": C, "D6:6": Y, "D6:15": Y, "D6:19": C, "D6:20": C, "D6:24": Y, "D6:25": Y, "D6:26": Y, "D6:27": Y,
    "D7:3": C, "D7:17": C,
    "D8:1": Y, "D8:6": C, "D8:8": Y, "D8:9": Y, "D8:16": C, "D8:17": C, "D8:21": C, "D8:22": C, "D8:24": C, "D8:29": C, "D8:33": Y,
    "D9:4": C, "D9:7": Y, "D9:8": Y,
    "D10:4": Y, "D10:11": C, "D10:12": C, "D10:29": Y, "D10:30": Y,
    "D11:4": C, "D11:6": Y, "D11:9": C, "D11:12": Y, "D11:13": C, "D11:16": Y, "D11:17": C, "D11:20": Y, "D11:25": Y,
    "D12:7": C, "D12:12": Y, "D12:15": C, "D12:17": C, "D12:19": Y, "D12:22": Y,
    "D13:10": Y, "D13:11": Y, "D13:16": C, "D13:17": Y, "D13:18": Y, "D13:19": Y,
    "D14:3": C, "D14:4": C, "D14:11": Y, "D14:12": Y, "D14:15": C, "D14:16": C,
    "D15:1": Y, "D15:11": Y, "D15:14": C, "D15:15": C, "D15:21": Y,
    "D16:0": Y, "D16:5": C, "D16:6": C, "D16:13": Y, "D16:19": C, "D16:21": C,
    "D17:4": C, "D17:12": Y, "D17:13": Y,
    "D18:4": C, "D18:6": C, "D18:13": C, "D18:16": Y, "D18:17": Y, "D18:18": Y, "D18:25": C, "D18:27": Y, "D18:28": Y,
}
# a new caption page on every jump cut, plus the phrase starts inside the longer ranges
breaks = {next(w["id"] for w in c.words if w["range"] == n) for n in range(len(c.edl["ranges"]))}
breaks |= {"D2:2", "D3:6", "D5:21", "D6:4", "D10:13", "D10:16", "D14:6", "D15:17", "D17:9", "D18:13"}
# ... minus the cuts that would strand one or two words on a page of their own
breaks -= {"H2:13", "D2:4", "D15:15", "D1b:6", "D3:11", "D3:17", "D6:2", "D6:12", "D6:18", "D7:1", "D8:1", "D10:24", "D10:29", "D11:9", "D13:9", "D14:2", "D15:18", "D17:3", "D18:4"}
pages = c.captions(
    spans=[(0, t_dr, "q"), (t_dr, t_st, "top"), (t_st, t_ins, "seam"), (t_ins, t_tw, None), (t_tw, t_d10, "seam"),
           (t_d10, t_d11, "top"), (t_d11, t_dr3, "seam"), (t_dr3, t_d16, "top"), (t_d16, t_d17, "seam"),
           (t_d17, t_d18, "top"), (t_d18, t_fin, "seam"), (t_fin, END, None)],
    marks=marks, breaks=breaks,
)

# ====================================================================================================
# 1. QUESTION CARD  (hook title -> one framed window: the host asks, Dr Azren starts answering)
# ====================================================================================================
c.add(f"""
<div id="qc" class="abs" style="inset:0;visibility:hidden">
  <div id="qc-top" class="abs" style="left:60px;top:176px;width:960px;display:flex;justify-content:space-between;align-items:center">
    <span class="credit">AWANI Pagi · Astro AWANI</span>
  </div>
  <div id="qc-title" class="abs" style="left:60px;top:254px;width:960px;transform-origin:0% 50%">
    <div class="qt1">Sejauh mana</div>
    <div class="qt1">peluang</div>
    <div class="qt2"><span class="qhl" id="qc-hl">pemulihan itu<i id="qc-ul"></i></span><span class="qm">?</span></div>
  </div>
  <div id="qc-host" class="abs tag" style="left:84px;top:1160px;opacity:0">Ikhwan Zafran <b>· Penyampai</b></div>
  <div id="qc-dr" class="abs tag" style="left:84px;top:1160px;opacity:0">Dr Azren <b>· Doktor Psikiatri</b></div>
</div>
""", f"""
.credit{{font-weight:700;font-size:25px;letter-spacing:.06em;color:{MUTED};text-transform:uppercase;white-space:nowrap;}}
.qt1{{font-weight:800;font-size:84px;line-height:1.07;letter-spacing:-.03em;white-space:nowrap;}}
.qt2{{font-weight:800;font-size:84px;line-height:1.1;letter-spacing:-.03em;margin-top:2px;white-space:nowrap;}}
.qhl{{font-family:{SERIF};font-style:italic;font-weight:400;font-size:116px;letter-spacing:-.02em;color:{YELLOW};position:relative;display:inline-block;padding:0 4px;}}
.qhl i{{position:absolute;left:0;right:0;bottom:8px;height:7px;border-radius:4px;background:{YELLOW};transform-origin:left center;}}
.qm{{font-family:{SERIF};font-style:italic;font-weight:400;font-size:116px;color:{YELLOW};}}
.tag{{font-weight:800;font-size:27px;letter-spacing:.02em;padding:9px 18px;border-radius:14px;background:rgba(7,18,38,.82);border:1.5px solid rgba(255,255,255,.16);}}
.tag b{{color:{CYAN};font-weight:700;}}
.ava{{width:96px;height:96px;border-radius:50%;object-fit:cover;border:3px solid {CYAN};box-shadow:0 8px 24px rgba(0,0,0,.4);}}
.by2{{font-weight:800;font-size:44px;letter-spacing:-.01em;margin-top:2px;}} .by2 span{{color:{CYAN};font-weight:700;font-size:34px;}}
""")
c.show("#qc", 0, t_dr, fade_out=0)
t_lift = qf(t_win - 0.3)
c.js(
    f"tl.fromTo('#qc-title', {{y:330, scale:1.0}}, {{y:330, scale:1.04, duration:{t_lift}, ease:'sine.out', transformOrigin:'0% 50%'}}, 0);",
    f"tl.to('#qc-title', {{y:0, scale:1, duration:0.6, ease:'power3.inOut'}}, {t_lift});",
    f"tl.fromTo('#qc-ul', {{scaleX:0}}, {{scaleX:1, duration:0.45, ease:'power3.out'}}, {T('H1:12', LEAD)});",
    f"tl.fromTo('#qc-hl', {{scale:1}}, {{scale:1.07, duration:0.16, ease:'power2.out', yoyo:true, repeat:1, transformOrigin:'50% 80%'}}, {T('H1:12', LEAD)});",
    f"tl.to('#qc-host', {{opacity:1, duration:0.25, ease:'power2.out'}}, {qf(t_win + 0.3)});",
    f"tl.set('#qc-host', {{opacity:0}}, {t_ans});",
    f"tl.set('#qc-dr', {{opacity:1}}, {t_ans});",
    # hand over to the answer: the card clears upward as the picture cuts to Dr Azren's single
    f"tl.to('#qc-top, #qc-title', {{y:-70, opacity:0, duration:0.36, ease:'power3.in', stagger:0.04}}, {qf(t_dr - 0.5)});",
)
c.sfx(t_lift, "whoosh", 0.7)
c.sfx(T("H1:12", LEAD), "tick")
c.sfx(t_ans, "pop", 0.7)
c.sfx(t_dr - 0.4, "whoosh")

# ====================================================================================================
# 2. NAME LOWER-THIRD + THE FOUR ILLNESSES -> SEMUA ORANG YANG ADA PENYAKIT MENTAL   (stack right of the speaker)
# ====================================================================================================
STACK = "left:694px;top:500px;width:352px"
dx = [("D1:11", "Kemurungan"), ("D1:12", "Anxiety"), ("D1:13", "Bipolar"), ("D1:14", "Skizofrenia")]
c.add(f"""
<div id="src" class="abs credit" style="left:60px;top:1712px;font-size:23px;visibility:hidden">Sumber · AWANI Pagi, Astro AWANI</div>
<div id="lt" class="abs" style="left:56px;top:1164px;visibility:hidden">
  <div class="lt-clip"><div id="lt-in" class="lt-in"><i></i><div><div class="lt1">DR AZREN</div><div class="lt2">Doktor Psikiatri</div><div class="lt3">Mental Health Advocate</div></div></div></div>
</div>
<div id="in" class="abs" style="{STACK};visibility:hidden">
  <span class="chip solid" id="in-chip">Pemulihan</span>
  <div class="glass mrow" id="in-0"><div class="m0">Penyakit-penyakit tadi</div>
    {''.join(f'<div class="m1 dxl" id="in-l{i}">{txt}</div>' for i, (_, txt) in enumerate(dx))}</div>
  <div class="glass mrow" id="in-1"><div class="m0">Semua orang yang ada</div><div class="m1">Penyakit <b>mental</b></div></div>
</div>
<div id="bp" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="bp-chip">03 · Bipolar</span>
  <div class="glass krow" id="bp-0"><div class="k0">Kalau macam</div><div class="k1">Bipolar</div></div>
  <div class="glass mrow" id="bp-1"><div class="m1">Berbeza <b>sikit</b></div><div class="m2">daripada kemurungan,<br>anxiety</div></div>
  <div class="glass mrow" id="bp-2"><div class="m0">Dia akan ada</div><div class="m1">Fasa <b>mania</b></div></div>
</div>
<div id="ps" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="ps-chip">04 · Skizofrenia</span>
  <div class="glass mrow" id="ps-0"><div class="m0">Gangguan seperti</div><div class="m1 dxl" id="ps-l0">Halusinasi</div><div class="m1 dxl" id="ps-l1">Delusi</div></div>
  <div class="glass mrow" id="ps-1"><div class="m0">Memerlukan rawatan</div><div class="m1"><b>Antipsikotik</b></div></div>
</div>
<div id="lp" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="lp-chip">04 · Skizofrenia</span>
  <div class="glass krow" id="lp-0"><div class="k0">Selalunya perlukan rawatan</div><div class="k1 sm">Jangka masa<br><b>sangat panjang</b></div></div>
</div>
""", f"""
.lt-clip{{overflow:hidden;border-radius:18px;}}
.lt-in{{display:flex;align-items:stretch;gap:18px;padding:16px 28px 16px 0;background:rgba(7,18,38,.88);border-radius:18px;}}
.lt-in i{{width:9px;border-radius:5px;background:{CYAN};margin-left:0;}}
.lt1{{font-weight:800;font-size:46px;letter-spacing:.02em;line-height:1;}}
.lt2{{font-weight:700;font-size:28px;letter-spacing:.1em;text-transform:uppercase;color:{CYAN};margin-top:8px;}}
.lt3{{font-weight:700;font-size:24px;letter-spacing:.04em;color:{MUTED};margin-top:4px;}}
.mrow{{margin-top:11px;padding:12px 15px 13px;border-radius:20px;opacity:0;}}
.m0{{font-weight:700;font-size:19px;letter-spacing:.08em;text-transform:uppercase;color:{MUTED};white-space:nowrap;}}
.m1{{font-weight:800;font-size:28px;line-height:1.14;letter-spacing:-.01em;white-space:nowrap;}} .m1 b{{color:{YELLOW};font-weight:800;}}
.m2{{font-weight:700;font-size:21px;color:{MUTED};margin-top:3px;white-space:nowrap;line-height:1.22;}}
.krow{{margin-top:12px;padding:13px 15px 15px;border-radius:20px;opacity:0;}}
.k0{{font-weight:700;font-size:20px;letter-spacing:.02em;color:{MUTED};white-space:nowrap;}}
.k1{{font-weight:800;font-size:37px;line-height:1.1;letter-spacing:-.015em;margin-top:4px;white-space:nowrap;}} .k1.sm{{font-size:31px;}}
.k1 b{{color:{YELLOW};font-weight:800;}}
.dxl{{opacity:0;line-height:1.32;}}
.psub{{font-weight:700;font-size:32px;color:{MUTED};opacity:0;white-space:nowrap;}} .psub b{{color:{WHITE};font-weight:800;}}
.fbox{{height:116px;padding:0 22px;border-radius:22px;display:flex;align-items:center;gap:16px;font-weight:800;font-size:30px;line-height:1.16;opacity:0;white-space:nowrap;}}
.fbox b{{color:{YELLOW};font-weight:800;}}
.pill{{display:inline-block;padding:6px 18px 7px;border-radius:14px;background:{YELLOW};color:{INK};font-weight:800;font-size:32px;opacity:0;white-space:nowrap;}}
.tcard{{height:204px;border-radius:26px;padding:20px 24px;opacity:0;}}
.t0{{font-weight:700;font-size:24px;letter-spacing:.08em;text-transform:uppercase;color:{MUTED};white-space:nowrap;}}
.t1{{font-weight:800;font-size:35px;line-height:1.18;letter-spacing:-.015em;margin-top:12px;white-space:nowrap;}} .t1 b{{color:{YELLOW};font-weight:800;}}
.rrow{{display:flex;align-items:center;gap:14px;padding:0 20px;border-radius:20px;font-weight:800;font-size:27px;letter-spacing:-.01em;opacity:0;white-space:nowrap;}}
.rrow i{{flex:none;width:15px;height:15px;border-radius:50%;background:{CYAN};}}
.lvl{{display:flex;align-items:center;justify-content:center;font-weight:800;font-size:40px;letter-spacing:-.02em;padding:0;}}
.big{{font-family:{SERIF};font-style:italic;font-weight:400;color:{YELLOW};line-height:1;white-space:nowrap;}}
.panel{{left:60px;top:1050px;width:960px;height:480px;visibility:hidden;}}
.panel > .chip, #in-chip, #bp-chip, #ps-chip, #lp-chip{{opacity:0;}}
""")
c.show("#src", t_dr, t_fin, fade_in=0.3, fade_out=0)
c.show("#lt", t_dr + 0.6, t_dr + 5.0, fade_out=0)
c.js(f"tl.fromTo('#lt-in', {{xPercent:-104}}, {{xPercent:0, duration:0.55, ease:'power3.out'}}, {qf(t_dr + 0.6)});",
     f"tl.to('#lt-in', {{xPercent:-104, duration:0.4, ease:'power3.in'}}, {qf(t_dr + 4.55)});")
c.show("#in", t_dr + 0.15, t_st, fade_out=0)
c.js(pop("#in-chip", t_dr + 0.15), slide("#in-0", T("D1:10", LEAD)), slide("#in-1", T("D1:16", LEAD)))
c.sfx(t_dr + 0.15, "pop")
for i, (wid, _) in enumerate(dx):
    c.js(f"tl.fromTo('#in-l{i}', {{opacity:0, x:18}}, {{opacity:1, x:0, duration:0.3, ease:'power3.out'}}, {T(wid, LEAD)});")
    c.sfx(T(wid, LEAD), "tick", 0.7)
c.sfx(T("D1:16", LEAD), "pop", 0.8)

# ====================================================================================================
# 3. ILLNESS TRAJECTORY -> PERJALANAN KEHIDUPAN MEREKA BERBEZA-BEZA   (station split screen: framed window)
# ====================================================================================================
lv = [("D3:25", "Mild"), ("D3:26", "Moderate"), ("D3:28", "Severe")]
ml = [("D4:14", "Pengurusan stres", 0, 246, 472), ("D4:16", "Pengurusan emosi", 488, 246, 472), ("D4:20", "Terapi-terapi yang tertentu", 0, 346, 960)]
c.add(f"""
<div id="tr" class="abs panel">
  <span class="chip" id="tr-chip">Penyakit mental</span>
  <div class="abs glass fbox" id="tr-a" style="left:0;top:70px;width:960px;height:112px;font-size:52px;letter-spacing:-.02em"><span>Illness <b>trajectory</b></span></div>
  <div class="abs glass tcard" id="tr-c" style="left:0;top:198px;width:960px;height:150px"><div class="t0">Maksudnya</div><div class="t1">Perjalanan kehidupan mereka <b>berbeza-beza</b></div></div>
  <div class="abs psub" id="tr-b" style="left:4px;top:370px">Berbanding <b>penyakit</b> yang mereka alami</div>
</div>
<div id="km" class="abs panel">
  <span class="chip y" id="km-chip">01 · Kemurungan</span>
  <div class="abs glass fbox" id="km-a" style="left:0;top:70px;width:960px;height:104px;font-size:48px;letter-spacing:-.02em">
    <span>Kemurungan</span><span class="pill" id="km-a1" style="margin-left:auto;font-size:30px">doktor akan nilai mereka</span></div>
  <div class="abs psub" id="km-b" style="left:4px;top:194px">Tahap <b style="color:{YELLOW}">keterukan</b> dia</div>
  {''.join(f'<div class="abs glass tcard lvl" id="km-l{i}" style="left:{i * 325}px;top:252px;width:310px;height:112px">{txt}</div>' for i, (_, txt) in enumerate(lv))}
</div>
<div id="ml" class="abs panel">
  <span class="chip y" id="ml-chip">01 · Kemurungan</span>
  <div class="abs glass fbox" id="ml-a" style="left:0;top:70px;width:960px;height:104px;font-size:48px;letter-spacing:-.02em">
    <span>Mild</span><span style="font-size:30px;color:{MUTED};font-weight:700">itu ringan</span><span class="pill" id="ml-a1" style="margin-left:auto;font-size:30px">doktor tak bagi ubat pun</span></div>
  <div class="abs psub" id="ml-b" style="left:4px;top:194px">Kita hanya <b>ajar</b></div>
  {''.join(f'<div class="abs glass rrow" id="ml-r{i}" style="left:{x}px;top:{y}px;width:{w}px;height:84px;font-size:31px"><i></i>{txt}</div>' for i, (_, txt, x, y, w) in enumerate(ml))}
</div>
<div id="md" class="abs panel">
  <span class="chip y" id="md-chip">01 · Kemurungan</span>
  <div class="abs glass fbox" id="md-a" style="left:0;top:70px;width:960px;height:104px;font-size:40px;letter-spacing:-.02em">
    <span>Moderate to severe</span><span class="pill" id="md-a1" style="margin-left:auto;font-size:29px">ubat antidepressant</span></div>
  <div class="abs glass tcard" id="md-c0" style="left:0;top:190px;width:472px;height:150px"><div class="t0">Untuk bantu mereka</div><div class="t1"><b>Pulih</b></div></div>
  <div class="abs glass tcard" id="md-c1" style="left:488px;top:190px;width:472px;height:150px"><div class="t0">Mereka mestilah</div><div class="t1"><b>Patuh</b> kepada ubat</div></div>
</div>
<div id="ef" class="abs panel">
  <span class="chip y" id="ef-chip">01 · Antidepressant</span>
  <div class="abs glass fbox" id="ef-a" style="left:0;top:70px;width:960px;height:104px;font-size:40px;letter-spacing:-.02em">
    <span>Efek dia</span><span class="pill" id="ef-a1" style="margin-left:auto;font-size:27px;background:{RED};color:{WHITE}">bukanlah ambil terus, terus okey</span></div>
  <div class="abs glass tcard" id="ef-c" style="left:0;top:190px;width:960px;height:150px;display:flex;align-items:center;gap:28px;padding:0 28px">
    <div class="big" id="ef-n" style="font-size:112px">2 <span style="font-size:52px">hingga</span> 6</div>
    <div><div class="t1" style="margin:0;font-size:44px"><b>minggu</b></div><div class="t0" style="margin-top:6px;font-size:22px">Jangka masa panjang sikit</div></div>
  </div>
  <div class="abs psub" id="ef-b" style="left:4px;top:362px">Dan kalau macam <b style="color:{YELLOW}">severe</b> tu,</div>
</div>
""")
c.show("#tr", t_st, t_d3, fade_in=0, fade_out=0.15)
c.js(pop("#tr-chip", t_st + 0.03), rise("#tr-a", T("D1b:6", LEAD)), rise("#tr-c", T("D2:0", LEAD)), rise("#tr-b", T("D2:7", LEAD), 10, 0.3))
c.sfx(t_st, "whoosh", 0.7)
c.sfx(T("D1b:6", LEAD), "hit", 0.8)
c.sfx(T("D2:0", LEAD), "pop", 0.8)
c.sfx(T("D2:7", LEAD), "tick", 0.7)

# ====================================================================================================
# 4. 01 KEMURUNGAN: TAHAP KETERUKAN -> MILD -> MODERATE TO SEVERE -> 2 HINGGA 6 MINGGU
# ====================================================================================================
c.show("#km", t_d3, t_d4, fade_out=0)
c.js(pop("#km-chip", t_d3 + 0.03), rise("#km-a", T("D3:2", LEAD)), punch("#km-a1", T("D3:6", LEAD)), rise("#km-b", T("D3:16", LEAD), 10, 0.3))
c.sfx(T("D3:2", LEAD), "hit", 0.8)
c.sfx(T("D3:6", LEAD), "tick")
c.sfx(T("D3:16", LEAD), "tick", 0.7)
for i, (wid, _) in enumerate(lv):
    c.js(rise(f"#km-l{i}", T(wid, LEAD), 24, 0.32))
    c.sfx(T(wid, LEAD), "pop", 0.8)
c.show("#ml", t_d4, t_d5, fade_in=0, fade_out=0)
c.js(pop("#ml-chip", t_d4 + 0.03), rise("#ml-a", T("D4:1", LEAD)), punch("#ml-a1", T("D4:6", LEAD)), rise("#ml-b", T("D4:11", LEAD), 10, 0.3))
c.sfx(T("D4:1", LEAD), "pop", 0.8)
c.sfx(T("D4:6", LEAD), "hit", 0.8)
for i, (wid, *_r) in enumerate(ml):
    c.js(slide(f"#ml-r{i}", T(wid, LEAD), -36))
    c.sfx(T(wid, LEAD), "tick", 0.8)
c.show("#md", t_d5, t_d6, fade_in=0, fade_out=0)
c.js(pop("#md-chip", t_d5 + 0.03), rise("#md-a", T("D5:4", LEAD)), punch("#md-a1", T("D5:11", LEAD)),
     rise("#md-c0", T("D5:13", LEAD)), rise("#md-c1", T("D5:19", LEAD)))
c.sfx(T("D5:4", LEAD), "pop", 0.8)
c.sfx(T("D5:11", LEAD), "hit", 0.8)
c.sfx(T("D5:13", LEAD), "pop", 0.8)
c.sfx(T("D5:19", LEAD), "pop", 0.8)
c.show("#ef", t_d6, t_ins, fade_in=0, fade_out=0)
c.js(pop("#ef-chip", t_d6 + 0.03), rise("#ef-a", T("D6:4", LEAD)), punch("#ef-a1", T("D6:6", LEAD)),
     rise("#ef-c", T("D6:18", LEAD)), punch("#ef-n", T("D6:24", LEAD)), rise("#ef-b", T("D7:1", LEAD), 10, 0.3))
c.sfx(T("D6:4", LEAD), "pop", 0.8)
c.sfx(T("D6:6", LEAD), "tick")
c.sfx(T("D6:18", LEAD), "pop", 0.7)
c.sfx(T("D6:24", LEAD), "hit", 0.9)
c.sfx(T("D7:1", LEAD), "tick", 0.7)

# ====================================================================================================
# 5. "MUNGKIN LEBIH LAMA DIA PUNYA PEMULIHAN TU,"   (full-screen kinetic card: the station's wipe plays underneath, unseen)
# ====================================================================================================
iw = ["D7:6", "D7:7", "D7:9", "D7:10", "D7:11", "D7:12"]
c.add(f"""
<div id="ins" class="abs" style="inset:0;visibility:hidden">
  <div id="ins-in" class="abs" style="left:60px;top:520px;width:960px">
    <div class="iw0" id="ins-0">mungkin</div>
    <div class="iw1"><span id="ins-1">lebih</span> <span id="ins-2">lama</span></div>
    <div class="iw1"><span id="ins-3">dia</span> <span id="ins-4">punya</span></div>
    <div class="iw1" style="font-size:112px"><span id="ins-5">pemulihan</span> <span id="ins-6">tu,</span></div>
    <i id="ins-bar"></i>
  </div>
</div>
""", f"""
.iw0{{font-family:{SERIF};font-style:italic;font-size:200px;line-height:1;color:{YELLOW};opacity:0;white-space:nowrap;}}
.iw1{{font-weight:800;font-size:128px;line-height:1.08;letter-spacing:-.03em;white-space:nowrap;}}
.iw1 span{{display:inline-block;opacity:0;}}
#ins-bar{{display:block;width:420px;height:10px;border-radius:5px;background:{CYAN};margin-top:34px;transform-origin:left center;}}
""")
c.show("#ins", t_ins, t_tw, fade_in=0, fade_out=0)
c.js(f"tl.fromTo('#ins-0', {{opacity:0, y:46}}, {{opacity:1, y:0, duration:0.3, ease:'power3.out'}}, {qf(t_ins + 0.02)});",
     *[f"tl.fromTo('#ins-{i + 1}', {{opacity:0, y:34}}, {{opacity:1, y:0, duration:0.24, ease:'power3.out'}}, {T(w, 0.06)});" for i, w in enumerate(iw)],
     f"tl.fromTo('#ins-bar', {{scaleX:0}}, {{scaleX:1, duration:{qf(t_tw - t_ins - 0.1)}, ease:'power2.out'}}, {qf(t_ins + 0.05)});",
     f"tl.fromTo('#ins-in', {{scale:1}}, {{scale:1.04, duration:{qf(t_tw - t_ins)}, ease:'sine.out', transformOrigin:'0% 50%'}}, {t_ins});")
c.sfx(t_ins, "whoosh", 0.8)
c.sfx(T("D7:7", 0.06), "hit", 0.7)

# ====================================================================================================
# 6. 02 ANXIETY: LEBIH FOKUS KEPADA TERAPI (two-shot window) -> TERAPI: KITA AJAR MEREKA ... -> UBAT-UBATAN (split)
# ====================================================================================================
tp = [("D8:16", "Pengurusan stres", 0, 192, 472), ("D8:21", "Mengendalikan anxiety", 488, 192, 472),
      ("D8:23", "Mengendalikan panik", 0, 280, 472), ("D8:29", "Bertenang dalam situasi yang genting", 0, 368, 960)]
c.add(f"""
<div id="ax" class="abs panel">
  <span class="chip y" id="ax-chip">02 · Anxiety</span>
  <div class="abs glass fbox" id="ax-a" style="left:0;top:70px;width:960px;height:112px;font-size:52px;letter-spacing:-.02em">
    <span>Anxiety</span><span class="pill" id="ax-a1" style="margin-left:auto;font-size:31px">lebih fokus kepada terapi</span></div>
</div>
<div id="tp" class="abs panel">
  <span class="chip y" id="tp-chip">02 · Anxiety</span>
  <div class="abs glass fbox" id="tp-a" style="left:0;top:70px;width:960px;height:104px;font-size:48px;letter-spacing:-.02em">
    <span>Terapi</span><span class="pill" id="tp-a1" style="margin-left:auto;font-size:30px">kita ajar mereka</span></div>
  {''.join(f'<div class="abs glass rrow" id="tp-r{i}" style="left:{x}px;top:{y}px;width:{w}px;height:76px;font-size:27px"><i></i>{txt}</div>' for i, (_, txt, x, y, w) in enumerate(tp))}
</div>
<div id="ub" class="abs panel">
  <span class="chip y" id="ub-chip">02 · Anxiety</span>
  <div class="abs glass tcard" id="ub-c" style="left:0;top:70px;width:960px;height:150px"><div class="t0">Ada juga patient-patient anxiety</div><div class="t1">Memerlukan <b>rawatan ubat-ubatan</b></div></div>
</div>
""")
c.show("#ax", t_tw, t_dr2, fade_in=0, fade_out=0)
c.js(pop("#ax-chip", t_ax + 0.03), rise("#ax-a", T("D8:1", LEAD)), punch("#ax-a1", T("D8:5", LEAD)))
c.sfx(t_tw, "whoosh", 0.7)
c.sfx(T("D8:1", LEAD), "hit", 0.8)
c.sfx(T("D8:5", LEAD), "tick")
c.show("#tp", t_dr2, t_d9, fade_in=0, fade_out=0)
c.js(f"tl.set('#tp-chip, #tp-a', {{opacity:1}}, {t_dr2});", punch("#tp-a1", T("D8:13", LEAD)))
c.sfx(t_dr2, "whoosh", 0.6)
c.sfx(T("D8:13", LEAD), "tick")
for i, (wid, *_r) in enumerate(tp):
    c.js(slide(f"#tp-r{i}", T(wid, LEAD), -36))
    c.sfx(T(wid, LEAD), "pop", 0.8)
c.show("#ub", t_d9, t_d10, fade_in=0, fade_out=0.15)
c.js(pop("#ub-chip", t_d9 + 0.03), rise("#ub-c", T("D9:1", LEAD)))
c.sfx(T("D9:1", LEAD), "pop", 0.8)

# ====================================================================================================
# 7. 03 BIPOLAR: BERBEZA SIKIT -> FASA MANIA (stack) -> MANIA (split) -> TURUN KE BAWAH, KEMURUNGAN -> MOOD STABILIZER
# ====================================================================================================
mn = [("D11:9", "Tidur jadi terganggu", 0, 182), ("D11:13", "Tenaga berlebih-lebihan", 488, 182),
      ("D11:17", "Idea datang mencurah-curah", 0, 270), ("D11:22", "Rasa macam nak marah", 488, 270)]
c.show("#bp", t_d10, t_d11, fade_out=0.15)
c.js(pop("#bp-chip", t_d10 + 0.03), slide("#bp-0", T("D10:4", LEAD)), slide("#bp-1", T("D10:11", LEAD)), slide("#bp-2", T("D10:24", LEAD)))
c.sfx(t_d10, "whoosh", 0.6)
c.sfx(T("D10:4", LEAD), "hit", 0.8)
c.sfx(T("D10:11", LEAD), "pop", 0.8)
c.sfx(T("D10:24", LEAD), "pop", 0.8)
c.add(f"""
<div id="mn" class="abs panel">
  <span class="chip y" id="mn-chip">03 · Fasa mania</span>
  <div class="abs glass fbox" id="mn-a" style="left:0;top:70px;width:960px;height:96px;font-size:40px;letter-spacing:-.02em"><span>Gembira yang <b>berlebih-lebihan</b></span></div>
  {''.join(f'<div class="abs glass rrow" id="mn-r{i}" style="left:{x}px;top:{y}px;width:472px;height:76px;font-size:25px"><i></i>{txt}</div>' for i, (_, txt, x, y) in enumerate(mn))}
</div>
<div id="dn" class="abs panel">
  <span class="chip y" id="dn-chip">03 · Bipolar</span>
  <div class="abs glass tcard" id="dn-c0" style="left:0;top:70px;width:472px;height:130px;padding:16px 24px"><div class="t0">Fasa</div><div class="t1" style="margin-top:6px;font-size:44px"><b>Mania</b></div></div>
  <div class="abs psub" id="dn-b" style="left:4px;top:224px;font-size:30px">Tiba-tiba dalam <b>satu fasa</b> tu</div>
  <div class="abs" id="dn-w" style="left:488px;top:70px;width:472px;height:130px">
    <div class="glass tcard" id="dn-c1" style="width:472px;height:130px;padding:16px 24px;border-color:rgba(45,212,240,.55)"><div class="t0" id="dn-t0">Dia turun ke bawah</div><div class="t1" style="margin-top:6px;font-size:44px"><b style="color:{CYAN}">Kemurungan</b></div></div>
  </div>
  <div class="abs" style="left:4px;top:296px"><span class="pill" id="dn-m" style="font-size:34px">Itu bipolar</span></div>
</div>
<div id="ms" class="abs panel">
  <span class="chip y" id="ms-chip">03 · Bipolar</span>
  <div class="abs glass fbox" id="ms-a" style="left:0;top:70px;width:960px;height:104px;font-size:40px;letter-spacing:-.02em">
    <span>Kita kena bagi ubat</span><span class="pill" id="ms-a1" style="margin-left:auto;font-size:31px">mood stabilizer</span></div>
  <div class="abs glass tcard" id="ms-c0" style="left:0;top:190px;width:472px;height:170px"><div class="t0">Untuk menstabilkan</div><div class="t1"><b>Dua pola</b><br>emosi dia</div></div>
  <div class="abs glass tcard" id="ms-c1" style="left:488px;top:190px;width:472px;height:170px"><div class="t0">Diperlukan untuk</div><div class="t1">Jangka masa<br><b>lebih panjang</b></div></div>
  <div class="abs psub" id="ms-b" style="left:4px;top:382px">dan <b style="color:{YELLOW}">follow up</b></div>
</div>
<div id="sk" class="abs panel">
  <span class="chip y" id="sk-chip">04 · Skizofrenia</span>
  <div class="abs glass fbox" id="sk-a" style="left:0;top:70px;width:960px;height:112px;font-size:52px;letter-spacing:-.02em">
    <span>Skizofrenia</span><span class="pill" id="sk-a1" style="margin-left:auto">psikosis</span></div>
</div>
""", "#dn-t0{opacity:0;}")
c.show("#mn", t_d11, t_d12, fade_out=0)
c.js(pop("#mn-chip", t_d11 + 0.03), rise("#mn-a", T("D11:4", LEAD)))
c.sfx(t_d11, "whoosh", 0.7)
c.sfx(T("D11:4", LEAD), "hit", 0.8)
for i, (wid, *_r) in enumerate(mn):
    c.js(slide(f"#mn-r{i}", T(wid, LEAD), -36))
    c.sfx(T(wid, LEAD), "pop", 0.8)
c.show("#dn", t_d12, t_d13, fade_in=0, fade_out=0)
c.js(f"tl.set('#dn-chip, #dn-c0', {{opacity:1}}, {t_d12});", rise("#dn-b", T("D12:7", LEAD), 10, 0.3),
     rise("#dn-c1", T("D12:12", LEAD)),
     f"tl.to('#dn-w', {{y:150, duration:0.55, ease:'power3.inOut'}}, {T('D12:15', LEAD)});",
     f"tl.to('#dn-t0', {{opacity:1, duration:0.25, ease:'power2.out'}}, {T('D12:15', LEAD)});",
     punch("#dn-m", T("D12:21", LEAD)))
c.sfx(T("D12:7", LEAD), "tick", 0.7)
c.sfx(T("D12:12", LEAD), "pop", 0.8)
c.sfx(T("D12:15", LEAD), "whoosh", 0.7)
c.sfx(T("D12:21", LEAD), "hit", 0.8)
c.show("#ms", t_d13, t_d15, fade_in=0, fade_out=0)
c.js(pop("#ms-chip", t_d13 + 0.03), rise("#ms-a", T("D13:5", LEAD)), punch("#ms-a1", T("D13:10", LEAD)),
     rise("#ms-c0", T("D13:15", LEAD)), rise("#ms-c1", T("D14:6", LEAD)), rise("#ms-b", T("D14:14", LEAD), 10, 0.3))
c.sfx(T("D13:5", LEAD), "pop", 0.8)
c.sfx(T("D13:10", LEAD), "hit", 0.8)
c.sfx(T("D13:15", LEAD), "pop", 0.8)
c.sfx(T("D14:6", LEAD), "pop", 0.8)
c.sfx(T("D14:14", LEAD), "tick", 0.7)

# ====================================================================================================
# 8. 04 SKIZOFRENIA: PSIKOSIS (two-shot window) -> HALUSINASI, DELUSI -> ANTIPSIKOTIK (stack) -> KEMAHIRAN (split)
#    -> JANGKA MASA SANGAT PANJANG (stack) -> WHO: 1 DARIPADA 3 (split)
# ====================================================================================================
c.show("#sk", t_d15, t_dr3, fade_in=0, fade_out=0)
c.js(pop("#sk-chip", t_d15 + 0.03), rise("#sk-a", T("D15:1", LEAD)), punch("#sk-a1", T("D15:11", LEAD)))
c.sfx(T("D15:1", LEAD), "hit", 0.8)
c.sfx(T("D15:11", LEAD), "tick")
c.show("#ps", t_dr3, t_d16, fade_out=0.15)
c.js(pop("#ps-chip", t_dr3 + 0.03), slide("#ps-0", T("D15:12", LEAD)),
     *[f"tl.fromTo('#ps-l{i}', {{opacity:0, x:18}}, {{opacity:1, x:0, duration:0.3, ease:'power3.out'}}, {T(w, LEAD)});" for i, w in enumerate(("D15:14", "D15:15"))],
     slide("#ps-1", T("D15:18", LEAD)))
c.sfx(t_dr3, "whoosh", 0.6)
c.sfx(T("D15:14", LEAD), "tick", 0.8)
c.sfx(T("D15:15", LEAD), "tick", 0.8)
c.sfx(T("D15:18", LEAD), "pop", 0.8)
c.add(f"""
<div id="ap" class="abs panel">
  <span class="chip y" id="ap-chip">04 · Antipsikotik</span>
  <div class="abs glass tcard" id="ap-c0" style="left:0;top:70px;width:472px;height:170px"><div class="t0">Kita bantu mereka</div><div class="t1">Mengurangkan<br><b>gejala-gejala</b></div></div>
  <div class="abs glass tcard" id="ap-c1" style="left:488px;top:70px;width:472px;height:170px"><div class="t0">Kita akan ajar juga</div><div class="t1"><b>Kemahiran-kemahiran</b><br>tertentu</div></div>
  <div class="abs glass fbox" id="ap-f" style="left:0;top:256px;width:960px;height:100px;font-size:29px"><span>Supaya mereka dapat <b>berfungsi dengan baik</b> dalam kehidupan</span></div>
</div>
<div id="wh" class="abs panel">
  <span class="chip y" id="wh-chip">04 · Data dan statistik</span>
  <div class="abs" style="right:0;top:2px"><span class="pill" id="wh-who" style="font-size:30px;background:{CYAN}">WHO</span></div>
  <div class="abs glass tcard" id="wh-c" style="left:0;top:70px;width:960px;height:214px;display:flex;align-items:center;justify-content:space-between;padding:0 36px">
    <div><div class="t0">Orang yang ada</div><div class="t1" style="margin-top:8px;font-size:46px">Skizofrenia</div></div>
    <div class="big" id="wh-n" style="font-size:158px;opacity:0">1 <span style="font-size:48px">daripada</span> 3</div>
  </div>
  <div class="abs glass fbox" id="wh-t" style="left:0;top:300px;width:960px;height:104px;font-size:36px"><span>Ada peluang untuk <b>pulih sepenuhnya</b></span></div>
</div>
""")
c.show("#ap", t_d16, t_d17, fade_out=0.15)
c.js(pop("#ap-chip", t_d16 + 0.03), rise("#ap-c0", T("D16:2", LEAD)), rise("#ap-c1", T("D16:9", LEAD)), rise("#ap-f", T("D16:16", LEAD)))
c.sfx(t_d16, "whoosh", 0.7)
c.sfx(T("D16:2", LEAD), "pop", 0.8)
c.sfx(T("D16:9", LEAD), "pop", 0.8)
c.sfx(T("D16:16", LEAD), "hit", 0.7)
c.show("#lp", t_d17, t_d18, fade_out=0.15)
c.js(pop("#lp-chip", t_d17 + 0.03), slide("#lp-0", T("D17:6", LEAD)))
c.sfx(t_d17, "whoosh", 0.6)
c.sfx(T("D17:6", LEAD), "hit", 0.8)
c.show("#wh", t_d18, t_fin + 0.05, fade_out=0)
c.js(pop("#wh-chip", T("D18:4", LEAD)), rise("#wh-c", T("D18:7", LEAD)), punch("#wh-who", T("D18:13", LEAD)),
     punch("#wh-n", T("D18:16", LEAD)), rise("#wh-t", T("D18:24", LEAD)))
c.sfx(t_d18, "whoosh", 0.7)
c.sfx(T("D18:7", LEAD), "pop", 0.8)
c.sfx(T("D18:13", LEAD), "tick")
c.sfx(T("D18:16", LEAD), "hit", 1.0)
c.sfx(T("D18:24", LEAD), "pop", 0.8)

# ====================================================================================================
# 9. END CARD   (full screen over the held last frame; his own words)
# ====================================================================================================
fl = [("Kemurungan", "tahap keterukan"), ("Anxiety", "fokus kepada terapi"), ("Bipolar", "mood stabilizer"), ("Skizofrenia", "antipsikotik")]
c.add(f"""
<div id="fin" class="abs" style="inset:0;visibility:hidden">
  <div class="abs" style="left:60px;top:300px"><span class="chip" id="fin-chip">Illness trajectory</span></div>
  <div class="abs fbig" id="fin-0" style="left:60px;top:388px;font-size:88px">Perjalanan</div>
  <div class="abs fbig" id="fin-1" style="left:60px;top:484px;font-size:88px">mereka</div>
  <div class="abs fser" id="fin-2" style="left:56px;top:586px">berbeza-beza.</div>
  <i class="abs" id="fin-bar" style="left:60px;top:770px;width:560px;height:9px;border-radius:5px;background:{YELLOW};transform-origin:left center"></i>
  {''.join(f'<div class="abs flist" id="fin-l{i}" style="left:60px;top:{826 + i * 86}px"><b>0{i + 1}</b>{a}<span>{b}</span></div>' for i, (a, b) in enumerate(fl))}
  <div class="abs" id="fin-by" style="left:60px;top:1236px;width:960px;display:flex;align-items:center;gap:20px">
    <img src="avatar_end.jpg" class="ava" style="width:84px;height:84px" alt="" />
    <div><div class="by2" style="font-size:40px">Dr Azren <span style="font-size:30px">· Doktor Psikiatri</span></div><div class="credit" style="font-size:22px;margin-top:4px">Sumber: AWANI Pagi · Astro AWANI</div></div>
  </div>
</div>
""", f"""
.fbig{{font-weight:800;font-size:112px;line-height:1.04;letter-spacing:-.03em;white-space:nowrap;opacity:0;}}
.fser{{font-family:{SERIF};font-style:italic;font-size:150px;line-height:1;color:{YELLOW};opacity:0;white-space:nowrap;}}
#fin-by, #fin-chip{{opacity:0;}}
.flist{{font-weight:800;font-size:46px;letter-spacing:-.015em;white-space:nowrap;opacity:0;}}
.flist b{{display:inline-block;width:96px;font-family:{SERIF};font-style:italic;font-weight:400;font-size:54px;color:{CYAN};}}
.flist span{{font-weight:700;font-size:30px;color:{MUTED};margin-left:18px;letter-spacing:0;}}
""")
c.show("#fin", t_fin, None)
c.js(pop("#fin-chip", t_fin + 0.15), rise("#fin-0", t_fin + 0.15, 40), rise("#fin-1", t_fin + 0.3, 40),
     rise("#fin-2", t_fin + 0.5, 50, 0.45),
     f"tl.fromTo('#fin-bar', {{scaleX:0}}, {{scaleX:1, duration:0.5, ease:'power3.out'}}, {qf(t_fin + 0.8)});",
     *[slide(f"#fin-l{i}", t_fin + 1.0 + 0.22 * i, -40) for i in range(len(fl))],
     rise("#fin-by", t_fin + 2.0, 26, 0.45))
c.sfx(t_fin, "whoosh", 0.8)
c.sfx(t_fin + 0.5, "hit", 0.8)
for i in range(len(fl)):
    c.sfx(t_fin + 1.0 + 0.22 * i, "tick", 0.6)
c.sfx(t_fin + 2.0, "pop", 0.6)

c.write()
print("keys:", [(round(k[0], 2), k[1]) for k in keys])
for p in pages:
    print(f"  {p['start']:6.2f}-{p['end']:6.2f} {str(p['pos']):5s} {p['text']}")
