"""ASTROAWANI_SHORT_07 storyboard — builds comp/index.html.

"Adakah ketiadaan simptom sudah mencukupi untuk menganggap seseorang itu pulih?":
banyak elemen yang doktor tengok -> sit down satu hingga dua jam -> tanya everything (masalah personal, bahan terlarang,
waktu kecil) -> kaitkan dengan simptom -> linkage, sejarah -> mental status examination, depan-depan, by observation
(nangis-nangis: kemurungan; pandang sekeliling, curiga: psikosis) -> ubat yang sewajarnya, appointment seterusnya,
penilaian -> 01 simptom yang sebelum ni -> 02 keupayaan tidur -> fokus dan motivation -> fungsi harian -> hubungan
dengan orang lain.
Every graphic is anchored to the word it illustrates (ids are 'ISLAND:index' from aligned.json).

Source (AWANI Pagi, 1920x1080 @ 25; source frames are pts*25):
  host single ............ 27067-27532  (his question; face at source ~(925, 275))
  wide two-shot .......... 27533-27649  (the answer's first words; Dr Azren at source ~(478, 380))
  Dr Azren single ........ 27650-30820  (the station's name super replaces the strap text 1107.4-1113.6 s)
  station wipe ........... 30821-       (after the answer; not in the cut)
In the host's single and in the two-shot only the speaker is shown, in a framed window; the strap (source y 878-950)
and the logo (x 1530-1762, y 90-202) stay out of frame throughout.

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
    "aw_qh":     {"win": QWIN, "face": (528, 270), "s": 1.6, "fixed": (1470, 440)},
    # ... the host in his single (source x 455-1415, y 35-655) ...
    "aw_qhs":    {"win": QWIN, "face": (520, 265), "s": 1.0, "fixed": (925, 275)},
    # ... and Dr Azren out of the two-shot as the answer starts (source x 189-789, y 243-631)
    "aw_qd":     {"win": QWIN, "face": (440, 280), "s": 1.6, "fixed": (478, 380)},
    # the station's split screen cropped onto Dr Azren's window (source x 116-596, y 214-697 / x 131-581, y 218-671)
    "aw_st":     {"win": SWIN, "face": (400, 330), "s": 1.667, "fixed": (356, 412)},
    "aw_st2":    {"win": SWIN, "face": (400, 345), "s": 1.78, "fixed": (356, 412)},
})
kit.CHROME.update({"aw_med": (1, 1, 0, 0, 1), "aw_med2": (1, 1, 0, 0, 1), "aw_split": (0, 0, 0, 1, 1), "aw_split2": (0, 0, 0, 1, 1),
                   **{k: (0, 0, 1, 0, 1) for k in ("aw_qhs", "aw_qh", "aw_qd", "aw_st", "aw_st2")}})

c = Comp(HERE, "awani-s07")
for f in ("face_dr0.json",):                                        # his single shot, tracked on the source
    c.face_track(f)
c.network(seed=71)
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
t_ans = rng_out("D0:2")                      # "banyak elemen ..."  the answer starts, on the wide two-shot
t_dr = src_frame(27650)                      # -> Dr Azren's single ("doktor akan sit down dengan dia")  -> full
t_b = rng_out("D2:1")                        # "doktor akan tanya everything"                            -> split
t_c = rng_out("D5:0")                        # "kita cuba kaitkan ..."                                   -> full
t_d = rng_out("D6:0")                        # "Dan kalau kita dah dapat dia punya linkage tu"           -> split
t_e = rng_out("D10:7")                       # "Kalau dia nampak macam nangis-nangis"                    -> full
t_f = rng_out("D14:1")                       # "doktor akan bagi ubat yang sewajarnya"                   -> split
t_g = rng_out("D18:9")                       # "Contohlah, bila dia ada kemurungan"                      -> full
t_h = rng_out("D21:3")                       # "Yang kedua adalah keupayaan dia untuk tidur"             -> split
t_h2 = rng_out("D25:1")                      # "di mana mereka kerap terjaga malam"                      -> full
t_i = rng_out("D26:1")                       # "Yang seterusnya adalah fokus dan juga motivation dia"    -> split
t_j = rng_out("D28:1")                       # "Seterusnya fungsi harian dia"                            -> full
t_k = rng_out("D31:1")                       # "Hubungan dia dengan orang lain pun ..."                  -> split
# end card over the held last frame; never later than the last speech frame + 1
t_fin = min(qf(c.speech_end + 0.12), qf(c.edl["ranges"][-1]["out"] + c.edl["ranges"][-1]["end"] - c.edl["ranges"][-1]["start"]))
END = c.dur
# the question is on the host's single, the answer's first words on the wide two-shot, the rest on Dr Azren's single
assert src_frame(27533) <= t_ans < t_dr == rng_out("D1:0"), (src_frame(27533), t_ans, t_dr)
assert c.edl["ranges"][-1]["end"] < 30821 / FPS, "the station wipe after the answer must stay out of the cut"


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




keys = [(0, "off", "cut"), (t_win, "aw_qhs", "cut"), (t_ans, "aw_qd", "cut")]
for t0, t1, a, b in ((t_dr, t_b, "aw_med", "aw_med2"), (t_b, t_c, "aw_split", "aw_split2"), (t_c, t_d, "aw_med2", "aw_med"),
                     (t_d, t_e, "aw_split2", "aw_split"), (t_e, t_f, "aw_med", "aw_med2"), (t_f, t_g, "aw_split", "aw_split2"),
                     (t_g, t_h, "aw_med2", "aw_med"), (t_h, t_h2, "aw_split2", "aw_split"), (t_h2, t_i, "aw_med", "aw_med2"),
                     (t_i, t_j, "aw_split", "aw_split2"), (t_j, t_k, "aw_med2", "aw_med"), (t_k, t_fin, "aw_split2", "aw_split")):
    keys.append((t0, a, "cut"))
    alternate(keys, t0, t1, a, b)
keys.append((t_fin, "off", "cut"))           # the held last frame stays under the end card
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
    "H1:6": C, "H1:7": Y, "H1:14": C, "H1:19": Y,
    "D0:2": Y, "D0:3": Y, "D0:12": C, "D1:2": Y, "D1:3": Y, "D1:9": C, "D1:11": Y, "D1:12": Y,
    "D2:3": C, "D2:4": Y, "D2:7": C, "D2:8": Y, "D3:3": Y, "D3:4": Y, "D3:8": C, "D3:9": Y, "D4:1": Y,
    "D5:2": Y, "D5:6": C, "D5:12": C, "D5:15": Y, "D5:17": Y, "D6:7": Y, "D6:11": C,
    "D7:3": C, "D7:5": Y, "D7:6": Y, "D7:7": Y, "D8:5": C, "D8:7": Y, "D9:3": C,
    "D10:1": C, "D10:2": C, "D10:5": Y, "D10:11": Y, "D10:17": C, "D11:2": Y,
    "D12:3": C, "D12:4": C, "D12:6": Y, "D13:8": C, "D13:15": Y,
    "D14:4": Y, "D14:6": C, "D15:8": Y, "D15:10": C, "D16:5": C, "D17:2": C, "D17:3": C, "D17:7": Y,
    "D18:0": Y, "D18:2": C, "D19:3": Y, "D19:6": C, "D19:8": Y, "D19:10": C, "D19:11": C, "D19:14": Y, "D19:15": Y,
    "D20:3": C, "D20:6": Y, "D21:1": C, "D21:4": Y, "D21:6": C, "D21:9": Y, "D22:4": C, "D23:3": C, "D23:4": C,
    "D24:1": C, "D24:7": Y, "D24:8": Y, "D25:4": C, "D25:5": Y, "D25:6": Y, "D25:9": Y, "D25:10": C, "D25:16": Y, "D25:17": C,
    "D26:5": Y, "D26:8": Y, "D27:6": C, "D27:8": Y, "D27:9": C, "D28:4": Y, "D28:5": Y,
    "D29:7": C, "D29:8": Y, "D29:10": C, "D29:11": C, "D30:2": Y, "D30:3": Y, "D30:7": C,
    "D31:1": Y, "D31:4": C, "D31:5": C, "D31:9": Y,
}
# a new caption page on every jump cut, plus the phrase starts inside the longer ranges
breaks = {next(w["id"] for w in c.words if w["range"] == n) for n in range(len(c.edl["ranges"]))}
breaks |= {"D0:8", "D1:8", "D3:8", "D5:6", "D5:8", "D5:11", "D5:15", "D6:5", "D7:4", "D10:18", "D12:5", "D13:11", "D15:8", "D17:4",
           "D17:8", "D19:9", "D19:13", "D24:5", "D25:7", "D25:16", "D29:7", "D30:4", "D31:7"}
# ... minus the cuts that would strand one or two words on a page of their own
breaks -= {"H1:6", "D6:11", "D13:7", "D19:0", "D21:0", "D24:1", "D28:4", "D29:3"}
# words that never open a caption's second line: particles and the tail of a fixed pair
no_start = {w["id"] for w in c.words if re.sub(r"[,.?!]+$", "", w["text"]).lower() in {"ni", "tu", "je", "pun", "ke", "pula", "itu", "lagi", "dia"}}
# a caption never comes up before the picture it belongs to: a word that starts on a layout change waits for that frame
SPANS = [(0, t_dr, "q"), (t_dr, t_b, "top"), (t_b, t_c, "seam"), (t_c, t_d, "top"), (t_d, t_e, "seam"), (t_e, t_f, "top"),
         (t_f, t_g, "seam"), (t_g, t_h, "top"), (t_h, t_h2, "seam"), (t_h2, t_i, "top"), (t_i, t_j, "seam"), (t_j, t_k, "top"),
         (t_k, t_fin, "seam"), (t_fin, END, None)]
held = [(w, a) for w in c.words for a, _, _ in SPANS if a <= w["start"] < a + 0.04]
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
  <div id="qc-title" class="abs" style="left:60px;top:250px;width:960px;transform-origin:0% 50%">
    <div class="qt1" style="font-size:66px">Adakah ketiadaan simptom</div>
    <div class="qt1" style="font-size:66px">sudah mencukupi untuk</div>
    <div class="qt1" style="font-size:66px">menganggap seseorang</div>
    <div class="qt2" style="font-size:66px">itu <span class="qhl" id="qc-hl" style="font-size:104px">pulih<i id="qc-ul"></i></span><span class="qm" style="font-size:104px">?</span></div>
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
    f"tl.fromTo('#qc-ul', {{scaleX:0}}, {{scaleX:1, duration:0.45, ease:'power3.out'}}, {T('H1:19', LEAD)});",
    f"tl.fromTo('#qc-hl', {{scale:1}}, {{scale:1.07, duration:0.16, ease:'power2.out', yoyo:true, repeat:1, transformOrigin:'50% 80%'}}, {T('H1:19', LEAD)});",
    f"tl.to('#qc-host', {{opacity:1, duration:0.25, ease:'power2.out'}}, {qf(t_win + 0.3)});",
    f"tl.set('#qc-host', {{opacity:0}}, {t_ans});",
    f"tl.set('#qc-dr', {{opacity:1}}, {t_ans});",
    # hand over to the answer: the card clears upward as the picture cuts to Dr Azren's single
    f"tl.to('#qc-top, #qc-title', {{y:-70, opacity:0, duration:0.36, ease:'power3.in', stagger:0.04}}, {qf(t_dr - 0.5)});",
)
c.sfx(t_lift, "whoosh", 0.7)
c.sfx(T("H1:19", LEAD), "tick")
c.sfx(t_ans, "pop", 0.7)
c.sfx(t_dr - 0.4, "whoosh")

# ====================================================================================================
# 2. NAME LOWER-THIRD + THE SIDE STACKS   (full-bleed: stack right of the speaker)
# ====================================================================================================
STACK = "left:694px;top:500px;width:352px"
c.add(f"""
<div id="src" class="abs credit" style="left:60px;top:1712px;font-size:23px;visibility:hidden">Sumber · AWANI Pagi, Astro AWANI</div>
<div id="lt" class="abs" style="left:56px;top:1164px;visibility:hidden">
  <div class="lt-clip"><div id="lt-in" class="lt-in"><i></i><div><div class="lt1">DR AZREN</div><div class="lt2">Doktor Psikiatri</div><div class="lt3">Mental Health Advocate</div></div></div></div>
