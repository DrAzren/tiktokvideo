"""ASTROAWANI_SHORT_08 storyboard — builds comp/index.html.

"Kenapa perkara sedemikian kembali berulang kepada mereka?":
gejala berulang ni kita panggil relapse -> simptom yang dah tak ada berlaku balik -> kadang-kadang lagi teruk daripada
sebelum ni -> saya akan minta dia datang balik, jumpa doktor yang merawat -> faktor dia banyak: yang pertama tidak
patuh kepada rawatan ubat (rasa dah okey; persepsi negatif: takut bergantung, takut orang kata gila) -> seterusnya
support system (tekanan daripada ibu bapa, suruh stop ubat; bos yang tidak memahami, MC) -> ada juga penggunaan
bahan terlarang -> faktor-faktor yang selalunya saya akan explore dulu.
Every graphic is anchored to the word it illustrates (ids are 'ISLAND:index' from aligned.json).

Source (AWANI Pagi, 1920x1080 @ 25; source frames are pts*25):
  wide two-shot .......... 30844-31716  (the host's question and the answer's first words; the camera drifts
                                         slowly: host at source ~(1440-1490, 420-432), Dr Azren ~(432, 360) at the end)
  Dr Azren single ........ 31717-34539  (the station's name super replaces the strap text ~1286-1291 s)
  wide two-shot .......... 34540-       (after the answer; not in the cut)
In the two-shot only the speaker is shown, in a framed window; the strap (source y 878-950) and the logo
(x 1530-1762, y 90-202) stay out of frame throughout. No station wipe or split screen falls inside this short.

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
    "aw_qh":     {"win": QWIN, "face": (528, 270), "s": 1.6, "fixed": (1465, 428)},
    # ... the host in his single (source x 455-1415, y 35-655) ...
    "aw_qhs":    {"win": QWIN, "face": (520, 265), "s": 1.0, "fixed": (925, 275)},
    # ... and Dr Azren out of the two-shot as the answer starts (source x 189-789, y 243-631)
    "aw_qd":     {"win": QWIN, "face": (440, 280), "s": 1.6, "fixed": (436, 362)},
    # the station's split screen cropped onto Dr Azren's window (source x 116-596, y 214-697 / x 131-581, y 218-671)
    "aw_st":     {"win": SWIN, "face": (400, 330), "s": 1.667, "fixed": (356, 412)},
    "aw_st2":    {"win": SWIN, "face": (400, 345), "s": 1.78, "fixed": (356, 412)},
})
kit.CHROME.update({"aw_med": (1, 1, 0, 0, 1), "aw_med2": (1, 1, 0, 0, 1), "aw_split": (0, 0, 0, 1, 1), "aw_split2": (0, 0, 0, 1, 1),
                   **{k: (0, 0, 1, 0, 1) for k in ("aw_qhs", "aw_qh", "aw_qd", "aw_st", "aw_st2")}})

c = Comp(HERE, "awani-s08")
for f in ("face_dr0.json",):                                        # his single shot, tracked on the source
    c.face_track(f)
c.network(seed=83)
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
t_ans = rng_out("D0:2")                      # "gejala berulang ni ..."  the answer starts, on the wide two-shot
t_dr = src_frame(31717)                      # -> Dr Azren's single (inside "relapse", the source's own cut) -> full
t_b = rng_out("D3:0")                        # "Bila dia berlaku balik, ..."                              -> split
t_c = rng_out("D8:0")                        # "Kalau kes macam ni, saya akan minta dia datang balik"     -> full
t_d = rng_out("D11:0")                       # "Sebab faktor dia banyak ... Yang pertama"                 -> split
t_e = rng_out("D15:0")                       # "Contohnya, rasa macam takut bergantung dengan ubat"       -> full
t_f = rng_out("D18:2")                       # "Seterusnya adalah support system"                         -> split
t_g = rng_out("D21:4")                       # "Ibu bapa kadang-kadang, especially remaja ..."            -> full
t_h = rng_out("D23:0")                       # "Support system dekat tempat kerja"                        -> split
t_i = rng_out("D25:0")                       # "Tapi bila bagi MC dekat bos"                              -> full
t_j = rng_out("D27:0")                       # "Kadang-kadang ada juga penggunaan bahan terlarang"        -> split
# end card over the held last frame; never later than the last speech frame + 1
t_fin = min(qf(c.speech_end + 0.12), qf(c.edl["ranges"][-1]["out"] + c.edl["ranges"][-1]["end"] - c.edl["ranges"][-1]["start"]))
END = c.dur
# the whole question and the answer's first words are on the wide two-shot, the rest on Dr Azren's single
assert c.edl["ranges"][0]["start"] >= 30844 / FPS and t_ans < t_dr < rng_out("D1:1"), (t_ans, t_dr, rng_out("D1:1"))
assert c.edl["ranges"][-1]["end"] < 34540 / FPS, "the two-shot after the answer must stay out of the cut"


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





keys = [(0, "off", "cut"), (t_win, "aw_qh", "cut"), (t_ans, "aw_qd", "cut")]
for t0, t1, a, b in ((t_dr, t_b, "aw_med", "aw_med2"), (t_b, t_c, "aw_split", "aw_split2"), (t_c, t_d, "aw_med2", "aw_med"),
                     (t_d, t_e, "aw_split2", "aw_split"), (t_e, t_f, "aw_med", "aw_med2"), (t_f, t_g, "aw_split", "aw_split2"),
                     (t_g, t_h, "aw_med2", "aw_med"), (t_h, t_i, "aw_split2", "aw_split"), (t_i, t_j, "aw_med", "aw_med2"),
                     (t_j, t_fin, "aw_split", "aw_split2")):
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
    "H1:2": Y, "H1:4": C, "H1:8": Y, "H2:1": C, "H2:5": Y,
    "D0:2": C, "D0:3": C, "D0:8": Y, "D1:1": Y, "D1:4": C, "D1:12": C, "D1:13": C, "D1:15": Y,
    "D2:3": C, "D2:4": C, "D2:6": C, "D2:7": Y, "D2:8": Y,
    "D3:2": C, "D3:3": C, "D3:6": C, "D3:14": Y, "D3:15": Y,
    "D8:8": Y, "D8:9": Y, "D9:2": C, "D9:4": Y, "D10:3": Y, "D10:4": C, "D10:5": C, "D10:10": Y,
    "D11:4": Y, "D11:6": Y, "D11:10": C, "D12:1": Y, "D12:4": C, "D12:5": Y, "D12:7": C, "D12:8": Y,
    "D13:9": Y, "D13:12": C, "D13:13": C, "D13:14": Y, "D14:2": C, "D14:4": Y, "D14:6": C,
    "D15:6": Y, "D15:7": Y, "D16:0": C, "D16:7": C, "D16:11": Y, "D17:1": C, "D17:3": Y,
    "D18:4": Y, "D18:5": Y, "D19:3": Y, "D19:5": C, "D20:1": C, "D20:2": C, "D20:11": Y, "D20:13": C, "D20:14": C,
    "D21:9": Y, "D21:12": Y, "D21:13": C, "D22:2": C, "D22:3": Y, "D22:6": C, "D22:8": C,
    "D23:3": C, "D23:4": C, "D23:7": Y, "D23:9": C, "D23:10": C, "D24:5": C, "D24:8": Y, "D24:13": Y,
    "D25:3": Y, "D25:5": C, "D25:9": Y, "D25:14": C, "D26:5": Y, "D26:7": C, "D26:8": C,
    "D27:7": Y, "D27:8": Y, "D28:3": Y, "D28:8": C,
}
# a new caption page on every jump cut, plus the phrase starts inside the longer ranges
breaks = {next(w["id"] for w in c.words if w["range"] == n) for n in range(len(c.edl["ranges"]))}
breaks |= {"H2:4", "D0:5", "D1:5", "D1:8", "D2:4", "D2:7", "D3:8", "D3:12", "D3:16", "D8:4", "D8:7",
           "D10:3", "D10:6", "D11:8", "D12:7", "D12:9", "D13:8", "D14:3", "D16:3", "D16:6", "D17:3", "D19:5", "D20:11", "D21:6", "D23:2",
           "D24:2", "D24:9", "D24:11", "D25:3", "D25:9", "D25:12", "D26:3", "D26:7", "D27:9", "D28:6"}
# ... minus the cuts that would strand one or two words on a page of their own
breaks -= {"H1:2", "H1:7", "D9:3", "D10:9", "D11:4", "D12:4", "D15:1", "D18:4", "D19:3", "D27:6", "D28:4"}
# words that never open a caption's second line: particles and the tail of a fixed pair
no_start = {w["id"] for w in c.words if re.sub(r"[,.?!]+$", "", w["text"]).lower() in {"ni", "tu", "je", "pun", "ke", "pula", "itu", "lagi", "dia", "tau", "dah"}}
# a caption never comes up before the picture it belongs to: a word that starts on a layout change waits for that frame
SPANS = [(0, t_dr, "q"), (t_dr, t_b, "top"), (t_b, t_c, "seam"), (t_c, t_d, "top"), (t_d, t_e, "seam"), (t_e, t_f, "top"),
         (t_f, t_g, "seam"), (t_g, t_h, "top"), (t_h, t_i, "seam"), (t_i, t_j, "top"), (t_j, t_fin, "seam"), (t_fin, END, None)]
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
    <div class="qt1" style="font-size:74px">Kenapa perkara</div>
    <div class="qt1" style="font-size:74px">sedemikian kembali</div>
    <div class="qt2" style="font-size:74px"><span class="qhl" id="qc-hl" style="font-size:118px">berulang<i id="qc-ul"></i></span><span class="qm" style="font-size:118px">?</span></div>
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
    f"tl.fromTo('#qc-ul', {{scaleX:0}}, {{scaleX:1, duration:0.45, ease:'power3.out'}}, {T('H2:5', LEAD)});",
    f"tl.fromTo('#qc-hl', {{scale:1}}, {{scale:1.07, duration:0.16, ease:'power2.out', yoyo:true, repeat:1, transformOrigin:'50% 80%'}}, {T('H2:5', LEAD)});",
    f"tl.to('#qc-host', {{opacity:1, duration:0.25, ease:'power2.out'}}, {qf(t_win + 0.3)});",
    f"tl.set('#qc-host', {{opacity:0}}, {t_ans});",
    f"tl.set('#qc-dr', {{opacity:1}}, {t_ans});",
    # hand over to the answer: the card clears upward as the picture cuts to Dr Azren's single
    f"tl.to('#qc-top, #qc-title', {{y:-70, opacity:0, duration:0.36, ease:'power3.in', stagger:0.04}}, {qf(t_dr - 0.5)});",
)
c.sfx(t_lift, "whoosh", 0.7)
c.sfx(T("H2:5", LEAD), "tick")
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
<div id="rl" class="abs" style="{STACK};visibility:hidden">
  <span class="chip solid" id="rl-chip">Gejala berulang</span>
  <div class="glass krow" id="rl-0"><div class="k0">Kita panggil sebagai</div><div class="k1"><b>Relapse</b></div></div>
  <div class="glass mrow" id="rl-1"><div class="m0">Simptom-simptom</div><div class="m1"><span class="ib" id="rl-1a">Pernah alami</span></div>
    <div class="m2"><span class="ib" id="rl-1b">dah <b>tak ada</b> dah sekarang</span></div></div>
  <div class="glass mrow" id="rl-2"><div class="m0">At a certain point of time</div><div class="m1"><span class="ib" id="rl-2a"><b>Berlaku balik</b></span></div></div>
</div>
<div id="dt" class="abs" style="{STACK};visibility:hidden">
  <span class="chip solid" id="dt-chip">Kes macam ni</span>
  <div class="glass krow" id="dt-0"><div class="k0">Saya akan minta dia</div><div class="k1 sm"><span class="ib" id="dt-0a"><b>Datang</b> balik</span></div></div>
  <div class="glass mrow" id="dt-1"><div class="m0">Jumpa dengan</div><div class="m1"><span class="ib" id="dt-1a">Doktor</span></div><div class="m2"><span class="ib" id="dt-1b">yang <b>merawat</b></span></div>
    <div class="m1"><span class="ib" id="dt-1c">Profesional</span></div><div class="m2"><span class="ib" id="dt-1d"><b>kesihatan mental</b></span></div></div>
  <div class="glass mrow" id="dt-2"><div class="m0">Kita akan tanya</div><div class="m1"><span class="ib" id="dt-2a">Beberapa <b>soalan</b></span></div></div>
</div>
<div id="pn" class="abs" style="{STACK};visibility:hidden">
  <span class="chip solid" id="pn-chip">Persepsi negatif</span>
  <div class="glass mrow" id="pn-0"><div class="m0">Contohnya, rasa macam</div><div class="m1"><span class="ib" id="pn-0a">Takut <b>bergantung</b></span></div><div class="m2"><span class="ib" id="pn-0b">dengan ubat</span></div></div>
  <div class="glass mrow" id="pn-1"><div class="m0">Takut orang kata</div><div class="m2"><span class="ib" id="pn-1a">kalau makan ubat psikiatri</span></div><div class="m1"><span class="ib" id="pn-1b">“Aku ni <b>gila</b>”</span></div></div>
  <div class="glass mrow" id="pn-2"><div class="m0">Takut dengan</div><div class="m1"><span class="ib" id="pn-2a"><b>Perspektif</b></span></div><div class="m2"><span class="ib" id="pn-2b">macam tu</span></div></div>
</div>
<div id="ib" class="abs" style="{STACK};visibility:hidden">
  <span class="chip solid" id="ib-chip">Ibu bapa</span>
  <div class="glass mrow" id="ib-0"><div class="m0">Especially remaja</div><div class="m1"><span class="ib" id="ib-0a">Suruh <b>stop ubat</b></span></div></div>
  <div class="glass mrow" id="ib-1"><div class="m0">Kata</div><div class="m1"><span class="ib" id="ib-1a">“Kau tak <b>gila</b> pun”</span></div><div class="m2"><span class="ib" id="ib-1b">tak payah makan ubat</span></div></div>
  <div class="glass krow" id="ib-2"><div class="k0">Sampai tahap</div><div class="k1 sm">macam tu</div></div>
</div>
<div id="mc" class="abs" style="{STACK};visibility:hidden">
  <span class="chip solid" id="mc-chip">Bila bagi MC</span>
  <div class="glass mrow" id="mc-0"><div class="m0">Dekat bos</div><div class="m1"><span class="ib" id="mc-0a">“Mengada-ngada</span></div><div class="m1"><span class="ib" id="mc-0b">je ni”</span></div>
    <div class="m2"><span class="ib" id="mc-0c">tak payah <b>MC</b></span></div></div>
  <div class="glass mrow" id="mc-1"><div class="m0">Boleh menyebabkan</div><div class="m1"><span class="ib" id="mc-1a">Simptom <b>relapse</b></span></div><div class="m2"><span class="ib" id="mc-1b">berlaku semula</span></div></div>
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
.panel > .chip, #rl-chip, #dt-chip, #pn-chip, #ib-chip, #mc-chip{{opacity:0;}}
""")
c.show("#src", t_dr, t_fin, fade_in=0.3, fade_out=0)
c.show("#lt", t_dr + 0.5, t_b, fade_out=0)
c.js(f"tl.fromTo('#lt-in', {{xPercent:-104}}, {{xPercent:0, duration:0.5, ease:'power3.out'}}, {qf(t_dr + 0.5)});",
     f"tl.to('#lt-in', {{xPercent:-104, duration:0.36, ease:'power3.in'}}, {qf(t_b - 0.42)});")
