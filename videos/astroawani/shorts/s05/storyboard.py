"""ASTROAWANI_SHORT_05 storyboard — builds comp/index.html.

"Apa perubahan awal yang perlu dilihat kepada pesakit ini, daripada segi perubahan emosi ke?":
mungkin diri kita tak dapat detect, orang lain yang detect dulu -> tiga kumpulan -> 01 emosi (perubahan yang
sangat-sangat drastik: sedih je berpanjangan / gembira yang berlebih-lebihan, cepat marah) -> 02 pemikiran (selalu
berfikiran negatif, fokus terganggu) -> 03 tingkah laku (perubahan yang ekstrem; skizofrenia, anxiety, kemurungan)
-> cepat-cepat dapatkan bantuan daripada profesional kesihatan mental.
Every graphic is anchored to the word it illustrates (ids are 'ISLAND:index' from aligned.json).

Source (AWANI Pagi, 1920x1080 @ 25; source frames are pts*25):
  wide two-shot .......... to 17782     host single ............ 17783-17967   (the question)
  wide two-shot .......... 17968-18042  Dr Azren single ........ 18043-18253   (the answer's first words)
  station wipe ........... 18254-18276  (under the kinetic card "saya akan bahagikan kepada tiga kumpulan, iaitu")
  station split screen ... 18277-20027  (Dr Azren in a window at source x 108-603, y 207-855, archive footage right)
  station wipe ........... 20028-20050  (under the kinetic card "sejak kebelakangan ni tumbuk pintu kat rumah.")
  Dr Azren single ........ 20051-21167
In the split screen and in the two-shot only the speaker is shown, in a framed window with the graphics panel below;
the archive footage, the strap (source y 878-950) and the logo (x 1530-1762, y 90-202) stay out of frame throughout.

    python storyboard.py
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tvalhijrah" / "pipeline"))
import kit  # noqa: E402
from kit import CYAN, FPS, INK, MUTED, SERIF, WHITE, YELLOW, Comp, qf  # noqa: E402

# ---- layouts for this source -------------------------------------------------------------------------------
QWIN = (60, 610, 960, 620, 40)
SWIN = (140, 44, 800, 806, 40)
kit.LAYOUTS.update({
    # full-bleed: in this interview he is turned well towards the host, so his fringe reaches ~147 source px right of
    # the tracked face centre: the face sits a little further left than in Short 04 to keep clear of the side stack
    "aw_med":    {"win": (0, 0, 1080, 1920, 0), "face": (378, 880), "s": 1.60},
    "aw_med2":   {"win": (0, 0, 1080, 1920, 0), "face": (368, 908), "s": 1.68},
    "aw_split":  {"win": (0, 0, 1080, 850, 0), "face": (590, 362), "s": 1.05},
    "aw_split2": {"win": (0, 0, 1080, 850, 0), "face": (585, 372), "s": 1.12},
    # question card window: the host out of the wide two-shot (shows source x 1122-1722, y 278-666) ...
    "aw_qh":     {"win": QWIN, "face": (528, 270), "s": 1.6, "fixed": (1452, 447)},
    # ... the host in his single (source x 455-1415, y 35-655) ...
    "aw_qhs":    {"win": QWIN, "face": (520, 265), "s": 1.0, "fixed": (975, 300)},
    # ... and Dr Azren out of the two-shot as the answer starts (source x 189-789, y 243-631)
    "aw_qd":     {"win": QWIN, "face": (440, 280), "s": 1.6, "fixed": (464, 418)},
    # the station's split screen cropped onto Dr Azren's window (source x 116-596, y 214-697 / x 131-581, y 218-671)
    "aw_st":     {"win": SWIN, "face": (400, 330), "s": 1.667, "fixed": (356, 412)},
    "aw_st2":    {"win": SWIN, "face": (400, 345), "s": 1.78, "fixed": (356, 412)},
})
kit.CHROME.update({"aw_med": (1, 1, 0, 0, 1), "aw_med2": (1, 1, 0, 0, 1), "aw_split": (0, 0, 0, 1, 1), "aw_split2": (0, 0, 0, 1, 1),
                   **{k: (0, 0, 1, 0, 1) for k in ("aw_qhs", "aw_qh", "aw_qd", "aw_st", "aw_st2")}})

c = Comp(HERE, "awani-s05")
for f in ("face_dr0.json", "face_dr1.json"):                        # his two single shots, tracked on the source
    c.face_track(f)
c.network(seed=53)
T, TE = c.t, c.te
LEAD = 0.10                                  # graphics start this early so the motion lands on the word
# scrims for this source: solid a little further down at the top (the source's top edge sits at y ~250-330),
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


def on(sel: str, t: float) -> str:
    """Already built when its panel comes up (a label that carries over from the panel before)."""
    return f"tl.set('{sel}', {{opacity:1}}, {qf(t)});"


# ---- beats (cut time). Camera changes are the first frame of the new shot in cut.mp4. ----------------
t_win = qf(1.1)                              # the hook title holds the first second on its own
t_h2 = rng_out("H2:0")                       # host: the wide two-shot -> his single ("daripada segi perubahan emosi ke?")
t_ans = rng_out("D0:1")                      # "kalau kita tengok ..."  the answer starts, still in the card window
t_dr = src_frame(18043)                      # -> Dr Azren's single (before "diri kita")              -> full
t_k1 = rng_out("D2:8")                       # "saya akan bahagikan kepada tiga kumpulan, iaitu"  -> kinetic card (covers wipe 1)
t_st = rng_out("D3:0")                       # "dari segi emosi dia ..."        -> station split screen: framed window
t_d4 = rng_out("D4:0")                       # "Emosi ni mungkin kita boleh nampak ..."
t_d5 = rng_out("D5:0")                       # "Contoh, sebelum ni okey je ..."
t_d6 = rng_out("D6:1")                       # "almost everyday dia sedih je berpanjangan ..."
t_d7 = rng_out("D7:12")                      # "Ni adalah perubahan emosi yang drastik."
t_d8 = rng_out("D8:0")                       # "Ataupun dia bukan setakat sedih ..."
t_d9 = rng_out("D9:0")                       # "Sampai tahap berbelanja berlebih-lebihan ..."
t_d11 = rng_out("D11:0")                     # "Itu pun perubahan emosi yang drastik."
t_d12 = rng_out("D12:8")                     # "Kriteria yang kedua adalah dari segi pemikiran dia ..."
t_d15 = rng_out("D15:2")                     # "Yang ketiga adalah tingkah laku ..."
t_k2 = rng_out("D17:0")                      # "sejak kebelakangan ni tumbuk pintu kat rumah."     -> kinetic card (covers wipe 2)
t_dr2 = rng_out("D18:0")                     # "Kalau orang yang ada skizofrenia pula,"  -> Dr Azren's single: split
t_d20 = rng_out("D20:0")                     # "Ataupun kalau orang yang ada anxiety,"                 -> full
t_d21 = rng_out("D21:12")                    # "Ataupun kemurungan,"                                   -> split
t_d23 = rng_out("D23:1")                     # "Kita akan nilai perubahan-perubahan tersebut."         -> full
t_d26 = rng_out("D26:1")                     # "Ataupun kita nampak ada kawan-kawan ..."               -> split
# end card over the held last frame; never later than the last speech frame + 1 (the hold frames are not retouched)
t_fin = min(qf(c.speech_end + 0.12), qf(c.edl["ranges"][-1]["out"] + c.edl["ranges"][-1]["end"] - c.edl["ranges"][-1]["start"]))
END = c.dur
# both station wipes (source frames 18254-18276 and 20028-20050) must sit wholly under a kinetic card
assert t_k1 <= src_frame(18254) and src_frame(18277) <= t_st, (t_k1, src_frame(18254), src_frame(18277), t_st)
assert t_k2 <= src_frame(20028) and src_frame(20051) <= t_dr2, (t_k2, src_frame(20028), src_frame(20051), t_dr2)
# the question's three shots are where the layouts expect them
assert src_frame(17783) == t_h2 and src_frame(17968) == t_ans, (src_frame(17783), t_h2, src_frame(17968), t_ans)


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


keys = [(0, "off", "cut"), (t_win, "aw_qh", "cut"), (t_h2, "aw_qhs", "cut"), (t_ans, "aw_qd", "cut"), (t_dr, "aw_med", "cut")]
alternate(keys, t_dr, t_k1, "aw_med", "aw_med2")
keys += [(t_k1, "off", "cut"), (t_st, "aw_st", "cut")]
alternate(keys, t_st, t_k2, "aw_st", "aw_st2")
keys += [(t_k2, "off", "cut"), (t_dr2, "aw_split", "cut")]
alternate(keys, t_dr2, t_d20, "aw_split", "aw_split2")
keys.append((t_d20, "aw_med", "cut"))
alternate(keys, t_d20, t_d21, "aw_med", "aw_med2")
keys.append((t_d21, "aw_split", "cut"))
alternate(keys, t_d21, t_d23, "aw_split", "aw_split2")
keys.append((t_d23, "aw_med2", "cut"))
alternate(keys, t_d23, t_d26, "aw_med2", "aw_med")
keys.append((t_d26, "aw_split2", "cut"))
alternate(keys, t_d26, t_fin, "aw_split2", "aw_split")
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
    "H1:2": C, "H1:3": C, "H1:6": Y, "H2:2": C, "H2:3": Y,
    "D0:4": C, "D0:9": Y, "D0:10": Y, "D1:2": Y, "D1:10": C, "D1:11": C, "D1:13": Y, "D1:14": Y, "D2:2": C,
    "D3:2": Y, "D3:4": Y, "D3:8": Y, "D3:9": Y,
    "D4:0": Y, "D4:11": C, "D4:12": C, "D4:14": Y, "D4:15": Y,
    "D5:0": C, "D5:3": C, "D5:7": C, "D5:8": Y, "D5:10": Y, "D5:11": Y, "D5:14": C,
    "D6:1": C, "D6:2": C, "D6:4": Y, "D6:6": Y, "D6:10": C, "D6:11": C, "D6:12": C,
    "D7:5": C, "D7:6": C, "D7:7": Y, "D7:9": C, "D7:11": C, "D7:14": C, "D7:15": C, "D7:17": Y,
    "D8:2": C, "D8:4": C, "D8:12": Y, "D8:13": Y, "D8:15": C,
    "D9:2": Y, "D9:3": C, "D9:4": Y, "D9:5": Y,
    "D10:0": Y, "D10:1": Y, "D10:5": C, "D10:11": C, "D10:13": Y, "D10:14": Y,
    "D11:2": C, "D11:3": C, "D11:5": Y,
    "D12:8": C, "D12:10": Y, "D12:14": Y, "D13:2": C, "D13:4": Y, "D13:5": Y,
    "D14:1": Y, "D14:3": C, "D14:4": Y, "D14:5": C,
    "D15:3": Y, "D15:5": Y, "D15:6": Y, "D15:8": C, "D15:9": C, "D15:11": Y,
    "D16:1": C, "D16:2": C, "D16:4": Y, "D16:5": Y, "D16:9": C, "D16:11": C, "D16:14": Y,
    "D18:5": Y, "D19:1": Y, "D19:3": C, "D19:4": C, "D19:12": C, "D19:13": C, "D19:17": Y, "D19:18": Y, "D19:22": C,
    "D20:5": Y, "D20:7": C, "D20:8": C, "D21:0": Y, "D21:1": Y, "D21:3": C, "D21:10": Y, "D21:13": Y,
    "D22:0": C, "D22:1": C, "D22:10": C, "D22:11": C, "D22:13": C, "D22:18": Y,
    "D23:3": Y, "D23:4": C, "D24:4": C, "D24:8": Y,
    "D25:1": Y, "D25:3": C, "D25:4": C, "D25:5": C,
    "D26:5": C, "D26:6": C, "D26:9": Y, "D26:12": Y, "D26:13": Y, "D26:18": Y,
}
# a new caption page on every jump cut, plus the phrase starts inside the longer ranges
breaks = {next(w["id"] for w in c.words if w["range"] == n) for n in range(len(c.edl["ranges"]))}
breaks |= {"D0:8", "D6:7", "D6:13", "D14:4", "D15:7", "D16:6", "D16:9", "D16:13", "D19:10", "D19:14", "D21:4", "D22:14", "D26:6"}
# ... minus the cuts that would strand one or two words on a page of their own
breaks -= {"H1:2", "D0:4", "D1:0", "D3:2", "D3:4", "D8:1", "D8:3", "D9:4", "D10:0", "D10:4", "D13:4", "D18:5", "D21:10", "D26:13"}
# words that never open a caption's second line: particles, the "laku" of "tingkah laku", the unit after a number
no_start = {w["id"] for w in c.words if re.sub(r"[,.?!]+$", "", w["text"]).lower() in {"ni", "tu", "je", "pun", "ke", "pula", "laku"}} | {"D5:11"}
# a caption never comes up before the picture it belongs to: "mungkin" starts 0.08 s before the cut to his single
# (it waits for the cut and sits with "diri kita"), and a word that starts on a layout change waits for that frame
SPANS = [(0, t_dr, "q"), (t_dr, t_k1, "top"), (t_k1, t_st, None), (t_st, t_k2, "seam"), (t_k2, t_dr2, None),
         (t_dr2, t_d20, "seam"), (t_d20, t_d21, "top"), (t_d21, t_d23, "seam"), (t_d23, t_d26, "top"),
         (t_d26, t_fin, "seam"), (t_fin, END, None)]
held = [(c.w("D0:8"), t_dr)] + [(w, a) for w in c.words for a, _, _ in SPANS if a <= w["start"] < a + 0.04]
orig = [(w, w["start"]) for w, _ in held]
for w, a in held:
    w["start"] = a + 0.04
pages = c.captions(spans=SPANS, marks=marks, breaks=breaks, no_start=no_start)
for w, s0 in orig:
    w["start"] = s0

# ====================================================================================================
# 1. QUESTION CARD  (hook title -> one framed window: the host asks, Dr Azren starts answering)
# ====================================================================================================
c.add(f"""
<div id="qc" class="abs" style="inset:0;visibility:hidden">
  <div id="qc-top" class="abs" style="left:60px;top:176px;width:960px;display:flex;justify-content:space-between;align-items:center">
    <span class="credit">AWANI Pagi · Astro AWANI</span>
  </div>
  <div id="qc-title" class="abs" style="left:60px;top:254px;width:960px;transform-origin:0% 50%">
    <div class="qt1">Apa perubahan</div>
    <div class="qt1">awal yang perlu</div>
    <div class="qt2"><span class="qhl" id="qc-hl">dilihat<i id="qc-ul"></i></span><span class="qm">?</span></div>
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
    f"tl.fromTo('#qc-ul', {{scaleX:0}}, {{scaleX:1, duration:0.45, ease:'power3.out'}}, {T('H1:6', LEAD)});",
    f"tl.fromTo('#qc-hl', {{scale:1}}, {{scale:1.07, duration:0.16, ease:'power2.out', yoyo:true, repeat:1, transformOrigin:'50% 80%'}}, {T('H1:6', LEAD)});",
    f"tl.to('#qc-host', {{opacity:1, duration:0.25, ease:'power2.out'}}, {qf(t_win + 0.3)});",
    f"tl.set('#qc-host', {{opacity:0}}, {t_ans});",
    f"tl.set('#qc-dr', {{opacity:1}}, {t_ans});",
    # hand over to the answer: the card clears upward as the picture cuts to Dr Azren's single
    f"tl.to('#qc-top, #qc-title', {{y:-70, opacity:0, duration:0.36, ease:'power3.in', stagger:0.04}}, {qf(t_dr - 0.5)});",
)
c.sfx(t_lift, "whoosh", 0.7)
c.sfx(T("H1:6", LEAD), "tick")
c.sfx(t_ans, "pop", 0.7)
c.sfx(t_dr - 0.4, "whoosh")

