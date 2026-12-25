"""ASTROAWANI_SHORT_06 storyboard — builds comp/index.html.

"Apakah faktor perubahan drastik secara mengejut itu?":
penyakit mental bukan satu faktor je, hasil gabungan beberapa faktor yang berinteraksi -> tiga kumpulan ->
01 biologikal (genetik / pengambilan bahan terlarang / masalah kesihatan) -> 02 psikologikal (personaliti, daya tahan
diri, mengendalikan emosi dan masalah, cara dibesarkan) -> 03 sosial, faktor luaran (konflik rumah tangga, konflik
keluarga, penderaan, masalah kewangan, persekitaran toksik, tak ada support system) -> digabungkan ketiga-tiga,
risiko lagi meningkat -> perumpamaan unggun api (genetik + kimia otak = unggun api; kewangan, trauma = pencetus).
Every graphic is anchored to the word it illustrates (ids are 'ISLAND:index' from aligned.json).

Source (AWANI Pagi, 1920x1080 @ 25; source frames are pts*25):
  wide two-shot .......... 22560-23338  (the host's question and the answer's first words)
  Dr Azren single ........ 23339-25837
  station wipe ........... 25838-25860  (under the kinetic card "masalah kewangan yang sangat teruk,")
  station split screen ... 25861-26751  (Dr Azren in a window at source x 110-604, y 206-854, archive footage right)
  station wipe ........... 26752-26774  (under the kinetic card "bara api tu supaya menyala." and the end card)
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
    "aw_qh":     {"win": QWIN, "face": (528, 270), "s": 1.6, "fixed": (1470, 440)},
    # ... the host in his single (source x 455-1415, y 35-655) ...
    "aw_qhs":    {"win": QWIN, "face": (520, 265), "s": 1.0, "fixed": (975, 300)},
    # ... and Dr Azren out of the two-shot as the answer starts (source x 189-789, y 243-631)
    "aw_qd":     {"win": QWIN, "face": (440, 280), "s": 1.6, "fixed": (476, 392)},
    # the station's split screen cropped onto Dr Azren's window (source x 116-596, y 214-697 / x 131-581, y 218-671)
    "aw_st":     {"win": SWIN, "face": (400, 330), "s": 1.667, "fixed": (356, 412)},
    "aw_st2":    {"win": SWIN, "face": (400, 345), "s": 1.78, "fixed": (356, 412)},
})
kit.CHROME.update({"aw_med": (1, 1, 0, 0, 1), "aw_med2": (1, 1, 0, 0, 1), "aw_split": (0, 0, 0, 1, 1), "aw_split2": (0, 0, 0, 1, 1),
                   **{k: (0, 0, 1, 0, 1) for k in ("aw_qhs", "aw_qh", "aw_qd", "aw_st", "aw_st2")}})

c = Comp(HERE, "awani-s06")
for f in ("face_dr0.json",):                                        # his single shot, tracked on the source
    c.face_track(f)
c.network(seed=61)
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
t_ans = rng_out("D0:2")                      # "faktor terjadinya ..."  the answer starts, still on the wide two-shot
t_dr = src_frame(23339)                      # -> Dr Azren's single (on "mental ni")                    -> full
t_b = rng_out("D3:0")                        # "antara faktor-faktor dia, saya akan bahagikan ..."      -> split
t_bi = c.t("D4:3", 0.1)                      # "Biologikal tu benda yang dalaman kita"   (panel change, same shot)
t_c = rng_out("D6:2")                        # "contohnya kalau kedua ibu bapa kita ..."                -> full
t_d = rng_out("D9:2")                        # "yang kedua adalah pengambilan bahan terlarang"          -> split
t_e = rng_out("D10:1")                       # "yang ketiga adalah masalah kesihatan"                   -> full
t_f = rng_out("D12:4")                       # "Yang kedua adalah psikologikal."                        -> split
t_f2 = rng_out("D14:0")                      # "daya tahan diri kita"                    (panel change on the cut)
t_g = rng_out("D16:1")                       # "macam mana kita mengendalikan emosi"                    -> full
t_h = rng_out("D17:13")                      # "Ini adalah faktor psikologikal. Dan yang ketiga ..."    -> split
t_i = rng_out("D20:2")                       # "kalau seorang itu mengalami konflik rumah tangga"       -> full
t_k1 = rng_out("D22:0")                      # "masalah kewangan yang sangat teruk,"      -> kinetic card (covers wipe 1)
t_st = rng_out("D23:0")                      # "persekitaran toksik ..."        -> station split screen: framed window
t_gb = rng_out("D24:0")                      # "Benda-benda ni semua, digabungkan ketiga-tiga ini"
t_ua = rng_out("D26:0")                      # "Kita boleh anggapkan perumpamaan dia seperti unggun api."
t_pc = rng_out("D28:1")                      # "Tapi datang pula masalah kewangan, trauma pada masa lalu."
t_k2 = rng_out("D29:2")                      # "bara api tu supaya menyala."              -> kinetic card (covers wipe 2)
# end card over the held last frame; never later than the last speech frame + 1
t_fin = min(qf(c.speech_end + 0.12), qf(c.edl["ranges"][-1]["out"] + c.edl["ranges"][-1]["end"] - c.edl["ranges"][-1]["start"]))
END = c.dur
# both station wipes (source frames 25838-25860 and 26752-26774) must sit wholly under a kinetic card / the end card
assert t_k1 <= src_frame(25838) and src_frame(25861) <= t_st, (t_k1, src_frame(25838), src_frame(25861), t_st)
assert t_k2 <= src_frame(26752), (t_k2, src_frame(26752))
# the question and the answer's first words are on the wide two-shot; his single starts inside the first answer range
assert t_ans < t_dr < rng_out("D1:0"), (t_ans, t_dr)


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



keys = [(0, "off", "cut"), (t_win, "aw_qh", "cut"), (t_ans, "aw_qd", "cut"), (t_dr, "aw_med", "cut")]
alternate(keys, t_dr, t_b, "aw_med", "aw_med2")
for t0, t1, a, b in ((t_b, t_c, "aw_split", "aw_split2"), (t_c, t_d, "aw_med2", "aw_med"), (t_d, t_e, "aw_split2", "aw_split"),
                     (t_e, t_f, "aw_med", "aw_med2"), (t_f, t_g, "aw_split", "aw_split2"), (t_g, t_h, "aw_med2", "aw_med"),
                     (t_h, t_i, "aw_split2", "aw_split"), (t_i, t_k1, "aw_med", "aw_med2")):
    keys.append((t0, a, "cut"))
    alternate(keys, t0, t1, a, b)
keys += [(t_k1, "off", "cut"), (t_st, "aw_st", "cut")]
alternate(keys, t_st, t_k2, "aw_st", "aw_st2")
keys.append((t_k2, "off", "cut"))            # the second wipe and the held last frame stay under the cards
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
    "H1:7": C, "H1:9": Y, "H1:11": Y,
    "D0:5": C, "D0:6": C, "D1:1": C, "D1:4": Y, "D1:5": Y, "D2:3": C, "D2:4": Y, "D2:8": C,
    "D3:8": Y, "D3:9": Y, "D3:13": C, "D4:2": Y, "D4:7": C, "D5:2": Y, "D5:5": C,
    "D6:5": C, "D6:6": C, "D6:9": Y, "D7:0": C, "D7:5": Y, "D7:6": Y, "D7:10": C, "D7:14": Y,
    "D8:6": Y, "D8:8": C,
    "D9:3": C, "D9:8": Y, "D9:9": Y, "D9:18": C, "D9:22": Y, "D9:23": Y,
    "D10:2": C, "D10:4": Y, "D10:5": Y, "D10:8": C, "D10:17": Y, "D11:1": Y, "D11:10": C, "D11:11": C,
    "D12:2": Y, "D12:5": C, "D12:7": Y, "D13:0": C, "D13:3": Y, "D13:11": Y,
    "D14:0": Y, "D14:1": Y, "D14:9": C, "D14:11": C, "D15:2": Y,
    "D16:4": C, "D16:5": Y, "D16:9": C, "D16:10": Y, "D17:1": C, "D17:7": Y, "D17:10": C, "D17:11": C,
    "D18:1": Y, "D18:4": C, "D18:7": Y, "D18:9": Y, "D19:0": C,
    "D20:6": Y, "D20:7": C, "D20:8": C, "D20:10": Y, "D21:1": Y, "D21:3": Y,
    "D23:0": C, "D23:1": Y, "D23:7": Y, "D23:8": Y, "D23:12": C,
    "D24:3": Y, "D24:4": C, "D25:6": C, "D25:8": Y, "D25:9": Y, "D25:13": C, "D25:16": Y,
    "D26:4": C, "D26:7": Y, "D26:8": Y, "D27:4": Y, "D27:9": C, "D27:10": Y, "D27:12": C, "D27:16": Y, "D27:17": Y,
    "D28:4": C, "D28:5": Y, "D28:7": Y, "D28:9": C, "D28:10": C, "D28:17": Y,
}
# a new caption page on every jump cut, plus the phrase starts inside the longer ranges
breaks = {next(w["id"] for w in c.words if w["range"] == n) for n in range(len(c.edl["ranges"]))}
breaks |= {"D0:6", "D1:7", "D2:5", "D3:7", "D4:3", "D6:8", "D7:12", "D8:4", "D10:6", "D10:15", "D12:8", "D13:3", "D17:3", "D17:8",
           "D18:2", "D18:8", "D19:4", "D23:9", "D24:3", "D27:11", "D27:14"}
# ... minus the cuts that would strand one or two words on a page of their own
breaks -= {"D2:2", "D5:2", "D5:5", "D11:1", "D13:7", "D14:13", "D18:0", "D27:7", "D27:16"}
breaks |= {"D13:6", "D13:11"}               # "iaitu" opens the next thought, not the tail of "psikologi diri kita"
# words that never open a caption's second line: particles and the tail of a fixed pair
no_start = {w["id"] for w in c.words if re.sub(r"[,.?!]+$", "", w["text"]).lower() in {"ni", "tu", "je", "pun", "ke", "pula", "itu", "lagi"}}
# a caption never comes up before the picture it belongs to: "mental ni," starts 0.17 s before the cut to his single
# (it waits for the cut and opens the first caption there), and a word that starts on a layout change waits for that frame
SPANS = [(0, t_dr, "q"), (t_dr, t_b, "top"), (t_b, t_c, "seam"), (t_c, t_d, "top"), (t_d, t_e, "seam"), (t_e, t_f, "top"),
         (t_f, t_g, "seam"), (t_g, t_h, "top"), (t_h, t_i, "seam"), (t_i, t_k1, "top"), (t_k1, t_st, None),
         (t_st, t_k2, "seam"), (t_k2, END, None)]
held = [(c.w("D0:6"), t_dr)] + [(w, a) for w in c.words for a, _, _ in SPANS if a <= w["start"] < a + 0.04]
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
    <div class="qt1">Apakah faktor</div>
    <div class="qt1">perubahan drastik</div>
    <div class="qt2">secara <span class="qhl" id="qc-hl">mengejut<i id="qc-ul"></i></span> itu<span class="qm">?</span></div>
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
    f"tl.fromTo('#qc-ul', {{scaleX:0}}, {{scaleX:1, duration:0.45, ease:'power3.out'}}, {T('H1:11', LEAD)});",
    f"tl.fromTo('#qc-hl', {{scale:1}}, {{scale:1.07, duration:0.16, ease:'power2.out', yoyo:true, repeat:1, transformOrigin:'50% 80%'}}, {T('H1:11', LEAD)});",
    f"tl.to('#qc-host', {{opacity:1, duration:0.25, ease:'power2.out'}}, {qf(t_win + 0.3)});",
    f"tl.set('#qc-host', {{opacity:0}}, {t_ans});",
    f"tl.set('#qc-dr', {{opacity:1}}, {t_ans});",
    # hand over to the answer: the card clears upward as the picture cuts to Dr Azren's single
    f"tl.to('#qc-top, #qc-title', {{y:-70, opacity:0, duration:0.36, ease:'power3.in', stagger:0.04}}, {qf(t_dr - 0.5)});",
)
c.sfx(t_lift, "whoosh", 0.7)
c.sfx(T("H1:11", LEAD), "tick")
c.sfx(t_ans, "pop", 0.7)
c.sfx(t_dr - 0.4, "whoosh")

# ====================================================================================================
# 2. NAME LOWER-THIRD + THE FOUR SIDE STACKS   (full-bleed: stack right of the speaker)
# ====================================================================================================
STACK = "left:694px;top:500px;width:352px"
c.add(f"""
<div id="src" class="abs credit" style="left:60px;top:1712px;font-size:23px;visibility:hidden">Sumber · AWANI Pagi, Astro AWANI</div>
<div id="lt" class="abs" style="left:56px;top:1164px;visibility:hidden">
  <div class="lt-clip"><div id="lt-in" class="lt-in"><i></i><div><div class="lt1">DR AZREN</div><div class="lt2">Doktor Psikiatri</div><div class="lt3">Mental Health Advocate</div></div></div></div>