# A. relapse: simptom yang pernah alami dah tak ada dah sekarang -> at a certain point of time berlaku balik
c.show("#rl", t_dr + 0.03, t_b, fade_out=0)
c.js(pop("#rl-chip", t_dr + 0.03), slide("#rl-0", t_dr + 0.08), slide("#rl-1", T("D1:3", LEAD)), rise("#rl-1a", T("D1:7", LEAD), 14, 0.28),
     rise("#rl-1b", T("D1:11", LEAD), 10, 0.28), slide("#rl-2", T("D2:0", LEAD)), rise("#rl-2a", T("D2:7", LEAD), 14, 0.28))
c.sfx(t_dr + 0.08, "hit", 0.8)
c.sfx(T("D1:3", LEAD), "pop", 0.8)
c.sfx(T("D1:7", LEAD), "tick", 0.7)
c.sfx(T("D1:11", LEAD), "tick", 0.7)
c.sfx(T("D2:0", LEAD), "pop", 0.8)
c.sfx(T("D2:7", LEAD), "hit", 0.8)
# C. datang balik: jumpa dengan doktor yang merawat, profesional kesihatan mental; beberapa soalan
c.show("#dt", t_c, t_d, fade_out=0)
c.js(pop("#dt-chip", t_c + 0.03), slide("#dt-0", T("D8:4", LEAD)), rise("#dt-0a", T("D8:8", LEAD), 14, 0.28), slide("#dt-1", T("D9:0", LEAD)),
     rise("#dt-1a", T("D9:2", LEAD), 14, 0.28), rise("#dt-1b", T("D9:3", LEAD), 10, 0.28), rise("#dt-1c", T("D10:3", LEAD), 14, 0.28),
     rise("#dt-1d", T("D10:4", LEAD), 10, 0.28), slide("#dt-2", T("D10:6", LEAD)), rise("#dt-2a", T("D10:9", LEAD), 14, 0.28))
