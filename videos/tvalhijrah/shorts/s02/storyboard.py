"""TVALHIJRAH_SHORT_02 storyboard — builds comp/index.html.

"Kenapa sanggup menanggung sakit fizikal?": punca -> analogi belon -> endorfin -> ketagihan.
Every graphic is anchored to the word it illustrates (ids are 'ISLAND:index' from aligned.json).

The source leaves Dr Azren's single three times (station slides under the balloon analogy, a
wide/host/wide run under the study line, the wide at the top of the answer): those stretches are
full-screen cards or a framed window, so the picture never shows the station's own slides.

    python storyboard.py
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "pipeline"))
from kit import CYAN, INK, MUTED, RED, SERIF, WHITE, YELLOW, Comp, qf  # noqa: E402

c = Comp(HERE, "tvah-s02")
for f in ("face_host.json", "face_dr1.json", "face_dr2.json", "face_dr3.json"):
    c.face_track(f)
c.network(seed=23)
T, TE = c.t, c.te
LEAD = 0.10                                  # graphics start this early so the motion lands on the word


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


# ---- beats (cut time). Camera changes are the first frame of the new shot in cut.mp4. ----------------
t_open = src_frame(15021)                    # 500.70 s: station slide has dissolved to the studio wide
t_host = src_frame(15128)                    # 504.27 s: wide -> host single
t_ans = rng_out("D1:1")                      # host -> Dr Azren answering, still on the wide
t_dr = src_frame(15802)                      # 526.73 s: wide -> Dr Azren single
t_bal = rng_out("D5:18")                     # source dissolves to station slides here -> full-screen analogy
t_ns = T("D7:0", 0.15)                       # "Dari sudut klinikal, dari sudut neuroscience tu"
t_neuro = rng_out("D7:7")                    # back on the single
t_p2 = rng_out("D7:61")                      # "So bila kita cederakan diri tu kita akan rasa lega sekejap"
t_temp = rng_out("D7:96")                    # "Sebab kelegaan tu hanyalah sementara" (a jump cut; source goes wide 0.6 s later)
t_study = T("D9:1", 0.1)
t_cycle = rng_out("D9:35")                   # single again
t_close = T("D9:60", 0.02)                   # "Tapi sebenarnya tidak." (the frame its caption page starts on)
t_fin = rng_out("D9:76")                     # last line -> full-screen statement
END = c.dur

t_win = t_open + 0.2                         # the window comes up as the hook title finishes lifting
F1 = 1 / 30
# layout changes land on source cuts as cuts; full-screen cards hand over through "offs" (a fade, no zoom,
# so the station's topic bug never slides into the frame)
keys = [(0, "off", "cut"), (t_win, "qwide", "cut"), (t_host, "q", "cut"), (t_ans, "qdr", "cut"), (t_dr, "med", "cut")]
# jump cuts on the single: alternate two framings, but never twice inside 2.5 s (reads as a twitch)
last, name = t_dr, "med"
for r0, r1 in zip(c.edl["ranges"], c.edl["ranges"][1:]):
    t = qf(r1["out"])
    if not (t_dr < t < t_bal) or abs(r1["wav_start"] - r0["wav_end"]) < 0.05 or t - last < 2.5:
        continue
    name = "med2" if name == "med" else "med"
    keys.append((t, name, "cut"))
    last = t
keys += [(t_bal, "off", "cut"), (t_neuro, "offs", "cut"), (t_neuro + F1, "split", "glide", 0.45)]
last, name = t_neuro, "split"
for r1 in c.edl["ranges"]:
    t = qf(r1["out"])
    if not (t_neuro < t < t_temp) or t - last < 2.5:
        continue
    name = "split2" if name == "split" else "split"
    keys.append((t, name, "cut"))
    last = t
keys += [(t_temp, "off", "cut"), (t_cycle, "offs", "cut"), (t_cycle + F1, "split", "glide", 0.4),
         (t_close, "close", "cut"), (t_fin, "off", "cut")]         # punch in on "Tapi sebenarnya tidak."
c.cam(keys)
# the framed window fades up once the wide is clean (the hook title holds the first beat on its own)
c.js(f"tl.fromTo('#win', {{opacity:0}}, {{opacity:1, duration:0.35, ease:'power2.out'}}, {qf(t_win)});")

# ---- captions -------------------------------------------------------------------------------------------
Y, C = "y", "c"
marks = {
    "H1:15": Y, "H1:16": Y, "H1:21": C, "H1:27": Y, "H1:29": Y,
    "D1:1": Y, "D1:2": Y, "D1:18": C, "D1:19": C, "D1:28": "bar",
    "D2:13": Y, "D2:15": C, "D2:21": C, "D2:22": C, "D2:26": Y, "D2:27": Y, "D2:33": C, "D2:34": C, "D2:42": Y,
    "D3:4": Y, "D3:5": Y, "D3:9": C, "D3:11": C, "D3:13": Y, "D3:22": Y, "D3:23": Y, "D3:30": C,
    "D4a:1": Y, "D4a:15": C, "D4a:16": C, "D4a:17": C, "D4b:1": Y, "D4b:2": Y, "D4t:0": "bar", "D4c:28": C,
    "D5:5": "c u", "D5:22": Y, "D5:24": Y, "D5:33": "bar", "D5:39": C, "D5:45": "bar", "D5:48": Y, "D5:53": Y, "D5:55": Y,
    "D5:73": C, "D5:82": "bar", "D5:93": Y, "D5:94": Y, "D5:95": Y,
    "D7:33": "bar", "D7:49": C, "D7:51": C, "D7:53": C, "D7:59": "bar", "D7:69": Y, "D7:70": Y, "D7:93": Y, "D7:94": Y,
    "D9:1": C, "D9:15": Y, "D9:18": Y, "D9:19": Y, "D9:21": "bar", "D9:36": Y, "D9:39": Y, "D9:46": C, "D9:47": C, "D9:57": C,
    "D9:62": "bar", "D9:64": Y, "D9:65": Y, "D9:69": C, "D9:70": C,
}
pages = c.captions(
    spans=[(0, t_dr, "q"), (t_dr, t_bal, "top"), (t_bal, t_ns, "low"), (t_ns, t_neuro, None), (t_neuro, t_temp, "seam"),
           (t_temp, t_study, None), (t_study, t_cycle, "low"), (t_cycle, t_close, "seam"), (t_close, t_fin, "top"), (t_fin, END, None)],
    marks=marks,
    breaks={"H1:15", "H1:23", "D1:1", "D1:3", "D1:9", "D1:14", "D1:21", "D2:14", "D2:17", "D2:24", "D2:29", "D2:33", "D2:40", "D3:3", "D3:8",
            "D3:12", "D3:20", "D3:26", "D4a:4", "D4a:9", "D4a:13", "D4b:0", "D4t:0", "D4c:23", "D4c:29", "D5:3", "D5:8", "D5:12",
            "D5:27", "D5:31", "D5:35", "D5:40", "D5:47", "D5:50", "D5:55", "D5:59", "D5:64", "D5:67", "D5:74", "D5:80", "D5:83",
            "D5:88", "D5:92", "D7:10", "D7:21", "D7:27", "D7:32", "D7:42", "D7:45", "D7:50", "D7:57", "D7:66", "D7:91",
            "D9:5", "D9:10", "D9:16", "D9:20", "D9:25", "D9:27", "D9:38", "D9:41", "D9:45", "D9:50", "D9:55", "D9:63", "D9:66",
            "D9:72"},
)

# ====================================================================================================
# 1. QUESTION CARD  (hook title -> framed window: wide, host, Dr Azren on the wide)
# ====================================================================================================
c.add(f"""
<div id="qc" class="abs" style="inset:0;visibility:hidden">
  <div id="qc-top" class="abs" style="left:60px;top:176px;width:960px;display:flex;justify-content:space-between;align-items:center">
    <span class="chip">Soalan 02</span><span class="credit">Assalamualaikum · TV AlHijrah</span>
  </div>
  <div id="qc-title" class="abs" style="left:60px;top:254px;width:960px;transform-origin:0% 50%">
    <div class="qt1">Kenapa sanggup</div>
    <div class="qt1">menanggung</div>
    <div class="qt2"><span class="qhl" id="qc-hl">sakit fizikal<i id="qc-ul"></i></span><span class="qm">?</span></div>
  </div>
  <div id="qc-host" class="abs tag" style="left:84px;top:1160px;opacity:0">Dewita Susila <b>· Hos</b></div>
  <div id="qc-many" class="abs" style="left:84px;top:1156px;opacity:0"><span class="chip y solid">Banyak punca</span></div>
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
c.js(
    # hook: the title holds the middle of the frame, then lifts as the window opens under it
    f"tl.fromTo('#qc-title', {{y:330, scale:1.1}}, {{y:330, scale:1.14, duration:{qf(t_open - 0.25)}, ease:'sine.out', transformOrigin:'0% 50%'}}, 0);",
    f"tl.to('#qc-title', {{y:0, scale:1, duration:0.6, ease:'power3.inOut'}}, {qf(t_open - 0.25)});",
    f"tl.fromTo('#qc-ul', {{scaleX:0}}, {{scaleX:1, duration:0.45, ease:'power3.out'}}, {T('H1:15', LEAD)});",
    f"tl.fromTo('#qc-hl', {{scale:1}}, {{scale:1.07, duration:0.16, ease:'power2.out', yoyo:true, repeat:1, transformOrigin:'50% 80%'}}, {T('H1:15', LEAD)});",
    f"tl.to('#qc-host', {{opacity:1, duration:0.25, ease:'power2.out'}}, {qf(t_host + 0.1)});",
    f"tl.set('#qc-host', {{opacity:0}}, {qf(t_ans)});",
    f"tl.fromTo('#qc-many', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.34, ease:'back.out(2)', transformOrigin:'0% 50%'}}, {T('D1:1', LEAD)});",
    f"tl.to('#qc-many', {{opacity:0, duration:0.2, ease:'power2.in'}}, {qf(t_dr - 0.5)});",
    # hand over to the answer: the card clears upward while the window opens onto Dr Azren
    f"tl.to('#qc-top, #qc-title', {{y:-70, opacity:0, duration:0.36, ease:'power3.in', stagger:0.04}}, {qf(t_dr - 0.44)});",
)
c.sfx(T("H1:15", LEAD), "tick")
c.sfx(t_open - 0.2, "whoosh", 0.7)
c.sfx(T("D1:1", LEAD), "pop", 0.8)
c.sfx(t_dr - 0.3, "whoosh")

