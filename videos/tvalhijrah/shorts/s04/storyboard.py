"""TVALHIJRAH_SHORT_04 storyboard — builds comp/index.html.

"Sejauh mana rawatan psikiatri membantu?": halangan (pelajar sekolah, persetujuan ibu bapa, "anak aku tak gila")
-> rekod tidak dikeluarkan tanpa kebenaran waris -> penilaian 1-2 jam -> psikoterapi / CBT -> libatkan orang
sekeliling -> penting kepada ibu bapa untuk aware.
Every graphic is anchored to the word it illustrates (ids are 'ISLAND:index' from aligned.json).

Source cameras: host single until 1431.73, studio wide (all three) until 1441.63, Dr Azren single until
1550.33, then the wide again to the end. On the wide the second guest sits from source x 1200: the framed
windows ("qwide", "qdr", "wdr") are cropped so he never enters the frame.

    python storyboard.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "pipeline"))
from kit import CYAN, INK, LAYOUTS, MUTED, RED, SERIF, WHITE, YELLOW, Comp, qf  # noqa: E402

c = Comp(HERE, "tvah-s04")
for f in ("face_host.json", "face_dr1.json"):
    c.face_track(f)
c.network(seed=47)
T, TE = c.t, c.te
LEAD = 0.10                                  # graphics start this early so the motion lands on the word
F1 = 1 / 30


def rng_out(wid: str) -> float:
    """Cut time of the first frame of the range a word sits in (a cut frame)."""
    return qf(c.edl["ranges"][c.w(wid)["range"]]["out"])


def src_frame(f: int) -> float:
    """Cut time at which source frame f (a camera change in the source) is first on screen; a change that
    falls inside a cut lands on the next range's first frame."""
    for r in c.edl["ranges"]:
        a, b = round(r["start"] * 30), round(r["end"] * 30)
        if f < b:
            return qf((round(r["out"] * 30) + max(0, f - a)) / 30)
    raise ValueError(f)


def pop(sel: str, t: float) -> str:
    return f"tl.fromTo('{sel}', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.34, ease:'back.out(2)', transformOrigin:'0% 50%'}}, {qf(t)});"


def rise(sel: str, t: float, y: int = 30, d: float = 0.4) -> str:
    return f"tl.fromTo('{sel}', {{opacity:0, y:{y}}}, {{opacity:1, y:0, duration:{d}, ease:'power3.out'}}, {qf(t)});"


def slide(sel: str, t: float, x: int = -36) -> str:
    return f"tl.fromTo('{sel}', {{opacity:0, x:{x}}}, {{opacity:1, x:0, duration:0.38, ease:'power3.out'}}, {qf(t)});"


def draw(sel: str, t: float, d: float = 0.4) -> str:
    return f"tl.to('{sel}', {{strokeDashoffset:0, duration:{d}, ease:'power3.out'}}, {qf(t)});"


# ---- beats (cut time). Camera changes are the first frame of the new shot in cut.mp4. ----------------
t_win = qf(1.1)                              # the hook title holds the first second on its own
t_wide = src_frame(42952)                    # 1431.73 s: host single -> studio wide
t_ans = rng_out("D1:2")                      # Dr Azren starts answering, still on the wide   -> crop on his chair
t_dr = src_frame(43249)                      # 1441.63 s: wide -> Dr Azren single
t_par = rng_out("D2:21")                     # "Tapi setengah ibu bapa pula ..."              -> split
t_rec = rng_out("D3:0")                      # "Jadi kita kena faham ..."                      -> full
t_as = rng_out("D4:0")                       # "Dan apa yang doktor akan assess ..."           -> split
t_tx = rng_out("D6:0")                       # "kita akan provide psikoterapi ..."             -> full
t_cbt = rng_out("D6:19")                     # "di mana kita akan ajar ..."                    -> split
t_inv = rng_out("D8:4")                      # "kita akan melibatkan juga orang sekeliling"    -> full
t_w2 = src_frame(46510)                      # 1550.33 s: Dr Azren single -> studio wide ("struktur dekat dia")
t_imp = rng_out("D9:21")                     # "Jadi penting kepada ibu bapa ..."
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


keys = [(0, "off", "cut"), (t_win, "qh", "cut"), (t_wide, "qwide", "cut"), (t_ans, "qdr", "cut"), (t_dr, "med", "cut")]
alternate(keys, t_dr, t_par, "med", "med2")
keys.append((t_par, "splitb", "cut"))
alternate(keys, t_par, t_rec, "splitb", "splitb2")
keys.append((t_rec, "med2", "cut"))
alternate(keys, t_rec, t_as, "med2", "med")
keys.append((t_as, "splitb", "cut"))
alternate(keys, t_as, t_tx, "splitb", "splitb2")
keys.append((t_tx, "med", "cut"))
alternate(keys, t_tx, t_cbt, "med", "med2")
keys.append((t_cbt, "splitb", "cut"))
alternate(keys, t_cbt, t_inv, "splitb", "splitb2")
keys.append((t_inv, "med3", "cut"))
alternate(keys, t_inv, t_w2, "med3", "med")
keys += [(t_w2, "wdr", "cut"), (t_imp, "wdr2", "cut"), (t_fin, "off", "cut")]
c.cam(keys)
c.js(f"tl.fromTo('#win', {{opacity:0}}, {{opacity:1, duration:0.35, ease:'power2.out'}}, {t_win});")