</div>
<div id="sd" class="abs" style="{STACK};visibility:hidden">
  <span class="chip solid" id="sd-chip">Banyak elemen</span>
  <div class="glass krow" id="sd-0"><div class="k0">Doktor akan</div><div class="k1"><b>Sit down</b></div><div class="m2"><span class="ib" id="sd-0a">dengan dia</span></div></div>
  <div class="glass mrow" id="sd-1"><div class="m0">Duduk kira-kira dalam</div><div class="m1"><span class="ib" id="sd-1a">Satu hingga</span></div><div class="m1"><span class="ib" id="sd-1b"><b>dua jam</b></span></div></div>
</div>
<div id="kt" class="abs" style="{STACK};visibility:hidden">
  <span class="chip solid" id="kt-chip">Kaitkan</span>
  <div class="glass krow" id="kt-0"><div class="k0">Kita cuba</div><div class="k1"><b>Kaitkan</b></div></div>
  <div class="glass mrow" id="kt-1"><div class="m0">Perubahan-perubahan</div><div class="m1"><span class="ib" id="kt-1a">Benda-benda</span></div><div class="m2"><span class="ib" id="kt-1b">yang dia alami</span></div>
    <div class="m2"><span class="ib" id="kt-1c">dalam <b>kehidupan</b> dia</span></div></div>
  <div class="glass mrow" id="kt-2"><div class="m0">Menyebabkan</div><div class="m1"><span class="ib" id="kt-2a"><b>Simptom</b></span></div><div class="m2"><span class="ib" id="kt-2b">tersebut berlaku</span></div></div>