</div>
<div id="nf" class="abs" style="{STACK};visibility:hidden">
  <span class="chip solid" id="nf-chip">Penyakit mental</span>
  <div class="glass mrow" id="nf-0"><div class="m0">Dia bukanlah</div><div class="m1"><span class="ib" id="nf-0a"><b>Satu faktor</b> je</span></div></div>
  <div class="glass krow" id="nf-1"><div class="k0">Dia adalah hasil</div><div class="k1"><b>Gabungan</b></div></div>
  <div class="glass mrow" id="nf-2"><div class="m0">Beberapa faktor</div><div class="m1">Yang berinteraksi</div></div>
</div>
<div id="gn" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="gn-chip">01 · Genetik</span>
  <div class="glass krow" id="gn-0"><div class="k0">Kalau kedua ibu bapa kita</div><div class="k1 sm"><span class="ib" id="gn-0a">Skizofrenia</span></div></div>
  <div class="glass mrow" id="gn-1"><div class="m0">Anak-anak pun ada</div><div class="m1"><span class="ib" id="gn-1a">Beberapa <b>peratus</b></span></div>
    <div class="m2"><span class="ib" id="gn-1b">faktor <b>risiko</b> juga</span></div></div>
  <div class="glass mrow" id="gn-2"><div class="m0">Setiap penyakit mental</div><div class="m1"><span class="ib" id="gn-2a">Ada <b>peratusan</b> dia</span></div></div>