c.sfx(t_c, "whoosh", 0.6)
c.sfx(T("D8:4", LEAD), "pop", 0.8)
c.sfx(T("D8:8", LEAD), "hit", 0.8)
c.sfx(T("D9:0", LEAD), "pop", 0.8)
c.sfx(T("D9:2", LEAD), "tick", 0.7)
c.sfx(T("D10:3", LEAD), "tick", 0.7)
c.sfx(T("D10:6", LEAD), "pop", 0.8)
c.sfx(T("D10:9", LEAD), "hit", 0.8)
# E. persepsi negatif: takut bergantung dengan ubat; takut orang kata aku ni gila; perspektif macam tu
c.show("#pn", t_e, t_f, fade_out=0)
c.js(pop("#pn-chip", t_e + 0.03), slide("#pn-0", t_e + 0.08), rise("#pn-0a", T("D15:6", LEAD), 14, 0.28), rise("#pn-0b", T("D15:8", LEAD), 10, 0.28),
     slide("#pn-1", T("D16:0", LEAD)), rise("#pn-1a", T("D16:3", LEAD), 10, 0.28), rise("#pn-1b", T("D16:9", LEAD), 14, 0.28),
     slide("#pn-2", T("D17:1", LEAD)), rise("#pn-2a", T("D17:3", LEAD), 14, 0.28), rise("#pn-2b", T("D17:4", LEAD), 10, 0.28))