# the station's topic bug sits at source x 1267-1710: where does its left edge land in the full-bleed layouts?
worst = 9999
for i, k in enumerate(keys):
    if k[1] in ("med", "med2", "med3", "close"):
        t1 = keys[i + 1][0] if i + 1 < len(keys) else END
        t = k[0]
        while t < t1:
            fx = c.face(t)[0]
            L = LAYOUTS[k[1]]
            worst = min(worst, L["face"][0] + (1267 - fx) * L["s"] * 1.035)
            t += 0.1
print(f"topic bug: left edge never left of canvas x = {worst:.0f} (frame is 1080 wide)")

# ---- captions -------------------------------------------------------------------------------------------
# "mereka ni," straddles the cut to his single: both words go to the new shot's caption position (the
# question card has cleared by then), so no question-card page hangs over the first frames of the single
t_capdr = min(t_dr, c.w("D1:14")["start"] - 0.001)
Y, C = "y", "c"
marks = {
    "H1:4": C, "H1:8": Y, "H1:12": Y, "H1:19": C,
    "D1:11": C, "D1:18": Y, "D1:21": Y, "D1:24": C, "D1:25": C, "D1:34": Y,
    "D2:0": C, "D2:1": C, "D2:2": C, "D2:13": Y, "D2:15": C, "D2:16": C, "D2:27": Y, "D2:28": Y, "D2:29": Y,
    "D2:38": Y, "D2:39": Y, "D2:42": C, "D2:49": C, "D2:50": C,
    "D3:4": Y, "D3:8": C, "D3:11": Y, "D3:16": Y, "D3:17": C, "D3:21": Y, "D3:22": Y, "D3:23": Y,
    "D4:5": Y, "D4:15": C, "D4:16": C, "D4:20": Y, "D4:21": Y, "D4:22": Y, "D4:23": Y, "D4:35": C, "D4:36": C, "D4:40": Y, "D4:53": "bar",
    "D5:5": C, "D5:7": C, "D5:15": Y, "D5:24": Y, "D5:30": C, "D5:37": Y, "D5:39": Y,
    "D6:5": Y, "D6:10": "bar", "D6:15": C, "D6:16": C, "D6:17": C, "D6:28": Y, "D6:29": Y, "D6:31": C,
    "D7:1": Y, "D7:4": C, "D7:6": Y, "D7:7": Y, "D7:15": C, "D7:20": Y, "D7:21": Y,
    "D8:6": Y, "D8:8": C, "D8:9": C, "D8:12": Y, "D8:18": C, "D8:22": Y, "D8:30": C, "D8:31": C,
    "D9:1": Y, "D9:2": Y, "D9:3": Y, "D9:5": Y, "D9:6": Y, "D9:17": C, "D9:18": C,
    "D9:22": Y, "D9:24": C, "D9:25": C, "D9:28": "bar", "D9:33": Y, "D9:34": Y, "D9:38": C, "D9:41": Y, "D9:48": Y,
}
pages = c.captions(
    spans=[(0, t_capdr, "q"), (t_capdr, t_par, "top"), (t_par, t_rec, "seam"), (t_rec, t_as, "top"), (t_as, t_tx, "seam"),
           (t_tx, t_cbt, "top"), (t_cbt, t_inv, "seam"), (t_inv, t_w2, "top"), (t_w2, t_fin, "seam"), (t_fin, END, None)],
    marks=marks,
    breaks={"H1:7", "H1:12", "H1:18",
            "D1:2", "D1:6", "D1:9", "D1:12", "D1:14", "D1:17", "D1:21", "D1:23", "D1:26", "D1:34",
            "D2:0", "D2:3", "D2:7", "D2:13", "D2:17", "D2:21", "D2:26", "D2:30", "D2:40", "D2:44", "D2:47",
            "D3:0", "D3:5", "D3:10", "D3:16", "D3:19", "D3:21",
            "D4:0", "D4:6", "D4:9", "D4:12", "D4:17", "D4:19", "D4:24", "D4:28", "D4:35", "D4:39", "D4:43", "D4:48", "D4:53",
            "D5:0", "D5:4", "D5:6", "D5:8", "D5:13", "D5:19", "D5:30", "D5:36",
            "D6:0", "D6:5", "D6:7", "D6:12", "D6:15", "D6:19", "D6:24", "D6:26", "D6:30", "D6:34",
            "D7:1", "D7:5", "D7:8", "D7:12", "D7:18", "D7:22",
            "D8:4", "D8:8", "D8:11", "D8:14", "D8:20", "D8:23", "D8:26", "D8:29", "D8:31",
            "D9:0", "D9:3", "D9:5", "D9:11", "D9:17", "D9:21", "D9:23", "D9:27", "D9:30", "D9:33", "D9:35", "D9:38", "D9:42",
            "D9:44", "D9:47"},
)