# ====================================================================================================
# 2. NAME LOWER-THIRD
# ====================================================================================================
t_list = T("D2:8", LEAD)
c.add(f"""
<div id="lt" class="abs" style="left:56px;top:1330px;visibility:hidden">
  <div class="lt-clip"><div id="lt-in" class="lt-in"><i></i><div><div class="lt1">DR AZREN</div><div class="lt2">Doktor Psikiatri</div><div class="lt3">Mental Health Advocate</div></div></div></div>
</div>
""", f"""
.lt-clip{{overflow:hidden;border-radius:18px;}}
.lt-in{{display:flex;align-items:stretch;gap:18px;padding:16px 28px 16px 0;background:rgba(7,18,38,.88);border-radius:18px;}}
.lt-in i{{width:9px;border-radius:5px;background:{CYAN};margin-left:0;}}
.lt1{{font-weight:800;font-size:46px;letter-spacing:.02em;line-height:1;}}
.lt2{{font-weight:700;font-size:28px;letter-spacing:.1em;text-transform:uppercase;color:{CYAN};margin-top:8px;}}
.lt3{{font-weight:700;font-size:24px;letter-spacing:.04em;color:{MUTED};margin-top:4px;}}
""")
c.show("#lt", t_dr + 0.75, t_list + 0.6, fade_out=0)
c.js(f"tl.fromTo('#lt-in', {{xPercent:-104}}, {{xPercent:0, duration:0.55, ease:'power3.out'}}, {qf(t_dr + 0.75)});",
     f"tl.to('#lt-in', {{xPercent:-104, duration:0.4, ease:'power3.in'}}, {qf(t_list + 0.15)});")

# ====================================================================================================
# 3. THE CAUSES: a numbered list that builds as he counts them   (left of the speaker)
# ====================================================================================================
rows = [("D2:13", "D2:15", "Trauma", "cth. kehilangan"),
        ("D3:3", "D3:9", "Kesihatan mental", "depression · anxiety"),
        ("D3:13", "D3:27", "Tak tahu urus emosi", "cara dibesarkan"),
        ("D4b:0", "D4t:0", "Ikut kawan", "trend · sekolah rendah")]
