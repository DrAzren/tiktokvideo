"""TVALHIJRAH_SHORT_03 storyboard — builds comp/index.html.

"Apa faktor seseorang mudah cederakan diri?": statistik -> trauma -> kesihatan mental / neuroperkembangan
(ADHD, autism) -> "kena tengok dulu mana satu punca dia".
Every graphic is anchored to the word it illustrates (ids are 'ISLAND:index' from aligned.json).

Dr Azren wears a lapel mic here and talks with both hands (source y 480-640): split screens use the
"splitb" layouts (face higher in the window) and the side stacks stop above the hands.

    python storyboard.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "pipeline"))
from kit import CYAN, INK, LAYOUTS, MUTED, RED, SERIF, WHITE, YELLOW, Comp, qf  # noqa: E402

c = Comp(HERE, "tvah-s03")
for f in ("face_host.json", "face_dr1.json"):
    c.face_track(f)
c.network(seed=31)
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


# ---- beats (cut time). Camera changes are the first frame of the new shot in cut.mp4. ----------------
t_win = qf(1.1)                              # the hook title holds the first second on its own
t_wide = src_frame(26351)                    # 878.37 s: host single -> studio wide
t_ans = rng_out("D1:3")                      # Dr Azren starts answering, still on the wide
t_dr = src_frame(26889)                      # 896.30 s: wide -> Dr Azren single
t_fk = rng_out("D2:0")                       # "Antara faktor-faktor ..."
t_tr = rng_out("D2:16")                      # "trauma pada masa lalu"                 -> split
t_mh = rng_out("D3:0")                       # "mungkin mereka ni mengalami masalah kesihatan mental"  -> full
t_au = rng_out("D4:0")                       # "Ataupun autism ni"                    -> split
t_look = rng_out("D5:0")                     # "Jadi kita kena tengok dulu"            -> close
t_stmt = rng_out("D5:23")                    # "Sebab orang yang trauma tak semestinya ..."  -> full-screen statement
t_cause = rng_out("D5:40")                   # "Boleh jadi disebabkan oleh ..."        -> split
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


keys = [(0, "off", "cut"), (t_win, "qh", "cut"), (t_wide, "qwide", "cut"), (t_dr, "med", "cut")]
alternate(keys, t_dr, t_tr, "med", "med2")
keys.append((t_tr, "splitb", "cut"))
alternate(keys, t_tr, t_mh, "splitb", "splitb2")
keys.append((t_mh, "med", "cut"))
alternate(keys, t_mh, t_au, "med", "med2")
keys.append((t_au, "splitb", "cut"))
alternate(keys, t_au, t_look, "splitb", "splitb2")
keys += [(t_look, "close", "cut"), (t_stmt, "off", "cut"), (t_cause, "offsb", "cut"), (t_cause + F1, "splitb", "glide", 0.45)]
alternate(keys, t_cause + 0.5, t_fin, "splitb", "splitb2")
keys.append((t_fin, "offsb", "glide", 0.35))
c.cam(keys)
c.js(f"tl.fromTo('#win', {{opacity:0}}, {{opacity:1, duration:0.35, ease:'power2.out'}}, {t_win});")

# the station's topic bug sits at source x 1267-1710: where does its left edge land in the full-bleed layouts?
worst = 9999
for i, k in enumerate(keys):
    if k[1] in ("med", "med2", "close"):
        t1 = keys[i + 1][0] if i + 1 < len(keys) else END
        t = k[0]
        while t < t1:
            fx = c.face(t)[0]
            L = LAYOUTS[k[1]]
            worst = min(worst, L["face"][0] + (1267 - fx) * L["s"] * 1.035)
            t += 0.1
print(f"topic bug: left edge never left of canvas x = {worst:.0f} (frame is 1080 wide)")

# ---- captions -------------------------------------------------------------------------------------------
# "dan statistik" straddles the cut to his single: both words go to the new shot's caption position, so the
# question-card page is gone before the cut (a page never ends sooner than 0.12 s after its last word starts)
t_capdr = min(t_dr, c.w("D1:7")["start"] - 0.001)
Y, C = "y", "c"
marks = {
    "H1:8": Y, "H1:17": Y, "H1:18": Y,
    "D1:6": C, "D1:8": C, "D1:18": Y, "D1:19": Y, "D1:20": Y, "D1:23": Y,
    "D2:1": C, "D2:7": Y, "D2:16": "bar", "D2:32": Y, "D2:38": Y,
    "D2b:1": Y, "D2b:11": C, "D2b:14": C, "D2b:15": C, "D2b:27": Y, "D2b:28": Y, "D2b:33": C,
    "D3:5": Y, "D3:6": Y, "D3:10": C, "D3:12": C, "D3:15": Y, "D3:20": C, "D3:22": "bar", "D3:31": Y, "D3:32": Y, "D3:33": Y,
    "D3:43": C, "D3:44": C,
    "D4:2": "bar", "D4:6": Y, "D4:7": Y, "D4:26": Y, "D4:32": C, "D4:33": C,
    "D4b:4": Y, "D4b:11": C, "D4b:12": C,
    "D5:7": Y, "D5:15": C, "D5:16": C, "D5:21": Y, "D5:22": Y,
    "D5:45": Y, "D5:49": C, "D5:50": C, "D5:54": Y, "D5:55": Y, "D5:60": C, "D5:61": C,
}
pages = c.captions(
    spans=[(0, t_capdr, "q"), (t_capdr, t_tr, "top"), (t_tr, t_mh, "seam"), (t_mh, t_au, "top"), (t_au, t_look, "seam"),
           (t_look, t_stmt, "top"), (t_stmt, t_cause, None), (t_cause, t_fin, "seam"), (t_fin, END, None)],
    marks=marks,
    breaks={"H1:14", "D1:3", "D1:10", "D1:15", "D1:18", "D1:20", "D2:0", "D2:8", "D2:13", "D2:16", "D2:26", "D2:30", "D2:34",
            "D2b:0", "D2b:3", "D2b:12", "D2b:20", "D2b:25", "D2b:30", "D2b:32", "D3:4", "D3:9", "D3:13", "D3:16", "D3:21",
            "D3:23", "D3:27", "D3:31", "D3:34", "D3:39", "D3:42", "D4:0", "D4:8", "D4:12", "D4:15", "D4:20", "D4:27", "D4:32",
            "D4b:0", "D4b:5", "D4b:8", "D4b:11", "D5:0", "D5:5", "D5:9", "D5:15", "D5:18", "D5:40", "D5:44", "D5:47", "D5:52",
            "D5:56", "D5:59"},
)

# ====================================================================================================
# 1. QUESTION CARD  (hook title -> framed window: host single, then the studio wide)
# ====================================================================================================
c.add(f"""
<div id="qc" class="abs" style="inset:0;visibility:hidden">
  <div id="qc-top" class="abs" style="left:60px;top:176px;width:960px;display:flex;justify-content:space-between;align-items:center">
    <span class="chip">Soalan 03</span><span class="credit">Assalamualaikum · TV AlHijrah</span>
  </div>
  <div id="qc-title" class="abs" style="left:60px;top:254px;width:960px;transform-origin:0% 50%">
    <div class="qt1">Apa faktor</div>
    <div class="qt1">seseorang mudah</div>
    <div class="qt2"><span class="qhl" id="qc-hl">cederakan diri<i id="qc-ul"></i></span><span class="qm">?</span></div>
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
    f"tl.fromTo('#qc-ul', {{scaleX:0}}, {{scaleX:1, duration:0.45, ease:'power3.out'}}, {T('H1:17', LEAD)});",
    f"tl.fromTo('#qc-hl', {{scale:1}}, {{scale:1.07, duration:0.16, ease:'power2.out', yoyo:true, repeat:1, transformOrigin:'50% 80%'}}, {T('H1:17', LEAD)});",
    f"tl.to('#qc-host', {{opacity:1, duration:0.25, ease:'power2.out'}}, {qf(t_win + 0.45)});",
    f"tl.set('#qc-host', {{opacity:0}}, {t_wide});",
    # hand over to the answer: the card clears upward as the picture cuts to Dr Azren
    f"tl.to('#qc-top, #qc-title', {{y:-70, opacity:0, duration:0.36, ease:'power3.in', stagger:0.04}}, {qf(t_dr - 0.62)});",
)
c.sfx(t_lift, "whoosh", 0.7)
c.sfx(T("H1:17", LEAD), "tick")
c.sfx(t_dr - 0.4, "whoosh")

