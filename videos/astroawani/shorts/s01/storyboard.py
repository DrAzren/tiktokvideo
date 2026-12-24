"""ASTROAWANI_SHORT_01 storyboard — builds comp/index.html.

"Apakah yang dimaksudkan dengan penyakit mental?": banyak jenis, bukan satu penyakit -> persepsi (gila, ganas,
tidak waras) -> banyak dimensi, dibahagi kepada kelompok -> 01 psikosis -> 02 gangguan mood -> 03 anxiety ->
dimensi lain -> ada yang perlu pemantauan jangka panjang, ada yang tak perlukan ubat pun.
Every graphic is anchored to the word it illustrates (ids are 'ISLAND:index' from aligned.json).

Source (AWANI Pagi, 1920x1080 @ 25): two-shot until 97.20 s (Dr Azren left, the host right), Dr Azren single
until 184.36 s, then the two-shot again. He looks screen-right, so he sits left of centre and the graphics take
the right. The station strap (source y 878-950, name super or topic) is up throughout and its logo sits at
x 1530-1762, y 90-202: every layout below is cropped to keep the logo out, and the strap falls under the
opaque foot of the frame (full-bleed) or below the window (split, framed windows).

    python storyboard.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tvalhijrah" / "pipeline"))
import kit  # noqa: E402
from kit import CYAN, FPS, INK, MUTED, RED, SERIF, WHITE, YELLOW, Comp, qf  # noqa: E402

# ---- layouts for this source -------------------------------------------------------------------------------
kit.LAYOUTS.update({
    # full-bleed, speaker left of centre; the source's top edge hides in the top scrim, the strap in the foot
    "aw_med":    {"win": (0, 0, 1080, 1920, 0), "face": (395, 880), "s": 1.60},
    "aw_med2":   {"win": (0, 0, 1080, 1920, 0), "face": (400, 912), "s": 1.72},
    # speaker in the top window (source rows ~25-835: above the strap), panel below
    "aw_split":  {"win": (0, 0, 1080, 850, 0), "face": (590, 362), "s": 1.05},
    "aw_split2": {"win": (0, 0, 1080, 850, 0), "face": (585, 372), "s": 1.12},
    # question card: the host, cropped out of the two-shot (source x 1160-1760, y 211-598)
    "aw_qh":     {"win": (60, 610, 960, 620, 40), "face": (528, 270), "s": 1.6, "fixed": (1490, 380)},
    # the closing two-shot cropped onto Dr Azren in a framed window (source x 221-773, y 244-658)
    "aw_w":      {"win": (140, 210, 800, 600, 40), "face": (390, 190), "s": 1.45, "fixed": (490, 375)},
})
kit.CHROME.update({"aw_med": (1, 1, 0, 0, 1), "aw_med2": (1, 1, 0, 0, 1), "aw_split": (0, 0, 0, 1, 1), "aw_split2": (0, 0, 0, 1, 1),
                   "aw_qh": (0, 0, 1, 0, 1), "aw_w": (0, 0, 1, 0, 1)})

c = Comp(HERE, "awani-s01")
c.face_track("face_dr.json")
c.network(seed=61)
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
t_dr = rng_out("D1:6")                       # the answer starts on the first frame of Dr Azren's single (97.20 s)
t_per = rng_out("D2:1")                      # "Kalau first time kita dengar ..."               persepsi
t_tapi = T("D2:41", LEAD)                    # "Tapi sebenarnya ..."                            (no cut here)
t_grp = rng_out("D2:52")                     # "Selalunya dimensi-dimensi dia ..."              -> split
t_psi = rng_out("D4:0")                      # "Gangguan psikosis ni adalah ..."                -> full
t_mood = rng_out("D5:4")                     # "Dimensi yang kedua ..."                         -> split
t_anx = rng_out("D6a:2")                     # "Kecelaruan yang ketiga ..."                     -> full
t_oth = rng_out("D7:0")                      # "Ada lagi banyak lagi dimensi lain ..."          -> split
t_two = src_frame(4609)                      # 184.36 s: Dr Azren single -> two-shot ("Besar sk|op ...")
t_fin = qf(c.speech_end + 0.12)              # end card over the held last frame
END = c.dur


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


keys = [(0, "off", "cut"), (t_win, "aw_qh", "cut"), (t_dr, "aw_med", "cut")]
alternate(keys, t_dr, t_grp, "aw_med", "aw_med2")
keys.append((t_grp, "aw_split", "cut"))
alternate(keys, t_grp, t_psi, "aw_split", "aw_split2")
keys.append((t_psi, "aw_med2", "cut"))
alternate(keys, t_psi, t_mood, "aw_med2", "aw_med")
keys.append((t_mood, "aw_split", "cut"))
alternate(keys, t_mood, t_anx, "aw_split", "aw_split2")
keys.append((t_anx, "aw_med", "cut"))
alternate(keys, t_anx, t_oth, "aw_med", "aw_med2")
keys.append((t_oth, "aw_split", "cut"))
alternate(keys, t_oth, t_two, "aw_split", "aw_split2")
keys += [(t_two, "aw_w", "cut"), (t_fin, "off", "cut")]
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
    "H1:4": C, "H1:6": Y, "H1:7": Y,
    "D1:11": Y, "D1:12": Y, "D1b:5": C,
    "D2:6": C, "D2:19": Y, "D2:21": Y, "D2:25": Y, "D2:26": Y, "D2:30": C, "D2:37": C, "D2:47": Y, "D2:48": Y,
    "D2:60": C, "D2:64": C, "D2:66": Y, "D2:67": Y,
    "D4:8": Y, "D4:12": Y, "D4:20": C, "D4:28": Y, "D4:29": Y, "D4:37": "bar",
    "D5:6": C, "D5:10": Y, "D5:11": Y, "D5:19": Y, "D5:22": C, "D5:28": Y, "D5:29": Y, "D5:30": Y, "D5:37": C, "D5:40": C, "D5:48": C,
    "D6a:4": C, "D6b:0": "bar", "D6b:5": Y, "D6b:6": Y, "D6b:7": Y, "D6b:8": Y, "D6b:9": Y, "D6b:10": Y,
    "D7:4": C, "D7:5": C, "D7:9": Y, "D7:11": Y, "D7:13": Y, "D7:15": C, "D7:16": C, "D7:18": Y, "D7:20": Y, "D7:22": C, "D7:26": C,
    "D8:1": Y, "D8:2": Y, "D8:12": C, "D8:13": C, "D8:14": C, "D8:19": Y, "D8:20": Y, "D8:21": Y,
}
pages = c.captions(
    spans=[(0, t_dr, "q"), (t_dr, t_grp, "top"), (t_grp, t_psi, "seam"), (t_psi, t_mood, "top"), (t_mood, t_anx, "seam"),
           (t_anx, t_oth, "top"), (t_oth, t_fin, "seam"), (t_fin, END, None)],
    marks=marks,
    breaks={"H1:2", "H1:5", "H1:8",
            "D1:6", "D1:9", "D1b:1", "D1b:5",
            "D2:1", "D2:4", "D2:7", "D2:10", "D2:13", "D2:16", "D2:19", "D2:21", "D2:23", "D2:29", "D2:32", "D2:36",
            "D2:41", "D2:46", "D2:52", "D2:54", "D2:57", "D2:59", "D2:62", "D2:66",
            "D4:0", "D4:3", "D4:6", "D4:8", "D4:11", "D4:13", "D4:17", "D4:20", "D4:24", "D4:27", "D4:30", "D4:34", "D4:36",
            "D5:4", "D5:7", "D5:9", "D5:16", "D5:19", "D5:20", "D5:28", "D5:33", "D5:36", "D5:45",
            "D6a:2", "D6a:5", "D6b:0", "D6b:3", "D6b:5", "D6b:8", "D6b:10",
            "D7:0", "D7:4", "D7:8", "D7:10", "D7:12", "D7:14", "D7:17", "D7:19", "D7:21", "D7:25",
            "D8:1", "D8:3", "D8:6", "D8:10", "D8:12", "D8:15", "D8:18", "D8:21"},
)

# ====================================================================================================
# 1. QUESTION CARD  (hook title -> framed window on the host)
# ====================================================================================================
c.add(f"""
<div id="qc" class="abs" style="inset:0;visibility:hidden">
  <div id="qc-top" class="abs" style="left:60px;top:176px;width:960px;display:flex;justify-content:space-between;align-items:center">
    <span class="chip">Soalan 01</span><span class="credit">AWANI Pagi · Astro AWANI</span>
  </div>
  <div id="qc-title" class="abs" style="left:60px;top:254px;width:960px;transform-origin:0% 50%">
    <div class="qt1">Apakah sebenarnya</div>
    <div class="qt1">yang dimaksudkan dengan</div>
    <div class="qt2"><span class="qhl" id="qc-hl">penyakit mental<i id="qc-ul"></i></span><span class="qm">?</span></div>
  </div>
  <div id="qc-host" class="abs tag" style="left:84px;top:1160px;opacity:0">Ikhwan Zafran <b>· Penyampai</b></div>
