"""ASTROAWANI_SHORT_03 storyboard — builds comp/index.html.

"Apakah faktor yang menyebabkan semangatnya telah pun naik, boleh kembali bekerja dan sebagainya?":
faktor-faktor yang mempengaruhi pemulihan -> 01 kepatuhan dengan ubat (pesakit yang "off" ubat sendiri; ubat tak
boleh stop macam tu je) -> 02 keluarga / support system -> 03 stressor dekat luar (masalah kewangan) ->
04 gaya hidup (tidur).
Every graphic is anchored to the word it illustrates (ids are 'ISLAND:index' from aligned.json).

Source (AWANI Pagi, 1920x1080 @ 25): wide two-shot until 349.96 s (the question and the first 2.6 s of the
answer), then Dr Azren's single. At 407.92 s the station runs its own wipe (a full-screen "AWANI PAGI" sting,
source frames 10198-10221) into a split screen that stays up to the end of the answer: Dr Azren in a window
at source x 109-602, y 207-856, archive footage on the right. Here the wipe frames sit under a full-screen
kinetic card of the words he is saying ("Tapi pada masa yang sama,"), and from the split screen on only his
window is shown, in a framed window of its own with the graphics panel below; the archive footage, the strap
(source y 878-950) and the logo (x 1530-1762, y 90-202) stay out of frame throughout.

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
    # question card window: the host out of the wide two-shot (shows source x 1082-1682, y 279-667) ...
    "aw_qh":     {"win": QWIN, "face": (528, 270), "s": 1.6, "fixed": (1412, 448)},
    # ... and Dr Azren out of the same two-shot as the answer starts (source x 192-792, y 230-617)
    "aw_qd":     {"win": QWIN, "face": (440, 280), "s": 1.6, "fixed": (467, 405)},
    # the station's split screen cropped onto Dr Azren's window (source x 116-596, y 214-697 / x 131-581, y 218-671)
    "aw_st":     {"win": SWIN, "face": (400, 330), "s": 1.667, "fixed": (356, 412)},
    "aw_st2":    {"win": SWIN, "face": (400, 345), "s": 1.78, "fixed": (356, 412)},
})
kit.CHROME.update({"aw_med": (1, 1, 0, 0, 1), "aw_med2": (1, 1, 0, 0, 1), "aw_split": (0, 0, 0, 1, 1), "aw_split2": (0, 0, 0, 1, 1),
                   "aw_qh": (0, 0, 1, 0, 1), "aw_qd": (0, 0, 1, 0, 1), "aw_st": (0, 0, 1, 0, 1), "aw_st2": (0, 0, 1, 0, 1)})

c = Comp(HERE, "awani-s03")
c.face_track("face_dr.json")
c.network(seed=37)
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
t_ans = rng_out("D1:2")                      # "Kalau kita tengok ..."  the answer starts, still in the card window
t_dr = src_frame(8749)                       # 349.96 s: -> Dr Azren's single ("faktor-faktor yang | mempengaruhi") -> full
t_d2 = rng_out("D2:0")                       # "Contoh apabila seseorang itu telah didiagnose ..."   (same side)
t_d3 = rng_out("D3:0")                       # "Kadang-kadang ada je pesakit ..."                    -> split
t_d4 = rng_out("D4:6")                       # "Ubat ni kita tak boleh stop macam tu je"             -> full
t_k = rng_out("D5:5")                        # "Yang kedua, ... keluarga"                            -> split
t_ins = rng_out("D6:12")                     # "tapi pada masa yang sama,"   -> kinetic card (covers the station wipe)
t_st = rng_out("D6:17")                      # "kalau dia balik rumah ..."   -> the station's split screen: framed window
t_s3 = rng_out("D7:12")                      # "Ataupun kita tengok dari segi stressor ..."
t_d8 = rng_out("D8:0")                       # "Contoh kalau dia ada masalah kewangan"
t_g = rng_out("D9:2")                        # "Yang terakhir adalah gaya hidup"
t_d10 = rng_out("D10:0")                     # "Kadang-kadang bila rasa dah pulih ..."
# end card over the held last frame; never later than the last speech frame + 1 (the hold frames are not retouched)
t_fin = min(qf(c.speech_end + 0.12), qf(c.edl["ranges"][-1]["out"] + c.edl["ranges"][-1]["end"] - c.edl["ranges"][-1]["start"]))
END = c.dur
# the wipe (source frames 10198-10221) must sit wholly under the kinetic card
assert t_ins <= src_frame(10198) and src_frame(10222) <= t_st, (t_ins, src_frame(10198), src_frame(10222), t_st)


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
alternate(keys, t_dr, t_d3, "aw_med", "aw_med2")
keys.append((t_d3, "aw_split", "cut"))
alternate(keys, t_d3, t_d4, "aw_split", "aw_split2")
keys.append((t_d4, "aw_med2", "cut"))
alternate(keys, t_d4, t_k, "aw_med2", "aw_med")
keys.append((t_k, "aw_split", "cut"))
alternate(keys, t_k, t_ins, "aw_split", "aw_split2")
keys += [(t_ins, "off", "cut"), (t_st, "aw_st", "cut")]
alternate(keys, t_st, t_fin, "aw_st", "aw_st2")
keys.append((t_fin, "off", "cut"))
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
    "H1:1": C, "H1:8": Y, "H1:11": Y, "H1:13": C, "H1:14": C,
    "D1:7": C, "D1:10": Y, "D1:19": Y, "D1:22": Y,
    "D2:6": C, "D2:13": C, "D2:14": C, "D2:15": C, "D2:17": C, "D2:20": Y, "D2:27": Y,
    "D3:7": C, "D3:15": Y, "D3:21": C, "D3:24": C, "D3:27": Y, "D3:29": Y, "D3:31": C, "D3:33": C, "D3:38": Y, "D3:39": Y,
    "D4:11": Y, "D4:17": Y, "D4:32": C, "D4:38": Y, "D4:41": C, "D4:43": C, "D4:44": C,
    "D5:3": C, "D5:6": Y, "D5:17": Y, "D5:20": C, "D5:21": C,
    "D6:3": C, "D6:4": C, "D6:9": C, "D6:20": C, "D6:27": Y, "D6:36": C, "D6:39": Y, "D6:41": Y,
    "D7:2": C, "D7:6": Y, "D7:8": Y, "D7:20": Y, "D7:23": C, "D7:33": C, "D7:35": Y, "D7:36": Y, "D7:40": Y,
    "D8:4": Y, "D8:5": Y, "D8:15": C, "D8:17": C, "D8:21": Y, "D8:24": Y, "D8:30": Y,
    "D9:3": C, "D9:5": Y, "D9:6": Y, "D9:17": C, "D9:27": C, "D9:30": C, "D9:35": C, "D9:37": Y,
    "D10:7": C, "D10:13": Y, "D10:16": C, "D10:17": C, "D10:27": C, "D10:30": C, "D10:36": Y, "D10:37": Y,
}
# a new caption page on every jump cut, plus the phrase starts inside the longer ranges
breaks = {next(w["id"] for w in c.words if w["range"] == n) for n in range(len(c.edl["ranges"]))}
breaks |= {"D1:13", "D2:5", "D2:8", "D2:21", "D2:24", "D2:26", "D3:5", "D3:12", "D3:19", "D3:23", "D3:26", "D3:36",
           "D4:37", "D4:40", "D4:43", "D4:45", "D6:8", "D6:21", "D6:23", "D7:4", "D7:30", "D7:32", "D7:39", "D7:41",
           "D8:3", "D8:15", "D8:20", "D8:22", "D9:4", "D9:24", "D9:26", "D9:28", "D9:33", "D9:36", "D10:1", "D10:11", "D10:28", "D10:35", "D10:37"}
# ... minus the cuts that would strand one word on a page of its own
breaks -= {"D2:2", "D2:13", "D3:31", "D5:17", "D6:32", "D7:20", "D8:29", "D10:2", "D10:6"}
# "yang" straddles the camera change at t_dr: it opens the first page of the full-bleed layout instead
t_q = min(t_dr, qf(c.t("D1:11") - 0.02))
breaks.add("D1:11")
pages = c.captions(
    spans=[(0, t_q, "q"), (t_q, t_d3, "top"), (t_d3, t_d4, "seam"), (t_d4, t_k, "top"), (t_k, t_ins, "seam"),
           (t_ins, t_st, None), (t_st, t_fin, "seam"), (t_fin, END, None)],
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
    <div class="qt1">Apakah faktor yang</div>
    <div class="qt1">menyebabkan semangatnya</div>
    <div class="qt2"><span class="qhl" id="qc-hl">telah pun naik<i id="qc-ul"></i></span><span class="qm">?</span></div>
  </div>
  <div id="qc-host" class="abs tag" style="left:84px;top:1160px;opacity:0">Ikhwan Zafran <b>· Penyampai</b></div>
  <div id="qc-dr" class="abs tag" style="left:84px;top:1160px;opacity:0">Dr Azren <b>· Doktor Psikiatri</b></div>
</div>
""", f"""
.credit{{font-weight:700;font-size:25px;letter-spacing:.06em;color:{MUTED};text-transform:uppercase;white-space:nowrap;}}
.qt1{{font-weight:800;font-size:74px;line-height:1.07;letter-spacing:-.03em;white-space:nowrap;}}
.qt2{{font-weight:800;font-size:74px;line-height:1.1;letter-spacing:-.03em;margin-top:2px;white-space:nowrap;}}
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
    f"tl.to('#qc-top, #qc-title', {{y:-70, opacity:0, duration:0.36, ease:'power3.in', stagger:0.04}}, {qf(t_dr - 0.62)});",
)
c.sfx(t_lift, "whoosh", 0.7)
c.sfx(T("H1:11", LEAD), "tick")
c.sfx(t_ans, "pop", 0.7)
c.sfx(t_dr - 0.4, "whoosh")

# ====================================================================================================
# 2. NAME LOWER-THIRD + 01 KEPATUHAN DENGAN UBAT -> DIAGNOSIS -> DOKTOR MENILAI   (stack right of the speaker)
# ====================================================================================================
STACK = "left:694px;top:500px;width:352px"
dx = [("D2:13", "Bipolar"), ("D2:14", "Skizofrenia"), ("D2:15", "Kemurungan"), ("D2:17", "Anxiety")]
c.add(f"""
<div id="src" class="abs credit" style="left:60px;top:1712px;font-size:23px;visibility:hidden">Sumber · AWANI Pagi, Astro AWANI</div>
<div id="lt" class="abs" style="left:56px;top:1164px;visibility:hidden">
  <div class="lt-clip"><div id="lt-in" class="lt-in"><i></i><div><div class="lt1">DR AZREN</div><div class="lt2">Doktor Psikiatri</div><div class="lt3">Mental Health Advocate</div></div></div></div>