# ====================================================================================================
# 2. NAME LOWER-THIRD + WHO IT AFFECTS   (left of the speaker)
# ====================================================================================================
c.add(f"""
<div id="lt" class="abs" style="left:56px;top:1330px;visibility:hidden">
  <div class="lt-clip"><div id="lt-in" class="lt-in"><i></i><div><div class="lt1">DR AZREN</div><div class="lt2">Doktor Psikiatri</div><div class="lt3">Mental Health Advocate</div></div></div></div>
</div>
<div id="ds" class="abs" style="left:30px;top:548px;width:352px;visibility:hidden">
  <span class="chip solid" id="ds-chip">Statistik</span>
  <div class="dhead" id="ds-h">Kebanyakan di kalangan</div>
  {''.join(f'<div class="glass drow" id="ds-r{i}"><i></i>{txt}</div>' for i, txt in enumerate(("Young adults", "Remaja", "Kanak-kanak")))}
</div>
<div id="fk" class="abs" style="left:30px;top:548px;width:352px;visibility:hidden">
  <span class="chip y solid" id="fk-chip">Faktor-faktor</span>
  <div class="glass fkc" id="fk-c">Apa yang<br><b>mencenderungkan</b><br>mereka?</div>
</div>
""", f"""
.lt-clip{{overflow:hidden;border-radius:18px;}}
.lt-in{{display:flex;align-items:stretch;gap:18px;padding:16px 28px 16px 0;background:rgba(7,18,38,.88);border-radius:18px;}}
.lt-in i{{width:9px;border-radius:5px;background:{CYAN};margin-left:0;}}
.lt1{{font-weight:800;font-size:46px;letter-spacing:.02em;line-height:1;}}
.lt2{{font-weight:700;font-size:28px;letter-spacing:.1em;text-transform:uppercase;color:{CYAN};margin-top:8px;}}
.lt3{{font-weight:700;font-size:24px;letter-spacing:.04em;color:{MUTED};margin-top:4px;}}
.dhead{{margin-top:12px;display:inline-block;padding:8px 14px;border-radius:12px;background:rgba(7,18,38,.84);font-weight:700;font-size:24px;color:{MUTED};opacity:0;white-space:nowrap;}}
.drow{{display:flex;align-items:center;gap:13px;margin-top:11px;padding:15px 16px;border-radius:20px;font-weight:800;font-size:32px;letter-spacing:-.01em;opacity:0;white-space:nowrap;}}
.drow i{{flex:none;width:16px;height:16px;border-radius:50%;background:{CYAN};}}
.fkc{{margin-top:12px;padding:16px 18px;border-radius:20px;font-weight:700;font-size:30px;line-height:1.2;opacity:0;}}
.fkc b{{font-weight:800;color:{YELLOW};}}
#ds-chip, #fk-chip{{opacity:0;}}
""")
c.show("#lt", t_dr + 0.6, T("D1:18") + 0.75, fade_out=0)
c.js(f"tl.fromTo('#lt-in', {{xPercent:-104}}, {{xPercent:0, duration:0.55, ease:'power3.out'}}, {qf(t_dr + 0.6)});",
     f"tl.to('#lt-in', {{xPercent:-104, duration:0.4, ease:'power3.in'}}, {qf(T('D1:18') + 0.3)});")