</div>
""", f"""
.credit{{font-weight:700;font-size:25px;letter-spacing:.06em;color:{MUTED};text-transform:uppercase;white-space:nowrap;}}
.qt1{{font-weight:800;font-size:74px;line-height:1.07;letter-spacing:-.03em;white-space:nowrap;}}
.qt2{{font-weight:800;font-size:74px;line-height:1.1;letter-spacing:-.03em;margin-top:2px;white-space:nowrap;}}
.qhl{{font-family:{SERIF};font-style:italic;font-weight:400;font-size:118px;letter-spacing:-.02em;color:{YELLOW};position:relative;display:inline-block;padding:0 4px;}}
.qhl i{{position:absolute;left:0;right:0;bottom:8px;height:7px;border-radius:4px;background:{YELLOW};transform-origin:left center;}}
.qm{{font-family:{SERIF};font-style:italic;font-weight:400;font-size:118px;color:{YELLOW};}}
.tag{{font-weight:800;font-size:27px;letter-spacing:.02em;padding:9px 18px;border-radius:14px;background:rgba(7,18,38,.82);border:1.5px solid rgba(255,255,255,.16);}}
.tag b{{color:{CYAN};font-weight:700;}}
.ava{{width:96px;height:96px;border-radius:50%;object-fit:cover;border:3px solid {CYAN};box-shadow:0 8px 24px rgba(0,0,0,.4);}}
.by2{{font-weight:800;font-size:44px;letter-spacing:-.01em;margin-top:2px;}} .by2 span{{color:{CYAN};font-weight:700;font-size:34px;}}
""")
c.show("#qc", 0, t_dr, fade_out=0)
t_lift = qf(t_win - 0.3)
c.js(
    # hook: the title holds the middle of the frame, then lifts as the window opens under it
    f"tl.fromTo('#qc-title', {{y:330, scale:1.0}}, {{y:330, scale:1.04, duration:{t_lift}, ease:'sine.out', transformOrigin:'0% 50%'}}, 0);",
    f"tl.to('#qc-title', {{y:0, scale:1, duration:0.6, ease:'power3.inOut'}}, {t_lift});",
    f"tl.fromTo('#qc-ul', {{scaleX:0}}, {{scaleX:1, duration:0.45, ease:'power3.out'}}, {T('H1:6', LEAD)});",
    f"tl.fromTo('#qc-hl', {{scale:1}}, {{scale:1.07, duration:0.16, ease:'power2.out', yoyo:true, repeat:1, transformOrigin:'50% 80%'}}, {T('H1:6', LEAD)});",
    f"tl.to('#qc-host', {{opacity:1, duration:0.25, ease:'power2.out'}}, {qf(t_win + 0.3)});",
    # hand over to the answer: the card clears upward as the picture cuts to Dr Azren
    f"tl.to('#qc-top, #qc-title', {{y:-70, opacity:0, duration:0.36, ease:'power3.in', stagger:0.04}}, {qf(t_dr - 0.62)});",
)
c.sfx(t_lift, "whoosh", 0.7)
c.sfx(T("H1:6", LEAD), "tick")
c.sfx(t_dr - 0.4, "whoosh")

# ====================================================================================================
# 2. NAME LOWER-THIRD + "BANYAK JENIS"   (stack right of the speaker) + the source credit at the foot
# ====================================================================================================
STACK = "left:694px;top:500px;width:352px"
c.add(f"""
<div id="src" class="abs credit" style="left:60px;top:1712px;font-size:23px;visibility:hidden">Sumber · AWANI Pagi, Astro AWANI</div>
<div id="lt" class="abs" style="left:56px;top:1206px;visibility:hidden">
  <div class="lt-clip"><div id="lt-in" class="lt-in"><i></i><div><div class="lt1">DR AZREN</div><div class="lt2">Doktor Psikiatri</div><div class="lt3">Mental Health Advocate</div></div></div></div>