# ====================================================================================================
# 1. QUESTION CARD  (hook title -> framed window: host single, the studio wide, then Dr Azren's chair)
# ====================================================================================================
c.add(f"""
<div id="qc" class="abs" style="inset:0;visibility:hidden">
  <div id="qc-top" class="abs" style="left:60px;top:176px;width:960px;display:flex;justify-content:space-between;align-items:center">
    <span class="chip">Soalan 04</span><span class="credit">Assalamualaikum · TV AlHijrah</span>
  </div>
  <div id="qc-title" class="abs" style="left:60px;top:254px;width:960px;transform-origin:0% 50%">
    <div class="qt1">Sejauh mana</div>
    <div class="qt1">rawatan psikiatri</div>
    <div class="qt2"><span class="qhl" id="qc-hl">membantu<i id="qc-ul"></i></span><span class="qm">?</span></div>
  </div>
  <div id="qc-host" class="abs tag" style="left:84px;top:1160px;opacity:0">Dewita Susila <b>· Hos</b></div>
</div>
""", f"""
.credit{{font-weight:700;font-size:25px;letter-spacing:.06em;color:{MUTED};text-transform:uppercase;}}
.qt1{{font-weight:800;font-size:84px;line-height:1.05;letter-spacing:-.03em;white-space:nowrap;}}
.qt2{{font-weight:800;font-size:84px;line-height:1.1;letter-spacing:-.03em;margin-top:2px;white-space:nowrap;}}
.qhl{{font-family:{SERIF};font-style:italic;font-weight:400;font-size:112px;letter-spacing:-.02em;color:{YELLOW};position:relative;display:inline-block;padding:0 4px;}}
.qhl i{{position:absolute;left:0;right:0;bottom:8px;height:7px;border-radius:4px;background:{YELLOW};transform-origin:left center;}}
.qm{{font-family:{SERIF};font-style:italic;font-weight:400;font-size:112px;color:{YELLOW};}}
.tag{{font-weight:800;font-size:27px;letter-spacing:.02em;padding:9px 18px;border-radius:14px;background:rgba(7,18,38,.82);border:1.5px solid rgba(255,255,255,.16);}}
.tag b{{color:{CYAN};font-weight:700;}}
.ava{{width:96px;height:96px;border-radius:50%;object-fit:cover;border:3px solid {CYAN};box-shadow:0 8px 24px rgba(0,0,0,.4);}}
.by2{{font-weight:800;font-size:44px;letter-spacing:-.01em;margin-top:2px;}} .by2 span{{color:{CYAN};font-weight:700;font-size:34px;}}
""")
c.show("#qc", 0, t_dr, fade_out=0)
t_lift = qf(t_win - 0.3)
c.js(
    # hook: the title holds the middle of the frame, then lifts as the window opens under it
    f"tl.fromTo('#qc-title', {{y:330, scale:1.1}}, {{y:330, scale:1.14, duration:{t_lift}, ease:'sine.out', transformOrigin:'0% 50%'}}, 0);",
    f"tl.to('#qc-title', {{y:0, scale:1, duration:0.6, ease:'power3.inOut'}}, {t_lift});",
    f"tl.fromTo('#qc-ul', {{scaleX:0}}, {{scaleX:1, duration:0.45, ease:'power3.out'}}, {T('H1:12', LEAD)});",
    f"tl.fromTo('#qc-hl', {{scale:1}}, {{scale:1.07, duration:0.16, ease:'power2.out', yoyo:true, repeat:1, transformOrigin:'50% 80%'}}, {T('H1:12', LEAD)});",
    f"tl.to('#qc-host', {{opacity:1, duration:0.25, ease:'power2.out'}}, {qf(t_win + 0.3)});",
    f"tl.set('#qc-host', {{opacity:0}}, {t_wide});",
    # hand over to the answer: the card clears upward as the picture cuts to Dr Azren
    f"tl.to('#qc-top, #qc-title', {{y:-70, opacity:0, duration:0.36, ease:'power3.in', stagger:0.04}}, {qf(t_dr - 0.62)});",
)
c.sfx(t_lift, "whoosh", 0.7)
c.sfx(T("H1:12", LEAD), "tick")
c.sfx(t_dr - 0.4, "whoosh")