c.show("#ds", t_dr + 0.15, t_fk, fade_out=0.2)
c.js(pop("#ds-chip", t_dr + 0.15), rise("#ds-h", T("D1:10", LEAD), 10, 0.3))
c.sfx(t_dr + 0.15, "pop")
for i, wid in enumerate(("D1:18", "D1:20", "D1:23")):
    c.js(slide(f"#ds-r{i}", T(wid, LEAD)))
    c.sfx(T(wid, LEAD), "pop", 0.8)
c.show("#fk", T("D2:1", LEAD), t_tr, fade_out=0.15)
c.js(pop("#fk-chip", T("D2:1", LEAD)), slide("#fk-c", T("D2:7", LEAD)))
c.sfx(T("D2:1", LEAD), "pop")
c.sfx(T("D2:7", LEAD), "tick", 0.7)

# ====================================================================================================
# 3. FAKTOR 01: TRAUMA   (split screen: speaker above, panel below)
# ====================================================================================================
ARROW = ('<svg width="64" height="44" viewBox="0 0 64 44"><path id="{id}" d="M4 22H54M38 6l16 16-16 16" fill="none" stroke="' + WHITE +
         '" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>')
tr_rows = [("D2:30", "Keluarga kucar-kacir"), ("D2:35", "Ibu ayah bercerai-berai"), ("D2b:1", "Penderaan")]
c.add(f"""
<div id="tr" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip y" id="tr-chip">Faktor 01</span>
  <div class="abs pbig ye" id="tr-big" style="left:0;top:64px">{''.join(f'<span>{ch}</span>' for ch in 'TRAUMA')}</div>
  <div class="abs psub" id="tr-sub" style="left:4px;top:170px">pada masa lalu</div>
  {''.join(f'<div class="abs glass rrow" id="tr-r{i}" style="left:420px;top:{i * 98}px;width:540px"><i></i>{txt}</div>' for i, (_, txt) in enumerate(tr_rows))}
  <div class="abs glass fbox" id="tr-b0" style="left:0;top:318px;width:306px">Tak tahu tempat<br>nak meluah</div>
  <div class="abs glass fbox" id="tr-b1" style="left:322px;top:318px;width:232px">Tak ada<br>safe space</div>
  <div class="abs" style="left:570px;top:352px">{ARROW.format(id='tr-arrow')}</div>
  <div class="abs fbox yb" id="tr-b2" style="left:650px;top:318px;width:310px">Kesakitan<br>fizikal</div>
</div>
""", f"""
.pbig{{font-weight:800;font-size:92px;line-height:1;letter-spacing:.005em;color:{CYAN};white-space:nowrap;}}
.pbig.ye{{color:{YELLOW};}}
.pbig span{{display:inline-block;opacity:0;}}
.psub{{font-weight:700;font-size:32px;color:{MUTED};opacity:0;white-space:nowrap;}}
.rrow{{display:flex;align-items:center;gap:15px;height:86px;padding:0 22px;border-radius:22px;font-weight:800;font-size:32px;letter-spacing:-.01em;opacity:0;white-space:nowrap;}}
.rrow i{{flex:none;width:16px;height:16px;border-radius:50%;background:{CYAN};}}
.fbox{{height:116px;padding:0 22px;border-radius:22px;display:flex;align-items:center;font-weight:800;font-size:30px;line-height:1.16;opacity:0;white-space:nowrap;}}
.fbox.yb{{background:{YELLOW};color:{INK};font-size:38px;line-height:1.08;box-shadow:0 14px 36px rgba(2,6,16,.45);}}
#tr-chip, #au-chip, #cz-chip{{opacity:0;}}
""")
c.show("#tr", t_tr, t_mh, fade_out=0.15)
c.js(pop("#tr-chip", t_tr + 0.03),
     f"tl.fromTo('#tr-big span', {{opacity:0, y:40, scale:0.7}}, {{opacity:1, y:0, scale:1, duration:0.4, ease:'back.out(2)', stagger:0.045}}, {qf(t_tr + 0.03)});",
     rise("#tr-sub", T("D2:17", LEAD), 10, 0.3))