</div>
<div id="in" class="abs" style="{STACK};visibility:hidden">
  <span class="chip solid" id="in-chip">Pemulihan</span>
  <div class="glass krow" id="in-0"><div class="k0">Yang mempengaruhi pemulihan</div><div class="k1">Kepatuhan<br><b>dengan ubat</b></div></div>
</div>
<div id="dx" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="dx-chip">01 · Ubat</span>
  <div class="glass mrow" id="dx-0"><div class="m0">Telah didiagnose</div>
    {''.join(f'<div class="m1 dxl" id="dx-l{i}">{txt}</div>' for i, (_, txt) in enumerate(dx))}</div>
  <div class="glass mrow" id="dx-1"><div class="m0">Doktor akan menilai</div><div class="m1">Perlu <b>ubat</b></div><div class="m2" id="dx-1b" style="opacity:0">ataupun tidak</div></div>
</div>
<div id="ub" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="ub-chip">01 · Ubat</span>
  <div class="glass krow" id="ub-0"><div class="k0">Ubat ni kita</div><div class="k1 sm">Tak boleh stop<br><b>macam tu je</b></div></div>
  <div class="glass mrow" id="ub-1"><div class="m1">Dia ada <b>cara</b></div><div class="m2" id="ub-1b" style="opacity:0">tak boleh dah okey terus stop</div></div>
  <div class="glass mrow" id="ub-2"><div class="m0">Ubat ni dia</div><div class="m1"><b>Melindungi</b> kita</div><div class="m2">daripada gejala tu<br>berlaku semula</div></div>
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
.m2{{font-weight:700;font-size:21px;color:{MUTED};margin-top:3px;white-space:nowrap;}}
.mnote{{margin-top:13px;display:inline-block;padding:10px 16px;border-radius:16px;background:{YELLOW};color:{INK};font-weight:800;font-size:27px;opacity:0;box-shadow:0 10px 26px rgba(2,6,16,.4);white-space:nowrap;}}
.mnote b{{font-family:{SERIF};font-style:italic;font-weight:400;font-size:34px;}}
.krow{{margin-top:12px;padding:13px 15px 15px;border-radius:20px;opacity:0;}}
.k0{{font-weight:700;font-size:20px;letter-spacing:.02em;color:{MUTED};white-space:nowrap;}}
.k1{{font-weight:800;font-size:37px;line-height:1.1;letter-spacing:-.015em;margin-top:4px;white-space:nowrap;}} .k1.sm{{font-size:31px;}}
.k1 b{{color:{YELLOW};font-weight:800;}}
#in-chip, #dx-chip, #ub-chip{{opacity:0;}}
.dxl{{opacity:0;line-height:1.32;}}
.m2{{line-height:1.22;}}
""")
c.show("#src", t_dr, t_fin, fade_in=0.3, fade_out=0)
c.show("#lt", t_dr + 0.6, t_dr + 5.0, fade_out=0)
c.js(f"tl.fromTo('#lt-in', {{xPercent:-104}}, {{xPercent:0, duration:0.55, ease:'power3.out'}}, {qf(t_dr + 0.6)});",
     f"tl.to('#lt-in', {{xPercent:-104, duration:0.4, ease:'power3.in'}}, {qf(t_dr + 4.55)});")
c.show("#in", t_dr + 0.15, t_d2, fade_out=0)
c.js(pop("#in-chip", t_dr + 0.15), slide("#in-0", T("D1:19", LEAD)))
c.sfx(t_dr + 0.15, "pop")
c.sfx(T("D1:19", LEAD), "hit", 0.8)
c.show("#dx", t_d2, t_d3, fade_in=0, fade_out=0.15)
c.js(pop("#dx-chip", t_d2 + 0.03), slide("#dx-0", T("D2:6", LEAD)), slide("#dx-1", T("D2:18", LEAD)),
     rise("#dx-1b", T("D2:28", LEAD), 8, 0.3))
c.sfx(T("D2:6", LEAD), "pop", 0.8)
for i, (wid, _) in enumerate(dx):
    c.js(f"tl.fromTo('#dx-l{i}', {{opacity:0, x:18}}, {{opacity:1, x:0, duration:0.3, ease:'power3.out'}}, {T(wid, LEAD)});")
    c.sfx(T(wid, LEAD), "tick", 0.7)
c.sfx(T("D2:18", LEAD), "pop", 0.8)
c.sfx(T("D2:28", LEAD), "tick", 0.6)

# ====================================================================================================
# 3. THE PATIENT WHO STOPS ON HIS OWN: AMBIL UBAT SIKIT -> TAK ADA SIMPTOM -> "AKU OFF LAH UBAT" -> BERLAKU SEMULA
# ====================================================================================================
c.add(f"""
<div id="st" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip y" id="st-chip">01 · Kepatuhan dengan ubat</span>
  <div class="abs glass tcard" id="st-c0" style="left:0;top:70px;width:472px;height:132px;padding:16px 24px"><div class="t0">Ada je pesakit</div><div class="t1" style="margin-top:8px">Dah ambil <b>ubat sikit</b></div></div>
  <div class="abs glass tcard" id="st-c1" style="left:488px;top:70px;width:472px;height:132px;padding:16px 24px"><div class="t0" style="color:{CYAN}">Lepas tu</div><div class="t1" style="margin-top:8px">Dah tak ada simptom</div></div>
  <div class="abs glass fbox" id="st-q" style="left:0;top:218px;width:960px;height:104px;font-size:28px">
    <span style="color:{MUTED};font-weight:700;font-size:24px">Dia kata</span><span>“Aku dah okey ni, dah sihat ni, aku <b>off lah ubat</b>.”</span></div>
  <div class="abs glass tcard" id="st-r" style="left:0;top:338px;width:960px;height:124px;padding:15px 24px;border-color:rgba(255,107,107,.55)"><div class="t0">Seminggu dua minggu lepas tu</div><div class="t1" style="margin-top:8px">Simptom dia <b style="color:{RED}">berlaku semula</b></div></div>