</div>
<div id="ks" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="ks-chip">01 · Biologikal</span>
  <div class="glass krow" id="ks-0"><div class="k0">Yang ketiga adalah</div><div class="k1 sm">Masalah <b>kesihatan</b></div></div>
  <div class="glass mrow" id="ks-1"><div class="m0">Seperti masalah</div><div class="m1"><span class="ib" id="ks-1a"><b>Thyroid</b></span></div><div class="m1"><span class="ib" id="ks-1b"><b>Kanser</b></span></div></div>
  <div class="glass mrow" id="ks-2"><div class="m0">Boleh menyebabkan</div><div class="m1">Penyakit mental</div><div class="m2">tertentu</div></div>
</div>
<div id="mm" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="mm-chip">02 · Psikologikal</span>
  <div class="glass mrow" id="mm-0"><div class="m0">Macam mana kita</div><div class="m1">Mengendalikan</div><div class="m1"><b>emosi</b></div></div>
  <div class="glass mrow" id="mm-1"><div class="m0">Macam mana kita</div><div class="m1">Mengendali <b>masalah</b></div><div class="m2"><span class="ib" id="mm-1a">dalam kehidupan kita</span></div></div>
  <div class="glass mrow" id="mm-2"><div class="m0">Macam mana cara kita</div><div class="m1"><span class="ib" id="mm-2a"><b>Dibesarkan</b></span></div><div class="m2"><span class="ib" id="mm-2b">oleh kedua ibu bapa kita</span></div></div>