c.sfx(t_tr, "whoosh", 0.7)
c.sfx(t_tr + 0.05, "hit")
for i, (wid, _) in enumerate(tr_rows):
    c.js(slide(f"#tr-r{i}", T(wid, LEAD), 36))
    c.sfx(T(wid, LEAD), "pop", 0.8)
c.js(f"tl.to('#tr .rrow', {{opacity:0.55, duration:0.3, ease:'power2.out'}}, {T('D2b:3', LEAD)});",
     rise("#tr-b0", T("D2b:5", LEAD)), rise("#tr-b1", T("D2b:12", LEAD)),
     f"tl.to('#tr-arrow', {{strokeDashoffset:0, duration:0.4, ease:'power3.out'}}, {T('D2b:25', LEAD)});",
     f"tl.fromTo('#tr-b2', {{opacity:0, x:-24, scale:0.9}}, {{opacity:1, x:0, scale:1, duration:0.42, ease:'back.out(1.8)', transformOrigin:'0% 50%'}}, {T('D2b:27', LEAD)});")
c.sfx(T("D2b:5", LEAD), "pop", 0.8)
c.sfx(T("D2b:12", LEAD), "pop", 0.8)
c.sfx(T("D2b:27", LEAD), "hit", 0.8)

# ====================================================================================================
# 4. FAKTOR 02: KESIHATAN MENTAL / NEUROPERKEMBANGAN / ADHD   (full-bleed; stack left of the speaker)
# ====================================================================================================
c.add(f"""
<div id="mh" class="abs" style="left:30px;top:470px;width:352px;visibility:hidden">
  <span class="chip y solid" id="mh-chip">Faktor 02</span>
  <div class="glass mrow" id="mh-r0"><div class="m1">Kesihatan mental</div><div class="m2"><span id="mh-s0">depression</span><span id="mh-s1"> · anxiety</span></div></div>
  <div class="glass mrow" id="mh-r1"><div class="m1">Neuroperkembangan</div><div class="m2 ser" id="mh-s2">neurodevelopmental</div></div>
  <div class="glass mrow" id="mh-r2"><div class="m0">Contohnya</div><div class="m3">ADHD</div>
    <div class="ml" id="mh-l0"><i></i>Sukar kawal emosi</div><div class="ml" id="mh-l1"><i></i>Impulsiviti</div><div class="ml" id="mh-l2"><i></i>Hiperaktif</div></div>
  <div class="mnote" id="mh-note">→ alihkan <b>perhatian</b></div>
</div>
""", f"""
.mrow{{margin-top:11px;padding:12px 15px 13px;border-radius:20px;opacity:0;}}
.m0{{font-weight:700;font-size:20px;letter-spacing:.1em;text-transform:uppercase;color:{MUTED};}}
.m1{{font-weight:800;font-size:28px;line-height:1.12;letter-spacing:-.01em;white-space:nowrap;}}
.m2{{font-weight:700;font-size:22px;color:{MUTED};margin-top:3px;white-space:nowrap;}} .m2 span{{opacity:0;}}
.m2.ser{{font-family:{SERIF};font-style:italic;font-weight:400;font-size:29px;color:{CYAN};opacity:0;line-height:1.05;}}
.m3{{font-weight:800;font-size:46px;line-height:1.05;color:{CYAN};letter-spacing:.01em;}}
.ml{{display:flex;align-items:center;gap:10px;font-weight:700;font-size:25px;margin-top:6px;opacity:0;white-space:nowrap;}}
.ml i{{flex:none;width:11px;height:11px;border-radius:50%;background:{YELLOW};}}
.mnote{{margin-top:13px;display:inline-block;padding:10px 16px;border-radius:16px;background:{YELLOW};color:{INK};font-weight:800;font-size:27px;opacity:0;box-shadow:0 10px 26px rgba(2,6,16,.4);white-space:nowrap;}}
.mnote b{{font-family:{SERIF};font-style:italic;font-weight:400;font-size:34px;}}
#mh-chip{{opacity:0;}}
""")
c.show("#mh", t_mh, t_au, fade_out=0.15)
c.js(pop("#mh-chip", t_mh + 0.03),
     slide("#mh-r0", T("D3:4", LEAD)), rise("#mh-s0", T("D3:10", LEAD), 8, 0.3), rise("#mh-s1", T("D3:12", LEAD), 8, 0.3),
     slide("#mh-r1", T("D3:15", LEAD)), rise("#mh-s2", T("D3:20", LEAD), 8, 0.3),
     slide("#mh-r2", T("D3:21", LEAD)),
     f"tl.fromTo('#mh-r2 .m3', {{scale:0.7}}, {{scale:1, duration:0.4, ease:'back.out(2.4)', transformOrigin:'0% 60%'}}, {T('D3:22', LEAD)});",
     f"tl.to('#mh-r0, #mh-r1', {{opacity:0.6, duration:0.3, ease:'power2.out'}}, {T('D3:23', LEAD)});",
     rise("#mh-l0", T("D3:26", LEAD), 8, 0.3), rise("#mh-l1", T("D3:32", LEAD), 8, 0.3), rise("#mh-l2", T("D3:33", LEAD), 8, 0.3),
     f"tl.fromTo('#mh-note', {{opacity:0, y:-14}}, {{opacity:1, y:0, duration:0.38, ease:'back.out(1.8)'}}, {T('D3:43', LEAD)});")