</div>
<div id="ob" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="ob-chip">By observation</span>
  <div class="glass mrow" id="ob-0"><div class="m0">Kalau dia nampak macam</div><div class="m1"><span class="ib" id="ob-0a">Nangis-nangis</span></div>
    <div class="m2"><span class="ib" id="ob-0b">petanda</span> <span class="ib" id="ob-0c"><b style="color:{YELLOW}">kemurungan</b></span></div></div>
  <div class="glass mrow" id="ob-1"><div class="m0">Ada pesakit yang</div><div class="m1"><span class="ib" id="ob-1a">Pandang sekeliling</span></div><div class="m1"><span class="ib" id="ob-1b">Rasa curiga</span></div>
    <div class="m2"><span class="ib" id="ob-1c">petanda</span> <span class="ib" id="ob-1d"><b style="color:{YELLOW}">psikosis</b></span></div></div>
</div>
<div id="s1" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="s1-chip">01 · Simptom</span>
  <div class="glass mrow" id="s1-0"><div class="m0">Bila dia ada kemurungan</div><div class="m1"><span class="ib" id="s1-0a">Rasa <b>sedih</b></span></div><div class="m2"><span class="ib" id="s1-0b">yang berpanjangan</span></div></div>
  <div class="glass mrow" id="s1-1"><div class="m0">Adakah</div><div class="m1"><span class="ib" id="s1-1a">Masih berlaku lagi</span></div><div class="m2"><span class="ib" id="s1-1b">dua minggu kebelakangan ni</span></div></div>
  <div class="glass mrow" id="s1-2"><div class="m0">Selepas berikan ubat</div><div class="m1"><span class="ib" id="s1-2a">Adakah ianya</span></div><div class="m1"><span class="ib" id="s1-2b"><b>berkurang</b></span></div></div>