</div>
<div id="sx" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="sx-chip">03 · Sosial</span>
  <div class="glass mrow" id="sx-0"><div class="m0">Seorang itu mengalami</div><div class="m1"><span class="ib" id="sx-0a"><b>Konflik</b></span></div><div class="m1"><span class="ib" id="sx-0b">rumah tangga</span></div>
    <div class="m2"><span class="ib" id="sx-0c">yang <b>berpanjangan</b></span></div></div>
  <div class="glass mrow" id="sx-1"><div class="m1">Konflik <b>keluarga</b></div></div>
  <div class="glass mrow" id="sx-2"><div class="m0">Ataupun</div><div class="m1"><span class="ib" id="sx-2a"><b>Penderaan</b></span></div></div>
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
.panel > .chip, #nf-chip, #gn-chip, #ks-chip, #mm-chip, #sx-chip{{opacity:0;}}
""")
c.show("#src", t_dr, t_k2, fade_in=0.3, fade_out=0)
c.show("#lt", t_dr + 0.6, t_b, fade_out=0)
c.js(f"tl.fromTo('#lt-in', {{xPercent:-104}}, {{xPercent:0, duration:0.55, ease:'power3.out'}}, {qf(t_dr + 0.6)});",
     f"tl.to('#lt-in', {{xPercent:-104, duration:0.4, ease:'power3.in'}}, {qf(t_b - 0.5)});")
# A. bukan satu faktor je -> hasil gabungan beberapa faktor yang berinteraksi
c.show("#nf", t_dr + 0.03, t_b, fade_out=0)
c.js(pop("#nf-chip", t_dr + 0.03), slide("#nf-0", T("D1:0", LEAD)), rise("#nf-0a", T("D1:4", LEAD), 14, 0.28), slide("#nf-1", T("D2:3", LEAD)),
     slide("#nf-2", T("D2:5", LEAD)))
c.sfx(t_dr + 0.03, "pop")
c.sfx(T("D1:0", LEAD), "pop", 0.8)
c.sfx(T("D1:4", LEAD), "hit", 0.8)
c.sfx(T("D2:3", LEAD), "hit", 0.8)
c.sfx(T("D2:5", LEAD), "pop", 0.8)
# C. genetik: kedua ibu bapa -> anak-anak ada beberapa peratus faktor risiko -> setiap penyakit ada peratusan dia
c.show("#gn", t_c, t_d, fade_out=0.15)
c.js(pop("#gn-chip", t_c + 0.03), slide("#gn-0", T("D6:4", LEAD)), rise("#gn-0a", T("D6:9", LEAD), 14, 0.28), slide("#gn-1", T("D7:0", LEAD)),
     rise("#gn-1a", T("D7:5", LEAD), 14, 0.28), rise("#gn-1b", T("D7:9", LEAD), 10, 0.28), slide("#gn-2", T("D8:1", LEAD)),
     rise("#gn-2a", T("D8:5", LEAD), 14, 0.28))
c.sfx(t_c, "whoosh", 0.6)
c.sfx(T("D6:4", LEAD), "pop", 0.8)
c.sfx(T("D6:9", LEAD), "hit", 0.8)
c.sfx(T("D7:0", LEAD), "pop", 0.8)
c.sfx(T("D7:5", LEAD), "hit", 0.8)
c.sfx(T("D7:9", LEAD), "tick", 0.7)
c.sfx(T("D8:1", LEAD), "pop", 0.8)
c.sfx(T("D8:5", LEAD), "tick", 0.7)
# E. yang ketiga: masalah kesihatan (thyroid, kanser)
c.show("#ks", t_e, t_f, fade_out=0.15)
c.js(pop("#ks-chip", t_e + 0.03), slide("#ks-0", T("D10:4", LEAD)), slide("#ks-1", T("D10:15", LEAD)), rise("#ks-1a", T("D10:17", LEAD), 14, 0.28),
     rise("#ks-1b", T("D11:1", LEAD), 14, 0.28), slide("#ks-2", T("D11:8", LEAD)))
c.sfx(t_e, "whoosh", 0.6)
c.sfx(T("D10:4", LEAD), "hit", 0.8)
c.sfx(T("D10:15", LEAD), "pop", 0.8)
c.sfx(T("D10:17", LEAD), "tick")
c.sfx(T("D11:1", LEAD), "tick")
c.sfx(T("D11:8", LEAD), "pop", 0.8)
# G. macam mana kita mengendalikan emosi / mengendali masalah / cara kita dibesarkan
c.show("#mm", t_g, t_h, fade_out=0.15)
c.js(pop("#mm-chip", t_g + 0.03), slide("#mm-0", T("D16:1", LEAD)), slide("#mm-1", T("D16:6", LEAD)), rise("#mm-1a", T("D17:0", LEAD), 10, 0.28),
     slide("#mm-2", T("D17:3", LEAD)), rise("#mm-2a", T("D17:7", LEAD), 14, 0.28), rise("#mm-2b", T("D17:8", LEAD), 10, 0.28))
c.sfx(t_g, "whoosh", 0.6)
c.sfx(T("D16:1", LEAD), "pop", 0.8)
c.sfx(T("D16:6", LEAD), "pop", 0.8)
c.sfx(T("D17:0", LEAD), "tick", 0.7)
c.sfx(T("D17:3", LEAD), "pop", 0.8)
c.sfx(T("D17:7", LEAD), "hit", 0.8)
# I. konflik rumah tangga yang berpanjangan / konflik keluarga / penderaan
c.show("#sx", t_i, t_k1, fade_out=0)
c.js(pop("#sx-chip", t_i + 0.03), slide("#sx-0", T("D20:3", LEAD)), rise("#sx-0a", T("D20:6", LEAD), 14, 0.28), rise("#sx-0b", T("D20:7", LEAD), 14, 0.28),
     rise("#sx-0c", T("D20:9", LEAD), 10, 0.28), slide("#sx-1", T("D21:0", LEAD)), slide("#sx-2", T("D21:2", LEAD)),
     rise("#sx-2a", T("D21:3", LEAD), 14, 0.28))
c.sfx(t_i, "whoosh", 0.6)
c.sfx(T("D20:3", LEAD), "pop", 0.8)
c.sfx(T("D20:6", LEAD), "hit", 0.8)
c.sfx(T("D20:9", LEAD), "tick", 0.7)
c.sfx(T("D21:0", LEAD), "pop", 0.8)
c.sfx(T("D21:3", LEAD), "hit", 0.8)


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
  <div id="k1-in" class="abs" style="left:60px;top:500px;width:960px">
    <div class="iw1" style="font-size:118px"><span id="k1-0">masalah</span></div>
    <div class="iws" style="font-size:236px;line-height:.98"><span id="k1-1">kewangan</span></div>
    <div class="iw1" style="font-size:92px;margin-top:14px"><span id="k1-2">yang</span> <span id="k1-3">sangat</span></div>
    <div class="iw1" style="font-size:150px"><span id="k1-4">teruk,</span></div>
    <i class="kbar" id="k1-bar"></i>
  </div>
</div>
<div id="k2" class="abs" style="inset:0;visibility:hidden">
  <div id="k2-in" class="abs" style="left:60px;top:520px;width:960px">
    <div class="iws" style="font-size:270px;line-height:.98"><span id="k2-0">bara</span> <span id="k2-1">api</span></div>
    <div class="iw1" style="font-size:96px;margin-top:14px"><span id="k2-2">tu</span> <span id="k2-3">supaya</span></div>
    <div class="iw1" style="font-size:168px"><span id="k2-4">menyala.</span></div>
    <i class="kbar" id="k2-bar"></i>
  </div>
</div>
""", f"""
.iw1{{font-weight:800;font-size:128px;line-height:1.08;letter-spacing:-.03em;white-space:nowrap;}}
.iw1 span{{display:inline-block;opacity:0;}} .iw1.mut span{{color:{MUTED};}}
.iws{{font-family:{SERIF};font-style:italic;color:{YELLOW};white-space:nowrap;}} .iws span{{display:inline-block;opacity:0;}}
.kbar{{display:block;width:420px;height:10px;border-radius:5px;background:{CYAN};margin-top:34px;transform-origin:left center;}}
""")
kinetic("k1", t_k1, t_st, ["D22:0", "D22:1", "D22:2", "D22:3", "D22:4"], "D22:1")
kinetic("k2", t_k2, t_fin, ["D29:2", "D29:3", "D29:4", "D29:5", "D29:6"], "D29:6")