c.add(f"""
<div id="pc" class="abs" style="left:30px;top:548px;width:352px;visibility:hidden">
  <span class="chip y solid" id="pc-chip">Punca</span>
  {''.join(f'<div class="glass prow" id="pc-r{i}"><span class="pn" id="pc-n{i}">0{i + 1}</span><div><div class="p1">{a}</div><div class="p2" id="pc-s{i}">{b}</div></div></div>' for i, (_, _, a, b) in enumerate(rows))}
  <div id="pc-note" class="pnote">Kena <b>explore</b> dulu</div>
</div>
""", f"""
.prow{{display:flex;align-items:center;gap:11px;margin-top:11px;padding:12px 12px 12px 11px;opacity:0;border-radius:20px;}}
.pn{{flex:none;width:52px;height:52px;border-radius:15px;background:{CYAN};color:{INK};font-weight:800;font-size:25px;display:flex;align-items:center;justify-content:center;letter-spacing:-.01em;}}
.p1{{font-weight:800;font-size:29px;line-height:1.12;letter-spacing:-.01em;}}
.p2{{font-weight:700;font-size:21px;color:{MUTED};margin-top:3px;opacity:0;white-space:nowrap;}}
.pnote{{margin-top:14px;display:inline-block;padding:11px 18px;border-radius:16px;background:{YELLOW};color:{INK};font-weight:800;font-size:29px;opacity:0;box-shadow:0 10px 26px rgba(2,6,16,.4);}}
.pnote b{{font-family:{SERIF};font-style:italic;font-weight:400;font-size:36px;}}
#pc-chip{{opacity:0;}}
""")
c.show("#pc", t_list, t_bal - 0.02, fade_out=0.22)
c.js(f"tl.fromTo('#pc-chip', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.34, ease:'back.out(2)', transformOrigin:'0% 50%'}}, {t_list});")
c.sfx(t_list, "pop")
for i, (wid, sub, _, _) in enumerate(rows):
    t = T(wid, LEAD)
    c.js(f"tl.fromTo('#pc-r{i}', {{opacity:0, x:-36}}, {{opacity:1, x:0, duration:0.38, ease:'power3.out'}}, {t});",
         f"tl.fromTo('#pc-n{i}', {{scale:0.5}}, {{scale:1, duration:0.4, ease:'back.out(2.4)'}}, {t});",
         f"tl.fromTo('#pc-s{i}', {{opacity:0, y:8}}, {{opacity:1, y:0, duration:0.3, ease:'power3.out'}}, {T(sub, LEAD)});")
    c.sfx(t, "pop", 0.8)
c.js(f"tl.to('#pc-n0', {{scale:1.18, backgroundColor:'{YELLOW}', duration:0.18, ease:'power2.out', yoyo:true, repeat:1}}, {T('D2:42', LEAD)});",
     f"tl.to('#pc .prow', {{opacity:0.62, duration:0.3, ease:'power2.out'}}, {T('D5:3', LEAD)});",
     f"tl.fromTo('#pc-note', {{opacity:0, y:-14}}, {{opacity:1, y:0, duration:0.38, ease:'back.out(1.8)'}}, {T('D5:5', LEAD)});")
c.sfx(T("D5:5", LEAD), "tick")

# ====================================================================================================
# 4. THE BALLOON ANALOGY   (full screen: the source is on station slides for this whole stretch)
# ====================================================================================================
CX, CY, R = 540, 900, 200
WAVE = "M90 712 " + " ".join(f"Q{165 + 150 * i} {692 if i % 2 == 0 else 732} {240 + 150 * i} 712" for i in range(6)) + " V1130 H90 Z"
levels = [("D5:38", 300, 0.66), ("D5:48", 235, 0.76), ("D5:52", 170, 0.86), ("D5:55", 105, 0.96), ("D5:61", 62, 1.04),
          ("D5:64", 30, 1.12), ("D5:72", 6, 1.24)]
tags = [("D5:47", "Masalah keluarga", "left:60px;top:372px", -300), ("D5:50", "Masalah tempat kerja", "right:60px;top:372px", 300),
        ("D5:55", "Kehilangan orang tersayang", "left:273px;top:464px;width:534px;text-align:center", 0)]
burst = [(math.cos(a), math.sin(a)) for a in [i * 2 * math.pi / 16 + 0.2 for i in range(16)]]
c.add(f"""
<div id="bal" class="abs" style="inset:0;visibility:hidden">
  <div class="abs" style="left:60px;top:176px"><span class="chip" id="bal-chip">Analogi</span></div>
  <div class="abs bh" id="bal-h" style="left:60px;top:246px">Kalau ada <b id="bal-h1">tekanan</b>, <b id="bal-h2">bebanan</b>…</div>
  {''.join(f'<div class="abs glass btag" id="bal-t{i}" style="{pos}">{txt}</div>' for i, (_, txt, pos, _) in enumerate(tags))}
  <svg class="abs" style="left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920">
    <defs>
      <clipPath id="bal-clip"><circle cx="{CX}" cy="{CY}" r="{R - 5}"/></clipPath>
      <linearGradient id="bal-wg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity=".85"/><stop offset="1" stop-color="#1583B8" stop-opacity=".85"/></linearGradient>
    </defs>
    {''.join(f'<circle class="bdrop" id="bal-d{i}" cx="{CX}" cy="0" r="13" fill="{CYAN}" opacity="0"/>' for i in range(9))}
    <g id="bal-shake"><g id="bal-g">
      <circle cx="{CX}" cy="{CY}" r="{R}" fill="rgba(45,212,240,.09)"/>
      <g clip-path="url(#bal-clip)"><g id="bal-water"><path id="bal-wave" d="{WAVE}" fill="url(#bal-wg)"/></g></g>
      <circle id="bal-body" cx="{CX}" cy="{CY}" r="{R}" fill="none" style="stroke:{CYAN}" stroke-width="9"/>
      <path id="bal-neck" d="M520 704 L527 674 H553 L560 704" fill="none" style="stroke:{CYAN}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>
      <path d="M404 842 A150 150 0 0 1 468 768" fill="none" stroke="rgba(255,255,255,.6)" stroke-width="9" stroke-linecap="round"/>
      <g id="bal-strain" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round" opacity="0">
        <path d="M300 760 L262 738"/><path d="M780 760 L818 738"/><path d="M286 1010 L246 1026"/><path d="M794 1010 L834 1026"/>
      </g>
    </g></g>
    <circle id="bal-ring" cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{WHITE}" stroke-width="10" opacity="0"/>
    {''.join(f'<circle class="bsp" id="bal-s{i}" cx="{CX}" cy="{CY}" r="{11 + (i * 7) % 12}" fill="{CYAN}" opacity="0"/>' for i in range(len(burst)))}
  </svg>
  <div class="abs" id="bal-eq" style="left:0;top:1176px;width:1080px;text-align:center;opacity:0"><span class="chip y solid" style="font-size:29px;letter-spacing:.08em">Air = stres kita</span></div>
  <div class="abs" id="bal-after" style="left:60px;top:650px;width:960px">
    <div class="ba0" id="bal-a0">Bila ia “meletup”…</div>
    <div class="ba1" id="bal-a1">sukar kawal</div>
    <div class="ba2" id="bal-a2">impuls emosi</div>
    <svg width="960" height="120" viewBox="0 0 960 120" style="display:block;margin-top:26px"><path id="bal-storm" d="M0 60 C40 60 40 8 80 8 S120 112 160 112 S200 4 240 4 S280 116 320 116 S360 10 400 10 S440 110 480 110 S520 20 560 20 S600 100 640 100 S680 30 720 30 S760 90 800 90 S840 48 880 48 S930 60 960 60" fill="none" stroke="{YELLOW}" stroke-width="6" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>
  </div>
</div>
<div id="ns" class="abs" style="inset:0;visibility:hidden"><div id="ns-in" class="abs" style="inset:0">
  <div class="abs" style="left:60px;top:700px"><span class="chip" id="ns-chip">Dari sudut klinikal</span></div>
  <div class="abs ns1" id="ns-1" style="left:60px;top:780px">dari sudut</div>
  <div class="abs ns2" id="ns-2" style="left:54px;top:838px">neuroscience<i id="ns-ul"></i></div>
</div></div>
""", f"""
.bh{{font-weight:800;font-size:62px;letter-spacing:-.025em;white-space:nowrap;opacity:0;}}
.bh b{{font-weight:800;color:{WHITE};}}
.btag{{padding:13px 22px;font-weight:700;font-size:33px;border-radius:999px;white-space:nowrap;opacity:0;}}
.ba0{{font-weight:700;font-size:46px;color:{MUTED};opacity:0;}}
.ba1{{font-weight:800;font-size:128px;line-height:1.04;letter-spacing:-.035em;margin-top:8px;opacity:0;}}
.ba2{{font-family:{SERIF};font-style:italic;font-size:150px;line-height:1.02;color:{YELLOW};opacity:0;}}
#bal-chip, #ns-chip{{opacity:0;}}
.ns1{{font-weight:700;font-size:52px;color:{MUTED};opacity:0;}}
.ns2{{font-family:{SERIF};font-style:italic;font-size:168px;line-height:1.05;color:{CYAN};opacity:0;position:relative;display:inline-block;}}
.ns2 i{{position:absolute;left:8px;right:8px;bottom:6px;height:7px;border-radius:4px;background:{YELLOW};transform-origin:left center;}}
""")
c.show("#bal", t_bal, t_ns + 0.05, fade_out=0.2)
SO = f"svgOrigin:'{CX} {CY}'"
c.js(f"tl.fromTo('#bal-chip', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.34, ease:'back.out(2)', transformOrigin:'0% 50%'}}, {qf(t_bal + 0.05)});",
     f"tl.fromTo('#bal-h', {{opacity:0, y:36}}, {{opacity:1, y:0, duration:0.42, ease:'power3.out'}}, {qf(t_bal + 0.05)});",
     f"tl.to('#bal-h1', {{color:'{YELLOW}', duration:0.25, ease:'power2.out'}}, {T('D5:22', LEAD)});",
     f"tl.to('#bal-h2', {{color:'{YELLOW}', duration:0.25, ease:'power2.out'}}, {T('D5:24', LEAD)});",
     f"tl.set('#bal-water', {{y:420}}, 0);",
     f"tl.fromTo('#bal-g', {{scale:0, opacity:0, {SO}}}, {{scale:0.6, opacity:1, duration:0.55, ease:'back.out(1.7)', {SO}}}, {T('D5:32', LEAD)});",
     f"tl.fromTo('#bal-wave', {{x:-150}}, {{x:0, duration:1.5, ease:'sine.inOut', repeat:13, yoyo:true}}, {qf(t_bal)});",
     f"tl.fromTo('#bal-eq', {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.36, ease:'power3.out'}}, {T('D5:42', LEAD)});")