# ====================================================================================================
# 2. NAME LOWER-THIRD + THE BARRIER   (left of the speaker)
# ====================================================================================================
c.add(f"""
<div id="lt" class="abs" style="left:56px;top:1330px;visibility:hidden">
  <div class="lt-clip"><div id="lt-in" class="lt-in"><i></i><div><div class="lt1">DR AZREN</div><div class="lt2">Doktor Psikiatri</div><div class="lt3">Mental Health Advocate</div></div></div></div>
</div>
<div id="ba" class="abs" style="left:30px;top:520px;width:352px;visibility:hidden">
  <span class="chip y solid" id="ba-chip">Halangan</span>
  <div class="glass mrow" id="ba-r0"><div class="m1"><b>Susah</b> dapat bantuan</div><div class="m2">profesional kesihatan mental</div></div>
  <div class="glass mrow" id="ba-r1"><div class="m0">Kebanyakannya</div><div class="m1">Kanak-kanak</div><div class="m2">pelajar sekolah menengah</div></div>
  <div class="glass mrow" id="ba-r2"><div class="m0">Mereka fikir kena dapat</div><div class="m1"><b>Persetujuan</b></div><div class="m1">ibu bapa dulu</div></div>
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
.m3{{font-weight:800;font-size:54px;line-height:1.05;color:{CYAN};letter-spacing:.01em;}}
.ml{{display:flex;align-items:center;gap:10px;font-weight:700;font-size:25px;margin-top:6px;opacity:0;white-space:nowrap;}}
.ml i{{flex:none;width:11px;height:11px;border-radius:50%;background:{YELLOW};}}
.ml b{{color:{CYAN};font-weight:800;}}
.mnote{{margin-top:13px;display:inline-block;padding:10px 16px;border-radius:16px;background:{YELLOW};color:{INK};font-weight:800;font-size:27px;opacity:0;box-shadow:0 10px 26px rgba(2,6,16,.4);white-space:nowrap;}}
.mnote b{{font-family:{SERIF};font-style:italic;font-weight:400;font-size:34px;}}
#ba-chip, #rc-chip, #tx-chip, #iv-chip{{opacity:0;}}
""")
c.show("#lt", t_dr + 0.6, t_dr + 5.0, fade_out=0)
c.js(f"tl.fromTo('#lt-in', {{xPercent:-104}}, {{xPercent:0, duration:0.55, ease:'power3.out'}}, {qf(t_dr + 0.6)});",
     f"tl.to('#lt-in', {{xPercent:-104, duration:0.4, ease:'power3.in'}}, {qf(t_dr + 4.55)});")
c.show("#ba", t_dr + 0.15, t_par, fade_out=0.15)
c.js(pop("#ba-chip", t_dr + 0.15))
c.sfx(t_dr + 0.15, "pop")
for i, wid in enumerate(("D1:18", "D1:34", "D2:13")):
    t = max(t_dr + 0.3, T(wid, LEAD))
    c.js(slide(f"#ba-r{i}", t))
    c.sfx(t, "pop", 0.8)

# ====================================================================================================
# 3. "ANAK AKU TAK GILA"   (split screen: speaker above, panel below)
# ====================================================================================================
ARROW = ('<svg width="64" height="44" viewBox="0 0 64 44"><path id="{id}" d="M4 22H54M38 6l16 16-16 16" fill="none" stroke="' + WHITE +
         '" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>')
c.add(f"""
<div id="pa" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip y" id="pa-chip">Setengah ibu bapa pula</span>
  <div class="abs psub" id="pa-sub" style="left:492px;top:6px">memang <b style="color:{RED}">tak nak</b></div>
  <div class="abs pq" id="pa-q" style="left:-4px;top:74px">“Anak aku tak gila.”</div>
  <div class="abs glass fbox" id="pa-b0" style="left:0;top:262px;width:472px"><i class="x">✕</i><span>Rekod masuk<br>dekat sekolah</span></div>
  <div class="abs glass fbox" id="pa-b1" style="left:488px;top:262px;width:472px"><i class="x">✕</i><span>Nanti susah<br>dapat kerja</span></div>
</div>
""", f"""
.pbig{{font-weight:800;font-size:92px;line-height:1;letter-spacing:.005em;color:{CYAN};white-space:nowrap;}}
.pbig.ye{{color:{YELLOW};}}
.pbig span{{display:inline-block;opacity:0;}}
.psub{{font-weight:700;font-size:32px;color:{MUTED};opacity:0;white-space:nowrap;}}
.pq{{font-family:{SERIF};font-style:italic;font-size:124px;line-height:1.1;color:{YELLOW};white-space:nowrap;opacity:0;}}
.rrow{{display:flex;align-items:center;gap:15px;height:86px;padding:0 22px;border-radius:22px;font-weight:800;font-size:30px;letter-spacing:-.01em;opacity:0;white-space:nowrap;}}
.rrow i{{flex:none;width:16px;height:16px;border-radius:50%;background:{CYAN};}}
.rrow .tg{{margin-left:auto;padding:5px 14px;border-radius:12px;background:{YELLOW};color:{INK};font-weight:800;font-size:25px;opacity:0;}}
.fbox{{height:116px;padding:0 22px;border-radius:22px;display:flex;align-items:center;gap:16px;font-weight:800;font-size:30px;line-height:1.16;opacity:0;white-space:nowrap;}}
.fbox b{{color:{YELLOW};font-weight:800;}}
.fbox.yb{{background:{YELLOW};color:{INK};font-size:36px;line-height:1.08;box-shadow:0 14px 36px rgba(2,6,16,.45);}}
.fbox .x{{flex:none;width:46px;height:46px;border-radius:14px;background:rgba(255,107,107,.18);color:{RED};font-style:normal;font-weight:800;font-size:26px;display:flex;align-items:center;justify-content:center;}}
#pa-chip, #as-chip, #cb-chip, #eco-chip, #im-chip{{opacity:0;}}
""")
c.show("#pa", t_par, t_rec, fade_out=0.15)
c.js(pop("#pa-chip", t_par + 0.03), rise("#pa-sub", T("D2:27", LEAD), 10, 0.3),
     f"tl.fromTo('#pa-q', {{opacity:0, y:36, scale:0.94}}, {{opacity:1, y:0, scale:1, duration:0.45, ease:'back.out(1.6)', transformOrigin:'0% 60%'}}, {T('D2:36', LEAD)});",
     rise("#pa-b0", T("D2:42", LEAD)), rise("#pa-b1", T("D2:47", LEAD)))