c.sfx(t_mh, "whoosh", 0.7)
c.sfx(t_mh + 0.03, "pop")
for wid, g in (("D3:4", 0.8), ("D3:15", 0.8), ("D3:22", 1.0), ("D3:32", 0.6), ("D3:33", 0.6)):
    c.sfx(T(wid, LEAD), "pop", g)
c.sfx(T("D3:43", LEAD), "tick")

# ====================================================================================================
# 5. AUTISM   (split screen)
# ====================================================================================================
au_rows = [("D4:6", "Sensory overload"), ("D4:24", "Sukar berkomunikasi"), ("D4:32", "Perubahan rutin")]
c.add(f"""
<div id="au" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip" id="au-chip" style="font-size:23px">Neuroperkembangan</span>
  <div class="abs pbig" id="au-big" style="left:0;top:64px">{''.join(f'<span>{ch}</span>' for ch in 'AUTISM')}</div>
  {''.join(f'<div class="abs glass rrow" id="au-r{i}" style="left:420px;top:{i * 98}px;width:540px"><i></i>{txt}</div>' for i, (_, txt) in enumerate(au_rows))}
  <div class="abs glass fbox" id="au-b0" style="left:0;top:318px;width:400px;font-size:34px"><span>Distress yang<br><b style="color:{RED}">sangat kuat</b></span></div>
  <div class="abs" style="left:416px;top:352px">{ARROW.format(id='au-arrow')}</div>
  <div class="abs fbox yb" id="au-b2" style="left:496px;top:318px;width:464px;font-size:44px">Kesakitan fizikal</div>
</div>
""")
c.show("#au", t_au, t_look, fade_out=0.15)
c.js(pop("#au-chip", t_au + 0.03),
     f"tl.fromTo('#au-big span', {{opacity:0, y:40, scale:0.7}}, {{opacity:1, y:0, scale:1, duration:0.4, ease:'back.out(2)', stagger:0.045}}, {T('D4:2', LEAD)});")