c.sfx(t_bal, "whoosh")
c.sfx(T("D5:32", LEAD), "pop")
scale = 0.6
drop = 0
for i, (wid, lvl, s) in enumerate(levels):
    t = T(wid, LEAD)
    top = CY - 226 * scale                    # where the neck sits at the current size
    src = next((dx for w0, _, _, dx in tags if w0 == wid or (wid, w0) in (("D5:48", "D5:47"), ("D5:52", "D5:50"))), 0)
    for k in range(2 if i in (4, 5) else 1):
        tk = qf(t + 0.22 * k)
        c.js(f"tl.fromTo('#bal-d{drop}', {{x:{src}, y:{470 if src or i == 3 else 400}, opacity:1}}, {{x:0, y:{round(top)}, duration:0.42, ease:'power2.in', immediateRender:false}}, {tk});",
             f"tl.set('#bal-d{drop}', {{opacity:0}}, {qf(tk + 0.42)});")
        drop += 1
    c.js(f"tl.to('#bal-water', {{y:{lvl}, duration:0.7, ease:'power2.inOut'}}, {qf(t + 0.3)});",
         f"tl.to('#bal-g', {{scale:{s}, duration:{0.6 if i < 6 else 0.45}, ease:'back.out(2.2)', {SO}}}, {qf(t + (0.36 if i < 6 else 0.1))});")
    scale = s
for i, (wid, _, _, _) in enumerate(tags):
    t = T(wid, LEAD)
    c.js(f"tl.fromTo('#bal-t{i}', {{opacity:0, y:-22}}, {{opacity:1, y:0, duration:0.36, ease:'power3.out'}}, {t});")
    c.sfx(t, "pop", 0.8)
t_strain, t_burst = T("D5:75", LEAD), T("D5:82", 0.02)
n_shake = int((t_burst - t_strain) / 0.07)
c.js(f"tl.to('#bal-body, #bal-neck', {{stroke:'{YELLOW}', duration:0.3, ease:'power2.out'}}, {T('D5:72', LEAD)});",
     f"tl.to('#bal-body, #bal-neck', {{stroke:'{RED}', duration:0.3, ease:'power2.out'}}, {t_strain});",
     f"tl.to('#bal-strain', {{opacity:1, duration:0.2, ease:'power2.out'}}, {t_strain});",
     f"tl.fromTo('#bal-shake', {{x:-7}}, {{x:7, duration:0.07, ease:'sine.inOut', repeat:{n_shake}, yoyo:true, immediateRender:false}}, {t_strain});",
     f"tl.to('#bal-g', {{scale:1.32, duration:{qf(t_burst - t_strain - 0.07)}, ease:'power2.in', {SO}}}, {t_strain});",
     # burst
     f"tl.to('#bal-g', {{scale:1.6, opacity:0, duration:0.12, ease:'power2.out', {SO}}}, {t_burst});",
     f"tl.fromTo('#bal-ring', {{scale:1.2, opacity:0.9, {SO}}}, {{scale:2.4, opacity:0, duration:0.6, ease:'power3.out', immediateRender:false, {SO}}}, {t_burst});",
     f"tl.to('#bal-t0, #bal-t1, #bal-t2, #bal-eq, #bal-h, #bal-chip', {{opacity:0, y:30, duration:0.35, ease:'power2.in', stagger:0.03}}, {qf(t_burst + 0.05)});")
for i, (dx, dy) in enumerate(burst):
    d = 300 + (i * 53) % 170
    dd = 0.7 + (i % 4) * 0.08
    c.js(f"tl.fromTo('#bal-s{i}', {{x:0, y:0, opacity:1, scale:1}}, {{x:{round(dx * d)}, y:{round(dy * d + 110)}, scale:0.5, duration:{dd}, ease:'power3.out', immediateRender:false}}, {t_burst});",
         f"tl.to('#bal-s{i}', {{opacity:0, duration:{round(dd * 0.5, 2)}, ease:'power2.in'}}, {qf(t_burst + dd * 0.5)});")
