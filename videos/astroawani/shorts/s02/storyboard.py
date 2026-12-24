"""ASTROAWANI_SHORT_02 storyboard — builds comp/index.html.

"Apakah perbezaan antara pesakit yang benar-benar pulih, pulih buat sementara dan pulih dalam tempoh yang
panjang?": pulih itu subjektif -> istilah yang maksudnya sama tapi berbeza-beza -> 01 symptom control ->
02 remission -> 03 recovery (fungsi harian kembali asal).
Every graphic is anchored to the word it illustrates (ids are 'ISLAND:index' from aligned.json).

Source (AWANI Pagi, 1920x1080 @ 25): two-shot until 219.24 s, the host's single until 228.12 s, a tighter
two-shot until 231.60 s (the answer starts on it), then Dr Azren's single to the end of the answer. The question
card keeps one window: the host asks in it, Dr Azren starts answering in it, and the picture goes full-bleed on
the source's own cut to his single. Station strap at source y 878-950, logo at x 1530-1762, y 90-202: every
layout keeps both out of frame or under the opaque foot.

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
kit.LAYOUTS.update({
    "aw_med":    {"win": (0, 0, 1080, 1920, 0), "face": (395, 880), "s": 1.60},
    "aw_med2":   {"win": (0, 0, 1080, 1920, 0), "face": (400, 912), "s": 1.72},
    "aw_split":  {"win": (0, 0, 1080, 850, 0), "face": (590, 362), "s": 1.05},
    "aw_split2": {"win": (0, 0, 1080, 850, 0), "face": (585, 372), "s": 1.12},
    # question card window: the host out of the wide two-shot (source x 1140-1740, y 271-658) ...
    "aw_qh":     {"win": QWIN, "face": (528, 270), "s": 1.6, "fixed": (1470, 440)},
    # ... the host's own single (face 297 px wide: scaled down to match; source x 339-1455, y 18-739) ...
    "aw_qh1":    {"win": QWIN, "face": (500, 250), "s": 0.86, "fixed": (920, 309)},
    # ... and Dr Azren out of the tighter two-shot the answer starts on (source x 169-769, y 205-592)
    "aw_qd":     {"win": QWIN, "face": (440, 280), "s": 1.6, "fixed": (444, 380)},
})
kit.CHROME.update({"aw_med": (1, 1, 0, 0, 1), "aw_med2": (1, 1, 0, 0, 1), "aw_split": (0, 0, 0, 1, 1), "aw_split2": (0, 0, 0, 1, 1),
                   "aw_qh": (0, 0, 1, 0, 1), "aw_qh1": (0, 0, 1, 0, 1), "aw_qd": (0, 0, 1, 0, 1)})

c = Comp(HERE, "awani-s02")
c.face_track("face_dr.json")
c.network(seed=73)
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
t_h2 = src_frame(5481)                       # 219.24 s: two-shot -> the host's single
t_ans = rng_out("D1:2")                      # "Kalau kita tengok ..."  the answer starts, still in the card window
t_dr = src_frame(5790)                       # 231.60 s: -> Dr Azren's single ("... ini | subjektif")   -> full
t_sc = rng_out("D3:0")                       # "Yang pertama adalah symptom control"            -> split
t_rm = rng_out("D4:0")                       # "Yang kedua adalah remission"                    -> full
t_rx = rng_out("D5:0")                       # "Contohnya dia dah ada minat ..."                (same side)
t_rc = rng_out("D6:0")                       # "Dan yang ketiga, paling penting ..."            -> split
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


keys = [(0, "off", "cut"), (t_win, "aw_qh", "cut"), (t_h2, "aw_qh1", "cut"), (t_ans, "aw_qd", "cut"), (t_dr, "aw_med", "cut")]
alternate(keys, t_dr, t_sc, "aw_med", "aw_med2")
keys.append((t_sc, "aw_split", "cut"))
alternate(keys, t_sc, t_rm, "aw_split", "aw_split2")
keys.append((t_rm, "aw_med2", "cut"))
alternate(keys, t_rm, t_rc, "aw_med2", "aw_med")
keys.append((t_rc, "aw_split", "cut"))
alternate(keys, t_rc, t_fin, "aw_split", "aw_split2")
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
    "H1:3": C, "H1:7": Y, "H1:8": Y, "H1:12": C, "H1:13": C, "H1:26": C, "H1:28": C,
    "D1:11": Y,
    "D2:11": C, "D2:12": C, "D2:16": C, "D2:24": C, "D2:26": C, "D2:30": Y,
    "D3:3": Y, "D3:4": Y, "D3:9": C, "D3:10": C, "D3:26": Y, "D3:27": Y, "D3:33": C, "D3:38": C, "D3:42": C,
    "D3:48": Y, "D3:49": Y, "D3:57": Y,
    "D4:3": Y, "D4:6": Y, "D4:16": C, "D4:17": C, "D4:28": C, "D4:30": Y, "D4:33": C,
    "D5:5": Y, "D5:18": C, "D5:19": C, "D5:20": C, "D5:26": Y, "D5:32": C, "D5:36": Y,
    "D6:6": C, "D6:7": C, "D6:11": "bar",
    "D7:0": Y, "D7:6": C, "D7:12": Y, "D7:13": Y, "D7:18": C, "D7:20": C, "D7:25": Y,
    "D8:3": C, "D8:4": C, "D8:8": Y, "D8:17": C, "D8:18": C, "D8:19": C, "D8:32": Y, "D8:41": C, "D8:43": Y,
}
pages = c.captions(
    spans=[(0, t_dr, "q"), (t_dr, t_sc, "top"), (t_sc, t_rm, "seam"), (t_rm, t_rc, "top"), (t_rc, t_fin, "seam"),
           (t_fin, END, None)],
    marks=marks,
    breaks={"H1:4", "H1:9", "H1:14", "H1:18", "H1:23", "H1:26",
            "D1:2", "D1:5", "D1:11",
            "D2:1", "D2:6", "D2:9", "D2:15", "D2:19", "D2:21", "D2:24", "D2:27",
            "D3:0", "D3:3", "D3:5", "D3:8", "D3:12", "D3:14", "D3:19", "D3:23", "D3:28", "D3:32", "D3:34", "D3:39",
            "D3:43", "D3:47", "D3:52", "D3:56",
            "D4:0", "D4:3", "D4:6", "D4:9", "D4:13", "D4:16", "D4:20", "D4:25", "D4:28", "D4:31",
            "D5:0", "D5:2", "D5:6", "D5:9", "D5:12", "D5:15", "D5:18", "D5:23", "D5:32",
            "D6:0", "D6:6", "D6:8", "D6:11",
            "D7:0", "D7:2", "D7:6", "D7:9", "D7:12", "D7:15", "D7:18", "D7:21", "D7:24",
            "D8:0", "D8:2", "D8:5", "D8:9", "D8:14", "D8:17", "D8:19", "D8:22", "D8:26", "D8:30", "D8:33", "D8:37", "D8:43"},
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
    <div class="qt1">Apakah perbezaan antara</div>
    <div class="qt1">pulih sementara dengan</div>
    <div class="qt2"><span class="qhl" id="qc-hl">benar-benar pulih<i id="qc-ul"></i></span><span class="qm">?</span></div>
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
    f"tl.fromTo('#qc-ul', {{scaleX:0}}, {{scaleX:1, duration:0.45, ease:'power3.out'}}, {T('H1:7', LEAD)});",
    f"tl.fromTo('#qc-hl', {{scale:1}}, {{scale:1.07, duration:0.16, ease:'power2.out', yoyo:true, repeat:1, transformOrigin:'50% 80%'}}, {T('H1:7', LEAD)});",
    f"tl.to('#qc-host', {{opacity:1, duration:0.25, ease:'power2.out'}}, {qf(t_win + 0.3)});",
    f"tl.set('#qc-host', {{opacity:0}}, {t_ans});",
    f"tl.set('#qc-dr', {{opacity:1}}, {t_ans});",
    # hand over to the answer: the card clears upward as the picture cuts to Dr Azren's single
    f"tl.to('#qc-top, #qc-title', {{y:-70, opacity:0, duration:0.36, ease:'power3.in', stagger:0.04}}, {qf(t_dr - 0.62)});",
)
c.sfx(t_lift, "whoosh", 0.7)
c.sfx(T("H1:7", LEAD), "tick")
c.sfx(t_ans, "pop", 0.7)
c.sfx(t_dr - 0.4, "whoosh")

# ====================================================================================================
# 2. NAME LOWER-THIRD + "SUBJEKTIF" -> "MAKSUD YANG SAMA, TAPI BERBEZA-BEZA"   (stack right of the speaker)
# ====================================================================================================
STACK = "left:694px;top:500px;width:352px"
c.add(f"""
<div id="src" class="abs credit" style="left:60px;top:1712px;font-size:23px;visibility:hidden">Sumber · AWANI Pagi, Astro AWANI</div>
<div id="lt" class="abs" style="left:56px;top:1164px;visibility:hidden">
  <div class="lt-clip"><div id="lt-in" class="lt-in"><i></i><div><div class="lt1">DR AZREN</div><div class="lt2">Doktor Psikiatri</div><div class="lt3">Mental Health Advocate</div></div></div></div>