c.sfx(t_au, "whoosh", 0.7)
c.sfx(T("D4:2", LEAD), "hit")
for i, (wid, _) in enumerate(au_rows):
    c.js(slide(f"#au-r{i}", T(wid, LEAD), 36))
    c.sfx(T(wid, LEAD), "pop", 0.8)
c.js(f"tl.to('#au .rrow', {{opacity:0.55, duration:0.3, ease:'power2.out'}}, {T('D4b:1', LEAD)});",
     rise("#au-b0", T("D4b:4", LEAD)),
     f"tl.to('#au-arrow', {{strokeDashoffset:0, duration:0.4, ease:'power3.out'}}, {T('D4b:9', LEAD)});",
     f"tl.fromTo('#au-b2', {{opacity:0, x:-24, scale:0.9}}, {{opacity:1, x:0, scale:1, duration:0.42, ease:'back.out(1.8)', transformOrigin:'0% 50%'}}, {T('D4b:11', LEAD)});")
c.sfx(T("D4b:4", LEAD), "pop")
c.sfx(T("D4b:11", LEAD), "hit", 0.8)

# ====================================================================================================
# 6. "KENA TENGOK DULU MANA SATU PUNCA DIA"   (close-up; a short stack left of the speaker)
# ====================================================================================================
c.add(f"""
<div id="lk" class="abs" style="left:30px;top:566px;width:312px;visibility:hidden">
  <div class="glass krow" id="lk-0"><div class="k0">Kena tengok dulu</div><div class="k1">Mana satu<br><b>punca</b> dia?</div></div>
  <div class="glass krow" id="lk-1"><div class="k0">Non-suicidal self-injury</div><div class="k1 sm">bukan <b>trauma</b><br>semata-mata</div></div>
</div>
""", f"""
.krow{{margin-top:12px;padding:13px 15px 15px;border-radius:20px;opacity:0;}}
.k0{{font-weight:700;font-size:20px;letter-spacing:.02em;color:{MUTED};white-space:nowrap;}}
.k1{{font-weight:800;font-size:37px;line-height:1.1;letter-spacing:-.015em;margin-top:4px;white-space:nowrap;}} .k1.sm{{font-size:32px;}}
.k1 b{{color:{YELLOW};font-weight:800;}}
""")
c.show("#lk", T("D5:3", LEAD), t_stmt, fade_out=0)
c.js(slide("#lk-0", T("D5:3", LEAD)), slide("#lk-1", T("D5:18", LEAD)))
c.sfx(t_look, "whoosh", 0.6)
c.sfx(T("D5:3", LEAD), "pop")
c.sfx(T("D5:18", LEAD), "pop", 0.8)