</div>
""", f"""
.psub{{font-weight:700;font-size:32px;color:{MUTED};opacity:0;white-space:nowrap;}} .psub b{{color:{WHITE};font-weight:800;}}
.fbox{{height:116px;padding:0 22px;border-radius:22px;display:flex;align-items:center;gap:16px;font-weight:800;font-size:30px;line-height:1.16;opacity:0;white-space:nowrap;}}
.fbox b{{color:{YELLOW};font-weight:800;}}
.pill{{display:inline-block;padding:6px 18px 7px;border-radius:14px;background:{YELLOW};color:{INK};font-weight:800;font-size:32px;opacity:0;white-space:nowrap;}}
.tcard{{height:204px;border-radius:26px;padding:20px 24px;opacity:0;}}
.t0{{font-weight:700;font-size:24px;letter-spacing:.08em;text-transform:uppercase;color:{MUTED};white-space:nowrap;}}
.t1{{font-weight:800;font-size:35px;line-height:1.18;letter-spacing:-.015em;margin-top:12px;white-space:nowrap;}} .t1 b{{color:{YELLOW};font-weight:800;}}
.rrow{{display:flex;align-items:center;gap:14px;padding:0 20px;border-radius:20px;font-weight:800;font-size:27px;letter-spacing:-.01em;opacity:0;white-space:nowrap;}}
.rrow i{{flex:none;width:15px;height:15px;border-radius:50%;background:{CYAN};}}
#st-chip, #kl-chip, #fm-chip, #sx-chip, #kw-chip, #gh-chip, #tz-chip{{opacity:0;}}
""")
c.show("#st", t_d3, t_d4, fade_out=0.15)
c.js(pop("#st-chip", t_d3 + 0.03), rise("#st-c0", T("D3:5", LEAD)), rise("#st-c1", T("D3:12", LEAD)),
     rise("#st-q", T("D3:19", LEAD)), rise("#st-r", T("D3:31", LEAD)))
c.sfx(t_d3, "whoosh", 0.7)
c.sfx(T("D3:5", LEAD), "pop", 0.8)
c.sfx(T("D3:12", LEAD), "pop", 0.8)
c.sfx(T("D3:19", LEAD), "tick")
c.sfx(T("D3:31", LEAD), "hit", 0.8)

# ====================================================================================================
# 4. UBAT TAK BOLEH STOP MACAM TU JE -> DIA ADA CARA -> MELINDUNGI KITA   (full-bleed, stack)
# ====================================================================================================
c.show("#ub", t_d4, t_k, fade_out=0.15)
c.js(pop("#ub-chip", t_d4 + 0.03), slide("#ub-0", T("D4:9", LEAD)), slide("#ub-1", T("D4:15", LEAD)),
     rise("#ub-1b", T("D4:24", LEAD), 8, 0.3), slide("#ub-2", T("D4:38", LEAD)))
c.sfx(t_d4, "whoosh", 0.6)
c.sfx(T("D4:9", LEAD), "hit", 0.8)
c.sfx(T("D4:15", LEAD), "pop", 0.8)
c.sfx(T("D4:24", LEAD), "tick", 0.6)
c.sfx(T("D4:38", LEAD), "pop", 0.8)

# ====================================================================================================
# 5. 02 KELUARGA / SUPPORT SYSTEM: MAKAN UBAT, TAHU URUS EMOSI ...   (split screen)
# ====================================================================================================
c.add(f"""
<div id="kl" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip y" id="kl-chip">02 · Yang kedua</span>
  <div class="abs glass fbox" id="kl-a" style="left:0;top:70px;width:960px;height:112px;font-size:50px;letter-spacing:-.02em">
    <span>Keluarga</span><span class="pill" id="kl-a1" style="margin-left:auto">support system</span></div>
  <div class="abs glass tcard" id="kl-c0" style="left:0;top:204px;width:472px;height:156px"><div class="t0">Dia</div><div class="t1">Makan <b>ubat</b></div></div>
  <div class="abs glass tcard" id="kl-c1" style="left:488px;top:204px;width:472px;height:156px"><div class="t0">Dia tahu cara</div><div class="t1">Menguruskan <b>emosi</b><br>dengan baik</div></div>