</div>
<div id="bj" class="abs" style="{STACK};visibility:hidden">
  <span class="chip solid" id="bj-chip">Penyakit mental</span>
  <div class="glass krow" id="bj-0"><div class="k0">Dia ada</div><div class="k1"><b>Banyak</b> jenis</div></div>
  <div class="mnote" id="bj-note">bukan <b>satu</b> penyakit</div>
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
.xrow{{display:flex;align-items:center;gap:13px;margin-top:11px;padding:11px 15px;border-radius:20px;font-weight:800;font-size:31px;letter-spacing:-.01em;opacity:0;white-space:nowrap;position:relative;}}
.xrow .x{{flex:none;width:40px;height:40px;border-radius:12px;background:rgba(255,107,107,.18);color:{RED};font-style:normal;font-weight:800;font-size:23px;display:flex;align-items:center;justify-content:center;}}
.xrow s{{position:absolute;left:62px;right:16px;top:50%;height:4px;border-radius:2px;background:{RED};transform:scaleX(0);transform-origin:left center;}}
#bj-chip, #pe-chip, #ps-chip, #ax-chip{{opacity:0;}}
""")
c.show("#src", t_dr, t_fin, fade_in=0.3, fade_out=0)
c.show("#lt", t_dr + 0.6, t_dr + 5.0, fade_out=0)
c.js(f"tl.fromTo('#lt-in', {{xPercent:-104}}, {{xPercent:0, duration:0.55, ease:'power3.out'}}, {qf(t_dr + 0.6)});",
     f"tl.to('#lt-in', {{xPercent:-104, duration:0.4, ease:'power3.in'}}, {qf(t_dr + 4.55)});")
c.show("#bj", t_dr + 0.15, t_per, fade_out=0.15)
c.js(pop("#bj-chip", t_dr + 0.15), slide("#bj-0", T("D1:11", LEAD)),
     f"tl.fromTo('#bj-note', {{opacity:0, y:-14}}, {{opacity:1, y:0, duration:0.38, ease:'back.out(1.8)'}}, {T('D1b:5', LEAD)});")
c.sfx(t_dr + 0.15, "pop")
c.sfx(T("D1:11", LEAD), "pop", 0.8)
c.sfx(T("D1b:5", LEAD), "tick")

# ====================================================================================================
# 3. PERSEPSI: GILA, GANAS, TIDAK WARAS -> "TAPI SEBENARNYA ... BANYAK DIMENSI"   (same side)
# ====================================================================================================
per = [("D2:19", "Gila"), ("D2:21", "Ganas"), ("D2:25", "Tidak waras")]
c.add(f"""
<div id="pe" class="abs" style="{STACK};visibility:hidden">
  <span class="chip solid" id="pe-chip" style="color:{RED};border-color:rgba(255,107,107,.6)">Persepsi</span>
  {''.join(f'<div class="glass xrow" id="pe-r{i}"><i class="x">✕</i><span>{txt}</span><s></s></div>' for i, (_, txt) in enumerate(per))}
  <div class="mnote" id="pe-note">Banyak <b>dimensi</b></div>