# ====================================================================================================
# 2. NAME LOWER-THIRD + DIRI KITA TAK DAPAT DETECT -> ORANG LAIN YANG DETECT DULU   (stack right of the speaker)
# ====================================================================================================
STACK = "left:694px;top:500px;width:352px"
c.add(f"""
<div id="src" class="abs credit" style="left:60px;top:1712px;font-size:23px;visibility:hidden">Sumber · AWANI Pagi, Astro AWANI</div>
<div id="lt" class="abs" style="left:56px;top:1164px;visibility:hidden">
  <div class="lt-clip"><div id="lt-in" class="lt-in"><i></i><div><div class="lt1">DR AZREN</div><div class="lt2">Doktor Psikiatri</div><div class="lt3">Mental Health Advocate</div></div></div></div>
</div>
<div id="dt" class="abs" style="{STACK};visibility:hidden">
  <span class="chip solid" id="dt-chip">Perubahan</span>
  <div class="glass mrow" id="dt-0"><div class="m0">Mungkin diri kita</div><div class="m1">Tak dapat <b>detect</b></div></div>
  <div class="glass mrow" id="dt-1"><div class="m0">Mungkin orang lain</div><div class="m1">Yang <b>detect dulu</b></div></div>
</div>
<div id="ax" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="ax-chip">03 · Anxiety</span>
  <div class="glass krow" id="ax-0"><div class="k0">Kalau orang yang ada</div><div class="k1">Anxiety</div></div>
  <div class="glass mrow" id="ax-1"><div class="m0">Tingkah laku dia</div><div class="m1">Mengelakkan <b>diri</b></div></div>
  <div class="glass mrow" id="ax-2"><div class="m0">Daripada</div><div class="m1">Situasi-situasi</div><div class="m2">yang boleh menyebabkan<br>dia jadi <b>anxious</b></div></div>
</div>
<div id="nl" class="abs" style="{STACK};visibility:hidden">
  <span class="chip solid" id="nl-chip">Perubahan</span>
  <div class="glass krow" id="nl-0"><div class="k0">Kita akan</div><div class="k1 sm">Nilai <b>perubahan</b></div></div>
  <div class="glass mrow" id="nl-1"><div class="m0">Apabila kita mengalami</div><div class="m1">Perubahan sebegini</div></div>
  <div class="glass mrow" id="nl-2"><div class="m0">Kita kena cepat-cepat</div><div class="m1">Dapatkan <b>bantuan</b></div></div>
  <div class="glass mrow" id="nl-3"><div class="m0">Daripada</div><div class="m1">Profesional</div><div class="m1">kesihatan mental</div></div>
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
.m2{{font-weight:700;font-size:21px;color:{MUTED};margin-top:3px;white-space:nowrap;line-height:1.22;}} .m2 b{{color:{WHITE};font-weight:800;}}
.krow{{margin-top:12px;padding:13px 15px 15px;border-radius:20px;opacity:0;}}
.k0{{font-weight:700;font-size:20px;letter-spacing:.02em;color:{MUTED};white-space:nowrap;}}
.k1{{font-weight:800;font-size:37px;line-height:1.1;letter-spacing:-.015em;margin-top:4px;white-space:nowrap;}} .k1.sm{{font-size:31px;}}
.k1 b{{color:{YELLOW};font-weight:800;}}
.psub{{font-weight:700;font-size:32px;color:{MUTED};opacity:0;white-space:nowrap;}} .psub b{{color:{WHITE};font-weight:800;}}
.fbox{{height:116px;padding:0 22px;border-radius:22px;display:flex;align-items:center;gap:16px;font-weight:800;font-size:30px;line-height:1.16;opacity:0;white-space:nowrap;}}
.fbox b{{color:{YELLOW};font-weight:800;}}
.pill{{display:inline-block;padding:6px 18px 7px;border-radius:14px;background:{YELLOW};color:{INK};font-weight:800;font-size:32px;opacity:0;white-space:nowrap;}}
.tcard{{height:204px;border-radius:26px;padding:20px 24px;opacity:0;}}
.t0{{font-weight:700;font-size:24px;letter-spacing:.08em;text-transform:uppercase;color:{MUTED};white-space:nowrap;}}
.t1{{font-weight:800;font-size:35px;line-height:1.18;letter-spacing:-.015em;margin-top:12px;white-space:nowrap;}} .t1 b{{color:{YELLOW};font-weight:800;}}
.rrow{{display:flex;align-items:center;gap:14px;padding:0 20px;border-radius:20px;font-weight:800;font-size:27px;letter-spacing:-.01em;opacity:0;white-space:nowrap;}}
.rrow i{{flex:none;width:15px;height:15px;border-radius:50%;background:{CYAN};}} .rrow b{{color:{YELLOW};font-weight:800;}}
.big{{font-family:{SERIF};font-style:italic;font-weight:400;color:{YELLOW};line-height:1;white-space:nowrap;}}
.ib{{display:inline-block;opacity:0;}}
.gn{{font-family:{SERIF};font-style:italic;font-size:88px;line-height:1;color:{CYAN};}}
.gl{{font-weight:800;font-size:36px;letter-spacing:-.02em;margin-top:16px;white-space:nowrap;}}
.panel{{left:60px;top:1050px;width:960px;height:480px;visibility:hidden;}}
.panel > .chip, #dt-chip, #ax-chip, #nl-chip{{opacity:0;}}
""")
c.show("#src", t_dr, t_fin, fade_in=0.3, fade_out=0)
c.show("#lt", t_dr + 0.6, t_k1, fade_out=0)
c.js(f"tl.fromTo('#lt-in', {{xPercent:-104}}, {{xPercent:0, duration:0.55, ease:'power3.out'}}, {qf(t_dr + 0.6)});",
     f"tl.to('#lt-in', {{xPercent:-104, duration:0.4, ease:'power3.in'}}, {qf(t_k1 - 0.5)});")