</div>
""")
c.show("#kl", t_k, t_ins, fade_out=0)
c.js(pop("#kl-chip", t_k + 0.03), rise("#kl-a", T("D5:17", LEAD)), punch("#kl-a1", T("D5:20", LEAD)),
     rise("#kl-c0", T("D6:3", LEAD)), rise("#kl-c1", T("D6:6", LEAD)))
c.sfx(t_k, "whoosh", 0.7)
c.sfx(T("D5:17", LEAD), "hit", 0.8)
c.sfx(T("D5:20", LEAD), "tick")
c.sfx(T("D6:3", LEAD), "pop", 0.8)
c.sfx(T("D6:6", LEAD), "pop", 0.8)

# ====================================================================================================
# 6. "TAPI PADA MASA YANG SAMA,"   (full-screen kinetic card: the station's wipe plays underneath, unseen)
# ====================================================================================================
iw = ["D6:13", "D6:14", "D6:15", "D6:16"]
c.add(f"""
<div id="ins" class="abs" style="inset:0;visibility:hidden">
  <div id="ins-in" class="abs" style="left:60px;top:600px;width:960px">
    <div class="iw0" id="ins-0">Tapi</div>
    <div class="iw1"><span id="ins-1">pada</span> <span id="ins-2">masa</span></div>
    <div class="iw1"><span id="ins-3">yang</span> <span id="ins-4">sama,</span></div>
    <i id="ins-bar"></i>
  </div>