</div>
""")
c.show("#pe", t_per, t_grp, fade_out=0.15)
c.js(pop("#pe-chip", T("D2:6", LEAD)))
c.sfx(t_per, "whoosh", 0.6)
c.sfx(T("D2:6", LEAD), "pop")
for i, (wid, _) in enumerate(per):
    c.js(slide(f"#pe-r{i}", T(wid, LEAD)))
    c.sfx(T(wid, LEAD), "pop", 0.8)
c.js(f"tl.to('#pe .xrow s', {{scaleX:1, duration:0.3, ease:'power3.out', stagger:0.09}}, {t_tapi});",
     f"tl.to('#pe .xrow', {{opacity:0.5, duration:0.3, ease:'power2.out', stagger:0.09}}, {qf(t_tapi + 0.12)});",
     f"tl.fromTo('#pe-note', {{opacity:0, y:-14}}, {{opacity:1, y:0, duration:0.38, ease:'back.out(1.8)'}}, {T('D2:47', LEAD)});")
c.sfx(t_tapi, "tick")
c.sfx(T("D2:47", LEAD), "hit", 0.8)

# ====================================================================================================
# 4. BEBERAPA KELOMPOK -> 01 GANGGUAN PSIKOSIS   (split screen: speaker above, panel below)
# ====================================================================================================
c.add(f"""
<div id="gp" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip" id="gp-chip">Dimensi-dimensi dia</span>
  <div class="abs psub" id="gp-sub" style="left:2px;top:72px">Kita bahagikan dalam bentuk <b>beberapa kelompok</b></div>
  {''.join(f'<div class="abs glass gcard" id="gp-c{i}" style="left:{i * 326}px;top:140px;width:308px"><div class="gnum">0{i + 1}</div><div class="glab" id="gp-l{i}">{lab}</div></div>' for i, lab in enumerate(("Gangguan<br>psikosis", "", "")))}