# ====================================================================================================
# 4. TIGA KUMPULAN -> 01 BIOLOGIKAL   (split: speaker above, panel below)
# ====================================================================================================
G3 = ["Biologikal", "Psikologikal", "Sosial"]


def cards(pid: str, top: int = 70) -> str:
    return "".join(f'<div class="abs glass tcard gcard" id="{pid}-c{i}" style="left:{i * 325}px;top:{top}px"><u id="{pid}-u{i}"></u>'
                   f'<div class="gn">0{i + 1}</div><div class="gl" id="{pid}-l{i}">{txt}</div></div>' for i, txt in enumerate(G3))


c.add(f"""
<div id="tg" class="abs panel">
  <span class="chip" id="tg-chip">Faktor-faktor</span>
  {cards("tg", 190)}
  <div class="abs glass fbox" id="tg-a" style="left:0;top:70px;width:960px;height:104px;font-size:36px;letter-spacing:-.015em">
    <span>Saya akan bahagikan kepada</span><span class="pill" id="tg-a1" style="margin-left:auto">tiga kumpulan</span></div>
</div>
<div id="bi" class="abs panel">
  <span class="chip y" id="bi-chip">01 · Biologikal</span>
  <div class="abs glass fbox" id="bi-a" style="left:0;top:70px;width:960px;height:104px;font-size:46px;letter-spacing:-.02em">
    <span>Biologikal</span><span class="pill" id="bi-a1" style="margin-left:auto;font-size:30px">benda yang dalaman kita</span></div>
  <div class="abs glass tcard" id="bi-c0" style="left:0;top:190px;width:472px;height:170px"><div class="t0">Contohnya</div><div class="t1" style="font-size:48px"><b>Genetik</b></div></div>
  <div class="abs glass tcard" id="bi-c1" style="left:488px;top:190px;width:472px;height:170px"><div class="t0">Genetik ni</div><div class="t1" style="font-size:48px"><span class="ib" id="bi-c1a">Keturunan</span></div></div>
</div>
<div id="bt" class="abs panel">
  <span class="chip y" id="bt-chip">01 · Biologikal</span>
  <div class="abs glass fbox" id="bt-a" style="left:0;top:70px;width:960px;height:104px;font-size:44px;letter-spacing:-.02em">
    <span>Yang <b>kedua</b></span><span class="pill" id="bt-a1" style="margin-left:auto;font-size:30px">pengambilan bahan terlarang</span></div>
  <div class="abs glass tcard" id="bt-c" style="left:0;top:190px;width:960px;height:196px"><div class="t0">Memang boleh dikaitkan dengan</div>
    <div class="t1" style="font-size:42px"><span class="ib" id="bt-c1">Pembentukan sesuatu</span><br><span class="ib" id="bt-c2"><b>penyakit mental</b> tertentu</span></div></div>
</div>
""")
c.show("#tg", t_b, t_bi, fade_in=0, fade_out=0.15)
c.js(pop("#tg-chip", t_b + 0.03), rise("#tg-a", T("D3:4", LEAD)), punch("#tg-a1", T("D3:8", LEAD)),
     *[rise(f"#tg-c{i}", T("D3:9", LEAD) + 0.14 * i, 24, 0.34) for i in range(3)],
     "tl.set('#tg-l0, #tg-l1, #tg-l2', {opacity:0}, 0);",
     f"tl.to('#tg-u0', {{opacity:1, duration:0.25, ease:'power2.out'}}, {T('D3:13', LEAD)});",
     f"tl.fromTo('#tg-l0', {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.3, ease:'power3.out'}}, {T('D4:2', LEAD)});")