c.sfx(t_par, "whoosh", 0.7)
c.sfx(T("D2:36", LEAD), "hit")
c.sfx(T("D2:42", LEAD), "pop", 0.8)
c.sfx(T("D2:47", LEAD), "pop", 0.8)

# ====================================================================================================
# 4. REKOD: TANPA KEBENARAN WARIS, TIDAK DIKELUARKAN   (full-bleed; stack left of the speaker)
# ====================================================================================================
c.add(f"""
<div id="rc" class="abs" style="left:30px;top:548px;width:352px;visibility:hidden">
  <span class="chip solid" id="rc-chip">Kena faham</span>
  <div class="glass krow" id="rc-0"><div class="k0">Rawatan dekat psikiatri</div><div class="k1">Tak release<br><b>rekod</b> kepada<br>sesiapa</div></div>
  <div class="mnote" id="rc-note">tanpa kebenaran <b>waris</b></div>
</div>
""", f"""
.krow{{margin-top:12px;padding:13px 15px 15px;border-radius:20px;opacity:0;}}
.k0{{font-weight:700;font-size:20px;letter-spacing:.02em;color:{MUTED};white-space:nowrap;}}
.k1{{font-weight:800;font-size:37px;line-height:1.1;letter-spacing:-.015em;margin-top:4px;white-space:nowrap;}} .k1.sm{{font-size:32px;}}
.k1 b{{color:{YELLOW};font-weight:800;}}
""")
c.show("#rc", t_rec, t_as, fade_out=0.15)
c.js(pop("#rc-chip", T("D3:4", LEAD)), slide("#rc-0", T("D3:6", LEAD)),
     f"tl.fromTo('#rc-0 .k1', {{opacity:0.25}}, {{opacity:1, duration:0.3, ease:'power2.out'}}, {T('D3:16', LEAD)});",
     f"tl.fromTo('#rc-note', {{opacity:0, y:-14}}, {{opacity:1, y:0, duration:0.38, ease:'back.out(1.8)'}}, {T('D3:21', LEAD)});")
c.sfx(t_rec, "whoosh", 0.6)
c.sfx(T("D3:4", LEAD), "pop")
c.sfx(T("D3:16", LEAD), "pop", 0.8)
c.sfx(T("D3:21", LEAD), "tick")

# ====================================================================================================
# 5. PENILAIAN: 1-2 JAM, APA YANG DOKTOR TANYA   (split screen)
# ====================================================================================================
as_rows = [("D4:40", 'Episod sebelum itu<span class="tg" id="as-tg">trigger</span>'), ("D5:4", "Gejala anxiety, depression"),
           ("D5:15", "Trauma pada masa lalu"), ("D5:23", "Masalah neuroperkembangan")]
c.add(f"""
<div id="as" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip" id="as-chip">Doktor akan assess</span>
  <div class="abs psub" id="as-sub" style="left:2px;top:74px;font-size:29px">Duduk dengan pesakit</div>
  <div class="abs pbig" id="as-big" style="left:0;top:122px">{''.join(f'<span>{ch}</span>' for ch in ('1', '–', '2', '&nbsp;', 'J', 'A', 'M'))}</div>
  <div class="abs fbox yb" id="as-b" style="left:0;top:294px;width:400px;font-size:33px">Daripada kecik<br>punya zaman</div>
  {''.join(f'<div class="abs glass rrow" id="as-r{i}" style="left:440px;top:{i * 98}px;width:520px"><i></i>{txt}</div>' for i, (_, txt) in enumerate(as_rows))}
  <div class="abs psub" id="as-more" style="left:444px;top:404px;font-size:29px">Banyak benda doktor akan tanya</div>
</div>
""")
c.show("#as", t_as, t_tx, fade_out=0.15)
c.js(pop("#as-chip", t_as + 0.03), rise("#as-sub", T("D4:14", LEAD), 10, 0.3),
     f"tl.fromTo('#as-big span', {{opacity:0, y:40, scale:0.7}}, {{opacity:1, y:0, scale:1, duration:0.4, ease:'back.out(2)', stagger:0.045}}, {T('D4:20', LEAD)});")