</div>
<div id="in" class="abs" style="{STACK};visibility:hidden">
  <span class="chip solid" id="in-chip">Pulih</span>
  <div class="glass krow" id="in-0"><div class="k0">Pulih dari penyakit mental</div><div class="k1"><b>Subjektif</b></div></div>
  <div class="glass mrow" id="in-1"><div class="m0">Istilah psikiatri</div><div class="m1">Maksud yang sama,</div></div>
  <div class="mnote" id="in-note">tapi <b>berbeza-beza</b></div>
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
#in-chip, #rm-chip{{opacity:0;}}
""")
c.show("#src", t_dr, t_fin, fade_in=0.3, fade_out=0)
c.show("#lt", t_dr + 0.6, t_dr + 5.0, fade_out=0)
c.js(f"tl.fromTo('#lt-in', {{xPercent:-104}}, {{xPercent:0, duration:0.55, ease:'power3.out'}}, {qf(t_dr + 0.6)});",
     f"tl.to('#lt-in', {{xPercent:-104, duration:0.4, ease:'power3.in'}}, {qf(t_dr + 4.55)});")
c.show("#in", t_dr + 0.15, t_sc, fade_out=0.15)
c.js(pop("#in-chip", t_dr + 0.15), slide("#in-0", T("D1:11", LEAD)), slide("#in-1", T("D2:21", LEAD)),
     f"tl.fromTo('#in-note', {{opacity:0, y:-14}}, {{opacity:1, y:0, duration:0.38, ease:'back.out(1.8)'}}, {T('D2:30', LEAD)});")
c.sfx(t_dr + 0.15, "pop")
c.sfx(T("D1:11", LEAD), "hit", 0.8)
c.sfx(T("D2:21", LEAD), "pop", 0.8)
c.sfx(T("D2:30", LEAD), "tick")

# ====================================================================================================
# 3. 01 SYMPTOM CONTROL: KAWALAN SIMPTOM -> GEJALA BERKURANG SIKIT -> SEBELUM / SEKARANG   (split screen)
# ====================================================================================================
c.add(f"""
<div id="sc" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip y" id="sc-chip">01 · Yang pertama</span>
  <div class="abs glass fbox" id="sc-a" style="left:0;top:70px;width:960px;height:112px;font-size:46px;letter-spacing:-.02em">
    <span>Symptom control</span><span class="pill" id="sc-a1" style="margin-left:auto">kawalan simptom</span></div>
  <div class="abs psub" id="sc-b" style="left:4px;top:200px">Gejala dia dah <b style="color:{YELLOW}">berkurang sikit</b></div>
  <div class="abs glass tcard" id="sc-c0" style="left:0;top:262px;width:472px"><div class="t0">Sebelum ni</div><div class="t1">Murung · tidur &amp;<br>selera makan <b style="color:{RED}">terganggu</b></div></div>
  <div class="abs glass tcard" id="sc-c1" style="left:488px;top:262px;width:472px"><div class="t0" style="color:{CYAN}">Sekarang</div><div class="t1"><b>Boleh tidur,</b><br>makan kembali terjaga</div></div>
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
#sc-chip, #rc-chip{{opacity:0;}}
""")
c.show("#sc", t_sc, t_rm, fade_out=0.15)
c.js(pop("#sc-chip", t_sc + 0.03), rise("#sc-a", T("D3:3", LEAD)), punch("#sc-a1", T("D3:9", LEAD)),
     rise("#sc-b", T("D3:23", LEAD), 10, 0.3), rise("#sc-c0", T("D3:30", LEAD)), rise("#sc-c1", T("D3:44", LEAD)))
c.sfx(t_sc, "whoosh", 0.7)
c.sfx(T("D3:3", LEAD), "hit", 0.8)
c.sfx(T("D3:9", LEAD), "tick")
c.sfx(T("D3:23", LEAD), "tick", 0.7)
c.sfx(T("D3:30", LEAD), "pop", 0.8)
c.sfx(T("D3:44", LEAD), "pop", 0.8)

# ====================================================================================================
# 4. 02 REMISSION: BERKURANG DENGAN SANGAT KETARA -> TAK LAGI MEMENUHI KRITERIA -> CONTOH   (full-bleed)
# ====================================================================================================
rx = [("D5:5", "Dah ada <b>minat</b>", "benda-benda yang dia suka"), ("D5:16", "Sedih <b>2–3 hari</b> je", "lepas tu dah okey balik"),
      ("D5:32", "<b>Fokus</b> kembali okey", "")]
c.add(f"""
<div id="rm" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid" id="rm-chip">02 · Remission</span>
  <div class="glass krow" id="rm-0"><div class="k0">Simptom dia dah</div><div class="k1 sm">Berkurang dengan<br><b>sangat ketara</b></div></div>
  <div class="glass mrow" id="rm-1"><div class="m0">Tak lagi memenuhi</div><div class="m1">Kriteria <b>depression</b></div><div class="m2" id="rm-1b" style="opacity:0">contoh kalau kemurungan</div></div>