c.sfx(t_b, "whoosh", 0.7)
c.sfx(T("D3:4", LEAD), "pop", 0.8)
c.sfx(T("D3:8", LEAD), "hit", 0.8)
for i in range(3):
    c.sfx(T("D3:9", LEAD) + 0.14 * i, "tick", 0.7)
c.sfx(T("D3:13", LEAD), "pop", 0.7)
c.sfx(T("D4:2", LEAD), "hit", 0.8)
c.show("#bi", t_bi, t_c, fade_in=0.15, fade_out=0)
c.js(pop("#bi-chip", t_bi + 0.03), rise("#bi-a", t_bi + 0.03), punch("#bi-a1", T("D4:5", LEAD)), rise("#bi-c0", T("D5:2", LEAD)),
     rise("#bi-c1", T("D5:3", LEAD)), rise("#bi-c1a", T("D5:5", LEAD), 16, 0.28))
c.sfx(t_bi, "pop", 0.8)
c.sfx(T("D4:5", LEAD), "tick")
c.sfx(T("D5:2", LEAD), "hit", 0.8)
c.sfx(T("D5:3", LEAD), "pop", 0.8)
c.sfx(T("D5:5", LEAD), "tick")
c.show("#bt", t_d, t_e, fade_in=0, fade_out=0.15)
c.js(pop("#bt-chip", t_d + 0.03), rise("#bt-a", max(t_d, T("D9:2", LEAD))), punch("#bt-a1", T("D9:7", LEAD)), rise("#bt-c", T("D9:16", LEAD)),
     rise("#bt-c1", T("D9:20", LEAD), 16, 0.28), rise("#bt-c2", T("D9:22", LEAD), 16, 0.28))
c.sfx(t_d, "whoosh", 0.7)
c.sfx(T("D9:7", LEAD), "hit", 0.8)
c.sfx(T("D9:16", LEAD), "pop", 0.8)
c.sfx(T("D9:20", LEAD), "tick", 0.7)
c.sfx(T("D9:22", LEAD), "hit", 0.8)

# ====================================================================================================
# 5. 02 PSIKOLOGIKAL -> 03 SOSIAL   (split)
# ====================================================================================================
c.add(f"""
<div id="ps" class="abs panel">
  <span class="chip y" id="ps-chip">02 · Psikologikal</span>
  <div class="abs glass fbox" id="ps-a" style="left:0;top:70px;width:960px;height:104px;font-size:44px;letter-spacing:-.02em">
    <span>Yang <b>kedua</b></span><span class="pill" id="ps-a1" style="margin-left:auto">psikologikal</span></div>
  <div class="abs glass tcard" id="ps-c" style="left:0;top:190px;width:960px;height:176px"><div class="t0">Psikologikal tu adalah</div>
    <div class="t1" style="font-size:40px"><span class="ib" id="ps-c1">Dalaman kita juga,</span> <span class="ib" id="ps-c2"><b>psikologi diri kita</b></span></div></div>
  <div class="abs glass rrow" id="ps-r" style="left:0;top:382px;width:960px;height:80px;font-size:33px"><i></i><span>Macam mana kita punya <b>personaliti</b> kita</span></div>
</div>
<div id="dt" class="abs panel">
  <span class="chip y" id="dt-chip">02 · Psikologikal</span>
  <div class="abs glass fbox" id="dt-a" style="left:0;top:70px;width:960px;height:104px;font-size:46px;letter-spacing:-.02em"><span><b>Daya tahan</b> diri kita</span></div>
  <div class="abs glass tcard" id="dt-c" style="left:0;top:190px;width:960px;height:160px"><div class="t0">Sebab daya tahan diri kita</div>
    <div class="t1" style="font-size:42px"><span class="ib" id="dt-c1">Berbeza dengan <b>individu lain</b></span></div></div>
  <div class="abs glass fbox" id="dt-f" style="left:0;top:366px;width:960px;height:96px;font-size:40px;letter-spacing:-.02em"><span>Setiap orang <b>berbeza</b></span></div>
</div>
<div id="t3" class="abs panel">
  <span class="chip" id="t3-chip">Tiga kumpulan</span>
  {cards("t3")}
  <div class="abs glass fbox" id="t3-a" style="left:0;top:300px;width:960px;height:104px;font-size:44px;letter-spacing:-.02em">
    <span>Faktor <b>luaran</b></span><span class="pill" id="t3-a1" style="margin-left:auto;font-size:30px">contohnya</span></div>
</div>
""")
c.show("#ps", t_f, t_f2, fade_in=0, fade_out=0)
c.js(pop("#ps-chip", t_f + 0.03), rise("#ps-a", max(t_f, T("D12:4", LEAD))), punch("#ps-a1", T("D12:7", LEAD)), rise("#ps-c", T("D12:8", LEAD)),
     rise("#ps-c1", T("D13:0", LEAD), 16, 0.28), rise("#ps-c2", T("D13:3", LEAD), 16, 0.28), slide("#ps-r", T("D13:7", LEAD), -36))