c.sfx(t_e, "whoosh", 0.6)
c.sfx(T("D15:6", LEAD), "hit", 0.8)
c.sfx(T("D16:0", LEAD), "pop", 0.8)
c.sfx(T("D16:3", LEAD), "tick", 0.7)
c.sfx(T("D16:9", LEAD), "hit", 0.8)
c.sfx(T("D17:1", LEAD), "pop", 0.8)
c.sfx(T("D17:3", LEAD), "tick", 0.7)
# G. ibu bapa: especially remaja, suruh stop ubat; "kau tak gila pun", tak payah makan ubat; sampai tahap macam tu
c.show("#ib", t_g, t_h, fade_out=0)
c.js(pop("#ib-chip", t_g + 0.03), slide("#ib-0", T("D21:8", LEAD)), rise("#ib-0a", T("D21:11", LEAD), 14, 0.28), slide("#ib-1", T("D22:0", LEAD)),
     rise("#ib-1a", T("D22:1", LEAD), 14, 0.28), rise("#ib-1b", T("D22:5", LEAD), 10, 0.28), slide("#ib-2", T("D22:9", LEAD)))
c.sfx(t_g, "whoosh", 0.6)
c.sfx(t_g + 0.03, "pop", 0.8)
c.sfx(T("D21:8", LEAD), "pop", 0.8)
c.sfx(T("D21:11", LEAD), "hit", 0.8)
c.sfx(T("D22:0", LEAD), "pop", 0.8)
c.sfx(T("D22:5", LEAD), "tick", 0.7)
c.sfx(T("D22:9", LEAD), "pop", 0.8)
# I. bila bagi MC dekat bos: "mengada-ngada je ni", tak payah MC -> boleh menyebabkan simptom relapse berlaku semula
c.show("#mc", t_i, t_j, fade_out=0)
c.js(pop("#mc-chip", t_i + 0.03), slide("#mc-0", T("D25:4", LEAD)), rise("#mc-0a", T("D25:9", LEAD), 14, 0.28), rise("#mc-0b", T("D25:10", LEAD), 14, 0.28),
     rise("#mc-0c", T("D25:12", LEAD), 10, 0.28), slide("#mc-1", T("D26:0", LEAD)), rise("#mc-1a", T("D26:4", LEAD), 14, 0.28),
     rise("#mc-1b", T("D26:7", LEAD), 10, 0.28))