</div>
<div id="rx" class="abs" style="{STACK};visibility:hidden">
  <span class="chip y solid">02 · Remission</span>
  {''.join(f'<div class="glass mrow" id="rx-r{i}"><div class="m1">{a}</div>' + (f'<div class="m2">{b}</div>' if b else '') + '</div>' for i, (_, a, b) in enumerate(rx))}
</div>
""")
c.show("#rm", t_rm, t_rx, fade_out=0)
c.show("#rx", t_rx, t_rc, fade_in=0, fade_out=0.15)
c.js(pop("#rm-chip", T("D4:3", LEAD)), slide("#rm-0", T("D4:14", LEAD)), slide("#rm-1", T("D4:25", LEAD)),
     rise("#rm-1b", T("D4:31", LEAD), 8, 0.3))
c.sfx(t_rm, "whoosh", 0.6)
c.sfx(T("D4:3", LEAD), "hit", 0.8)
c.sfx(T("D4:14", LEAD), "pop", 0.8)
c.sfx(T("D4:25", LEAD), "pop", 0.8)
c.sfx(T("D4:31", LEAD), "tick", 0.6)
for i, (wid, _, _) in enumerate(rx):
    c.js(slide(f"#rx-r{i}", T(wid, LEAD)))
    c.sfx(T(wid, LEAD), "pop", 0.8)

# ====================================================================================================
# 5. 03 RECOVERY: BUKAN SETAKAT SIMPTOM MENURUN, TAPI FUNGSI HARIAN -> KEMBALI ASAL   (split screen)
# ====================================================================================================
rc = [("D7:18", "Fokus bekerja"), ("D8:0", "Hubungan dengan orang lain"), ("D8:14", "Menyelesaikan masalah"), ("D8:19", "Motivasi pergi kerja")]
c.add(f"""
<div id="rc" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip y" id="rc-chip">03 · Paling penting</span>
  <div class="abs glass fbox" id="rc-a" style="left:0;top:68px;width:960px;height:104px;font-size:50px;letter-spacing:-.02em">
    <span>Recovery</span><span class="pill" id="rc-a1" style="margin-left:auto">fungsi harian</span></div>
  <div class="abs psub" id="rc-b" style="left:4px;top:186px;font-size:30px">Bukan setakat <b>simptom menurun</b></div>
  {''.join(f'<div class="abs glass rrow" id="rc-r{i}" style="left:{(i % 2) * 488}px;top:{240 + (i // 2) * 78}px;width:472px;height:66px"><i></i>{txt}</div>' for i, (_, txt) in enumerate(rc))}
  <div class="abs psub" id="rc-m" style="left:4px;top:406px;font-size:34px">Semuanya <b style="color:{YELLOW}">kembali asal</b> macam sebelum ni</div>