c.show("#dt", t_dr + 0.03, t_k1, fade_out=0)
c.js(pop("#dt-chip", t_dr + 0.03), slide("#dt-0", T("D1:0", LEAD)), slide("#dt-1", T("D1:10", LEAD)))
c.sfx(t_dr + 0.03, "pop")
c.sfx(T("D1:0", LEAD), "pop", 0.8)
c.sfx(T("D1:10", LEAD), "pop", 0.8)


# ====================================================================================================
# 3. KINETIC CARDS   (full screen: each one covers a station wipe, which plays underneath, unseen)
# ====================================================================================================
def kinetic(pid: str, t0: float, t1: float, words: list[str], hit: str) -> None:
    """words: the ids of the card's <span>s in order (the first is up on the card's first frame)."""
    c.show(f"#{pid}", t0, t1, fade_in=0, fade_out=0)
    c.js(f"tl.fromTo('#{pid}-0', {{opacity:0, y:46}}, {{opacity:1, y:0, duration:0.3, ease:'power3.out'}}, {qf(t0 + 0.02)});",
         *[f"tl.fromTo('#{pid}-{i + 1}', {{opacity:0, y:34}}, {{opacity:1, y:0, duration:0.24, ease:'power3.out'}}, {T(w, 0.06)});"
           for i, w in enumerate(words[1:])],
         f"tl.fromTo('#{pid}-bar', {{scaleX:0}}, {{scaleX:1, duration:{qf(t1 - t0 - 0.1)}, ease:'power2.out'}}, {qf(t0 + 0.05)});",
         f"tl.fromTo('#{pid}-in', {{scale:1}}, {{scale:1.04, duration:{qf(t1 - t0)}, ease:'sine.out', transformOrigin:'0% 50%'}}, {t0});")
    c.sfx(t0, "whoosh", 0.8)
    c.sfx(T(hit, 0.06), "hit", 0.7)