# ====================================================================================================
# 7. "TAK SEMESTINYA"   (full screen; the type is the subtitle, his words in order)
# ====================================================================================================
sm = [("a0", "D5:24", "s0", 300, "Orang yang"), ("a1", "D5:26", "s1 ye", 356, "TRAUMA"), ("a2", "D5:27", "s2", 510, "tak semestinya"),
      ("a3", "D5:29", "s3 cy", 622, "akan self-injury."),
      ("b0", "D5:31", "s0", 850, "Orang yang"), ("b1", "D5:33", "s1 cy b1", 906, "SELF-INJURY"), ("b2", "D5:34", "s2", 1044, "pun tak semestinya"),
      ("b3", "D5:37", "s0", 1170, "disebabkan oleh"), ("b4", "D5:39", "s3 ye", 1226, "trauma.")]
c.add(f"""
<div id="sm" class="abs" style="inset:0;visibility:hidden">
  {''.join(f'<div class="abs {cls}" id="sm-{k}" style="left:60px;top:{top}px">{txt}</div>' for k, _, cls, top, txt in sm)}
  <i class="abs" id="sm-rule" style="left:60px;top:790px;width:960px;height:3px;background:rgba(255,255,255,.22);transform-origin:left center"></i>
</div>
""", f"""
#sm .s0{{font-weight:700;font-size:50px;color:{MUTED};opacity:0;white-space:nowrap;}}
#sm .s1{{font-weight:800;font-size:150px;line-height:1;letter-spacing:-.02em;opacity:0;white-space:nowrap;}} #sm .b1{{font-size:124px;top:912px;}}
#sm .s2{{font-family:{SERIF};font-style:italic;font-size:104px;line-height:1.05;color:{WHITE};opacity:0;white-space:nowrap;}}
#sm .s3{{font-weight:800;font-size:104px;line-height:1.05;letter-spacing:-.03em;opacity:0;white-space:nowrap;}}
.ye{{color:{YELLOW};}} .cy{{color:{CYAN};}}
""")
c.show("#sm", t_stmt, t_cause + 0.05, fade_out=0)
for k, wid, _, _, _ in sm:
    c.js(rise(f"#sm-{k}", max(t_stmt, T(wid, LEAD)), 44))
c.js(f"tl.fromTo('#sm-rule', {{scaleX:0}}, {{scaleX:1, duration:0.5, ease:'power3.inOut'}}, {T('D5:31', 0.3)});",
     f"tl.to('#sm > *', {{y:-60, opacity:0, duration:0.24, ease:'power2.in'}}, {qf(t_cause - 0.3)});")
c.sfx(t_stmt, "whoosh")
c.sfx(T("D5:26", LEAD), "hit")
c.sfx(T("D5:33", LEAD), "hit", 0.9)
c.sfx(T("D5:39", LEAD), "pop")
c.sfx(t_cause, "whoosh", 0.8)

# ====================================================================================================
# 8. "BOLEH JADI DISEBABKAN OLEH ..."   (split screen)
# ====================================================================================================
cz = [("D5:44", "Masalah", "neuroperkembangan"), ("D5:48", "Masalah", "kesihatan mental"),
      ("D5:52", "Cara nak", "alihkan perhatian"), ("D5:56", "Kesukaran", "mengawal emosi")]