c.sfx(t_f, "whoosh", 0.7)
c.sfx(T("D12:7", LEAD), "hit", 0.8)
c.sfx(T("D12:8", LEAD), "pop", 0.8)
c.sfx(T("D13:0", LEAD), "tick", 0.7)
c.sfx(T("D13:3", LEAD), "tick", 0.7)
c.sfx(T("D13:7", LEAD), "pop", 0.8)
c.show("#dt", t_f2, t_g, fade_in=0, fade_out=0.15)
c.js(on("#dt-chip", t_f2), rise("#dt-a", max(t_f2, T("D14:0", LEAD))), rise("#dt-c", T("D14:4", LEAD)), rise("#dt-c1", T("D14:9", LEAD), 16, 0.28),
     rise("#dt-f", T("D15:0", LEAD)))
c.sfx(t_f2, "hit", 0.8)
c.sfx(T("D14:4", LEAD), "pop", 0.8)
c.sfx(T("D14:9", LEAD), "tick")
c.sfx(T("D15:0", LEAD), "hit", 0.8)
# recap of the three groups: 01 and 02 are done, 03 is named now
c.show("#t3", t_h, t_i, fade_in=0, fade_out=0.15)
c.js(pop("#t3-chip", t_h + 0.03), *[on(f"#t3-c{i}", t_h) for i in range(3)], "tl.set('#t3-l2', {opacity:0}, 0);",
     f"tl.set('#t3-c0', {{opacity:0.55}}, {t_h});",
     f"tl.to('#t3-u1', {{opacity:1, duration:0.25, ease:'power2.out'}}, {T('D18:0', LEAD)});",
     f"tl.to('#t3-u1', {{opacity:0, duration:0.25, ease:'power2.in'}}, {T('D18:4', LEAD)});",
     f"tl.to('#t3-c1', {{opacity:0.55, duration:0.25, ease:'power2.in'}}, {T('D18:4', LEAD)});",
     f"tl.to('#t3-u2', {{opacity:1, duration:0.25, ease:'power2.out'}}, {T('D18:4', LEAD)});",
     f"tl.fromTo('#t3-l2', {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.3, ease:'power3.out'}}, {T('D18:7', LEAD)});",
     rise("#t3-a", T("D18:8", LEAD)), punch("#t3-a1", T("D19:4", LEAD)))
c.sfx(t_h, "whoosh", 0.7)
c.sfx(T("D18:0", LEAD), "tick")
c.sfx(T("D18:4", LEAD), "pop", 0.8)
c.sfx(T("D18:7", LEAD), "hit", 0.8)
c.sfx(T("D18:8", LEAD), "pop", 0.8)
c.sfx(T("D19:4", LEAD), "tick")