c.add(f"""
<div id="k1" class="abs" style="inset:0;visibility:hidden">
  <div id="k1-in" class="abs" style="left:60px;top:480px;width:960px">
    <div class="iw1" style="font-size:96px"><span id="k1-0">saya</span> <span id="k1-1">akan</span></div>
    <div class="iw1" style="font-size:96px"><span id="k1-2">bahagikan</span> <span id="k1-3">kepada</span></div>
    <div class="iw0" id="k1-4" style="font-size:300px;line-height:.92">tiga</div>
    <div class="iw1"><span id="k1-5">kumpulan,</span></div>
    <div class="iw1 mut" style="font-size:72px"><span id="k1-6">iaitu</span></div>
    <i class="kbar" id="k1-bar"></i>
  </div>
</div>
<div id="k2" class="abs" style="inset:0;visibility:hidden">
  <div id="k2-in" class="abs" style="left:60px;top:520px;width:960px">
    <div class="iw1" style="font-size:72px"><span id="k2-0">sejak</span> <span id="k2-1">kebelakangan</span> <span id="k2-2">ni</span></div>
    <div class="iw0" id="k2-3" style="font-size:260px;line-height:1">tumbuk</div>
    <div class="iw1"><span id="k2-4">pintu</span></div>
    <div class="iw1"><span id="k2-5">kat</span> <span id="k2-6">rumah.</span></div>
    <i class="kbar" id="k2-bar"></i>
  </div>
</div>
""", f"""
.iw0{{font-family:{SERIF};font-style:italic;font-size:200px;line-height:1;color:{YELLOW};opacity:0;white-space:nowrap;}}
.iw1{{font-weight:800;font-size:128px;line-height:1.08;letter-spacing:-.03em;white-space:nowrap;}}
.iw1 span{{display:inline-block;opacity:0;}} .iw1.mut span{{color:{MUTED};}}
.kbar{{display:block;width:420px;height:10px;border-radius:5px;background:{CYAN};margin-top:34px;transform-origin:left center;}}
""")
kinetic("k1", t_k1, t_st, ["D2:8", "D2:9", "D2:10", "D2:11", "D2:12", "D2:13", "D2:14"], "D2:12")
kinetic("k2", t_k2, t_dr2, ["D17:0", "D17:1", "D17:2", "D17:4", "D17:5", "D17:6", "D17:7"], "D17:4")