c.sfx(t_i, "whoosh", 0.6)
c.sfx(t_i + 0.03, "pop", 0.8)
c.sfx(T("D25:4", LEAD), "pop", 0.8)
c.sfx(T("D25:9", LEAD), "hit", 0.8)
c.sfx(T("D25:12", LEAD), "tick", 0.7)
c.sfx(T("D26:0", LEAD), "pop", 0.8)
c.sfx(T("D26:4", LEAD), "hit", 0.8)
c.sfx(T("D26:7", LEAD), "tick", 0.7)

# ====================================================================================================
# 3. SPLIT PANELS   (speaker above, panel below)
# ====================================================================================================
THREE = ["Rawatan ubat", "Support system", "Bahan terlarang"]
c.add(f"""
<div id="bb" class="abs panel">
  <span class="chip" id="bb-chip">Bila berlaku balik</span>
  <div class="abs glass tcard" id="bb-c" style="left:0;top:70px;width:960px;height:152px"><div class="t0">Kadang-kadang ada kes juga</div>
    <div class="t1" style="font-size:44px"><span class="ib" id="bb-c1">yang saya <b>pernah jumpa</b></span></div></div>
  <div class="abs glass fbox" id="bb-a" style="left:0;top:238px;width:960px;height:104px;font-size:44px;letter-spacing:-.02em">
    <span>Berlaku <b>lagi teruk</b></span><span class="pill" id="bb-a1" style="margin-left:auto;font-size:30px">daripada sebelum ni</span></div>
</div>
<div id="f1" class="abs panel">
  <span class="chip y" id="f1-chip">Yang pertama</span>
  <div class="abs glass fbox" id="f1-a" style="left:0;top:70px;width:960px;height:96px;font-size:40px;letter-spacing:-.015em">
    <span>Faktor dia <b>banyak</b></span><span class="pill" id="f1-a1" style="margin-left:auto;font-size:28px">yang menyebabkan relapse</span></div>
  <div class="abs glass tcard" id="f1-c" style="left:0;top:180px;width:960px;height:152px"><div class="t0">Yang pertama</div>
    <div class="t1" style="font-size:44px"><span class="ib" id="f1-c1"><b>Tidak patuh</b> kepada rawatan ubat</span></div></div>
  <div class="abs glass rrow" id="f1-r0" style="left:0;top:346px;width:960px;height:62px;font-size:29px"><i></i><span>Rasa dah okey, dah kembali berfungsi: <b>tak payahlah makan ubat</b></span></div>
  <div class="abs glass rrow" id="f1-r1" style="left:0;top:418px;width:960px;height:62px;font-size:30px"><i></i><span><b>Persepsi yang negatif</b> dengan ubat-ubatan</span></div>
</div>
<div id="ss" class="abs panel">
  <span class="chip y" id="ss-chip">Seterusnya</span>
  <div class="abs glass fbox" id="ss-a" style="left:0;top:70px;width:960px;height:104px;font-size:44px;letter-spacing:-.02em">
    <span>Seterusnya adalah</span><span class="pill" id="ss-a1" style="margin-left:auto">support system</span></div>
  <div class="abs glass rrow" id="ss-r0" style="left:0;top:190px;width:960px;height:76px;font-size:32px"><i></i><span>Dia makan ubat, <b>patuh dengan rawatan</b></span></div>
  <div class="abs glass tcard" id="ss-c" style="left:0;top:282px;width:960px;height:176px"><div class="t0">Support system dia pula</div>
    <div class="t1" style="font-size:42px"><span class="ib" id="ss-c1">Hari-hari balik rumah</span><br><span class="ib" id="ss-c2"><b>tekanan</b> daripada ibu bapa</span></div></div>
</div>
<div id="tk" class="abs panel">
  <span class="chip y" id="tk-chip">Tempat kerja</span>
  <div class="abs glass fbox" id="tk-a" style="left:0;top:70px;width:960px;height:104px;font-size:44px;letter-spacing:-.02em">
    <span>Support system</span><span class="pill" id="tk-a1" style="margin-left:auto;font-size:32px">dekat tempat kerja</span></div>
  <div class="abs glass rrow" id="tk-r0" style="left:0;top:190px;width:960px;height:76px;font-size:32px"><i></i><span>Mungkin ada bos yang <b>tidak memahami</b></span></div>
  <div class="abs glass tcard" id="tk-c" style="left:0;top:282px;width:960px;height:176px"><div class="t0">Dapat rawatan ataupun tengah relapse</div>
    <div class="t1" style="font-size:42px"><span class="ib" id="tk-c1">Simptom mereka mungkin</span><br><span class="ib" id="tk-c2">memerlukan <b>MC</b></span></div></div>
</div>
<div id="bt" class="abs panel">
  <span class="chip y" id="bt-chip">Ada juga</span>
  {''.join(f'<div class="abs glass rrow" id="bt-g{i}" style="left:{i * 326}px;top:70px;width:308px;height:96px;font-size:30px;justify-content:center;padding:0"><span>{txt}</span></div>' for i, txt in enumerate(THREE))}
  <div class="abs glass fbox" id="bt-a" style="left:0;top:184px;width:960px;height:112px;font-size:40px;letter-spacing:-.02em">
    <span>Penggunaan <b>bahan terlarang</b></span><span class="pill" id="bt-a1" style="margin-left:auto;font-size:30px">pun boleh jadi juga</span></div>
  <div class="abs psub" id="bt-b" style="left:4px;top:318px">Antara faktor-faktor yang selalunya <b>saya akan explore dulu</b></div>
</div>
""")
# B. bila dia berlaku balik: ada kes juga yang saya pernah jumpa -> lagi teruk daripada sebelum ni
#    (the four "sampai tahap ..." sentences that followed are out of the cut: user QC, 27 Dec)
c.show("#bb", t_b, t_c, fade_in=0, fade_out=0)
c.js(pop("#bb-chip", t_b + 0.03), rise("#bb-c", T("D3:4", LEAD)), rise("#bb-c1", T("D3:8", LEAD), 16, 0.28), rise("#bb-a", T("D3:12", LEAD)),
     punch("#bb-a1", T("D3:16", LEAD)))