</div>
""", f"""
.psub{{font-weight:700;font-size:32px;color:{MUTED};opacity:0;white-space:nowrap;}} .psub b{{color:{WHITE};font-weight:800;}}
.gcard{{height:290px;border-radius:26px;padding:20px 24px;opacity:0;}}
.gnum{{font-family:{SERIF};font-style:italic;font-size:118px;line-height:.95;color:{CYAN};}}
.glab{{font-weight:800;font-size:40px;line-height:1.1;letter-spacing:-.02em;margin-top:18px;white-space:nowrap;opacity:0;}}
.rrow{{display:flex;align-items:center;gap:15px;height:86px;padding:0 22px;border-radius:22px;font-weight:800;font-size:30px;letter-spacing:-.01em;opacity:0;white-space:nowrap;}}
.rrow i{{flex:none;width:16px;height:16px;border-radius:50%;background:{CYAN};}}
.rrow .tg{{padding:5px 14px;border-radius:12px;background:{YELLOW};color:{INK};font-weight:800;font-size:25px;opacity:0;}}
.rrow .tg.first{{margin-left:auto;}}
.fbox{{height:116px;padding:0 22px;border-radius:22px;display:flex;align-items:center;gap:16px;font-weight:800;font-size:30px;line-height:1.16;opacity:0;white-space:nowrap;}}
.fbox b{{color:{YELLOW};font-weight:800;}}
.pill{{display:inline-block;padding:6px 18px 7px;border-radius:14px;background:{YELLOW};color:{INK};font-weight:800;font-size:32px;opacity:0;white-space:nowrap;}}
.pill.cy{{background:rgba(45,212,240,.16);color:{CYAN};border:2px solid rgba(45,212,240,.55);}}
#gp-chip, #md-chip, #ot-chip, #sk-chip{{opacity:0;}}
""")
c.show("#gp", t_grp, t_psi, fade_out=0.15)
c.js(pop("#gp-chip", t_grp + 0.03), rise("#gp-sub", T("D2:56", LEAD), 10, 0.3),
     f"tl.fromTo('#gp .gcard', {{opacity:0, y:34}}, {{opacity:1, y:0, duration:0.4, ease:'power3.out', stagger:0.1}}, {T('D2:59', LEAD)});",
     f"tl.to('#gp-c0', {{borderColor:'{YELLOW}', duration:0.25, ease:'power2.out'}}, {T('D2:64', LEAD)});",
     f"tl.to('#gp-c0 .gnum', {{color:'{YELLOW}', duration:0.25, ease:'power2.out'}}, {T('D2:64', LEAD)});",
     f"tl.to('#gp-c1, #gp-c2', {{opacity:0.45, duration:0.3, ease:'power2.out'}}, {T('D2:64', LEAD)});",
     rise("#gp-l0", T("D2:66", LEAD), 16, 0.35))
c.sfx(t_grp, "whoosh", 0.7)
c.sfx(T("D2:59", LEAD), "pop", 0.8)
c.sfx(T("D2:64", LEAD), "tick")
c.sfx(T("D2:66", LEAD), "hit", 0.8)

# ====================================================================================================
# 5. 01 PSIKOSIS: TERPUTUS HUBUNGAN DENGAN REALITI -> HALUSINASI, DELUSI -> SKIZOFRENIA   (full-bleed)
# ====================================================================================================
c.add(f"""
<div id="ps" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="ps-chip">01 · Psikosis</span>
  <div class="glass krow" id="ps-0"><div class="k0">Bila mana seseorang itu</div><div class="k1 sm">Terputus hubungan<br>dengan <b>realiti</b></div></div>
  <div class="glass mrow" id="ps-1"><div class="m0">Contohnya</div><div class="m1" id="ps-h">Halusinasi</div><div class="m1" id="ps-d" style="opacity:0">Delusi</div></div>
  <div class="mnote" id="ps-note"><b>Skizofrenia</b></div>