c.sfx(t_strain, "riser")
c.sfx(t_burst, "hit", 1.2)
c.sfx(t_burst + 0.02, "whoosh", 0.8)
c.js(f"tl.fromTo('#bal-a0', {{opacity:0, y:20}}, {{opacity:1, y:0, duration:0.36, ease:'power3.out'}}, {T('D5:83', LEAD)});",
     f"tl.fromTo('#bal-a1', {{opacity:0, y:50}}, {{opacity:1, y:0, duration:0.42, ease:'power3.out'}}, {T('D5:91', LEAD)});",
     f"tl.fromTo('#bal-a2', {{opacity:0, y:50}}, {{opacity:1, y:0, duration:0.42, ease:'power3.out'}}, {T('D5:94', LEAD)});",
     f"tl.to('#bal-storm', {{strokeDashoffset:0, duration:1.0, ease:'power2.inOut'}}, {T('D5:94')});")
c.sfx(T("D5:91", LEAD), "pop", 0.7)
c.sfx(T("D5:94", LEAD), "hit", 0.8)

# section title: "Dari sudut klinikal, dari sudut neuroscience"  (the type is the subtitle)
t_ns_out = qf(T("D7:21") - 0.5)
c.show("#ns", t_ns, t_ns_out + 0.34, fade_out=0)
c.js(f"tl.fromTo('#ns-chip', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.34, ease:'back.out(2)', transformOrigin:'0% 50%'}}, {T('D7:0', LEAD)});",
     f"tl.fromTo('#ns-1', {{opacity:0, y:24}}, {{opacity:1, y:0, duration:0.34, ease:'power3.out'}}, {T('D7:3', LEAD)});",
     f"tl.fromTo('#ns-2', {{opacity:0, y:60}}, {{opacity:1, y:0, duration:0.45, ease:'power3.out'}}, {T('D7:5', LEAD)});",
     f"tl.fromTo('#ns-ul', {{scaleX:0}}, {{scaleX:1, duration:0.4, ease:'power3.out'}}, {qf(T('D7:5') + 0.2)});",
     # the speaker's window opens above it: the title drops to head the panel, then makes way for the diagram
     f"tl.to('#ns-in', {{y:352, duration:0.5, ease:'power3.inOut'}}, {qf(t_neuro - 0.44)});",
     f"tl.to('#ns-in', {{x:-60, opacity:0, duration:0.3, ease:'power3.in'}}, {t_ns_out});")
c.sfx(T("D7:5", LEAD), "pop")
c.sfx(t_neuro - 0.4, "whoosh")

# ====================================================================================================
# 5. ENDORPHIN   (split screen: speaker above, infographic below)
# ====================================================================================================
mol = [(150, 60), (270, 30), (150, 215), (350, 110), (220, 130), (400, 40), (320, 200)]
c.add(f"""
<div id="en" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip" id="en-chip">Dalam badan kita</span>
  <div class="abs ebig" id="en-big" style="left:0;top:66px">{''.join(f'<span>{ch}</span>' for ch in 'ENDORFIN')}</div>
  <div class="abs esub" id="en-sub" style="left:4px;top:196px">kimia yang dihasilkan badan</div>
  <div class="abs" id="en-add" style="left:0;top:286px;display:flex;align-items:center;gap:18px">
    <svg width="74" height="44" viewBox="0 0 74 44"><path id="en-arrow" d="M4 22H62M44 6l18 16-18 16" fill="none" stroke="{WHITE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>
    <span class="eadd" id="en-addt">Efek ketagihan</span>
  </div>
  <svg class="abs" style="left:520px;top:0" width="440" height="420" viewBox="0 0 440 420">
    {''.join(f'<circle class="emol" cx="{x}" cy="{y}" r="15" fill="{CYAN}" opacity="0"/>' for x, y in mol)}
    <path id="en-rec" d="M150 270 V330 A70 70 0 0 0 290 330 V270" fill="rgba(255,255,255,.06)" style="stroke:{WHITE}" stroke-width="9" stroke-linecap="round" opacity="0"/>
    <circle id="en-key" cx="220" cy="130" r="40" fill="{CYAN}" opacity="0"/>
    <circle id="en-glow" cx="220" cy="322" r="46" fill="none" stroke="{YELLOW}" stroke-width="7" opacity="0"/>
  </svg>
  <div class="abs elab" id="en-rlab" style="left:520px;top:420px;width:440px;text-align:center">Reseptor <b>opioid</b></div>
</div>
<div id="lg" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <div class="abs glass lcard" id="lg-a" style="left:0;top:0;width:466px;height:340px">
    <div class="l1 ye" id="lg-a1">Lega</div><div class="l2" id="lg-a2">sekejap</div>
    <i class="lbar"><b id="lg-bar"></b></i>
  </div>
  <div class="abs glass lcard" id="lg-b" style="left:494px;top:0;width:466px;height:340px">
    <div class="l0">Tapi masalah</div><div class="l1" id="lg-b1">tak hilang</div>
    <svg viewBox="0 0 24 24" width="62" height="62" style="position:absolute;right:26px;top:26px"><circle cx="12" cy="12" r="11" fill="{RED}"/><path d="M8 8l8 8M16 8l-8 8" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>
  </div>
</div>
""", f"""
.ebig{{font-weight:800;font-size:112px;line-height:1;letter-spacing:.005em;color:{CYAN};white-space:nowrap;}}
.ebig span{{display:inline-block;opacity:0;}}
.esub{{font-weight:700;font-size:31px;color:{MUTED};opacity:0;white-space:nowrap;}}
.eadd{{font-weight:800;font-size:50px;color:{INK};background:{YELLOW};padding:8px 22px;border-radius:16px;white-space:nowrap;display:inline-block;opacity:0;}}
.elab{{font-weight:700;font-size:30px;color:{WHITE};opacity:0;}} .elab b{{color:{CYAN};font-weight:800;}}
#en-chip{{opacity:0;}}
.lcard{{padding:30px 34px;opacity:0;}}
.l0{{font-weight:700;font-size:40px;color:{MUTED};}}
.l1{{font-weight:800;font-size:104px;line-height:1.04;letter-spacing:-.03em;white-space:nowrap;}} .l1.ye{{color:{YELLOW};font-size:128px;}}
#lg-b1{{font-size:84px;margin-top:6px;}}
.l2{{font-family:{SERIF};font-style:italic;font-size:84px;line-height:1;color:{WHITE};opacity:0;}}
.lbar{{position:absolute;left:34px;right:34px;bottom:34px;height:12px;border-radius:6px;background:rgba(255,255,255,.14);overflow:hidden;display:block;}}
.lbar b{{display:block;height:100%;background:{YELLOW};border-radius:6px;transform-origin:left center;}}
""")
c.show("#en", t_neuro + 0.4, t_p2 - 0.02, fade_out=0.22)
c.js(f"tl.fromTo('#en-chip', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.34, ease:'back.out(2)', transformOrigin:'0% 50%'}}, {T('D7:21', LEAD)});",
     f"tl.fromTo('#en-big span', {{opacity:0, y:40, scale:0.7}}, {{opacity:1, y:0, scale:1, duration:0.4, ease:'back.out(2)', stagger:0.045}}, {T('D7:33', LEAD)});",
     f"tl.fromTo('#en-sub', {{opacity:0, y:10}}, {{opacity:1, y:0, duration:0.3, ease:'power3.out'}}, {qf(TE('D7:33') + 0.05)});",
     f"tl.fromTo('.emol', {{opacity:0, scale:0, transformOrigin:'50% 50%'}}, {{opacity:0.9, scale:1, duration:0.34, ease:'back.out(2.4)', stagger:0.1}}, {T('D7:42', LEAD)});",
     f"tl.fromTo('#en-rec', {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.4, ease:'power3.out'}}, {T('D7:44', LEAD)});",
     f"tl.fromTo('#en-key', {{opacity:0, scale:0.4, y:0, transformOrigin:'50% 50%'}}, {{opacity:1, scale:1, y:0, duration:0.34, ease:'back.out(2)'}}, {T('D7:45', LEAD)});",
     f"tl.to('.emol', {{opacity:0.25, duration:0.3, ease:'power2.out'}}, {T('D7:45', LEAD)});",
     f"tl.to('#en-key', {{y:186, duration:0.55, ease:'power3.inOut'}}, {T('D7:49', 0.25)});",
     f"tl.to('#en-rec', {{stroke:'{YELLOW}', duration:0.25, ease:'power2.out'}}, {qf(T('D7:49') + 0.3)});",
     f"tl.fromTo('#en-glow', {{opacity:0.9, scale:1, transformOrigin:'50% 50%'}}, {{opacity:0, scale:2.2, duration:0.6, ease:'power3.out', immediateRender:false}}, {qf(T('D7:49') + 0.3)});",
     f"tl.fromTo('#en-rlab', {{opacity:0, y:10}}, {{opacity:1, y:0, duration:0.3, ease:'power3.out'}}, {T('D7:51', LEAD)});",
     f"tl.to('#en-arrow', {{strokeDashoffset:0, duration:0.4, ease:'power3.out'}}, {T('D7:57', LEAD)});",
     f"tl.fromTo('#en-addt', {{opacity:0, x:-24, scale:0.9}}, {{opacity:1, x:0, scale:1, duration:0.42, ease:'back.out(1.8)', transformOrigin:'0% 50%'}}, {T('D7:58', LEAD)});")