c.sfx(t_as, "whoosh", 0.7)
c.sfx(T("D4:20", LEAD), "hit")
for i, (wid, _) in enumerate(as_rows):
    c.js(slide(f"#as-r{i}", T(wid, LEAD), 36))
    c.sfx(T(wid, LEAD), "pop", 0.8)
c.js(f"tl.fromTo('#as-tg', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.3, ease:'back.out(2.2)'}}, {T('D4:53', LEAD)});",
     rise("#as-more", T("D5:30", LEAD), 10, 0.3),
     f"tl.fromTo('#as-b', {{opacity:0, y:24, scale:0.92}}, {{opacity:1, y:0, scale:1, duration:0.42, ease:'back.out(1.8)', transformOrigin:'0% 50%'}}, {T('D5:36', LEAD)});")
c.sfx(T("D4:53", LEAD), "tick")
c.sfx(T("D5:36", LEAD), "pop")

# ====================================================================================================
# 6. RAWATAN: PSIKOTERAPI -> CBT   (full-bleed; stack left of the speaker)
# ====================================================================================================
c.add(f"""
<div id="tx" class="abs" style="left:30px;top:548px;width:352px;visibility:hidden">
  <span class="chip y solid" id="tx-chip">Rawatan</span>
  <div class="glass mrow" id="tx-r0"><div class="m1" style="font-size:34px">Psikoterapi</div><div class="m2">terapi-terapi tertentu</div></div>
  <div class="glass mrow" id="tx-r1"><div class="m0">Seperti</div><div class="m3">CBT</div>
    <div class="ml" id="tx-l0"><span><b>C</b>ognitive</span></div><div class="ml" id="tx-l1"><span><b>B</b>ehavioural</span></div><div class="ml" id="tx-l2"><span><b>T</b>herapy</span></div></div>
</div>
""")
c.show("#tx", t_tx, t_cbt, fade_out=0.15)
c.js(pop("#tx-chip", t_tx + 0.03), slide("#tx-r0", T("D6:5", LEAD)), slide("#tx-r1", T("D6:9", LEAD)),
     f"tl.fromTo('#tx-r1 .m3', {{scale:0.7}}, {{scale:1, duration:0.4, ease:'back.out(2.4)', transformOrigin:'0% 60%'}}, {T('D6:10', LEAD)});",
     rise("#tx-l0", T("D6:15", LEAD), 8, 0.3), rise("#tx-l1", T("D6:16", LEAD), 8, 0.3), rise("#tx-l2", T("D6:17", LEAD), 8, 0.3))
c.sfx(t_tx, "whoosh", 0.6)
c.sfx(t_tx + 0.03, "pop")
c.sfx(T("D6:5", LEAD), "pop", 0.8)
c.sfx(T("D6:10", LEAD), "hit", 0.8)
for wid in ("D6:15", "D6:16", "D6:17"):
    c.sfx(T(wid, LEAD), "tick", 0.6)

# ====================================================================================================
# 7. CBT: PEMIKIRAN NEGATIF -> ALTERNATIVE THOUGHTS   (split screen)
# ====================================================================================================
c.add(f"""
<div id="cb" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip" id="cb-chip">CBT · kita ajar pesakit</span>
  <div class="abs glass fbox" id="cb-a" style="left:0;top:66px;width:960px;height:100px;font-size:34px"><span>Tindakan tersebut <b style="color:{RED}">tidak sihat</b></span></div>
  <div class="abs glass fbox" id="cb-b0" style="left:0;top:184px;width:318px;font-size:34px">Pemikiran<br>negatif</div>
  <div class="abs" style="left:336px;top:218px">{ARROW.format(id='cb-arrow')}</div>
  <div class="abs fbox yb" id="cb-b1" style="left:418px;top:184px;width:542px">Alternative thoughts<br>yang lebih sihat</div>
  <div class="abs glass fbox" id="cb-c" style="left:0;top:318px;width:960px;height:124px;font-size:34px"><span>Perbuatan menjadi <b>lebih sihat</b><br>pada masa akan datang</span></div>
</div>
""")
c.show("#cb", t_cbt, t_inv, fade_out=0.15)
c.js(pop("#cb-chip", t_cbt + 0.03), rise("#cb-a", T("D6:26", LEAD)),
     rise("#cb-b0", T("D7:3", LEAD)), draw("#cb-arrow", T("D7:5", LEAD)),
     f"tl.fromTo('#cb-b1', {{opacity:0, x:-24, scale:0.9}}, {{opacity:1, x:0, scale:1, duration:0.42, ease:'back.out(1.8)', transformOrigin:'0% 50%'}}, {T('D7:6', LEAD)});",
     f"tl.to('#cb-a', {{opacity:0.55, duration:0.3, ease:'power2.out'}}, {T('D7:3', LEAD)});",
     rise("#cb-c", T("D7:15", LEAD)))