</div>
""")
c.show("#ps", t_psi, t_mood, fade_out=0.15)
c.js(pop("#ps-chip", t_psi + 0.03), slide("#ps-0", T("D4:8", LEAD)), slide("#ps-1", T("D4:28", LEAD)),
     rise("#ps-d", T("D4:29", LEAD), 10, 0.3),
     f"tl.fromTo('#ps-note', {{opacity:0, y:-14}}, {{opacity:1, y:0, duration:0.38, ease:'back.out(1.8)'}}, {T('D4:37', LEAD)});")
c.sfx(t_psi, "whoosh", 0.6)
c.sfx(t_psi + 0.03, "pop")
c.sfx(T("D4:8", LEAD), "pop", 0.8)
c.sfx(T("D4:28", LEAD), "pop", 0.8)
c.sfx(T("D4:29", LEAD), "tick", 0.6)
c.sfx(T("D4:37", LEAD), "hit", 0.8)

# ====================================================================================================
# 6. 02 GANGGUAN MOOD: DEPRESSION (KEMURUNGAN), BIPOLAR MOOD DISORDER TYPE 1 / TYPE 2   (split screen)
# ====================================================================================================
c.add(f"""
<div id="md" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip y" id="md-chip">02 · Gangguan mood</span>
  <div class="abs glass fbox" id="md-a" style="left:0;top:74px;width:960px;height:124px;font-size:44px;letter-spacing:-.02em">
    <span>Depression</span><span class="pill" id="md-a1" style="margin-left:6px">kemurungan</span></div>
  <div class="abs glass fbox" id="md-b" style="left:0;top:214px;width:960px;height:124px;font-size:44px;letter-spacing:-.02em">
    <span>Bipolar <span style="font-size:32px;color:{MUTED};font-weight:700;letter-spacing:0">mood disorder</span></span>
    <span class="pill cy" id="md-b1" style="margin-left:auto">Type 1</span><span class="pill cy" id="md-b2">Type 2</span></div>
  <div class="abs psub" id="md-c" style="left:4px;top:362px">Dua jenis · yang ini yang <b style="color:{YELLOW}">common</b></div>