</div>
""", f"""
.iw0{{font-family:{SERIF};font-style:italic;font-size:210px;line-height:1;color:{YELLOW};opacity:0;white-space:nowrap;}}
.iw1{{font-weight:800;font-size:128px;line-height:1.08;letter-spacing:-.03em;white-space:nowrap;}}
.iw1 span{{display:inline-block;opacity:0;}}
#ins-bar{{display:block;width:420px;height:10px;border-radius:5px;background:{CYAN};margin-top:34px;transform-origin:left center;}}
""")
c.show("#ins", t_ins, t_st, fade_in=0, fade_out=0)
c.js(f"tl.fromTo('#ins-0', {{opacity:0, y:46}}, {{opacity:1, y:0, duration:0.3, ease:'power3.out'}}, {qf(t_ins + 0.02)});",
     *[f"tl.fromTo('#ins-{i + 1}', {{opacity:0, y:34}}, {{opacity:1, y:0, duration:0.24, ease:'power3.out'}}, {T(w, 0.06)});" for i, w in enumerate(iw)],
     f"tl.fromTo('#ins-bar', {{scaleX:0}}, {{scaleX:1, duration:{qf(t_st - t_ins - 0.1)}, ease:'power2.out'}}, {qf(t_ins + 0.05)});",
     f"tl.fromTo('#ins-in', {{scale:1}}, {{scale:1.04, duration:{qf(t_st - t_ins)}, ease:'sine.out', transformOrigin:'0% 50%'}}, {t_ins});")
c.sfx(t_ins, "whoosh", 0.8)
c.sfx(T("D6:16", 0.06), "hit", 0.7)

# ====================================================================================================
# 7. ... BALIK RUMAH, FAMILY MARAH-MARAH -> "TAK PAYAHLAH MAKAN UBAT" -> PEMULIHAN SANGKUT   (framed window)
# ====================================================================================================
c.add(f"""
<div id="fm" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip y" id="fm-chip">02 · Keluarga</span>
  <div class="abs glass fbox" id="fm-a" style="left:0;top:70px;width:960px;height:104px;font-size:44px;letter-spacing:-.02em">
    <span>Balik rumah</span><span class="pill" id="fm-a1" style="margin-left:auto;font-size:30px">family keep on marah-marah</span></div>
  <div class="abs glass fbox" id="fm-q" style="left:0;top:190px;width:960px;height:104px;font-size:29px">
    <span>“Kau ni tak ada apa-apa, <b>tak payahlah makan ubat</b>.”</span></div>
  <div class="abs glass tcard" id="fm-r" style="left:0;top:310px;width:960px;height:124px;padding:15px 24px;border-color:rgba(255,107,107,.55)"><div class="t0">Pemulihan tu dia akan</div><div class="t1" style="margin-top:8px"><b style="color:{RED}">Sangkut sikit</b>, terjejas sikit kat situ</div></div>