</div>
<div id="t2" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="t2-chip">02 · Tidur</span>
  <div class="glass mrow" id="t2-0"><div class="m0">Di mana mereka</div><div class="m1"><span class="ib" id="t2-0a">Kerap terjaga</span></div><div class="m1"><span class="ib" id="t2-0b"><b>malam</b></span></div></div>
  <div class="glass mrow" id="t2-1"><div class="m0">Susah nak</div><div class="m1"><span class="ib" id="t2-1a"><b>Initiate</b> tidur</span></div></div>
  <div class="glass mrow" id="t2-2"><div class="m0">Kita akan tengok juga</div><div class="m1"><span class="ib" id="t2-2a"><b>Performance</b></span></div><div class="m2"><span class="ib" id="t2-2b">tidur dia macam mana</span></div></div>
</div>
<div id="fh" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="fh-chip">04 · Fungsi</span>
  <div class="glass krow" id="fh-0"><div class="k0">Seterusnya</div><div class="k1 sm"><span class="ib" id="fh-0a"><b>Fungsi</b> harian</span></div></div>
  <div class="glass mrow" id="fh-1"><div class="m0">Dah mula tahu</div><div class="m1"><span class="ib" id="fh-1a">Menguruskan</span></div><div class="m1"><span class="ib" id="fh-1b"><b>tekanan</b></span></div>
    <div class="m2"><span class="ib" id="fh-1c">di tempat kerja</span></div></div>
  <div class="glass mrow" id="fh-2"><div class="m0">Boleh menjalankan</div><div class="m1"><span class="ib" id="fh-2a"><b>Rutin</b> harian</span></div><div class="m2"><span class="ib" id="fh-2b">seperti biasa di rumah</span></div></div>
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
.gs{{font-weight:700;font-size:23px;color:{MUTED};margin-top:4px;white-space:nowrap;}}
.gcard{{width:310px;height:214px;padding:18px 22px;}}
.gcard u{{position:absolute;inset:-2px;border-radius:26px;border:3px solid {YELLOW};opacity:0;}}
.panel{{left:60px;top:1050px;width:960px;height:480px;visibility:hidden;}}
.panel > .chip, #sd-chip, #kt-chip, #ob-chip, #s1-chip, #t2-chip, #fh-chip{{opacity:0;}}
""")
c.show("#src", t_dr, t_fin, fade_in=0.3, fade_out=0)
c.show("#lt", t_dr + 0.5, t_b, fade_out=0)
c.js(f"tl.fromTo('#lt-in', {{xPercent:-104}}, {{xPercent:0, duration:0.5, ease:'power3.out'}}, {qf(t_dr + 0.5)});",
     f"tl.to('#lt-in', {{xPercent:-104, duration:0.36, ease:'power3.in'}}, {qf(t_b - 0.42)});")
# A. doktor akan sit down dengan dia, duduk kira-kira dalam satu hingga dua jam
c.show("#sd", t_dr + 0.03, t_b, fade_out=0)
c.js(pop("#sd-chip", t_dr + 0.03), slide("#sd-0", t_dr + 0.08), rise("#sd-0a", T("D1:4", LEAD), 10, 0.28), slide("#sd-1", T("D1:6", LEAD)),
     rise("#sd-1a", T("D1:9", LEAD), 14, 0.28), rise("#sd-1b", T("D1:11", LEAD), 14, 0.28))
c.sfx(t_dr + 0.03, "pop")
c.sfx(T("D1:2", LEAD), "hit", 0.8)
c.sfx(T("D1:6", LEAD), "pop", 0.8)
c.sfx(T("D1:9", LEAD), "tick", 0.7)
c.sfx(T("D1:11", LEAD), "hit", 0.8)
# C. kita cuba kaitkan: perubahan-perubahan, benda-benda yang dia alami -> menyebabkan simptom tersebut berlaku
c.show("#kt", t_c, t_d, fade_out=0)
c.js(pop("#kt-chip", t_c + 0.03), slide("#kt-0", max(t_c + 0.05, T("D5:1", LEAD))), slide("#kt-1", T("D5:5", LEAD)), rise("#kt-1a", T("D5:7", LEAD), 14, 0.28),
     rise("#kt-1b", T("D5:8", LEAD), 10, 0.28), rise("#kt-1c", T("D5:11", LEAD), 10, 0.28), slide("#kt-2", T("D5:15", LEAD)),
     rise("#kt-2a", T("D5:17", LEAD), 14, 0.28), rise("#kt-2b", T("D5:18", LEAD), 10, 0.28))
c.sfx(t_c, "whoosh", 0.6)
c.sfx(max(t_c + 0.05, T("D5:1", LEAD)), "pop", 0.8)
c.sfx(T("D5:5", LEAD), "pop", 0.8)
c.sfx(T("D5:7", LEAD), "tick", 0.7)
c.sfx(T("D5:11", LEAD), "tick", 0.7)
c.sfx(T("D5:15", LEAD), "pop", 0.8)
c.sfx(T("D5:17", LEAD), "hit", 0.8)
# E. by observation: nangis-nangis -> kemurungan; pandang sekeliling, rasa curiga -> psikosis
c.show("#ob", t_e, t_f, fade_out=0)
c.js(pop("#ob-chip", t_e + 0.03), slide("#ob-0", t_e + 0.08), rise("#ob-0a", T("D10:11", LEAD), 14, 0.28), rise("#ob-0b", T("D10:17", LEAD), 10, 0.28),
     rise("#ob-0c", T("D11:2", LEAD), 10, 0.28), slide("#ob-1", T("D12:0", LEAD)), rise("#ob-1a", T("D12:3", LEAD), 14, 0.28),
     rise("#ob-1b", T("D12:5", LEAD), 14, 0.28), rise("#ob-1c", T("D13:8", LEAD), 10, 0.28), rise("#ob-1d", T("D13:15", LEAD), 10, 0.28))
c.sfx(t_e, "whoosh", 0.6)
c.sfx(T("D10:11", LEAD), "pop", 0.8)
c.sfx(T("D10:17", LEAD), "tick", 0.7)
c.sfx(T("D11:2", LEAD), "hit", 0.8)
c.sfx(T("D12:0", LEAD), "pop", 0.8)
c.sfx(T("D12:3", LEAD), "tick", 0.7)
c.sfx(T("D12:5", LEAD), "tick", 0.7)
c.sfx(T("D13:8", LEAD), "tick", 0.7)
c.sfx(T("D13:15", LEAD), "hit", 0.8)
# G. 01 simptom yang sebelum ni: rasa sedih yang berpanjangan -> masih berlaku lagi? -> berkurang?
c.show("#s1", t_g, t_h, fade_out=0)
c.js(pop("#s1-chip", t_g + 0.03), slide("#s1-0", T("D19:0", LEAD)), rise("#s1-0a", T("D19:5", LEAD), 14, 0.28), rise("#s1-0b", T("D19:7", LEAD), 10, 0.28),
     slide("#s1-1", T("D19:9", LEAD)), rise("#s1-1a", T("D19:10", LEAD), 14, 0.28), rise("#s1-1b", T("D19:13", LEAD), 10, 0.28),
     slide("#s1-2", T("D20:0", LEAD)), rise("#s1-2a", T("D20:4", LEAD), 14, 0.28), rise("#s1-2b", T("D20:6", LEAD), 14, 0.28))
c.sfx(t_g, "whoosh", 0.6)
c.sfx(t_g + 0.03, "pop", 0.8)
c.sfx(T("D19:0", LEAD), "pop", 0.8)
c.sfx(T("D19:5", LEAD), "hit", 0.8)
c.sfx(T("D19:9", LEAD), "pop", 0.8)
c.sfx(T("D19:13", LEAD), "tick", 0.7)
c.sfx(T("D20:0", LEAD), "pop", 0.8)
c.sfx(T("D20:6", LEAD), "hit", 0.8)
# H2. 02 tidur: kerap terjaga malam, susah nak initiate tidur, performance tidur dia
c.show("#t2", t_h2, t_i, fade_out=0)
c.js(on("#t2-chip", t_h2), slide("#t2-0", t_h2 + 0.05), rise("#t2-0a", T("D25:4", LEAD), 14, 0.28), rise("#t2-0b", T("D25:6", LEAD), 14, 0.28),
     slide("#t2-1", T("D25:7", LEAD)), rise("#t2-1a", T("D25:9", LEAD), 14, 0.28), slide("#t2-2", T("D25:12", LEAD)),
     rise("#t2-2a", T("D25:16", LEAD), 14, 0.28), rise("#t2-2b", T("D25:17", LEAD), 10, 0.28))
c.sfx(t_h2, "whoosh", 0.6)
c.sfx(T("D25:4", LEAD), "pop", 0.8)
c.sfx(T("D25:6", LEAD), "tick", 0.7)
c.sfx(T("D25:7", LEAD), "pop", 0.8)
c.sfx(T("D25:9", LEAD), "hit", 0.8)
c.sfx(T("D25:12", LEAD), "pop", 0.8)
c.sfx(T("D25:16", LEAD), "hit", 0.8)
# J. 04 fungsi harian: menguruskan tekanan di tempat kerja, rutin harian seperti biasa di rumah
c.show("#fh", t_j, t_k, fade_out=0)
c.js(pop("#fh-chip", t_j + 0.03), slide("#fh-0", t_j + 0.05), rise("#fh-0a", T("D28:4", LEAD), 14, 0.28), slide("#fh-1", T("D29:0", LEAD)),
     rise("#fh-1a", T("D29:7", LEAD), 14, 0.28), rise("#fh-1b", T("D29:8", LEAD), 14, 0.28), rise("#fh-1c", T("D29:9", LEAD), 10, 0.28),
     slide("#fh-2", T("D30:0", LEAD)), rise("#fh-2a", T("D30:2", LEAD), 14, 0.28), rise("#fh-2b", T("D30:4", LEAD), 10, 0.28))
c.sfx(t_j, "whoosh", 0.6)
c.sfx(T("D28:4", LEAD), "hit", 0.8)
c.sfx(T("D29:0", LEAD), "pop", 0.8)
c.sfx(T("D29:8", LEAD), "hit", 0.8)
c.sfx(T("D29:9", LEAD), "tick", 0.7)
c.sfx(T("D30:0", LEAD), "pop", 0.8)
c.sfx(T("D30:2", LEAD), "hit", 0.8)

# ====================================================================================================
# 3. SPLIT PANELS   (speaker above, panel below)
# ====================================================================================================
FIVE = ["Simptom", "Tidur", "Fokus", "Fungsi", "Hubungan"]
c.add(f"""
<div id="ty" class="abs panel">
  <span class="chip" id="ty-chip">Sejarah dia</span>
  <div class="abs glass fbox" id="ty-a" style="left:0;top:70px;width:960px;height:104px;font-size:44px;letter-spacing:-.02em">
    <span>Doktor akan tanya</span><span class="pill" id="ty-a1" style="margin-left:auto">everything</span></div>
  <div class="abs glass rrow" id="ty-r0" style="left:0;top:190px;width:960px;height:72px;font-size:32px"><i></i><span>Masalah <b>personal</b> dia</span></div>
  <div class="abs glass rrow" id="ty-r1" style="left:0;top:274px;width:960px;height:72px;font-size:32px"><i></i><span>Sejarah pengambilan <b>bahan terlarang</b></span></div>
  <div class="abs glass rrow" id="ty-r2" style="left:0;top:358px;width:960px;height:72px;font-size:32px"><i></i><span>Sejarah dia <b>waktu kecil</b> dulu macam mana</span></div>
  <div class="abs psub" id="ty-b" style="left:4px;top:442px"><b>Everything</b> kita akan tengok</div>