c.sfx(t_cbt, "whoosh", 0.7)
c.sfx(T("D6:26", LEAD), "pop", 0.8)
c.sfx(T("D7:3", LEAD), "pop", 0.8)
c.sfx(T("D7:6", LEAD), "hit", 0.8)
c.sfx(T("D7:15", LEAD), "pop", 0.8)

# ====================================================================================================
# 8. LIBATKAN ORANG SEKELILING   (full-bleed; stack left of the speaker)
# ====================================================================================================
c.add(f"""
<div id="iv" class="abs" style="left:30px;top:548px;width:352px;visibility:hidden">
  <span class="chip solid" id="iv-chip">Rawatan</span>
  <div class="glass krow" id="iv-0"><div class="k0">Kita akan</div><div class="k1 sm">Libatkan orang<br><b>sekeliling</b> dia</div></div>
  <div class="glass krow" id="iv-1"><div class="k0">Remaja</div><div class="k1 sm">tak boleh dia<br><b>sorang</b> je</div></div>
  <div class="mnote" id="iv-note">bukan <b>individualis</b></div>
</div>
""")
c.show("#iv", t_inv, t_w2, fade_out=0)
c.js(pop("#iv-chip", t_inv + 0.03), slide("#iv-0", T("D8:6", LEAD)), slide("#iv-1", T("D8:12", LEAD)),
     f"tl.fromTo('#iv-note', {{opacity:0, y:-14}}, {{opacity:1, y:0, duration:0.38, ease:'back.out(1.8)'}}, {T('D8:22', LEAD)});")
c.sfx(t_inv, "whoosh", 0.6)
c.sfx(T("D8:6", LEAD), "pop")
c.sfx(T("D8:12", LEAD), "pop", 0.8)
c.sfx(T("D8:22", LEAD), "tick")

# ====================================================================================================
# 9. KESELURUHAN STRUKTUR   (studio wide in a framed window; diagram below)
# ====================================================================================================
eco = [("D9:1", "Ibu bapa"), ("D9:3", "Kawan-kawan dia"), ("D9:5", "Organisasi sekolah")]
ECO_Y = (107, 217, 327)
c.add(f"""
<div id="eco" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip" id="eco-chip">Keseluruhan struktur</span>
  <svg class="abs" style="left:0;top:0" width="960" height="480" viewBox="0 0 960 480">
    {''.join(f'<path id="eco-p{i}" d="M300 217 C 366 217, 354 {y}, 420 {y}" fill="none" stroke="{CYAN}" stroke-width="5" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>' for i, y in enumerate(ECO_Y))}
  </svg>
  <div class="abs enode" id="eco-n" style="left:0;top:157px;width:300px">REMAJA</div>
  {''.join(f'<div class="abs glass rrow" id="eco-r{i}" style="left:420px;top:{y - 43}px;width:540px;font-size:33px"><i></i>{txt}</div>' for i, ((_, txt), y) in enumerate(zip(eco, ECO_Y)))}
  <div class="abs glass estrip" id="eco-s" style="left:0;top:394px;width:960px">Itu antara <b>kepentingan rawatan</b></div>
</div>
""", f"""
.enode{{height:120px;border-radius:28px;background:{YELLOW};color:{INK};font-weight:800;font-size:52px;letter-spacing:.02em;display:flex;align-items:center;justify-content:center;box-shadow:0 14px 36px rgba(2,6,16,.45);opacity:0;}}
.estrip{{height:78px;border-radius:22px;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:32px;opacity:0;white-space:nowrap;}}
.estrip b{{color:{YELLOW};font-weight:800;margin-left:.3em;}}
""")
c.show("#eco", t_w2, t_imp, fade_out=0)
c.js(pop("#eco-chip", t_w2 + 0.03),
     f"tl.fromTo('#eco-n', {{opacity:0, scale:0.7}}, {{opacity:1, scale:1, duration:0.4, ease:'back.out(2)'}}, {qf(t_w2 + 0.06)});",
     rise("#eco-s", T("D9:13", LEAD), 16, 0.35))
c.sfx(t_w2, "whoosh", 0.7)
c.sfx(t_w2 + 0.06, "hit", 0.8)
for i, (wid, _) in enumerate(eco):
    c.js(draw(f"#eco-p{i}", T(wid, LEAD), 0.34), slide(f"#eco-r{i}", T(wid, LEAD) + 0.1, 36))
    c.sfx(T(wid, LEAD) + 0.1, "pop", 0.8)
c.sfx(T("D9:13", LEAD), "tick", 0.7)