</div>
""")
c.show("#fm", t_st, t_s3, fade_in=0, fade_out=0.15)
c.js(pop("#fm-chip", t_st + 0.03), rise("#fm-a", T("D6:19", LEAD)), punch("#fm-a1", T("D6:23", LEAD)),
     rise("#fm-q", T("D6:32", LEAD)), rise("#fm-r", T("D7:2", LEAD)))
c.sfx(t_st, "whoosh", 0.7)
c.sfx(T("D6:19", LEAD), "pop", 0.8)
c.sfx(T("D6:23", LEAD), "tick")
c.sfx(T("D6:32", LEAD), "pop", 0.8)
c.sfx(T("D7:2", LEAD), "hit", 0.8)

# ====================================================================================================
# 8. 03 STRESSOR DEKAT LUAR -> MASIH BERLAKU? BERPANJANGAN? -> MASALAH KEWANGAN
# ====================================================================================================
c.add(f"""
<div id="sx" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip y" id="sx-chip">03 · Dari segi stressor</span>
  <div class="abs glass fbox" id="sx-a" style="left:0;top:70px;width:960px;height:104px;font-size:50px;letter-spacing:-.02em">
    <span>Stressor</span><span class="pill" id="sx-a1" style="margin-left:auto">dekat luar</span></div>
  <div class="abs psub" id="sx-b" style="left:4px;top:190px;font-size:30px">Benda-benda yang menyebabkan dia <b>stress</b></div>
  <div class="abs glass tcard" id="sx-c0" style="left:0;top:246px;width:472px;height:160px"><div class="t0">Kita tengok</div><div class="t1">Masih <b>berlaku</b><br>lagi tak?</div></div>
  <div class="abs glass tcard" id="sx-c1" style="left:488px;top:246px;width:472px;height:160px"><div class="t0">Adakah</div><div class="t1"><b>Berpanjangan</b><br>berbanding biasa?</div></div>