</div>
<div id="ms" class="abs panel">
  <span class="chip" id="ms-chip">Penilaian</span>
  <div class="abs glass fbox" id="ms-a" style="left:0;top:70px;width:960px;height:96px;font-size:38px;letter-spacing:-.015em">
    <span>Dah dapat dia punya <b>linkage</b></span><span class="pill" id="ms-a1" style="margin-left:auto;font-size:30px">sejarah dia</span></div>
  <div class="abs glass tcard" id="ms-c" style="left:0;top:180px;width:960px;height:152px"><div class="t0">Kita akan buat penilaian seperti</div>
    <div class="t1" style="font-size:46px"><span class="ib" id="ms-c1"><b>Mental status examination</b></span></div></div>
  <div class="abs glass rrow" id="ms-r0" style="left:0;top:346px;width:960px;height:62px;font-size:30px"><i></i><span>Doktor akan tengok pesakit tu <b>depan-depan</b></span></div>
  <div class="abs glass rrow" id="ms-r1" style="left:0;top:418px;width:960px;height:62px;font-size:30px"><i></i><span>Perubahan <b>bentuk badan</b> dia</span>
    <span class="pill" id="ms-r1a" style="margin-left:auto;font-size:25px;padding:4px 14px 5px">by observation</span></div>
</div>
<div id="ub" class="abs panel">
  <span class="chip" id="ub-chip">Ubat</span>
  <div class="abs glass fbox" id="ub-a" style="left:0;top:70px;width:960px;height:104px;font-size:42px;letter-spacing:-.02em">
    <span>Doktor akan bagi</span><span class="pill" id="ub-a1" style="margin-left:auto;font-size:30px">ubat yang sewajarnya</span></div>
  <div class="abs glass tcard" id="ub-c0" style="left:0;top:190px;width:472px;height:176px"><div class="t0">Bila kita bagi ubat</div>
    <div class="t1" style="font-size:38px"><span class="ib" id="ub-c0a"><b>Appointment</b></span><br><span class="ib" id="ub-c0b">yang seterusnya</span></div></div>
  <div class="abs glass tcard" id="ub-c1" style="left:488px;top:190px;width:472px;height:176px"><div class="t0">Selepas dia makan ubat</div>
    <div class="t1" style="font-size:38px"><span class="ib" id="ub-c1a">Kita akan buat</span><br><span class="ib" id="ub-c1b"><b>penilaian</b></span></div></div>
  <div class="abs psub" id="ub-b" style="left:4px;top:388px">dari segi dia punya <b>simptom yang sebelum ni</b></div>