</div>
""")
c.show("#md", t_mood, t_anx, fade_out=0.15)
c.js(pop("#md-chip", t_mood + 0.03), rise("#md-a", T("D5:19", LEAD)), punch("#md-a1", T("D5:22", LEAD)),
     rise("#md-b", T("D5:28", LEAD)), punch("#md-b1", T("D5:36", LEAD)), punch("#md-b2", T("D5:39", LEAD)),
     rise("#md-c", T("D5:46", LEAD), 10, 0.3))
c.sfx(t_mood, "whoosh", 0.7)
c.sfx(T("D5:19", LEAD), "pop", 0.8)
c.sfx(T("D5:22", LEAD), "tick")
c.sfx(T("D5:28", LEAD), "pop", 0.8)
c.sfx(T("D5:36", LEAD), "tick", 0.7)
c.sfx(T("D5:39", LEAD), "tick", 0.7)

# ====================================================================================================
# 7. 03 ANXIETY: GENERALIZED ANXIETY DISORDER, PANIC DISORDER, AGORAPHOBIA   (full-bleed)
# ====================================================================================================
anx = [("D6b:5", "Generalized<br>anxiety disorder"), ("D6b:8", "Panic disorder"), ("D6b:10", "Agoraphobia")]
c.add(f"""
<div id="ax" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="ax-chip">03 · Anxiety</span>
  <div class="glass krow" id="ax-0"><div class="k0">Kita panggil sebagai</div><div class="k1"><b>Anxiety</b></div></div>
  {''.join(f'<div class="glass mrow" id="ax-r{i}"><div class="m1">{txt}</div></div>' for i, (_, txt) in enumerate(anx))}
</div>
""")
c.show("#ax", t_anx, t_oth, fade_out=0.15)
c.js(pop("#ax-chip", T("D6a:4", LEAD)), slide("#ax-0", T("D6b:0", LEAD)))
c.sfx(t_anx, "whoosh", 0.6)
c.sfx(T("D6a:4", LEAD), "pop")
c.sfx(T("D6b:0", LEAD), "hit", 0.8)
for i, (wid, _) in enumerate(anx):
    c.js(slide(f"#ax-r{i}", T(wid, LEAD)))
    c.sfx(T(wid, LEAD), "pop", 0.8)

# ====================================================================================================
# 8. BANYAK LAGI DIMENSI LAIN   (split screen)
# ====================================================================================================
oth = [("D7:9", "Kecelaruan personaliti", ()), ("D7:11", "Kecelaruan identiti", ()),
       ("D7:13", "Neurodevelopmental", (("D7:15", "autism"), ("D7:16", "ADHD"))),
       ("D7:18", "Kecelaruan pemakanan", ()), ("D7:20", "Neurodegeneration", (("D7:22", "demensia"),))]
rows = ""
for i, (_, txt, tags) in enumerate(oth):
    tg = "".join(f'<span class="tg{" first" if j == 0 else ""}" id="ot-t{i}{j}">{t}</span>' for j, (_, t) in enumerate(tags))
    rows += f'<div class="abs glass rrow" id="ot-r{i}" style="left:0;top:{66 + i * 78}px;width:960px;height:68px"><i></i>{txt}{tg}</div>'
c.add(f"""
<div id="ot" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip" id="ot-chip">Banyak lagi dimensi lain</span>
  <div class="abs psub" id="ot-more" style="right:6px;top:6px;font-size:30px">dan <b>banyak lagi</b>…</div>
  {rows}
</div>
""")
c.show("#ot", t_oth, t_two, fade_out=0)
c.js(pop("#ot-chip", t_oth + 0.03), rise("#ot-more", T("D7:26", LEAD), 10, 0.3))
c.sfx(t_oth, "whoosh", 0.7)
for i, (wid, _, tags) in enumerate(oth):
    c.js(slide(f"#ot-r{i}", T(wid, LEAD), -36))
    c.sfx(T(wid, LEAD), "pop", 0.8)
    for j, (twid, _) in enumerate(tags):
        c.js(punch(f"#ot-t{i}{j}", T(twid, LEAD)))
        c.sfx(T(twid, LEAD), "tick", 0.6)
c.sfx(T("D7:26", LEAD), "tick", 0.7)

# ====================================================================================================
# 9. BESAR SKOP: ADA YANG PERLU PEMANTAUAN JANGKA PANJANG, ADA YANG TAK PERLUKAN UBAT   (framed two-shot)
# ====================================================================================================
c.add(f"""
<div id="sk" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip y" id="sk-chip">Besar skop penyakit mental</span>
  <div class="abs glass scard" id="sk-0" style="left:0;top:78px;width:472px"><div class="s0">Ada penyakit mental yang</div><div class="s1">memerlukan<br><b>pemantauan<br>jangka panjang</b></div></div>
  <div class="abs glass scard" id="sk-1" style="left:488px;top:78px;width:472px"><div class="s0">Ada penyakit mental yang</div><div class="s1"><b style="color:{CYAN}">tak perlukan<br>ubat pun</b></div></div>