</div>
<div id="kw" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip y" id="kw-chip">03 · Contoh</span>
  <div class="abs glass fbox" id="kw-a" style="left:0;top:70px;width:960px;height:104px;font-size:40px;letter-spacing:-.02em">
    <span>Masalah kewangan</span><span class="pill" id="kw-a1" style="margin-left:auto;font-size:27px">berpanjangan dan berlarutan</span></div>
  <div class="abs psub" id="kw-b" style="left:4px;top:192px">Sedikit sebanyak boleh <b style="color:{YELLOW}">menjejaskan</b></div>
  <div class="abs glass rrow" id="kw-r0" style="left:0;top:256px;width:472px;height:92px;font-size:34px"><i></i>Dia punya fungsi</div>
  <div class="abs glass rrow" id="kw-r1" style="left:488px;top:256px;width:472px;height:92px;font-size:34px"><i></i>Tahap pemulihan dia</div>
</div>
""")
c.show("#sx", t_s3, t_d8, fade_out=0)
c.js(pop("#sx-chip", t_s3 + 0.03), rise("#sx-a", T("D7:20", LEAD)), punch("#sx-a1", T("D7:22", LEAD)),
     rise("#sx-b", T("D7:29", LEAD), 10, 0.3), rise("#sx-c0", T("D7:35", LEAD)), rise("#sx-c1", T("D7:39", LEAD)))
c.sfx(T("D7:20", LEAD), "hit", 0.8)
c.sfx(T("D7:22", LEAD), "tick")
c.sfx(T("D7:29", LEAD), "tick", 0.7)
c.sfx(T("D7:35", LEAD), "pop", 0.8)
c.sfx(T("D7:39", LEAD), "pop", 0.8)
c.show("#kw", t_d8, t_g, fade_in=0, fade_out=0.15)
c.js(pop("#kw-chip", t_d8 + 0.03), rise("#kw-a", T("D8:4", LEAD)), punch("#kw-a1", T("D8:15", LEAD)),
     rise("#kw-b", T("D8:18", LEAD), 10, 0.3), slide("#kw-r0", T("D8:24", LEAD), -36), slide("#kw-r1", T("D8:29", LEAD), -36))
c.sfx(T("D8:4", LEAD), "hit", 0.8)
c.sfx(T("D8:15", LEAD), "tick")
c.sfx(T("D8:18", LEAD), "tick", 0.7)
c.sfx(T("D8:24", LEAD), "pop", 0.8)
c.sfx(T("D8:29", LEAD), "pop", 0.8)

# ====================================================================================================
# 9. 04 GAYA HIDUP: BIPOLAR (MANIA / DEPRESSION) -> TIDUR -> TAK JAGA TIDUR BALIK
# ====================================================================================================
tz = [("D10:15", "Start tidur lewat", 0, 0, 472), ("D10:22", "Tak jaga tidur waktu malam", 488, 0, 472), ("D10:28", "Tidur waktu siang lama", 0, 86, 472)]
c.add(f"""
<div id="gh" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip y" id="gh-chip">04 · Yang terakhir</span>
  <div class="abs glass fbox" id="gh-a" style="left:0;top:70px;width:960px;height:104px;font-size:50px;letter-spacing:-.02em">
    <span>Gaya hidup</span><span class="pill" id="gh-a1" style="margin-left:auto">tidur</span></div>
  <div class="abs psub" id="gh-b" style="left:4px;top:190px;font-size:30px">Contoh macam <b>bipolar</b>, boleh mengalami fasa</div>
  <div class="abs glass tcard" id="gh-c0" style="left:0;top:244px;width:472px;height:104px;padding:0 24px;display:flex;align-items:center"><div class="t1" style="margin:0;font-size:42px"><b>Mania</b></div></div>
  <div class="abs glass tcard" id="gh-c1" style="left:488px;top:244px;width:472px;height:104px;padding:0 24px;display:flex;align-items:center"><div class="t1" style="margin:0;font-size:42px"><b style="color:{CYAN}">Depression</b></div></div>
  <div class="abs psub" id="gh-m" style="left:4px;top:372px;font-size:34px">Antara aspek yang <b style="color:{YELLOW}">perlu dijaga</b></div>
</div>
<div id="tz" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip y" id="tz-chip">04 · Tidur</span>
  <div class="abs glass fbox" id="tz-a" style="left:0;top:70px;width:960px;height:104px;font-size:38px;letter-spacing:-.02em">
    <span>Bila rasa <b>dah pulih</b></span><span class="pill" id="tz-a1" style="margin-left:auto;font-size:28px">start tak jaga tidur balik</span></div>
  {''.join(f'<div class="abs glass rrow" id="tz-r{i}" style="left:{x}px;top:{192 + y}px;width:{w}px;height:72px;font-size:26px"><i></i>{txt}</div>' for i, (_, txt, x, y, w) in enumerate(tz))}
  <div class="abs psub" id="tz-m" style="left:4px;top:378px;font-size:34px">Ini pun boleh <b style="color:{YELLOW}">menjejaskan pemulihan</b></div>