</div>
""")
c.show("#rc", t_rc, t_fin + 0.05, fade_out=0)
c.js(pop("#rc-chip", t_rc + 0.03), rise("#rc-a", T("D6:11", LEAD)), rise("#rc-b", T("D7:2", LEAD), 10, 0.3),
     punch("#rc-a1", T("D7:12", LEAD)), rise("#rc-m", T("D8:31", LEAD), 10, 0.3))
c.sfx(t_rc, "whoosh", 0.7)
c.sfx(T("D6:11", LEAD), "hit", 0.8)
c.sfx(T("D7:2", LEAD), "tick", 0.7)
c.sfx(T("D7:12", LEAD), "tick")
for i, (wid, _) in enumerate(rc):
    c.js(slide(f"#rc-r{i}", T(wid, LEAD), -36))
    c.sfx(T(wid, LEAD), "pop", 0.8)
c.sfx(T("D8:31", LEAD), "hit", 0.7)

# ====================================================================================================
# 6. END CARD   (full screen over the held last frame; his own words)
# ====================================================================================================
c.add(f"""
<div id="fin" class="abs" style="inset:0;visibility:hidden">
  <div class="abs" style="left:60px;top:390px"><span class="chip" id="fin-chip">Recovery</span></div>
  <div class="abs fbig" id="fin-0" style="left:60px;top:480px">Bukan setakat</div>
  <div class="abs fbig" id="fin-1" style="left:60px;top:598px;font-size:104px">simptom menurun,</div>
  <div class="abs fser" id="fin-2" style="left:56px;top:728px">fungsi harian.</div>
  <i class="abs" id="fin-bar" style="left:60px;top:912px;width:560px;height:9px;border-radius:5px;background:{YELLOW};transform-origin:left center"></i>
  <div class="abs fsub" id="fin-3" style="left:60px;top:968px">Fokus, hubungan dan motivasi<br>kembali asal macam sebelum ni.<br><b>Itu dah kita nak capai.</b></div>
  <div class="abs" id="fin-by" style="left:60px;top:1260px;width:960px;display:flex;align-items:center;gap:20px">
    <img src="avatar_end.jpg" class="ava" style="width:84px;height:84px" alt="" />
    <div><div class="by2" style="font-size:40px">Dr Azren <span style="font-size:30px">· Doktor Psikiatri</span></div><div class="credit" style="font-size:22px;margin-top:4px">Sumber: AWANI Pagi · Astro AWANI</div></div>
  </div>
</div>
""", f"""
.fbig{{font-weight:800;font-size:112px;line-height:1.04;letter-spacing:-.03em;white-space:nowrap;opacity:0;}}
.fser{{font-family:{SERIF};font-style:italic;font-size:150px;line-height:1;color:{YELLOW};opacity:0;white-space:nowrap;}}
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