# ====================================================================================================
# 4. TIGA KUMPULAN -> 01 EMOSI   (station split screen: framed window, panel below)
# ====================================================================================================
g3 = [("D3:2", "Emosi"), ("D3:4", "Pemikiran"), ("D3:8", "Tingkah laku")]
sd = [("D6:10", "Dah tak ada minat nak buat benda-benda yang dia suka"), ("D7:2", "Rasa diri macam <b>tak ada harapan</b>"),
      ("D7:9", "Pemikiran tentang kematian")]
c.add(f"""
<div id="tg" class="abs panel">
  <span class="chip" id="tg-chip">Tiga kumpulan</span>
  {''.join(f'<div class="abs glass tcard" id="tg-c{i}" style="left:{i * 325}px;top:70px;width:310px;height:214px;padding:18px 22px"><div class="gn">0{i + 1}</div><div class="gl">{txt}</div></div>' for i, (_, txt) in enumerate(g3))}
</div>
<div id="em" class="abs panel">
  <span class="chip y" id="em-chip">01 · Emosi</span>
  <div class="abs glass fbox" id="em-a" style="left:0;top:70px;width:960px;height:104px;font-size:48px;letter-spacing:-.02em">
    <span>Emosi</span><span class="pill" id="em-a1" style="margin-left:auto;font-size:30px">kita boleh nampak</span></div>
  <div class="abs glass tcard" id="em-c" style="left:0;top:190px;width:960px;height:192px"><div class="t0">Dia mengalami</div>
    <div class="t1" style="font-size:44px">Perubahan emosi yang<br><b class="ib" id="em-b">sangat-sangat drastik</b></div></div>
</div>
<div id="ct" class="abs panel">
  <span class="chip y" id="ct-chip">01 · Emosi</span>
  <div class="abs glass tcard" id="ct-c0" style="left:0;top:70px;width:472px;height:190px"><div class="t0">Contoh, sebelum ni</div><div class="t1">Okey je,<br>tak ada masalah</div></div>
  <div class="abs glass tcard" id="ct-c1" style="left:488px;top:70px;width:472px;height:190px;border-color:rgba(255,203,69,.55)"><div class="t0">Tiba-tiba, dalam</div>
    <div class="t1" style="margin-top:6px"><span class="big ib" id="ct-n" style="font-size:72px">2 minggu</span><br>kebelakangan ni</div></div>
  <div class="abs glass fbox" id="ct-f" style="left:0;top:276px;width:960px;height:100px;font-size:44px;letter-spacing:-.02em"><span><b>Sedih</b> je</span></div>
</div>
<div id="sd" class="abs panel">
  <span class="chip y" id="sd-chip">01 · Emosi</span>
  <div class="abs glass fbox" id="sd-a" style="left:0;top:70px;width:960px;height:96px;font-size:40px;letter-spacing:-.02em">
    <span>Almost <b>everyday</b></span><span class="pill" id="sd-a1" style="margin-left:auto;font-size:29px">sedih je berpanjangan</span></div>
  <div class="abs psub" id="sd-b" style="left:4px;top:182px;font-size:30px">Sampai <b>tahap</b></div>
  {''.join(f'<div class="abs glass rrow" id="sd-r{i}" style="left:0;top:{232 + i * 84}px;width:960px;height:74px"><i></i><span>{txt}</span></div>' for i, (_, txt) in enumerate(sd))}
</div>
<div id="d1" class="abs panel">
  <span class="chip y" id="d1-chip">01 · Emosi</span>
  <div class="abs glass tcard" id="d1-c" style="left:0;top:70px;width:960px;height:178px"><div class="t0">Ni adalah</div><div class="t1" style="font-size:52px">Perubahan emosi yang <b>drastik</b></div></div>
</div>
<div id="hp" class="abs panel">
  <span class="chip y" id="hp-chip">01 · Emosi</span>
  <div class="abs glass fbox" id="hp-a" style="left:0;top:70px;width:960px;height:104px;font-size:46px;letter-spacing:-.02em"><span>Bukan setakat <b>sedih</b></span></div>
  <div class="abs glass tcard" id="hp-c" style="left:0;top:190px;width:960px;height:170px"><div class="t0">Mungkin seseorang tu jadi</div>
    <div class="t1" style="font-size:42px"><span class="ib" id="hp-w0">Happy,</span> <span class="ib" id="hp-w1">gembira yang <b>berlebih-lebihan</b></span></div></div>
</div>
<div id="sp" class="abs panel">
  <span class="chip y" id="sp-chip">01 · Emosi</span>
  <div class="abs psub" id="sp-b" style="left:4px;top:70px;font-size:30px">Sampai <b>tahap</b></div>
  <div class="abs glass rrow" id="sp-r0" style="left:0;top:120px;width:960px;height:76px;font-size:31px"><i></i><span>Berbelanja <b>berlebih-lebihan</b></span></div>
  <div class="abs glass rrow" id="sp-r1" style="left:0;top:208px;width:472px;height:76px;font-size:31px"><i></i>Shopping spree</div>
  <div class="abs glass rrow" id="sp-r2" style="left:488px;top:208px;width:472px;height:76px;font-size:31px"><i></i>Memandu laju</div>
  <div class="abs psub" id="sp-c" style="left:4px;top:304px;font-size:30px">Dulu <b>elok je</b>, tak ada apa pun,</div>
  <div class="abs glass fbox" id="sp-f" style="left:0;top:356px;width:960px;height:100px;font-size:42px;letter-spacing:-.02em"><span>Tiba-tiba jadi <b>cepat marah</b></span></div>
</div>
<div id="d2" class="abs panel">
  <span class="chip y" id="d2-chip">01 · Emosi</span>
  <div class="abs glass tcard" id="d2-c" style="left:0;top:70px;width:960px;height:178px"><div class="t0">Itu pun</div><div class="t1" style="font-size:52px">Perubahan emosi yang <b>drastik</b></div></div>
</div>
""")
c.show("#tg", t_st, t_d4, fade_in=0, fade_out=0.15)
c.js(pop("#tg-chip", t_st + 0.03))
c.sfx(t_st, "whoosh", 0.7)
for i, (wid, _) in enumerate(g3):
    c.js(rise(f"#tg-c{i}", T(wid, LEAD), 24, 0.34))
    c.sfx(T(wid, LEAD), "pop", 0.8)