</div>
<div id="td" class="abs panel">
  <span class="chip y" id="td-chip">02 · Tidur</span>
  <div class="abs glass fbox" id="td-a" style="left:0;top:70px;width:960px;height:104px;font-size:44px;letter-spacing:-.02em">
    <span>Yang <b>kedua</b></span><span class="pill" id="td-a1" style="margin-left:auto;font-size:30px">keupayaan dia untuk tidur</span></div>
  <div class="abs glass rrow" id="td-r" style="left:0;top:190px;width:960px;height:76px;font-size:32px"><i></i><span>Selalu juga kita akan <b>menilai</b> benda ni</span></div>
  <div class="abs glass tcard" id="td-c" style="left:0;top:282px;width:960px;height:160px"><div class="t0">Kebanyakan simptom yang akan affect</div>
    <div class="t1" style="font-size:48px"><span class="ib" id="td-c1">Gangguan <b>tidur</b></span></div></div>
</div>
<div id="fk" class="abs panel">
  <span class="chip y" id="fk-chip">03 · Fokus</span>
  <div class="abs glass tcard" id="fk-c0" style="left:0;top:70px;width:472px;height:164px"><div class="t0">Yang seterusnya adalah</div><div class="t1" style="font-size:54px"><span class="ib" id="fk-c0a"><b>Fokus</b></span></div></div>
  <div class="abs glass tcard" id="fk-c1" style="left:488px;top:70px;width:472px;height:164px"><div class="t0">Dan juga</div><div class="t1" style="font-size:50px"><span class="ib" id="fk-c1a"><b>Motivation</b> dia</span></div></div>
  <div class="abs glass rrow" id="fk-r0" style="left:0;top:250px;width:960px;height:76px;font-size:32px"><i></i><span>Sama ada dia dah boleh <b>fokus</b></span></div>
  <div class="abs glass rrow" id="fk-r1" style="left:0;top:338px;width:960px;height:76px;font-size:32px"><i></i><span>Buat <b>tugas-tugasan harian</b> dia</span></div>