</div>
""")
c.show("#gh", t_g, t_d10, fade_out=0)
c.js(pop("#gh-chip", t_g + 0.03), rise("#gh-a", T("D9:5", LEAD)), rise("#gh-b", T("D9:15", LEAD), 10, 0.3),
     rise("#gh-c0", T("D9:27", LEAD)), rise("#gh-c1", T("D9:30", LEAD)), rise("#gh-m", T("D9:31", LEAD), 10, 0.3),
     punch("#gh-a1", T("D9:37", LEAD)))
c.sfx(T("D9:5", LEAD), "hit", 0.8)
c.sfx(T("D9:15", LEAD), "tick", 0.7)
c.sfx(T("D9:27", LEAD), "pop", 0.8)
c.sfx(T("D9:30", LEAD), "pop", 0.8)
c.sfx(T("D9:37", LEAD), "hit", 0.7)
c.show("#tz", t_d10, t_fin + 0.05, fade_in=0, fade_out=0)
c.js(pop("#tz-chip", t_d10 + 0.03), rise("#tz-a", T("D10:1", LEAD)), punch("#tz-a1", T("D10:10", LEAD)),
     rise("#tz-m", T("D10:33", LEAD), 10, 0.3))
c.sfx(T("D10:1", LEAD), "pop", 0.8)
c.sfx(T("D10:10", LEAD), "tick")
for i, (wid, *_rest) in enumerate(tz):
    c.js(slide(f"#tz-r{i}", T(wid, LEAD), -36))
    c.sfx(T(wid, LEAD), "pop", 0.8)
c.sfx(T("D10:33", LEAD), "hit", 0.7)

# ====================================================================================================
# 10. END CARD   (full screen over the held last frame; his own words)
# ====================================================================================================
fl = ["Kepatuhan dengan ubat", "Keluarga, support system", "Stressor dekat luar", "Gaya hidup · tidur"]
c.add(f"""
<div id="fin" class="abs" style="inset:0;visibility:hidden">
  <div class="abs" style="left:60px;top:300px"><span class="chip" id="fin-chip">Pemulihan</span></div>
  <div class="abs fbig" id="fin-0" style="left:60px;top:388px;font-size:88px">Faktor-faktor yang</div>
  <div class="abs fbig" id="fin-1" style="left:60px;top:484px;font-size:88px">mempengaruhi</div>
  <div class="abs fser" id="fin-2" style="left:56px;top:586px">pemulihan.</div>
  <i class="abs" id="fin-bar" style="left:60px;top:770px;width:560px;height:9px;border-radius:5px;background:{YELLOW};transform-origin:left center"></i>
  {''.join(f'<div class="abs flist" id="fin-l{i}" style="left:60px;top:{826 + i * 86}px"><b>0{i + 1}</b>{txt}</div>' for i, txt in enumerate(fl))}
  <div class="abs" id="fin-by" style="left:60px;top:1236px;width:960px;display:flex;align-items:center;gap:20px">
    <img src="avatar_end.jpg" class="ava" style="width:84px;height:84px" alt="" />
    <div><div class="by2" style="font-size:40px">Dr Azren <span style="font-size:30px">· Doktor Psikiatri</span></div><div class="credit" style="font-size:22px;margin-top:4px">Sumber: AWANI Pagi · Astro AWANI</div></div>
  </div>
</div>
""", f"""
.fbig{{font-weight:800;font-size:112px;line-height:1.04;letter-spacing:-.03em;white-space:nowrap;opacity:0;}}
.fser{{font-family:{SERIF};font-style:italic;font-size:150px;line-height:1;color:{YELLOW};opacity:0;white-space:nowrap;}}
.fsub{{font-weight:700;font-size:40px;line-height:1.3;color:{MUTED};opacity:0;white-space:nowrap;}} .fsub b{{color:{WHITE};font-weight:800;}}
#fin-by, #fin-chip{{opacity:0;}}
.flist{{font-weight:800;font-size:46px;letter-spacing:-.015em;white-space:nowrap;opacity:0;}}
.flist b{{display:inline-block;width:96px;font-family:{SERIF};font-style:italic;font-weight:400;font-size:54px;color:{CYAN};}}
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