c.show("#em", t_d4, t_d5, fade_out=0)
c.js(pop("#em-chip", t_d4 + 0.03), rise("#em-a", T("D4:0", LEAD)), punch("#em-a1", T("D4:5", LEAD)),
     rise("#em-c", T("D4:10", LEAD)), rise("#em-b", T("D4:14", LEAD), 16, 0.3))
c.sfx(T("D4:0", LEAD), "hit", 0.8)
c.sfx(T("D4:5", LEAD), "tick")
c.sfx(T("D4:10", LEAD), "pop", 0.8)
c.sfx(T("D4:14", LEAD), "hit", 0.8)
c.show("#ct", t_d5, t_d6, fade_in=0, fade_out=0)
c.js(on("#ct-chip", t_d5), rise("#ct-c0", T("D5:1", LEAD)), rise("#ct-c1", T("D5:8", LEAD)), punch("#ct-n", T("D5:10", LEAD)),
     rise("#ct-f", T("D5:14", LEAD)))
c.sfx(T("D5:1", LEAD), "pop", 0.8)
c.sfx(T("D5:8", LEAD), "pop", 0.8)
c.sfx(T("D5:10", LEAD), "hit", 0.8)
c.sfx(T("D5:14", LEAD), "pop", 0.8)
c.show("#sd", t_d6, t_d7, fade_in=0, fade_out=0)
c.js(on("#sd-chip", t_d6), rise("#sd-a", max(t_d6, T("D6:1", LEAD))), punch("#sd-a1", T("D6:4", LEAD)), rise("#sd-b", T("D6:7", LEAD), 10, 0.3))
c.sfx(t_d6, "pop", 0.8)
c.sfx(T("D6:4", LEAD), "tick")
for i, (wid, _) in enumerate(sd):
    c.js(slide(f"#sd-r{i}", T(wid, LEAD), -36))
    c.sfx(T(wid, LEAD), "pop", 0.8)
c.show("#d1", t_d7, t_d8, fade_in=0, fade_out=0)
c.js(on("#d1-chip", t_d7), rise("#d1-c", max(t_d7, T("D7:12", LEAD)), 24, 0.34))
c.sfx(t_d7, "hit", 0.8)
c.show("#hp", t_d8, t_d9, fade_in=0, fade_out=0)
c.js(on("#hp-chip", t_d8), rise("#hp-a", T("D8:2", LEAD)), rise("#hp-c", T("D8:5", LEAD)), rise("#hp-w0", T("D8:12", LEAD), 16, 0.28),
     rise("#hp-w1", T("D8:13", LEAD), 16, 0.28))
c.sfx(T("D8:2", LEAD), "pop", 0.8)
c.sfx(T("D8:5", LEAD), "pop", 0.7)
c.sfx(T("D8:12", LEAD), "hit", 0.8)
c.sfx(T("D8:13", LEAD), "tick", 0.8)
c.show("#sp", t_d9, t_d11, fade_in=0, fade_out=0)
c.js(on("#sp-chip", t_d9), rise("#sp-b", max(t_d9, T("D9:0", LEAD)), 10, 0.3), slide("#sp-r0", T("D9:2", LEAD), -36), slide("#sp-r1", T("D9:4", LEAD), -36),
     slide("#sp-r2", T("D10:0", LEAD), -36), rise("#sp-c", T("D10:4", LEAD), 10, 0.3), rise("#sp-f", T("D10:11", LEAD)))
c.sfx(T("D9:2", LEAD), "pop", 0.8)
c.sfx(T("D9:4", LEAD), "pop", 0.8)
c.sfx(T("D10:0", LEAD), "pop", 0.8)
c.sfx(T("D10:4", LEAD), "tick", 0.7)
c.sfx(T("D10:11", LEAD), "hit", 0.8)
c.show("#d2", t_d11, t_d12, fade_in=0, fade_out=0)
c.js(on("#d2-chip", t_d11), rise("#d2-c", max(t_d11, T("D11:0", LEAD)), 24, 0.34))
c.sfx(t_d11, "hit", 0.8)