c.sfx(t_neuro + 0.1, "whoosh", 0.6)
c.sfx(T("D7:21", LEAD), "pop", 0.8)
c.sfx(T("D7:33", LEAD), "hit")
c.sfx(T("D7:42", LEAD), "tick", 0.7)
c.sfx(qf(T("D7:49") + 0.3), "pop")
c.sfx(T("D7:58", LEAD), "hit", 0.8)

c.show("#lg", t_p2, t_temp, fade_out=0.15)
c.js(f"tl.fromTo('#lg-a', {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.4, ease:'power3.out'}}, {T('D7:68', LEAD)});",
     f"tl.fromTo('#lg-a1', {{scale:0.8}}, {{scale:1, duration:0.4, ease:'back.out(2)', transformOrigin:'0% 80%'}}, {T('D7:69', LEAD)});",
     f"tl.fromTo('#lg-a2', {{opacity:0, x:-16}}, {{opacity:1, x:0, duration:0.3, ease:'power3.out'}}, {T('D7:70', LEAD)});",
     f"tl.fromTo('#lg-bar', {{scaleX:1}}, {{scaleX:0.06, duration:1.5, ease:'power2.inOut'}}, {T('D7:70')});",
     f"tl.fromTo('#lg-b', {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.4, ease:'power3.out'}}, {T('D7:91', LEAD)});",
     f"tl.fromTo('#lg-b1', {{scale:0.85}}, {{scale:1, duration:0.36, ease:'back.out(2)', transformOrigin:'0% 80%'}}, {T('D7:93', LEAD)});")
c.sfx(T("D7:68", LEAD), "pop")
c.sfx(T("D7:91", LEAD), "pop")

# ====================================================================================================
# 6. "SEMENTARA" -> THE STUDY   (full screen: the source is on the wide / the host here)
# ====================================================================================================
c.add(f"""
<div id="tp" class="abs" style="inset:0;visibility:hidden">
  <div class="abs t0" id="tp-0" style="left:60px;top:560px">Sebab kelegaan tu</div>
  <div class="abs t1" id="tp-1" style="left:60px;top:640px">hanyalah</div>
  <div class="abs t2" id="tp-2" style="left:56px;top:762px">SEMENTARA</div>
  <i class="abs" id="tp-bar" style="left:60px;top:930px;width:960px;height:12px;border-radius:6px;background:{YELLOW};transform-origin:left center;opacity:0"></i>
  <div class="abs t3" id="tp-3" style="left:60px;top:968px">sahaja.</div>
</div>
<div id="st" class="abs" style="inset:0;visibility:hidden">
  <div class="abs" style="left:60px;top:176px"><span class="chip" id="st-chip">Kajian menunjukkan</span></div>
  <div class="abs s0" id="st-0" style="left:60px;top:270px">Tindakan cederakan diri</div>
  <div class="abs s1" id="st-1" style="left:60px;top:352px">boleh bagi kesan</div>
  <div class="abs s1" id="st-2" style="left:60px;top:452px">yang <b>sama</b> dengan</div>
  <div class="abs s0" id="st-3" style="left:60px;top:582px">pengambilan</div>
  <div class="abs s2" id="st-4" style="left:56px;top:640px">bahan terlarang</div>
  <i class="abs" id="st-rule" style="left:60px;top:806px;width:960px;height:3px;background:rgba(255,255,255,.22);transform-origin:left center"></i>
  <div class="abs s0" id="st-5" style="left:60px;top:842px">Rasa</div>
  <div class="abs s3" id="st-6" style="left:56px;top:900px">KETAGIHAN</div>
  <div class="abs s4" id="st-7" style="left:60px;top:1090px"><svg width="86" height="86" viewBox="0 0 86 86"><path id="st-loop" d="M70 43a27 27 0 1 1-9-20M62 8v16H46" fill="none" stroke="{CYAN}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg><span id="st-7t">pada masa akan datang…</span></div>
</div>
""", f"""
.t0{{font-weight:700;font-size:54px;color:{MUTED};opacity:0;}}
.t1{{font-weight:800;font-size:112px;line-height:1;letter-spacing:-.03em;opacity:0;}}
.t2{{font-weight:800;font-size:150px;line-height:1;letter-spacing:-.02em;color:{YELLOW};opacity:0;white-space:nowrap;}}
.t3{{font-family:{SERIF};font-style:italic;font-size:104px;line-height:1;opacity:0;}}
.s0{{font-weight:700;font-size:50px;color:{MUTED};opacity:0;white-space:nowrap;}}
.s1{{font-weight:800;font-size:92px;line-height:1;letter-spacing:-.03em;opacity:0;white-space:nowrap;}} .s1 b{{color:{YELLOW};font-weight:800;}}
.s2{{font-family:{SERIF};font-style:italic;font-size:142px;line-height:1.02;color:{CYAN};opacity:0;white-space:nowrap;}}
.s3{{font-weight:800;font-size:152px;line-height:1;letter-spacing:-.02em;color:{YELLOW};opacity:0;white-space:nowrap;}}
.s4{{display:flex;align-items:center;gap:20px;font-family:{SERIF};font-style:italic;font-size:66px;color:{WHITE};white-space:nowrap;}}
#st-chip, #st-7t{{opacity:0;}}
""")
c.show("#tp", t_temp, t_study + 0.05, fade_out=0.2)
for el, wid in (("0", "D7:96"), ("1", "D7:99"), ("2", "D7:100"), ("3", "D7:101")):
    c.js(f"tl.fromTo('#tp-{el}', {{opacity:0, y:46}}, {{opacity:1, y:0, duration:0.4, ease:'power3.out'}}, {T(wid, LEAD)});")