c.add(f"""
<div id="cz" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip y" id="cz-chip">Boleh jadi disebabkan oleh</span>
  {''.join(f'<div class="abs glass zc" id="cz-{i}" style="left:{(i % 2) * 490}px;top:{72 + (i // 2) * 186}px"><span class="zn">{i + 1}</span><div><div class="z0">{a}</div><div class="z1">{b}</div></div></div>' for i, (_, a, b) in enumerate(cz))}
</div>
""", f"""
.zc{{width:470px;height:168px;padding:0 20px;border-radius:24px;display:flex;align-items:center;gap:16px;opacity:0;}}
.zn{{flex:none;width:50px;height:50px;border-radius:15px;background:{CYAN};color:{INK};font-weight:800;font-size:26px;display:flex;align-items:center;justify-content:center;}}
.z0{{font-weight:700;font-size:27px;color:{MUTED};white-space:nowrap;}}
.z1{{font-weight:800;font-size:35px;line-height:1.12;letter-spacing:-.02em;white-space:nowrap;}}
""")
c.show("#cz", t_cause + 0.3, t_fin + 0.3, fade_out=0.3)
c.js(pop("#cz-chip", t_cause + 0.35))
for i, (wid, _, _) in enumerate(cz):
    t = max(t_cause + 0.5, T(wid, LEAD))
    c.js(rise(f"#cz-{i}", t))
    c.sfx(t, "pop", 0.8)

# ====================================================================================================
# 9. END CARD   (full screen over the held last frame; his own sentence, word for word)
# ====================================================================================================
c.add(f"""
<div id="fin" class="abs" style="inset:0;visibility:hidden">
  <div class="abs" style="left:60px;top:390px"><span class="chip" id="fin-chip">Jadi…</span></div>
  <div class="abs fbig" id="fin-0" style="left:60px;top:480px">Kita kena</div>
  <div class="abs fbig" id="fin-1" style="left:60px;top:600px">tengok dulu</div>
  <div class="abs fser" id="fin-2" style="left:56px;top:736px">mana satu</div>
  <div class="abs fser" id="fin-3" style="left:56px;top:886px">punca dia.</div>
  <i class="abs" id="fin-bar" style="left:60px;top:1070px;width:560px;height:9px;border-radius:5px;background:{YELLOW};transform-origin:left center"></i>
  <div class="abs" id="fin-by" style="left:60px;top:1240px;width:960px;display:flex;align-items:center;gap:20px">
    <img src="avatar_end.jpg" class="ava" style="width:84px;height:84px" alt="" />
    <div><div class="by2" style="font-size:40px">Dr Azren <span style="font-size:30px">· Doktor Psikiatri</span></div><div class="credit" style="font-size:22px;margin-top:4px">Sumber: Assalamualaikum · TV AlHijrah</div></div>
  </div>
</div>
""", f"""
.fbig{{font-weight:800;font-size:112px;line-height:1.04;letter-spacing:-.03em;white-space:nowrap;opacity:0;}}
.fser{{font-family:{SERIF};font-style:italic;font-size:156px;line-height:1;color:{YELLOW};opacity:0;white-space:nowrap;}}
#fin-by, #fin-chip{{opacity:0;}}
""")
c.show("#fin", t_fin, None)
c.js(pop("#fin-chip", t_fin + 0.15), rise("#fin-0", t_fin + 0.15, 40), rise("#fin-1", t_fin + 0.33, 40),
     rise("#fin-2", t_fin + 0.6, 50, 0.45), rise("#fin-3", t_fin + 0.85, 50, 0.45),
     f"tl.fromTo('#fin-bar', {{scaleX:0}}, {{scaleX:1, duration:0.5, ease:'power3.out'}}, {qf(t_fin + 1.1)});",
     rise("#fin-by", t_fin + 1.45, 26, 0.45))
c.sfx(t_fin, "whoosh", 0.8)
c.sfx(t_fin + 0.6, "hit", 0.8)
c.sfx(t_fin + 1.45, "pop", 0.6)

c.write()
print("keys:", [(round(k[0], 2), k[1]) for k in keys])
for p in pages:
    print(f"  {p['start']:6.2f}-{p['end']:6.2f} {str(p['pos']):5s} {p['text']}")