# ====================================================================================================
# 5. 02 PEMIKIRAN -> 03 TINGKAH LAKU   (station split screen: framed window)
# ====================================================================================================
pk = [("D13:4", "Selalu berfikiran <b>negatif</b>"), ("D14:1", "Fokus mereka <b>terganggu</b>"), ("D14:4", "Concentration <b>terganggu</b>")]
c.add(f"""
<div id="pk" class="abs panel">
  <span class="chip y" id="pk-chip">02 · Pemikiran</span>
  <div class="abs glass fbox" id="pk-a" style="left:0;top:70px;width:960px;height:104px;font-size:44px;letter-spacing:-.02em">
    <span>Kriteria yang <b>kedua</b></span><span class="pill" id="pk-a1" style="margin-left:auto;font-size:32px">pemikiran</span></div>
  {''.join(f'<div class="abs glass rrow" id="pk-r{i}" style="left:0;top:{190 + i * 96}px;width:960px;height:84px;font-size:33px"><i></i><span>{txt}</span></div>' for i, (_, txt) in enumerate(pk))}
</div>
<div id="tk" class="abs panel">
  <span class="chip y" id="tk-chip">03 · Tingkah laku</span>
  <div class="abs glass fbox" id="tk-a" style="left:0;top:70px;width:960px;height:104px;font-size:44px;letter-spacing:-.02em">
    <span>Yang <b>ketiga</b></span><span class="pill" id="tk-a1" style="margin-left:auto;font-size:32px">tingkah laku</span></div>
  <div class="abs glass tcard" id="tk-c0" style="left:0;top:190px;width:472px;height:150px"><div class="t0">Perubahan yang</div><div class="t1" style="font-size:44px"><b>Ekstrem</b></div></div>
  <div class="abs glass tcard" id="tk-c1" style="left:488px;top:190px;width:472px;height:150px"><div class="t0">Perubahan yang</div><div class="t1" style="font-size:44px"><b>Sangat drastik</b></div></div>
  <div class="abs psub" id="tk-b" style="left:4px;top:362px">Contohnya, sebelum ni <b>elok je, okey je</b></div>
</div>
""")
c.show("#pk", t_d12, t_d15, fade_in=0, fade_out=0)
c.js(pop("#pk-chip", t_d12 + 0.03), rise("#pk-a", max(t_d12, T("D12:8", LEAD))), punch("#pk-a1", T("D12:14", LEAD)))
c.sfx(t_d12, "whoosh", 0.7)
c.sfx(T("D12:14", LEAD), "hit", 0.8)
for i, (wid, _) in enumerate(pk):
    c.js(slide(f"#pk-r{i}", T(wid, LEAD), -36))
    c.sfx(T(wid, LEAD), "pop", 0.8)
c.show("#tk", t_d15, t_k2, fade_in=0, fade_out=0)
c.js(pop("#tk-chip", t_d15 + 0.03), rise("#tk-a", max(t_d15, T("D15:2", LEAD))), punch("#tk-a1", T("D15:5", LEAD)),
     rise("#tk-c0", T("D15:7", LEAD)), rise("#tk-c1", T("D16:0", LEAD)), rise("#tk-b", T("D16:6", LEAD), 10, 0.3))
c.sfx(t_d15, "whoosh", 0.7)
c.sfx(T("D15:5", LEAD), "hit", 0.8)
c.sfx(T("D15:7", LEAD), "pop", 0.8)
c.sfx(T("D16:0", LEAD), "pop", 0.8)
c.sfx(T("D16:6", LEAD), "tick", 0.7)

# ====================================================================================================
# 6. 03 TINGKAH LAKU: SKIZOFRENIA (split) -> ANXIETY (stack) -> KEMURUNGAN (split)
# ====================================================================================================
sz = [("D19:1", "Curiga dekat orang lain"), ("D19:8", "Rasa macam diri dia <b>tak selamat</b>"), ("D19:16", "Pergi <b>serang jiran</b> sebelah rumah dia")]
c.add(f"""
<div id="sz" class="abs panel">
  <span class="chip y" id="sz-chip">03 · Tingkah laku</span>
  <div class="abs glass fbox" id="sz-a" style="left:0;top:70px;width:960px;height:104px;font-size:48px;letter-spacing:-.02em">
    <span>Skizofrenia</span><span class="pill" id="sz-a1" style="margin-left:auto;font-size:30px">contoh</span></div>
  {''.join(f'<div class="abs glass rrow" id="sz-r{i}" style="left:0;top:{190 + i * 96}px;width:960px;height:84px;font-size:33px"><i></i><span>{txt}</span></div>' for i, (_, txt) in enumerate(sz))}
</div>
<div id="km" class="abs panel">
  <span class="chip y" id="km-chip">03 · Tingkah laku</span>
  <div class="abs glass fbox" id="km-a" style="left:0;top:70px;width:960px;height:104px;font-size:48px;letter-spacing:-.02em"><span>Kemurungan</span></div>
  <div class="abs glass tcard" id="km-c0" style="left:0;top:190px;width:472px;height:176px"><div class="t0">Sebelum ni</div><div class="t1">Keluar jalan-jalan<br>dengan kawan-kawan</div></div>
  <div class="abs glass tcard" id="km-c1" style="left:488px;top:190px;width:472px;height:176px;border-color:rgba(255,203,69,.55)"><div class="t0">Sekarang ni</div><div class="t1">Dah mula<br><b>menyendiri</b></div></div>
</div>
<div id="kw" class="abs panel">
  <span class="chip" id="kw-chip">Kawan-kawan · kenalan</span>
  <div class="abs glass tcard" id="kw-c0" style="left:0;top:70px;width:472px;height:176px"><div class="t0">Kita nampak ada</div><div class="t1">Kawan-kawan,<br>kenalan</div></div>
  <div class="abs glass tcard" id="kw-c1" style="left:488px;top:70px;width:472px;height:176px"><div class="t0">Yang ada</div><div class="t1"><b>Gejala-gejala</b><br>macam ni</div></div>
  <div class="abs glass fbox" id="kw-f" style="left:0;top:262px;width:960px;height:104px;font-size:36px;letter-spacing:-.015em">
    <span>Cepat-cepat <b>galakkan</b> mereka</span><span class="pill" id="kw-f1" style="margin-left:auto;font-size:30px">dapatkan rawatan</span></div>
</div>
""")
c.show("#sz", t_dr2, t_d20, fade_in=0, fade_out=0.15)
c.js(pop("#sz-chip", t_dr2 + 0.03), rise("#sz-a", T("D18:5", LEAD)), punch("#sz-a1", T("D19:22", LEAD)))
c.sfx(t_dr2, "whoosh", 0.7)
c.sfx(T("D18:5", LEAD), "hit", 0.8)
for i, (wid, _) in enumerate(sz):
    c.js(slide(f"#sz-r{i}", T(wid, LEAD), -36))
    c.sfx(T(wid, LEAD), "pop", 0.8)