c.sfx(t_b, "whoosh", 0.6)
c.sfx(T("D3:4", LEAD), "pop", 0.7)
c.sfx(T("D3:12", LEAD), "pop", 0.7)
c.sfx(T("D3:16", LEAD), "tick", 0.6)
# D. faktor dia banyak -> yang pertama, tidak patuh kepada rawatan ubat -> rasa dah okey -> persepsi negatif
c.show("#f1", t_d, t_e, fade_in=0, fade_out=0)
c.js(pop("#f1-chip", T("D12:0", LEAD)), rise("#f1-a", t_d + 0.05), punch("#f1-a1", T("D11:9", LEAD)), rise("#f1-c", T("D12:0", LEAD)),
     rise("#f1-c1", T("D12:4", LEAD), 16, 0.28), slide("#f1-r0", T("D13:5", LEAD), -36), slide("#f1-r1", T("D14:0", LEAD), -36))
c.sfx(t_d, "whoosh", 0.7)
c.sfx(T("D11:9", LEAD), "tick")
c.sfx(T("D12:0", LEAD), "pop", 0.8)
c.sfx(T("D12:4", LEAD), "hit", 0.9)
c.sfx(T("D13:5", LEAD), "pop", 0.8)
c.sfx(T("D14:0", LEAD), "pop", 0.8)
# F. seterusnya adalah support system -> patuh dengan rawatan -> hari-hari balik rumah tekanan daripada ibu bapa
c.show("#ss", t_f, t_g, fade_in=0, fade_out=0)
c.js(pop("#ss-chip", t_f + 0.03), rise("#ss-a", t_f + 0.05), punch("#ss-a1", T("D18:4", LEAD)), slide("#ss-r0", T("D19:0", LEAD), -36),
     rise("#ss-c", T("D20:1", LEAD)), rise("#ss-c1", T("D20:8", LEAD), 16, 0.28), rise("#ss-c2", T("D20:11", LEAD), 16, 0.28))