c.js(f"tl.to('#tp-bar', {{opacity:1, duration:0.2, ease:'power2.out'}}, {T('D7:100', LEAD)});",
     f"tl.fromTo('#tp-bar', {{scaleX:1}}, {{scaleX:0.05, duration:1.3, ease:'power2.inOut'}}, {T('D7:100')});")
c.sfx(t_temp, "whoosh")
c.sfx(T("D7:100", LEAD), "hit")

c.show("#st", t_study, t_cycle + 0.25, fade_out=0)
c.js(f"tl.fromTo('#st-chip', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.34, ease:'back.out(2)', transformOrigin:'0% 50%'}}, {T('D9:1', LEAD)});")
for el, wid in (("0", "D9:5"), ("1", "D9:11"), ("2", "D9:14"), ("3", "D9:17"), ("4", "D9:18"), ("5", "D9:20"), ("6", "D9:21")):
    c.js(f"tl.fromTo('#st-{el}', {{opacity:0, y:44}}, {{opacity:1, y:0, duration:0.4, ease:'power3.out'}}, {T(wid, LEAD)});")
c.js(f"tl.fromTo('#st-rule', {{scaleX:0}}, {{scaleX:1, duration:0.5, ease:'power3.inOut'}}, {T('D9:20', 0.3)});",
     f"tl.to('#st-loop', {{strokeDashoffset:0, duration:0.7, ease:'power2.inOut'}}, {T('D9:25', LEAD)});",
     f"tl.fromTo('#st-7t', {{opacity:0, x:-20}}, {{opacity:1, x:0, duration:0.4, ease:'power3.out'}}, {T('D9:27', LEAD)});",
     f"tl.to('#st-chip, #st-0, #st-1, #st-2, #st-3, #st-4, #st-rule, #st-5, #st-6, #st-7', {{y:-60, opacity:0, duration:0.3, ease:'power3.in', stagger:0.015}}, {qf(t_cycle - 0.1)});")
c.sfx(T("D9:1", LEAD), "pop")
c.sfx(T("D9:18", LEAD), "hit", 0.8)
c.sfx(T("D9:21", LEAD), "hit")
c.sfx(t_cycle - 0.1, "whoosh")

# ====================================================================================================
# 7. THE LOOP   (split screen)
# ====================================================================================================
nodes = [("D9:36", "Stres lagi,", "masalah lagi"), ("D9:44", "Pilih untuk", "buat lagi"), ("D9:55", "Sebab dapat", "kelegaan")]
c.add(f"""
<div id="cy" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  {''.join(f'<div class="abs glass cnode" id="cy-n{i}" style="left:{i * 330}px;top:0"><span class="cn">{i + 1}</span><div class="c1">{a}</div><div class="c2">{b}</div></div>' for i, (_, a, b) in enumerate(nodes))}
  <svg class="abs" style="left:0;top:0" width="960" height="420" viewBox="0 0 960 420">
    <path class="carr" id="cy-a0" d="M304 100H326M316 88l12 12-12 12" />
    <path class="carr" id="cy-a1" d="M634 100H656M646 88l12 12-12 12" />
    <path id="cy-back" d="M810 216 V262 A40 40 0 0 1 770 302 H190 A40 40 0 0 1 150 262 V226 M134 242l16-18 16 18" fill="none" stroke="{YELLOW}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>
  </svg>
</div>
""", f"""
.cnode{{width:300px;height:204px;padding:20px 22px;opacity:0;border-radius:24px;}}
.cn{{display:inline-flex;width:46px;height:46px;border-radius:13px;background:{CYAN};color:{INK};font-weight:800;font-size:25px;align-items:center;justify-content:center;}}
.c1{{font-weight:700;font-size:33px;color:{MUTED};margin-top:12px;white-space:nowrap;}}
.c2{{font-weight:800;font-size:41px;line-height:1.1;color:{WHITE};white-space:nowrap;}}
#cy-n2 .c2{{color:{YELLOW};}}
.carr{{fill:none;stroke:{WHITE};stroke-width:6;stroke-linecap:round;stroke-linejoin:round;opacity:0;}}
""")
c.show("#cy", t_cycle + 0.3, t_close, fade_out=0.2)
for i, (wid, _, _) in enumerate(nodes):
    t = T(wid, LEAD)
    c.js(f"tl.fromTo('#cy-n{i}', {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.4, ease:'power3.out'}}, {t});")
    if i:
        c.js(f"tl.fromTo('#cy-a{i - 1}', {{opacity:0, x:-10}}, {{opacity:1, x:0, duration:0.26, ease:'power3.out'}}, {qf(t - 0.12)});")
    c.sfx(t, "pop", 0.8)
c.js(f"tl.to('#cy-back', {{strokeDashoffset:0, duration:0.6, ease:'power2.inOut'}}, {T('D9:57', 0.05)});")