# ====================================================================================================
# 10. PENTING KEPADA IBU BAPA: TIDAK DIRAWAT -> KOMPLIKASI -> BAWA KE DEWASA   (same window)
# ====================================================================================================
c.add(f"""
<div id="im" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip y" id="im-chip">Penting kepada ibu bapa</span>
  <div class="abs glass fbox" id="im-b0" style="left:0;top:74px;width:330px;font-size:34px">Gejala<br>tidak dirawat</div>
  <div class="abs" style="left:348px;top:108px">{ARROW.format(id='im-arrow')}</div>
  <div class="abs fbox yb" id="im-b1" style="left:430px;top:74px;width:530px;font-size:38px">Komplikasi<br>lebih berbahaya</div>
  <svg class="abs" style="left:0;top:250px" width="960" height="60" viewBox="0 0 960 60">
    <path d="M40 30H920" fill="none" stroke="rgba(255,255,255,.2)" stroke-width="6" stroke-linecap="round"/>
    <path id="im-line" d="M40 30H920" fill="none" stroke="{CYAN}" stroke-width="6" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>
  </svg>
  <i class="abs tdot" id="im-d0" style="left:22px;top:262px"></i>
  <i class="abs tdot ye" id="im-d1" style="left:902px;top:262px"></i>
  <div class="abs tlab" id="im-l0" style="left:0;top:318px">Kanak-kanak</div>
  <div class="abs tlab ye" id="im-l1" style="right:0;top:318px;text-align:right">Dewasa</div>
  <div class="abs psub" id="im-mid" style="left:0;top:398px;width:960px;text-align:center;font-size:30px">boleh bawa kepada dewasa nanti</div>
</div>
""", f"""
.tdot{{width:36px;height:36px;border-radius:50%;background:{CYAN};box-shadow:0 0 0 8px rgba(45,212,240,.22);opacity:0;}}
.tdot.ye{{background:{YELLOW};box-shadow:0 0 0 8px rgba(255,203,69,.22);}}
.tlab{{font-weight:800;font-size:44px;letter-spacing:-.02em;white-space:nowrap;opacity:0;}} .tlab.ye{{color:{YELLOW};}}
""")
c.show("#im", t_imp, t_fin + 0.05, fade_out=0)
c.js(pop("#im-chip", t_imp + 0.03), rise("#im-b0", T("D9:31", LEAD)), draw("#im-arrow", T("D9:35", LEAD)),
     f"tl.fromTo('#im-b1', {{opacity:0, x:-24, scale:0.9}}, {{opacity:1, x:0, scale:1, duration:0.42, ease:'back.out(1.8)', transformOrigin:'0% 50%'}}, {T('D9:38', LEAD)});",
     pop("#im-d0", T("D9:43", LEAD)), rise("#im-l0", T("D9:43", LEAD), 14, 0.3),
     draw("#im-line", T("D9:45", LEAD), 0.9),
     pop("#im-d1", T("D9:48", LEAD)), rise("#im-l1", T("D9:48", LEAD), 14, 0.3), rise("#im-mid", T("D9:48", LEAD) + 0.2, 10, 0.3))
c.sfx(t_imp, "whoosh", 0.6)
c.sfx(T("D9:31", LEAD), "pop", 0.8)
c.sfx(T("D9:38", LEAD), "hit", 0.8)
c.sfx(T("D9:43", LEAD), "pop", 0.7)
c.sfx(T("D9:48", LEAD), "pop", 0.8)

# ====================================================================================================
# 11. END CARD   (full screen over the held last frame; his own words)
# ====================================================================================================
c.add(f"""
<div id="fin" class="abs" style="inset:0;visibility:hidden">
  <div class="abs" style="left:60px;top:390px"><span class="chip" id="fin-chip">Jadi…</span></div>
  <div class="abs fbig" id="fin-0" style="left:60px;top:480px">Penting kepada</div>
  <div class="abs fbig" id="fin-1" style="left:60px;top:600px">ibu bapa</div>
  <div class="abs fser" id="fin-2" style="left:56px;top:736px">untuk aware.</div>
  <i class="abs" id="fin-bar" style="left:60px;top:920px;width:560px;height:9px;border-radius:5px;background:{YELLOW};transform-origin:left center"></i>
  <div class="abs fsub" id="fin-3" style="left:60px;top:980px">Jika gejala-gejala ini tidak dirawat,<br>ia boleh bawa kepada <b>dewasa</b>.</div>
  <div class="abs" id="fin-by" style="left:60px;top:1240px;width:960px;display:flex;align-items:center;gap:20px">
    <img src="avatar_end.jpg" class="ava" style="width:84px;height:84px" alt="" />
    <div><div class="by2" style="font-size:40px">Dr Azren <span style="font-size:30px">· Doktor Psikiatri</span></div><div class="credit" style="font-size:22px;margin-top:4px">Sumber: Assalamualaikum · TV AlHijrah</div></div>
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