# ====================================================================================================
# 6. STATION SPLIT SCREEN (framed window): 03 SOSIAL -> DIGABUNGKAN -> UNGGUN API -> PENCETUS
# ====================================================================================================
c.add(f"""
<div id="tx" class="abs panel">
  <span class="chip y" id="tx-chip">03 · Sosial</span>
  <div class="abs glass rrow" id="tx-r0" style="left:0;top:70px;width:960px;height:88px;font-size:35px"><i></i><span>Persekitaran <b>toksik</b> di tempat kerja</span></div>
  <div class="abs glass rrow" id="tx-r1" style="left:0;top:172px;width:960px;height:88px;font-size:35px"><i></i><span>Tak ada <b>support system</b> yang cukup</span></div>
  <div class="abs psub" id="tx-b" style="left:4px;top:282px">di <b>sekeliling kita</b></div>
</div>
<div id="gb" class="abs panel">
  <span class="chip" id="gb-chip">Ketiga-tiga</span>
  {''.join(f'<div class="abs glass rrow" id="gb-g{i}" style="left:{i * 325}px;top:70px;width:310px;height:80px;font-size:30px;justify-content:center">{txt}</div>' for i, txt in enumerate(G3))}
  <div class="abs glass tcard" id="gb-c" style="left:0;top:166px;width:960px;height:160px"><div class="t0">Seorang itu boleh menyebabkan</div>
    <div class="t1" style="font-size:40px"><span class="ib" id="gb-c1">Pembentukan sesuatu <b>penyakit mental</b></span></div></div>
  <div class="abs glass fbox" id="gb-f" style="left:0;top:342px;width:960px;height:100px;font-size:42px;letter-spacing:-.02em">
    <span>Risiko dia</span><span class="pill" id="gb-f1" style="margin-left:auto">lagi meningkat</span></div>
</div>
<div id="ua" class="abs panel">
  <span class="chip" id="ua-chip">Perumpamaan</span>
  <div class="abs glass fbox" id="ua-a" style="left:0;top:70px;width:960px;height:124px;font-size:34px;letter-spacing:-.015em">
    <span>Perumpamaan dia seperti</span><span class="big ib" id="ua-a1" style="margin-left:auto;font-size:92px">unggun api</span></div>
  <div class="abs glass tcard" id="ua-c0" style="left:0;top:210px;width:472px;height:160px"><div class="t0">Kita punya</div><div class="t1" style="font-size:44px"><b>Genetik</b></div></div>
  <div class="abs glass tcard" id="ua-c1" style="left:488px;top:210px;width:472px;height:160px"><div class="t0">Kita punya</div><div class="t1">Perubahan <b>kimia</b><br>dekat otak</div></div>
  <div class="abs psub" id="ua-b" style="left:4px;top:390px">adalah seperti <b>unggun api kita</b></div>
</div>
<div id="pc" class="abs panel">
  <span class="chip y" id="pc-chip">Pencetus</span>
  <div class="abs psub" id="pc-b" style="left:4px;top:70px">Tapi <b>datang pula</b></div>
  <div class="abs glass rrow" id="pc-r0" style="left:0;top:122px;width:472px;height:88px;font-size:33px"><i></i><span>Masalah <b>kewangan</b></span></div>
  <div class="abs glass rrow" id="pc-r1" style="left:488px;top:122px;width:472px;height:88px;font-size:33px"><i></i><span><b>Trauma</b> pada masa lalu</span></div>
  <div class="abs glass fbox" id="pc-f" style="left:0;top:226px;width:960px;height:108px;font-size:38px;letter-spacing:-.015em">
    <span>Benda-benda ni semua</span><span class="pill" id="pc-f1" style="margin-left:auto">jadi pencetus</span></div>
</div>
""")
c.show("#tx", t_st, t_gb, fade_in=0, fade_out=0)
c.js(pop("#tx-chip", t_st + 0.03), slide("#tx-r0", max(t_st, T("D23:0", LEAD)), -36), slide("#tx-r1", T("D23:5", LEAD), -36), rise("#tx-b", T("D23:11", LEAD), 10, 0.3))
c.sfx(t_st, "whoosh", 0.7)
c.sfx(t_st + 0.05, "pop", 0.8)
c.sfx(T("D23:5", LEAD), "pop", 0.8)
c.sfx(T("D23:11", LEAD), "tick", 0.7)
c.show("#gb", t_gb, t_ua, fade_in=0, fade_out=0)
c.js(pop("#gb-chip", t_gb + 0.03), *[rise(f"#gb-g{i}", T("D24:3", LEAD) + 0.16 * i, 20, 0.3) for i in range(3)], rise("#gb-c", T("D25:1", LEAD)),
     rise("#gb-c1", T("D25:6", LEAD), 16, 0.28), rise("#gb-f", T("D25:13", LEAD)), punch("#gb-f1", T("D25:15", LEAD)))
c.sfx(t_gb, "whoosh", 0.7)
for i in range(3):
    c.sfx(T("D24:3", LEAD) + 0.16 * i, "tick", 0.8)
c.sfx(T("D25:1", LEAD), "pop", 0.8)
c.sfx(T("D25:6", LEAD), "hit", 0.8)
c.sfx(T("D25:13", LEAD), "pop", 0.8)
c.sfx(T("D25:15", LEAD), "hit", 0.9)
c.show("#ua", t_ua, t_pc, fade_in=0, fade_out=0)
c.js(pop("#ua-chip", t_ua + 0.03), rise("#ua-a", T("D26:4", LEAD)), punch("#ua-a1", T("D26:7", LEAD)), rise("#ua-c0", T("D27:2", LEAD)),
     rise("#ua-c1", T("D27:7", LEAD)), rise("#ua-b", T("D27:14", LEAD), 10, 0.3))
c.sfx(t_ua, "whoosh", 0.7)
c.sfx(T("D26:4", LEAD), "pop", 0.8)
c.sfx(T("D26:7", LEAD), "hit", 0.9)
c.sfx(T("D27:2", LEAD), "pop", 0.8)
c.sfx(T("D27:7", LEAD), "pop", 0.8)
c.sfx(T("D27:14", LEAD), "tick", 0.7)
c.show("#pc", t_pc, t_k2, fade_in=0, fade_out=0)
c.js(pop("#pc-chip", t_pc + 0.03), rise("#pc-b", max(t_pc, T("D28:1", LEAD)), 10, 0.3), slide("#pc-r0", T("D28:4", LEAD), -36), slide("#pc-r1", T("D28:7", LEAD), -36),
     rise("#pc-f", T("D28:12", LEAD)), punch("#pc-f1", T("D28:16", LEAD)))
c.sfx(t_pc, "whoosh", 0.7)
c.sfx(T("D28:4", LEAD), "pop", 0.8)
c.sfx(T("D28:7", LEAD), "pop", 0.8)
c.sfx(T("D28:12", LEAD), "pop", 0.7)
c.sfx(T("D28:16", LEAD), "hit", 0.9)

# ====================================================================================================
# 7. END CARD   (full screen over the held last frame; his own words)
# ====================================================================================================
fl = [("Biologikal", "genetik, bahan terlarang"), ("Psikologikal", "personaliti, daya tahan diri"), ("Sosial", "faktor luaran")]
c.add(f"""
<div id="fin" class="abs" style="inset:0;visibility:hidden">
  <div class="abs" style="left:60px;top:300px"><span class="chip" id="fin-chip">Tiga kumpulan faktor</span></div>
  <div class="abs fbig" id="fin-0" style="left:60px;top:388px;font-size:88px">Hasil gabungan</div>
  <div class="abs fbig" id="fin-1" style="left:60px;top:484px;font-size:88px">beberapa</div>
  <div class="abs fser" id="fin-2" style="left:56px;top:586px">faktor.</div>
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