# ====================================================================================================
# 8. "TIDAK SIHAT"   (close-up; a short stack left of the speaker)
# ====================================================================================================
X = f'<svg viewBox="0 0 24 24" class="ico"><circle cx="12" cy="12" r="11" fill="{RED}"/><path d="M8 8l8 8M16 8l-8 8" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>'
c.add(f"""
<div id="ts" class="abs" style="left:30px;top:560px;width:312px;visibility:hidden">
  <div class="glass trow" id="ts-0">{X}<div>Sangat-sangat<br><b>tidak sihat</b></div></div>
  <div class="glass trow" id="ts-1"><span class="tplus">+</span><div>Masalah <b>lain</b><br>pula</div></div>
</div>
""", f"""
.trow{{display:flex;align-items:center;gap:11px;margin-top:12px;padding:13px 13px;font-weight:700;font-size:30px;line-height:1.14;opacity:0;border-radius:20px;}}
.trow b{{font-weight:800;color:{YELLOW};}}
.ico{{width:40px;height:40px;flex:none;}}
.tplus{{flex:none;width:40px;height:40px;border-radius:50%;background:{YELLOW};color:{INK};font-weight:800;font-size:36px;line-height:1;display:flex;align-items:center;justify-content:center;}}
""")
c.show("#ts", T("D9:63", LEAD), t_fin, fade_out=0)
c.js(f"tl.fromTo('#ts-0', {{opacity:0, x:-36}}, {{opacity:1, x:0, duration:0.38, ease:'power3.out'}}, {T('D9:63', LEAD)});",
     f"tl.fromTo('#ts-1', {{opacity:0, x:-36}}, {{opacity:1, x:0, duration:0.38, ease:'power3.out'}}, {T('D9:69', LEAD)});")
c.sfx(T("D9:62", LEAD), "tick")
c.sfx(T("D9:63", LEAD), "pop", 0.8)
c.sfx(T("D9:69", LEAD), "pop", 0.8)

# ====================================================================================================
# 9. CLOSING STATEMENT + END CARD   (full screen; his last line, word for word)
# ====================================================================================================
STORM = "M0 60 C40 60 40 8 80 8 S120 112 160 112 S200 4 240 4 S280 116 320 116 S360 10 400 10 S440 110 480 110 S520 20 560 20 S600 100 640 100 S680 30 720 30 S760 90 800 90 S840 48 880 48 S930 60 960 60"
c.add(f"""
<div id="fin" class="abs" style="inset:0;visibility:hidden">
  <div class="abs" style="left:60px;top:176px"><span class="chip" id="fin-chip">Lega sekejap, tapi…</span></div>
  <div class="abs fbig" id="fin-a" style="left:60px;top:300px">Masalah<br><span class="fx" id="fin-a2">tak settle,<i id="fin-strike"></i></span></div>
  <div class="abs fmid" id="fin-mid" style="left:60px;top:590px"><svg viewBox="0 0 60 90" width="60" height="90"><path id="fin-arrow" d="M30 4v74M8 56l22 24 22-24" fill="none" stroke="{WHITE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg></div>
  <div class="abs fbig" id="fin-b" style="left:60px;top:716px"><span id="fin-b1">masalah</span><br><b class="ye" id="fin-b2">KETAGIHAN</b></div>
  <div class="abs fser" id="fin-c" style="left:60px;top:1010px">pula yang muncul.</div>
  <svg class="abs" style="left:60px;top:1150px" width="960" height="120" viewBox="0 0 960 120"><path id="fin-storm" d="{STORM}" fill="none" stroke="{YELLOW}" stroke-width="6" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>
  <div class="abs" id="fin-by" style="left:60px;top:1330px;width:960px;display:flex;align-items:center;gap:20px">
    <img src="avatar_end.jpg" class="ava" style="width:84px;height:84px" alt="" />
    <div><div class="by2" style="font-size:40px">Dr Azren <span style="font-size:30px">· Doktor Psikiatri</span></div><div class="credit" style="font-size:22px;margin-top:4px">Sumber: Assalamualaikum · TV AlHijrah</div></div>
  </div>
</div>
""", f"""
.fbig{{font-weight:800;font-size:112px;line-height:1.04;letter-spacing:-.03em;white-space:nowrap;}}
.fbig b{{font-size:156px;letter-spacing:-.02em;line-height:1;display:inline-block;}} .ye{{color:{YELLOW};}}
.fx{{position:relative;display:inline-block;color:{MUTED};opacity:0;}}
.fx i{{position:absolute;left:-6px;right:-6px;top:.58em;height:9px;border-radius:5px;background:{RED};transform-origin:left center;}}
.fser{{font-family:{SERIF};font-style:italic;font-size:92px;line-height:1;color:{WHITE};opacity:0;white-space:nowrap;}}
#fin-b1, #fin-b2, #fin-by, #fin-chip{{opacity:0;}} #fin-b1{{display:inline-block;}}
""")
c.show("#fin", t_fin, None)
c.js(f"tl.fromTo('#fin-chip', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.34, ease:'back.out(2)', transformOrigin:'0% 50%'}}, {qf(t_fin)});",
     f"tl.fromTo('#fin-a', {{opacity:0, y:40}}, {{opacity:1, y:0, duration:0.42, ease:'power3.out'}}, {qf(t_fin)});",
     f"tl.fromTo('#fin-a2', {{opacity:0, x:-20}}, {{opacity:1, x:0, duration:0.34, ease:'power3.out'}}, {T('D9:77', LEAD)});",
     f"tl.fromTo('#fin-strike', {{scaleX:0}}, {{scaleX:1, duration:0.32, ease:'power2.inOut'}}, {qf(T('D9:78') + 0.25)});",
     f"tl.to('#fin-arrow', {{strokeDashoffset:0, duration:0.4, ease:'power3.out'}}, {T('D9:79', 0.3)});",
     f"tl.fromTo('#fin-b1', {{opacity:0, y:40}}, {{opacity:1, y:0, duration:0.4, ease:'power3.out'}}, {T('D9:79', LEAD)});",
     f"tl.fromTo('#fin-b2', {{opacity:0, y:60, scale:0.8}}, {{opacity:1, y:0, scale:1, duration:0.5, ease:'back.out(1.8)', transformOrigin:'0% 100%'}}, {T('D9:80', LEAD)});",
     f"tl.fromTo('#fin-c', {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.4, ease:'power3.out'}}, {T('D9:81', LEAD)});",
     f"tl.to('#fin-storm', {{strokeDashoffset:0, duration:1.1, ease:'power2.inOut'}}, {T('D9:80')});",
     f"tl.fromTo('#fin-by', {{opacity:0, y:26}}, {{opacity:1, y:0, duration:0.45, ease:'power3.out'}}, {qf(c.speech_end + 0.35)});")
c.sfx(t_fin - 0.9, "riser")
c.sfx(t_fin, "hit")
c.sfx(T("D9:80", LEAD), "hit")
c.sfx(c.speech_end + 0.35, "pop", 0.6)

c.write()
print("keys:", [(round(k[0], 2), k[1]) for k in keys])
for p in pages:
    print(f"  {p['start']:6.2f}-{p['end']:6.2f} {str(p['pos']):5s} {p['text']}")