</div>
""", f"""
.scard{{height:300px;border-radius:26px;padding:24px 26px;opacity:0;}}
.s0{{font-weight:700;font-size:25px;color:{MUTED};white-space:nowrap;}}
.s1{{font-weight:800;font-size:46px;line-height:1.1;letter-spacing:-.02em;margin-top:14px;white-space:nowrap;}} .s1 b{{color:{YELLOW};font-weight:800;}}
""")
c.show("#sk", t_two, t_fin + 0.05, fade_out=0)
c.js(pop("#sk-chip", t_two + 0.03), rise("#sk-0", T("D8:11", LEAD)), rise("#sk-1", T("D8:19", LEAD)))
c.sfx(t_two, "whoosh", 0.7)
c.sfx(T("D8:11", LEAD), "pop", 0.8)
c.sfx(T("D8:19", LEAD), "hit", 0.8)

# ====================================================================================================
# 10. END CARD   (full screen over the held last frame; his own words)
# ====================================================================================================
c.add(f"""
<div id="fin" class="abs" style="inset:0;visibility:hidden">
  <div class="abs" style="left:60px;top:390px"><span class="chip" id="fin-chip">Penyakit mental</span></div>
  <div class="abs fbig" id="fin-0" style="left:60px;top:480px">Besar skop</div>
  <div class="abs fbig" id="fin-1" style="left:60px;top:598px;font-size:104px">penyakit-penyakit</div>
  <div class="abs fser" id="fin-2" style="left:56px;top:728px">mental ni.</div>
  <i class="abs" id="fin-bar" style="left:60px;top:912px;width:560px;height:9px;border-radius:5px;background:{YELLOW};transform-origin:left center"></i>
  <div class="abs fsub" id="fin-3" style="left:60px;top:968px">Ada yang memerlukan pemantauan<br>jangka panjang, ada yang<br><b>tak perlukan ubat pun</b>.</div>
  <div class="abs" id="fin-by" style="left:60px;top:1260px;width:960px;display:flex;align-items:center;gap:20px">
    <img src="avatar_end.jpg" class="ava" style="width:84px;height:84px" alt="" />
    <div><div class="by2" style="font-size:40px">Dr Azren <span style="font-size:30px">· Doktor Psikiatri</span></div><div class="credit" style="font-size:22px;margin-top:4px">Sumber: AWANI Pagi · Astro AWANI</div></div>
  </div>
</div>
""", f"""
.fbig{{font-weight:800;font-size:112px;line-height:1.04;letter-spacing:-.03em;white-space:nowrap;opacity:0;}}
.fser{{font-family:{SERIF};font-style:italic;font-size:156px;line-height:1;color:{YELLOW};opacity:0;white-space:nowrap;}}
.fsub{{font-weight:700;font-size:40px;line-height:1.3;color:{MUTED};opacity:0;white-space:nowrap;}} .fsub b{{color:{WHITE};font-weight:800;}}
#fin-by, #fin-chip{{opacity:0;}}
""")
c.show("#fin", t_fin, None)
c.js(pop("#fin-chip", t_fin + 0.15), rise("#fin-0", t_fin + 0.15, 40), rise("#fin-1", t_fin + 0.33, 40),
     rise("#fin-2", t_fin + 0.6, 50, 0.45),
     f"tl.fromTo('#fin-bar', {{scaleX:0}}, {{scaleX:1, duration:0.5, ease:'power3.out'}}, {qf(t_fin + 0.95)});",
     rise("#fin-3", t_fin + 1.15, 24, 0.4), rise("#fin-by", t_fin + 1.5, 26, 0.45))
c.sfx(t_fin, "whoosh", 0.8)
c.sfx(t_fin + 0.6, "hit", 0.8)
c.sfx(t_fin + 1.5, "pop", 0.6)

c.write()
print("keys:", [(round(k[0], 2), k[1]) for k in keys])
for p in pages:
    print(f"  {p['start']:6.2f}-{p['end']:6.2f} {str(p['pos']):5s} {p['text']}")