c.sfx(t_f, "whoosh", 0.7)
c.sfx(T("D18:4", LEAD), "hit", 0.9)
c.sfx(T("D19:0", LEAD), "pop", 0.8)
c.sfx(T("D20:1", LEAD), "pop", 0.8)
c.sfx(T("D20:8", LEAD), "tick", 0.7)
c.sfx(T("D20:11", LEAD), "hit", 0.8)
# H. support system dekat tempat kerja: bos yang tidak memahami; mungkin memerlukan MC
c.show("#tk", t_h, t_i, fade_in=0, fade_out=0)
c.js(pop("#tk-chip", t_h + 0.03), rise("#tk-a", t_h + 0.05), punch("#tk-a1", T("D23:2", LEAD)), slide("#tk-r0", T("D23:5", LEAD), -36),
     rise("#tk-c", T("D24:0", LEAD)), rise("#tk-c1", T("D24:9", LEAD), 16, 0.28), rise("#tk-c2", T("D24:12", LEAD), 16, 0.28))
c.sfx(t_h, "whoosh", 0.7)
c.sfx(T("D23:2", LEAD), "hit", 0.8)
c.sfx(T("D23:5", LEAD), "pop", 0.8)
c.sfx(T("D24:0", LEAD), "pop", 0.8)
c.sfx(T("D24:9", LEAD), "tick", 0.7)
c.sfx(T("D24:12", LEAD), "hit", 0.8)
# J. ada juga penggunaan bahan terlarang: the three factors as small cards, the third lit as he names it
c.show("#bt", t_j, t_fin + 0.05, fade_in=0, fade_out=0)
c.js(pop("#bt-chip", t_j + 0.03), *[f"tl.set('#bt-g{i}', {{opacity:0.55}}, {t_j});" for i in range(2)],
     f"tl.fromTo('#bt-g2', {{opacity:0, scale:0.7}}, {{opacity:1, scale:1, duration:0.34, ease:'back.out(2)'}}, {T('D27:6', LEAD)});",
     rise("#bt-a", T("D27:6", LEAD)), punch("#bt-a1", T("D27:9", LEAD)), rise("#bt-b", T("D28:0", LEAD), 10, 0.3))