</div>
<div id="hb" class="abs panel">
  <span class="chip y" id="hb-chip">05 · Hubungan</span>
  {''.join(f'<div class="abs glass rrow" id="hb-g{i}" style="left:{i * 195}px;top:70px;width:180px;height:96px;font-size:25px;justify-content:center;flex-direction:column;gap:3px;padding:0">'
           f'<span style="font-family:{SERIF};font-style:italic;font-weight:400;font-size:32px;line-height:1;color:{CYAN}">0{i + 1}</span><span>{txt}</span></div>' for i, txt in enumerate(FIVE))}
  <div class="abs glass fbox" id="hb-a" style="left:0;top:184px;width:960px;height:112px;font-size:44px;letter-spacing:-.02em">
    <span><b>Hubungan</b> dia dengan</span><span class="pill" id="hb-a1" style="margin-left:auto">orang lain</span></div>
  <div class="abs psub" id="hb-b" style="left:4px;top:318px">pun kita akan <b>tengok juga</b></div>
</div>
""")
# B. doktor akan tanya everything
c.show("#ty", t_b, t_c, fade_in=0, fade_out=0)
c.js(pop("#ty-chip", t_b + 0.03), rise("#ty-a", t_b + 0.05), punch("#ty-a1", T("D2:4", LEAD)), slide("#ty-r0", T("D2:7", LEAD), -36),
     slide("#ty-r1", T("D3:1", LEAD), -36), slide("#ty-r2", T("D3:6", LEAD), -36), rise("#ty-b", T("D4:1", LEAD), 10, 0.3))
c.sfx(t_b, "whoosh", 0.7)
c.sfx(T("D2:4", LEAD), "hit", 0.8)
c.sfx(T("D2:7", LEAD), "pop", 0.8)
c.sfx(T("D3:1", LEAD), "pop", 0.8)
c.sfx(T("D3:6", LEAD), "pop", 0.8)
c.sfx(T("D4:1", LEAD), "hit", 0.8)
# D. linkage, sejarah dia -> mental status examination -> depan-depan -> by observation
c.show("#ms", t_d, t_e, fade_in=0, fade_out=0)
c.js(pop("#ms-chip", t_d + 0.03), rise("#ms-a", T("D6:3", LEAD)), punch("#ms-a1", T("D6:11", LEAD)), rise("#ms-c", T("D7:0", LEAD)),
     rise("#ms-c1", T("D7:5", LEAD), 16, 0.28), slide("#ms-r0", T("D8:0", LEAD), -36), slide("#ms-r1", T("D10:0", LEAD), -36),
     punch("#ms-r1a", T("D10:4", LEAD)))
c.sfx(t_d, "whoosh", 0.7)
c.sfx(T("D6:3", LEAD), "pop", 0.8)
c.sfx(T("D6:11", LEAD), "tick")
c.sfx(T("D7:0", LEAD), "pop", 0.8)
c.sfx(T("D7:5", LEAD), "hit", 0.9)
c.sfx(T("D8:0", LEAD), "pop", 0.8)
c.sfx(T("D10:0", LEAD), "pop", 0.8)
c.sfx(T("D10:4", LEAD), "tick")
# F. ubat yang sewajarnya -> appointment yang seterusnya -> penilaian dari segi simptom yang sebelum ni
c.show("#ub", t_f, t_g, fade_in=0, fade_out=0)
c.js(pop("#ub-chip", t_f + 0.03), rise("#ub-a", t_f + 0.05), punch("#ub-a1", T("D14:4", LEAD)), rise("#ub-c0", T("D15:0", LEAD)),
     rise("#ub-c0a", T("D15:8", LEAD), 16, 0.28), rise("#ub-c0b", T("D15:9", LEAD), 12, 0.28), rise("#ub-c1", T("D17:0", LEAD)),
     rise("#ub-c1a", T("D17:4", LEAD), 16, 0.28), rise("#ub-c1b", T("D17:7", LEAD), 16, 0.28), rise("#ub-b", T("D17:8", LEAD), 10, 0.3))
c.sfx(t_f, "whoosh", 0.7)
c.sfx(T("D14:4", LEAD), "hit", 0.8)
c.sfx(T("D15:0", LEAD), "pop", 0.8)
c.sfx(T("D15:8", LEAD), "hit", 0.8)
c.sfx(T("D17:0", LEAD), "pop", 0.8)
c.sfx(T("D17:7", LEAD), "hit", 0.8)
c.sfx(T("D17:8", LEAD), "tick", 0.7)
# H. 02 keupayaan dia untuk tidur -> gangguan tidur
c.show("#td", t_h, t_h2, fade_in=0, fade_out=0)
c.js(pop("#td-chip", t_h + 0.03), rise("#td-a", t_h + 0.05), punch("#td-a1", T("D21:6", LEAD)), slide("#td-r", T("D22:0", LEAD), -36),
     rise("#td-c", T("D24:0", LEAD)), rise("#td-c1", T("D24:7", LEAD), 16, 0.28))
c.sfx(t_h, "whoosh", 0.7)
c.sfx(T("D21:6", LEAD), "hit", 0.8)
c.sfx(T("D22:0", LEAD), "pop", 0.8)
c.sfx(T("D24:0", LEAD), "pop", 0.8)
c.sfx(T("D24:7", LEAD), "hit", 0.9)
# I. 03 fokus dan juga motivation -> dah boleh fokus buat tugas-tugasan harian
c.show("#fk", t_i, t_j, fade_in=0, fade_out=0)
c.js(pop("#fk-chip", t_i + 0.03), rise("#fk-c0", t_i + 0.05), rise("#fk-c0a", T("D26:5", LEAD), 16, 0.28), rise("#fk-c1", T("D26:6", LEAD)),
     rise("#fk-c1a", T("D26:8", LEAD), 16, 0.28), slide("#fk-r0", T("D27:1", LEAD), -36), slide("#fk-r1", T("D27:7", LEAD), -36))
c.sfx(t_i, "whoosh", 0.7)
c.sfx(T("D26:5", LEAD), "hit", 0.9)
c.sfx(T("D26:6", LEAD), "pop", 0.8)
c.sfx(T("D26:8", LEAD), "hit", 0.8)
c.sfx(T("D27:1", LEAD), "pop", 0.8)
c.sfx(T("D27:7", LEAD), "pop", 0.8)
# K. 05 hubungan dia dengan orang lain: the five things he assesses, the last one lit as he names it
c.show("#hb", t_k, t_fin + 0.05, fade_in=0, fade_out=0)
c.js(pop("#hb-chip", t_k + 0.03), *[f"tl.set('#hb-g{i}', {{opacity:0.55}}, {t_k});" for i in range(4)],
     f"tl.fromTo('#hb-g4', {{opacity:0, scale:0.7}}, {{opacity:1, scale:1, duration:0.34, ease:'back.out(2)'}}, {qf(t_k + 0.12)});",
     rise("#hb-a", t_k + 0.2), punch("#hb-a1", T("D31:4", LEAD)), rise("#hb-b", T("D31:6", LEAD), 10, 0.3))
c.sfx(t_k, "whoosh", 0.7)
c.sfx(t_k + 0.12, "hit", 0.8)
c.sfx(T("D31:4", LEAD), "hit", 0.8)
c.sfx(T("D31:6", LEAD), "tick", 0.7)

# ====================================================================================================
# 4. END CARD   (full screen over the held last frame; his own words)
# ====================================================================================================
fl = [("Simptom", "yang sebelum ni"), ("Tidur", "keupayaan dia untuk tidur"), ("Fokus", "dan juga motivation"),
      ("Fungsi harian", "di tempat kerja, di rumah"), ("Hubungan", "dengan orang lain")]
c.add(f"""
<div id="fin" class="abs" style="inset:0;visibility:hidden">
  <div class="abs" style="left:60px;top:270px"><span class="chip" id="fin-chip">Penilaian doktor</span></div>
  <div class="abs fbig" id="fin-0" style="left:60px;top:356px;font-size:88px">Banyak elemen</div>
  <div class="abs fbig" id="fin-1" style="left:60px;top:452px;font-size:88px">yang doktor</div>
  <div class="abs fser" id="fin-2" style="left:56px;top:554px">tengok.</div>
  <i class="abs" id="fin-bar" style="left:60px;top:738px;width:560px;height:9px;border-radius:5px;background:{YELLOW};transform-origin:left center"></i>
  {''.join(f'<div class="abs flist" id="fin-l{i}" style="left:60px;top:{800 + i * 84}px;font-size:42px"><b style="font-size:50px;width:90px">0{i + 1}</b>{a}<span style="font-size:28px">{b}</span></div>' for i, (a, b) in enumerate(fl))}
  <div class="abs" id="fin-by" style="left:60px;top:1262px;width:960px;display:flex;align-items:center;gap:20px">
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
     *[slide(f"#fin-l{i}", t_fin + 1.0 + 0.2 * i, -40) for i in range(len(fl))],
     rise("#fin-by", t_fin + 2.2, 26, 0.45))
c.sfx(t_fin, "whoosh", 0.8)
c.sfx(t_fin + 0.5, "hit", 0.8)
for i in range(len(fl)):
    c.sfx(t_fin + 1.0 + 0.2 * i, "tick", 0.6)
c.sfx(t_fin + 2.2, "pop", 0.6)

c.write()
print("keys:", [(round(k[0], 2), k[1]) for k in keys])
for p in pages:
    print(f"  {p['start']:6.2f}-{p['end']:6.2f} {str(p['pos']):5s} {p['text']}")