c.sfx(T("D19:22", LEAD), "tick")
c.show("#ax", t_d20, t_d21, fade_out=0.15)
c.js(pop("#ax-chip", t_d20 + 0.03), slide("#ax-0", T("D20:5", LEAD)), slide("#ax-1", T("D21:0", LEAD)), slide("#ax-2", T("D21:3", LEAD)))
c.sfx(t_d20, "whoosh", 0.6)
c.sfx(T("D20:5", LEAD), "hit", 0.8)
c.sfx(T("D21:0", LEAD), "pop", 0.8)
c.sfx(T("D21:3", LEAD), "pop", 0.8)
c.show("#km", t_d21, t_d23, fade_out=0.15)
c.js(pop("#km-chip", t_d21 + 0.03), rise("#km-a", T("D21:13", LEAD)), rise("#km-c0", T("D22:6", LEAD)), rise("#km-c1", T("D22:14", LEAD)))
c.sfx(t_d21, "whoosh", 0.7)
c.sfx(T("D21:13", LEAD), "hit", 0.8)
c.sfx(T("D22:6", LEAD), "pop", 0.8)
c.sfx(T("D22:14", LEAD), "pop", 0.8)

# ====================================================================================================
# 7. KITA AKAN NILAI -> CEPAT-CEPAT DAPATKAN BANTUAN (stack) -> KAWAN-KAWAN, KENALAN: GALAKKAN MEREKA (split)
# ====================================================================================================
c.show("#nl", t_d23, t_d26, fade_out=0.15)
c.js(pop("#nl-chip", t_d23 + 0.03), slide("#nl-0", T("D23:3", LEAD)), slide("#nl-1", T("D24:1", LEAD)), slide("#nl-2", T("D24:8", LEAD)),
     slide("#nl-3", T("D25:3", LEAD)))
c.sfx(t_d23, "whoosh", 0.6)
c.sfx(T("D23:3", LEAD), "pop", 0.8)
c.sfx(T("D24:1", LEAD), "pop", 0.7)
c.sfx(T("D24:8", LEAD), "hit", 0.8)
c.sfx(T("D25:3", LEAD), "pop", 0.8)
c.show("#kw", t_d26, t_fin + 0.05, fade_out=0)
c.js(pop("#kw-chip", t_d26 + 0.03), rise("#kw-c0", T("D26:5", LEAD)), rise("#kw-c1", T("D26:9", LEAD)), rise("#kw-f", T("D26:12", LEAD)),
     punch("#kw-f1", T("D26:17", LEAD)))
c.sfx(t_d26, "whoosh", 0.7)
c.sfx(T("D26:5", LEAD), "pop", 0.8)
c.sfx(T("D26:9", LEAD), "pop", 0.8)
c.sfx(T("D26:12", LEAD), "pop", 0.8)
c.sfx(T("D26:17", LEAD), "hit", 0.9)

# ====================================================================================================
# 8. END CARD   (full screen over the held last frame; his own words)
# ====================================================================================================
fl = [("Emosi", "perubahan yang drastik"), ("Pemikiran", "selalu berfikiran negatif"), ("Tingkah laku", "perubahan yang ekstrem")]
c.add(f"""
<div id="fin" class="abs" style="inset:0;visibility:hidden">
  <div class="abs" style="left:60px;top:300px"><span class="chip" id="fin-chip">Tiga kumpulan</span></div>
  <div class="abs fbig" id="fin-0" style="left:60px;top:388px;font-size:88px">Cepat-cepat</div>
  <div class="abs fbig" id="fin-1" style="left:60px;top:484px;font-size:88px">dapatkan</div>
  <div class="abs fser" id="fin-2" style="left:56px;top:586px">bantuan.</div>
  <i class="abs" id="fin-bar" style="left:60px;top:770px;width:560px;height:9px;border-radius:5px;background:{YELLOW};transform-origin:left center"></i>
  {''.join(f'<div class="abs flist" id="fin-l{i}" style="left:60px;top:{836 + i * 92}px"><b>0{i + 1}</b>{a}<span>{b}</span></div>' for i, (a, b) in enumerate(fl))}
  <div class="abs" id="fin-by" style="left:60px;top:1180px;width:960px;display:flex;align-items:center;gap:20px">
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
     *[slide(f"#fin-l{i}", t_fin + 1.0 + 0.24 * i, -40) for i in range(len(fl))],
     rise("#fin-by", t_fin + 2.0, 26, 0.45))
c.sfx(t_fin, "whoosh", 0.8)
c.sfx(t_fin + 0.5, "hit", 0.8)
for i in range(len(fl)):
    c.sfx(t_fin + 1.0 + 0.24 * i, "tick", 0.6)
c.sfx(t_fin + 2.0, "pop", 0.6)

c.write()
print("keys:", [(round(k[0], 2), k[1]) for k in keys])
for p in pages:
    print(f"  {p['start']:6.2f}-{p['end']:6.2f} {str(p['pos']):5s} {p['text']}")