c.sfx(t_j, "whoosh", 0.7)
c.sfx(T("D27:6", LEAD), "hit", 0.8)
c.sfx(T("D27:9", LEAD), "tick", 0.7)
c.sfx(T("D28:0", LEAD), "pop", 0.7)

# ====================================================================================================
# 4. END CARD   (full screen over the held last frame)
#    The three factors are Dr Azren's own text, supplied at QC on 27 Dec ("End card ganti dgn tulis faktor2 relapse
#    yang lain"); they are not said in the interview, so the card is titled "yang lain" and the credit reads "Video:".
# ====================================================================================================
fl = [("Tidak <em>konsisten</em> dengan rawatan", ""),
      ("<em>Stressor</em> yang berlebihan<br>dan berpanjangan", "masalah rumah tangga, masalah kewangan, buli"),
      ("Tidak tahu mengendalikan<br><em>emosi</em> dengan baik", "")]
ftop = [716, 806, 992]
c.add(f"""
<div id="fin" class="abs" style="inset:0;visibility:hidden">
  <div class="abs" style="left:60px;top:270px"><span class="chip" id="fin-chip">Relapse</span></div>
  <div class="abs fbig" id="fin-0" style="left:60px;top:356px;font-size:88px">Faktor-faktor</div>
  <div class="abs fser" id="fin-2" style="left:56px;top:458px">yang lain.</div>
  <i class="abs" id="fin-bar" style="left:60px;top:642px;width:560px;height:9px;border-radius:5px;background:{YELLOW};transform-origin:left center"></i>
  {''.join(f'<div class="abs fitem" id="fin-l{i}" style="left:60px;top:{ftop[i]}px"><b>0{i + 1}</b><div><div class="ft">{a}</div>{f"<div class=fs>{b}</div>" if b else ""}</div></div>' for i, (a, b) in enumerate(fl))}
  <div class="abs" id="fin-by" style="left:60px;top:1150px;width:960px;display:flex;align-items:center;gap:20px">
    <img src="avatar_end.jpg" class="ava" style="width:84px;height:84px" alt="" />
    <div><div class="by2" style="font-size:40px">Dr Azren <span style="font-size:30px">· Doktor Psikiatri</span></div><div class="credit" style="font-size:22px;margin-top:4px">Video: AWANI Pagi · Astro AWANI</div></div>
  </div>
</div>
""", f"""
.fbig{{font-weight:800;font-size:112px;line-height:1.04;letter-spacing:-.03em;white-space:nowrap;opacity:0;}}
.fser{{font-family:{SERIF};font-style:italic;font-size:150px;line-height:1;color:{YELLOW};opacity:0;white-space:nowrap;}}
#fin-by, #fin-chip{{opacity:0;}}
.fitem{{width:960px;display:flex;align-items:flex-start;opacity:0;}}
.fitem b{{flex:0 0 96px;font-family:{SERIF};font-style:italic;font-weight:400;font-size:58px;line-height:1;color:{CYAN};}}
.fitem .ft{{font-weight:800;font-size:46px;line-height:1.16;letter-spacing:-.015em;}}
.fitem .ft em{{font-style:normal;color:{YELLOW};}}
.fitem .fs{{font-weight:700;font-size:29px;line-height:1.25;color:{MUTED};margin-top:10px;}}
""")
c.show("#fin", t_fin, None)
c.js(pop("#fin-chip", t_fin + 0.15), rise("#fin-0", t_fin + 0.15, 40),
     rise("#fin-2", t_fin + 0.4, 50, 0.45),
     f"tl.fromTo('#fin-bar', {{scaleX:0}}, {{scaleX:1, duration:0.5, ease:'power3.out'}}, {qf(t_fin + 0.7)});",
     *[slide(f"#fin-l{i}", t_fin + 1.0 + 0.6 * i, -40) for i in range(len(fl))],
     rise("#fin-by", t_fin + 2.9, 26, 0.45))
c.sfx(t_fin, "whoosh", 0.8)
c.sfx(t_fin + 0.4, "hit", 0.8)
for i in range(len(fl)):
    c.sfx(t_fin + 1.0 + 0.6 * i, "tick", 0.6)
c.sfx(t_fin + 2.9, "pop", 0.6)

c.write()
print("keys:", [(round(k[0], 2), k[1]) for k in keys])
for p in pages:
    print(f"  {p['start']:6.2f}-{p['end']:6.2f} {str(p['pos']):5s} {p['text']}")
