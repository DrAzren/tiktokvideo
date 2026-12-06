"""TVALHIJRAH_SHORT_01 storyboard — builds comp/index.html.

Every graphic is anchored to the word it illustrates (ids are 'ISLAND:index' from aligned.json,
so they follow the words if the cut changes).

    python storyboard.py
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "pipeline"))
from kit import CYAN, INK, MUTED, NAVY, RED, SERIF, WHITE, YELLOW, Comp, qf  # noqa: E402

c = Comp(HERE, "tvah-s01")
c.face_track("face_host.json")
c.face_track("face_dr.json")
c.network(seed=11)
T, TE = c.t, c.te
LEAD = 0.10                                  # graphics start this early so the motion lands on the word

# ---- beats (cut time) --------------------------------------------------------------------------------
t_wide = 251 / 30                         # host single -> studio wide: first wide frame of cut.mp4 (checked frame by frame)
t_dr = 9.0667                                # first frame of Dr Azren
t_myth = 15.5667
t_term = 25.2333
t_stat = 32.4
t_def = 45.1333
t_emo = 54.5333
t_cope = T("D3:74", 0.25)                    # "Jadi bila mereka terjadi macam itu"
t_fin = 78.9333                              # source cuts to the wide here -> full-screen statement
END = c.dur

c.cam([
    (0, "q", "cut"), (t_wide, "qwide", "cut"),
    (t_dr, "med", "glide", 0.75),
    (t_myth, "med2", "cut"),
    (18.0667, "med3", "cut"),             # tighter while the station's name super is up: pushes it out of frame
    (t_term, "med2", "cut"),
    (t_stat, "split", "glide", 0.55),
    (t_def, "pip", "glide", 0.6),
    (t_emo, "med", "glide", 0.75),
    (58.7, "med2", "cut"), (63.6, "med", "cut"), (67.8667, "med2", "cut"),
    (t_cope, "close", "glide", 1.0),
    (t_fin, "off", "cut"),
])

# ---- captions -------------------------------------------------------------------------------------------
Y, C = "y", "c"
marks = {
    "H1:25": Y, "H1:26": Y, "H1:39": "bar", "H2:11": C,
    "D1:8": "c u", "D1:24": C, "D1:25": C, "D1:27": Y, "D1:28": Y, "D1:32": "bar", "D1:35": Y, "D1:40": Y, "D1:41": Y,
    "D2:5": "c u", "D2:12": C, "D2:13": C, "D2:14": "bar",
    "D2:25": Y, "D2:26": Y, "D2:27": Y, "D2:44": C, "D2:45": C,
    "D3:41": C, "D3:43": Y, "D3:44": Y, "D3:50": C, "D3:59": Y, "D3:68": Y, "D3:72": Y,
    "D3:92": C, "D3:93": "c u",
}
pages = c.captions(
    spans=[(0, t_dr, "q"), (t_dr, t_stat, "top"), (t_stat, t_def, "seam"), (t_def, t_emo, None),
           (t_emo, t_fin, "top"), (t_fin, END, None)],
    marks=marks,
    breaks={"H1:31", "H1:36", "H2:10", "D1:9", "D1:15", "D1:22", "D1:27", "D1:29", "D1:33", "D1:36", "D2:7", "D2:12", "D2:22",
            "D2:25", "D2:28", "D2:37", "D2:40", "D2:47", "D3:32", "D3:39", "D3:45", "D3:54", "D3:60", "D3:65", "D3:70",
            "D3:75", "D3:80", "D3:84", "D3:90", "D3:92"},
)

# The station's own name super (text at source y 868-960, 192.9-200.5 s) is covered while it is up; the
# cover starts exactly where the text would appear, so the hands above it stay in picture.
def cut_span(a: float, b: float) -> tuple[float, float]:
    ts = []
    for r in c.edl["ranges"]:
        lo, hi = max(a, r["wav_start"]), min(b, r["wav_end"])
        if lo < hi:
            ts += [r["out"] + lo - r["wav_start"], r["out"] + hi - r["wav_start"]]
    return min(ts), max(ts)


s0, s1 = cut_span(192.6, 200.7)
sup_top = int(min(c.screen_y(t, 862) for t in np.arange(s0, s1, 0.1)))
print(f"name super: cut {s0:.2f}-{s1:.2f}, covered from y={sup_top}")
c.add(f'''<div id="scrimSuper" class="abs" style="left:0;top:{sup_top - 90}px;width:1080px;height:{1920 - sup_top + 90}px;visibility:hidden;
  background:linear-gradient(180deg,rgba(7,18,38,0) 0px,rgba(7,18,38,.8) 60px,{INK} 90px,{INK} 100%)"></div>''')
c.show("#scrimSuper", s0 - 0.25, s1 + 0.25, fade_in=0.25, fade_out=0.25)

# ====================================================================================================
# 1. QUESTION CARD  (0 -> Dr Azren appears)
# ====================================================================================================
c.add(f"""
<div id="qc" class="abs" style="inset:0;visibility:hidden">
  <div id="qc-top" class="abs" style="left:60px;top:176px;width:960px;display:flex;justify-content:space-between;align-items:center">
    <span class="chip">Soalan 01</span><span class="credit">Assalamualaikum · TV AlHijrah</span>
  </div>
  <div id="qc-title" class="abs" style="left:60px;top:262px;width:960px">
    <div class="qt1">Mencederakan diri:</div>
    <div class="qt2">sekadar <span class="qhl" id="qc-hl">mengada-ngada<i id="qc-ul"></i></span><span class="qm">?</span></div>
  </div>
  <div id="qc-host" class="abs tag" style="left:84px;top:1160px">Dewita Susila <b>· Hos</b></div>
  <div id="qc-by" class="abs" style="left:60px;top:1418px;width:960px;display:flex;align-items:center;gap:22px">
    <img src="avatar.jpg" class="ava" alt="" />
    <div><div class="by1">Dijawab oleh</div><div class="by2">Dr Azren <span>· Doktor Psikiatri</span></div></div>
  </div>
</div>
""", f"""
.credit{{font-weight:700;font-size:25px;letter-spacing:.06em;color:{MUTED};text-transform:uppercase;}}
.qt1{{font-weight:800;font-size:82px;line-height:1.04;letter-spacing:-.03em;}}
.qt2{{font-weight:800;font-size:82px;line-height:1.1;letter-spacing:-.03em;margin-top:6px;white-space:nowrap;}}
.qhl{{font-family:{SERIF};font-style:italic;font-weight:400;font-size:100px;letter-spacing:-.02em;color:{YELLOW};position:relative;display:inline-block;padding:0 4px;}}
.qhl i{{position:absolute;left:0;right:0;bottom:6px;height:7px;border-radius:4px;background:{YELLOW};transform-origin:left center;}}
.qm{{font-family:{SERIF};font-style:italic;font-weight:400;font-size:100px;color:{YELLOW};}}
.tag{{font-weight:800;font-size:27px;letter-spacing:.02em;padding:9px 18px;border-radius:14px;background:rgba(7,18,38,.82);border:1.5px solid rgba(255,255,255,.16);}}
.tag b{{color:{CYAN};font-weight:700;}}
.ava{{width:96px;height:96px;border-radius:50%;object-fit:cover;border:3px solid {CYAN};box-shadow:0 8px 24px rgba(0,0,0,.4);}}
.by1{{font-weight:700;font-size:25px;letter-spacing:.14em;text-transform:uppercase;color:{MUTED};}}
.by2{{font-weight:800;font-size:44px;letter-spacing:-.01em;margin-top:2px;}} .by2 span{{color:{CYAN};font-weight:700;font-size:34px;}}
""")
c.show("#qc", 0, t_dr + 0.3, fade_out=0)
c.js(
    "tl.fromTo('#qc-title', {scale:1.035}, {scale:1, duration:1.6, ease:'power3.out', transformOrigin:'0% 50%'}, 0);",
    f"tl.fromTo('#qc-hl', {{scale:1}}, {{scale:1.08, duration:0.16, ease:'power2.out', yoyo:true, repeat:1, transformOrigin:'50% 80%'}}, {T('H1:39', LEAD)});",
    f"tl.fromTo('#qc-ul', {{scaleX:0}}, {{scaleX:1, duration:0.45, ease:'power3.out'}}, {T('H1:39', LEAD)});",
    f"tl.to('#qc-host', {{opacity:0, duration:0.2, ease:'power2.in'}}, {qf(t_wide - 0.2)});",
    # hand over to the answer: the card clears upward while the window opens onto Dr Azren
    f"tl.to('#qc-top, #qc-title', {{y:-70, opacity:0, duration:0.36, ease:'power3.in', stagger:0.04}}, {qf(t_dr - 0.2)});",
    f"tl.to('#qc-by', {{y:60, opacity:0, duration:0.3, ease:'power3.in'}}, {qf(t_dr - 0.12)});",
)
c.sfx(T("H1:39", LEAD), "tick")
c.sfx(t_dr - 0.12, "whoosh")

# ====================================================================================================
# 2. NAME LOWER-THIRD
# ====================================================================================================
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
c.show("#lt", t_dr + 0.75, t_myth - 0.05, fade_out=0)
c.js(f"tl.fromTo('#lt-in', {{xPercent:-104}}, {{xPercent:0, duration:0.55, ease:'power3.out'}}, {qf(t_dr + 0.75)});",
     f"tl.to('#lt-in', {{xPercent:-104, duration:0.4, ease:'power3.in'}}, {qf(t_myth - 0.5)});")

# ====================================================================================================
# 3. STIGMA -> "tidak semestinya ..." list   (left of the speaker)
# ====================================================================================================
X = f'<svg viewBox="0 0 24 24" class="ico"><circle cx="12" cy="12" r="11" fill="{RED}"/><path d="M8 8l8 8M16 8l-8 8" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>'
rows = [("D1:32", ["Mengada-ngada"]), ("D1:35", ["Nak perhatian"]), ("D1:40", ["Niat mengakhiri", "riwayat"])]
c.add(f"""
<div id="myth" class="abs" style="left:34px;top:548px;width:386px;visibility:hidden">
  <span class="chip y solid" id="myth-chip">Stigma</span>
  <div class="glass mhead" id="myth-panel">Tidak semestinya…</div>
  {''.join(f'<div class="glass mrow" id="myth-r{i}">{X}<div>{"".join(f"""<span class="mtxt">{ln}<i></i></span>""" for ln in lines)}</div></div>' for i, (_, lines) in enumerate(rows))}
</div>
""", f"""
.mhead{{margin-top:14px;padding:13px 20px;font-weight:800;font-size:33px;color:{CYAN};opacity:0;border-radius:20px;display:inline-block;}}
.mrow{{display:flex;align-items:flex-start;gap:12px;margin-top:12px;padding:13px 16px;font-weight:700;font-size:35px;line-height:1.16;opacity:0;border-radius:20px;}}
.ico{{width:40px;height:40px;flex:none;margin-top:2px;}}
.mtxt{{position:relative;display:table;white-space:nowrap;}}
.mtxt i{{position:absolute;left:-4px;right:-4px;top:.56em;height:5px;border-radius:3px;background:{RED};transform-origin:left center;}}
""")
c.show("#myth", T("D1:8", LEAD), t_term - 0.05, fade_out=0.25)
c.js(f"tl.fromTo('#myth-chip', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.34, ease:'back.out(2)', transformOrigin:'0% 50%'}}, {T('D1:8', LEAD)});",
     f"tl.fromTo('#myth-panel', {{opacity:0, y:-18}}, {{opacity:1, y:0, duration:0.4, ease:'power3.out'}}, {T('D1:27', LEAD)});")
c.sfx(T("D1:8", LEAD), "pop")
c.sfx(T("D1:27", LEAD), "whoosh", 0.6)
for i, (wid, _) in enumerate(rows):
    t = T(wid, LEAD)
    c.js(f"tl.fromTo('#myth-r{i}', {{opacity:0, x:-36}}, {{opacity:1, x:0, duration:0.36, ease:'power3.out'}}, {t});",
         f"tl.fromTo('#myth-r{i} .mtxt i', {{scaleX:0}}, {{scaleX:1, duration:0.32, ease:'power2.inOut', stagger:0.14}}, {qf(t + 0.5)});",
         f"tl.to('#myth-r{i} .mtxt', {{color:'{MUTED}', duration:0.3, ease:'power2.out'}}, {qf(t + 0.55)});")
    c.sfx(t, "pop", 0.8)
    c.sfx(t + 0.5, "tick", 0.7)

# ====================================================================================================
# 4. THE TERM: NSSI   (left of the speaker)
# ====================================================================================================
c.add(f"""
<div id="term" class="abs" style="left:34px;top:548px;width:386px;visibility:hidden">
  <span class="chip solid" id="term-chip" style="font-size:25px">Istilah psikiatri</span>
  <div class="glass tpanel" id="term-panel">
    <div class="tw" id="term-w1">Non-Suicidal</div>
    <div class="tw" id="term-w2">Self-Injury</div>
    <div class="tbig" id="term-big"><span>N</span><span>S</span><span>S</span><span>I</span></div>
    <i id="term-ul"></i>
  </div>
</div>
""", f"""
.tpanel{{margin-top:14px;padding:20px 22px 24px;opacity:0;position:relative;}}
.tw{{font-family:{SERIF};font-style:italic;font-size:54px;line-height:1.06;color:{WHITE};opacity:0;}}
.tbig{{font-weight:800;font-size:122px;line-height:1;letter-spacing:.02em;color:{CYAN};margin-top:12px;}}
.tbig span{{display:inline-block;opacity:0;}}
#term-ul{{display:block;height:7px;border-radius:4px;background:{YELLOW};margin-top:6px;transform-origin:left center;}}
""")
c.show("#term", T("D2:4", LEAD), t_stat - 0.05, fade_out=0.25)
c.js(f"tl.fromTo('#term-chip', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.34, ease:'back.out(2)', transformOrigin:'0% 50%'}}, {T('D2:4', LEAD)});",
     f"tl.fromTo('#term-panel', {{opacity:0, y:-18}}, {{opacity:1, y:0, duration:0.4, ease:'power3.out'}}, {T('D2:12', 0.3)});",
     f"tl.fromTo('#term-w1', {{opacity:0, x:-30}}, {{opacity:1, x:0, duration:0.36, ease:'power3.out'}}, {T('D2:12', LEAD)});",
     f"tl.fromTo('#term-w2', {{opacity:0, x:-30}}, {{opacity:1, x:0, duration:0.36, ease:'power3.out'}}, {T('D2:13', LEAD)});",
     f"tl.fromTo('#term-big span', {{opacity:0, y:40, scale:0.7}}, {{opacity:1, y:0, scale:1, duration:0.4, ease:'back.out(2)', stagger:0.09}}, {T('D2:14', LEAD)});",
     f"tl.fromTo('#term-ul', {{scaleX:0}}, {{scaleX:1, duration:0.5, ease:'power3.out'}}, {qf(T('D2:14') + 0.4)});")
c.sfx(T("D2:4", LEAD), "pop")
c.sfx(T("D2:12", 0.3), "whoosh", 0.6)
c.sfx(T("D2:14", LEAD), "hit")

# ====================================================================================================
# 5. THE STATISTIC: 1 in 10   (split screen: speaker above, infographic below)
# ====================================================================================================
PERSON = '<svg viewBox="0 0 40 64" class="pp"><circle cx="20" cy="12" r="10"/><path d="M4 62V40c0-9 7-15 16-15s16 6 16 15v22z"/></svg>'
c.add(f"""
<div id="stat" class="abs" style="left:60px;top:1050px;width:960px;height:480px;visibility:hidden">
  <span class="chip" id="stat-chip">Di Malaysia</span>
  <div class="abs snum" style="left:0;top:66px"><span id="stat-n1" class="n1">1</span><span id="stat-of" class="of">daripada</span><span id="stat-n10" class="n10">10</span></div>
  <div class="abs sgrid" id="stat-grid" style="left:500px;top:74px">{PERSON * 10}</div>
  <div class="abs sline" id="stat-l1" style="left:0;top:268px"><b>remaja</b> — pelajar sekolah rendah &amp; menengah</div>
  <div class="abs" id="stat-l2" style="left:0;top:338px"><span class="chip y">Majoriti: young adults</span></div>
  <div class="abs ssrc" id="stat-src" style="left:0;top:418px">Sumber disebut: Morbidity Survey 2022 (NHMS)</div>
</div>
""", f"""
.snum{{display:flex;align-items:baseline;gap:18px;white-space:nowrap;}}
.n1{{font-weight:800;font-size:184px;line-height:1;color:{YELLOW};letter-spacing:-.04em;display:inline-block;opacity:0;}}
.of{{font-family:{SERIF};font-style:italic;font-size:52px;color:{MUTED};display:inline-block;opacity:0;}}
.n10{{font-weight:800;font-size:184px;line-height:1;letter-spacing:-.04em;display:inline-block;opacity:0;}}
.sgrid{{display:grid;grid-template-columns:repeat(5,76px);gap:14px 16px;}}
.pp{{width:76px;height:84px;fill:rgba(255,255,255,.26);opacity:0;}}
.sline{{font-weight:700;font-size:37px;color:{WHITE};opacity:0;white-space:nowrap;}} .sline b{{color:{YELLOW};font-weight:800;}}
#stat-l2{{opacity:0;}}
.ssrc{{font-weight:700;font-size:25px;letter-spacing:.05em;color:{MUTED};opacity:0;}}
#stat-chip{{opacity:0;}}
""")
c.show("#stat", t_stat + 0.3, t_def + 0.1, fade_out=0.28)
c.js(f"tl.fromTo('#stat-chip', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.34, ease:'back.out(2)', transformOrigin:'0% 50%'}}, {T('D2:23', LEAD)});",
     f"tl.fromTo('#stat-n1', {{opacity:0, y:60, scale:0.6}}, {{opacity:1, y:0, scale:1, duration:0.45, ease:'back.out(1.9)', transformOrigin:'50% 100%'}}, {T('D2:25', LEAD)});",
     f"tl.fromTo('#stat-of', {{opacity:0, x:-16}}, {{opacity:1, x:0, duration:0.3, ease:'power3.out'}}, {T('D2:26', LEAD)});",
     f"tl.fromTo('#stat-n10', {{opacity:0, y:60, scale:0.6}}, {{opacity:1, y:0, scale:1, duration:0.45, ease:'back.out(1.9)', transformOrigin:'50% 100%'}}, {T('D2:27', LEAD)});",
     f"tl.fromTo('#stat-grid .pp', {{opacity:0, y:22}}, {{opacity:1, y:0, duration:0.3, ease:'power3.out', stagger:0.05}}, {qf(T('D2:27') + 0.12)});",
     f"tl.to('#stat-grid .pp:nth-child(3)', {{fill:'{YELLOW}', scale:1.16, duration:0.4, ease:'back.out(2.4)', transformOrigin:'50% 100%'}}, {T('D2:28', LEAD)});",
     f"tl.fromTo('#stat-l1', {{opacity:0, x:-30}}, {{opacity:1, x:0, duration:0.4, ease:'power3.out'}}, {T('D2:28', LEAD)});",
     f"tl.fromTo('#stat-l2', {{opacity:0, x:-30}}, {{opacity:1, x:0, duration:0.4, ease:'power3.out'}}, {T('D2:41', LEAD)});",
     f"tl.fromTo('#stat-src', {{opacity:0}}, {{opacity:1, duration:0.4, ease:'power2.out'}}, {T('D2:48', LEAD)});")
c.sfx(t_stat, "whoosh")
c.sfx(T("D2:25", LEAD), "hit", 0.8)
c.sfx(T("D2:27", LEAD), "hit", 0.8)
c.sfx(T("D2:28", LEAD), "pop")
c.sfx(T("D2:41", LEAD), "pop", 0.8)

# ====================================================================================================
# 6. THE DEFINITION   (full-screen kinetic type, speaker picture-in-picture; the type is the subtitle)
# ====================================================================================================
c.add(f"""
<div id="def" class="abs" style="inset:0;visibility:hidden">
  <div class="abs" style="left:60px;top:176px"><span class="chip" id="def-chip">Definisi klinikal</span></div>
  <div class="abs dhead" style="left:60px;top:250px"><span id="def-nssi" class="dn">NSSI</span><span id="def-full" class="df">Non-Suicidal<br>Self-Injury</span></div>
  <i class="abs" id="def-rule" style="left:60px;top:438px;width:960px;height:3px;background:rgba(255,255,255,.22);transform-origin:left center"></i>
  <div class="abs dsmall" id="def-s" style="left:60px;top:470px">merujuk kepada tindakan</div>
  <div class="abs dline" style="left:60px;top:536px"><span id="def-a">mencederakan</span></div>
  <div class="abs dline" style="left:60px;top:640px"><span id="def-b">tubuh badan sendiri</span></div>
  <div class="abs dline c" style="left:60px;top:760px"><span id="def-c">dengan sengaja,</span></div>
  <div class="abs dline" style="left:60px;top:890px"><span id="def-d" class="tanpa">TANPA<i></i></span> <span id="def-e">niat untuk</span></div>
  <div class="abs dline" style="left:60px;top:994px"><span id="def-f">mengakhiri riwayat.</span></div>
  <div class="abs tag" id="def-name" style="left:78px;top:1470px;font-size:25px;padding:8px 15px">Dr Azren</div>
</div>
""", f"""
.dhead{{display:flex;align-items:center;gap:30px;white-space:nowrap;}}
.dn{{font-weight:800;font-size:170px;line-height:1;letter-spacing:.01em;color:{CYAN};display:inline-block;}}
.df{{font-family:{SERIF};font-style:italic;font-size:58px;line-height:1.02;color:{WHITE};display:inline-block;}}
.dsmall{{font-weight:700;font-size:38px;color:{MUTED};opacity:0;}}
.dline{{font-weight:800;font-size:86px;line-height:1.1;letter-spacing:-.03em;white-space:nowrap;}}
.dline span{{display:inline-block;opacity:0;}}
.dline.c span{{color:{CYAN};}}
.tanpa{{position:relative;color:{INK};padding:0 18px;z-index:0;}}
.tanpa i{{position:absolute;inset:6px 0 4px 0;background:{YELLOW};border-radius:14px;z-index:-1;transform-origin:left center;}}
.dneq{{padding:26px 30px;opacity:0;}}
.neq-row{{display:flex;align-items:center;gap:22px;}}
.neq-row b{{font-weight:800;font-size:60px;color:{CYAN};}}
.neq-row .neq{{font-weight:800;font-size:80px;line-height:1;color:{YELLOW};}}
.neq-row em{{font-style:normal;font-weight:700;font-size:36px;line-height:1.15;color:{WHITE};}}
#def-chip, #def-nssi, #def-full, #def-name{{opacity:0;}}
""")
c.show("#def", t_def + 0.45, t_emo + 0.12, fade_out=0.3)
c.js(f"tl.fromTo('#def-chip', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.34, ease:'back.out(2)', transformOrigin:'0% 50%'}}, {qf(t_def + 0.5)});",
     f"tl.fromTo('#def-nssi', {{opacity:0, y:50}}, {{opacity:1, y:0, duration:0.45, ease:'power3.out'}}, {qf(t_def + 0.5)});",
     f"tl.fromTo('#def-full', {{opacity:0, x:-24}}, {{opacity:1, x:0, duration:0.45, ease:'power3.out'}}, {T('D3:1', LEAD)});",
     f"tl.fromTo('#def-rule', {{scaleX:0}}, {{scaleX:1, duration:0.6, ease:'power3.inOut'}}, {T('D3:3', 0.3)});",
     f"tl.fromTo('#def-s', {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.3, ease:'power3.out'}}, {T('D3:3', LEAD)});",
     f"tl.fromTo('#def-name', {{opacity:0}}, {{opacity:1, duration:0.3, ease:'power2.out'}}, {qf(t_def + 0.8)});")
for el, wid in (("a", "D3:6"), ("b", "D3:7"), ("c", "D3:10"), ("d", "D3:12"), ("e", "D3:13"), ("f", "D3:15")):
    t = T(wid, LEAD)
    c.js(f"tl.fromTo('#def-{el}', {{opacity:0, y:46}}, {{opacity:1, y:0, duration:0.42, ease:'power3.out'}}, {t});")
c.js(f"tl.fromTo('#def-d i', {{scaleX:0}}, {{scaleX:1, duration:0.3, ease:'power3.out'}}, {T('D3:12', LEAD)});")
c.sfx(t_def, "whoosh")
c.sfx(T("D3:6", LEAD), "pop", 0.7)
c.sfx(T("D3:10", LEAD), "pop", 0.7)
c.sfx(T("D3:12", LEAD), "hit")

# ====================================================================================================
# 7. WHAT THEY GO THROUGH   (stacked callouts, left of the speaker)
# ====================================================================================================
WAVE = (f'<svg viewBox="0 0 96 56" class="ic2"><path id="emo-wave" d="M4 28 C12 28 12 6 20 6 S28 50 36 50 S44 2 52 2 S60 54 68 54 S76 16 84 16 S90 28 92 28" '
        f'fill="none" stroke="{YELLOW}" stroke-width="5" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>')
MUTE = (f'<svg viewBox="0 0 96 56" class="ic2"><path d="M14 8h52a8 8 0 0 1 8 8v18a8 8 0 0 1-8 8H40L26 52V42H14a8 8 0 0 1-8-8V16a8 8 0 0 1 8-8z" fill="none" stroke="{CYAN}" stroke-width="5" stroke-linejoin="round"/>'
        f'<path id="emo-slash" d="M84 6L60 50" stroke="{RED}" stroke-width="6" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>')
HEART = (f'<svg viewBox="0 0 96 56" class="ic2"><path d="M48 50C20 34 14 22 20 12c6-9 20-8 28 4 8-12 22-13 28-4 6 10 0 22-28 38z" fill="none" stroke="{CYAN}" stroke-width="5" stroke-linejoin="round"/>'
         f'<path id="emo-crack" d="M50 14l-8 12 12 6-8 14" fill="none" stroke="{YELLOW}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>')
c.add(f"""
<div id="emo" class="abs" style="left:34px;top:548px;width:386px;visibility:hidden">
  <span class="chip solid" id="emo-chip">Apa yang dialami</span>
  <div class="glass ecard" id="emo-c1">{WAVE}<div><div class="e1">Emosi yang <b>sangat kuat</b></div><div class="e2" id="emo-s1">sukar dikawal</div></div></div>
  <div class="glass ecard" id="emo-c2">{MUTE}<div><div class="e1">Tiada tempat <b>meluahkan</b></div></div></div>
  <div class="glass ecard" id="emo-c3">{HEART}<div><div class="e1" id="emo-r">Rasa <b>ditolak</b></div><div class="e1" id="emo-f">Rasa <b>gagal</b></div></div></div>
</div>
""", f"""
.ecard{{margin-top:12px;padding:16px 16px 16px 14px;display:flex;align-items:center;gap:12px;opacity:0;border-radius:22px;}}
.ic2{{width:66px;height:40px;flex:none;}}
.e1{{font-weight:700;font-size:34px;line-height:1.14;}} .e1 b{{font-weight:800;color:{YELLOW};}}
.e2{{font-weight:700;font-size:24px;letter-spacing:.06em;text-transform:uppercase;color:{MUTED};margin-top:5px;opacity:0;}}
#emo-chip{{font-size:25px;letter-spacing:.1em;opacity:0;}} #emo-f{{opacity:0;margin-top:3px;}}
""")
c.show("#emo", T("D3:32", LEAD), t_cope + 0.2, fade_out=0.3)
c.js(f"tl.fromTo('#emo-chip', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.34, ease:'back.out(2)', transformOrigin:'0% 50%'}}, {T('D3:32', LEAD)});")
for cid, wid in (("c1", "D3:41"), ("c2", "D3:55"), ("c3", "D3:68")):
    t = T(wid, LEAD)
    c.js(f"tl.fromTo('#emo-{cid}', {{opacity:0, x:-40}}, {{opacity:1, x:0, duration:0.42, ease:'power3.out'}}, {t});")
    c.sfx(t, "pop", 0.8)
c.js(f"tl.to('#emo-wave', {{strokeDashoffset:0, duration:0.9, ease:'power2.inOut'}}, {qf(T('D3:41') + 0.1)});",
     f"tl.fromTo('#emo-s1', {{opacity:0, y:8}}, {{opacity:1, y:0, duration:0.3, ease:'power3.out'}}, {T('D3:50', LEAD)});",
     f"tl.to('#emo-slash', {{strokeDashoffset:0, duration:0.35, ease:'power3.out'}}, {qf(T('D3:59') - 0.05)});",
     f"tl.to('#emo-crack', {{strokeDashoffset:0, duration:0.4, ease:'power3.out'}}, {qf(T('D3:68') + 0.2)});",
     f"tl.fromTo('#emo-f', {{opacity:0, y:10}}, {{opacity:1, y:0, duration:0.32, ease:'power3.out'}}, {T('D3:72', LEAD)});")
c.sfx(T("D3:59") - 0.05, "tick", 0.7)

# ====================================================================================================
# 8. CLOSING STATEMENT + END CARD   (full screen; the source is on the studio wide here)
# ====================================================================================================
PULSE = "M0 60 H250 L280 60 L300 12 L330 108 L352 40 L370 60 H960"
STORM = "M0 60 C40 60 40 8 80 8 S120 112 160 112 S200 4 240 4 S280 116 320 116 S360 10 400 10 S440 110 480 110 S520 20 560 20 S600 100 640 100 S680 30 720 30 S760 90 800 90 S840 48 880 48 S930 60 960 60"
c.add(f"""
<div id="fin" class="abs" style="inset:0;visibility:hidden">
  <div class="abs" style="left:60px;top:176px"><span class="chip" id="fin-chip">Kenapa mereka buat begitu?</span></div>
  <div class="abs fsm" id="fin-a0" style="left:60px;top:300px">Mereka menggunakan</div>
  <div class="abs fbig" id="fin-a1" style="left:60px;top:352px">kesakitan<br><b class="cy">FIZIKAL</b></div>
  <svg class="abs" style="left:60px;top:650px" width="960" height="120" viewBox="0 0 960 120"><path id="fin-pulse" d="{PULSE}" fill="none" stroke="{CYAN}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>
  <div class="abs fmid" id="fin-mid" style="left:60px;top:800px"><svg viewBox="0 0 60 90" width="60" height="90"><path id="fin-arrow" d="M30 4v74M8 56l22 24 22-24" fill="none" stroke="{WHITE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg><span id="fin-mtxt">untuk <em>mengalihkan</em></span></div>
  <div class="abs fbig" id="fin-b1" style="left:60px;top:930px"><span id="fin-b1a">kesakitan</span><br><b class="ye" id="fin-b1b">EMOSI</b></div>
  <svg class="abs" style="left:60px;top:1228px" width="960" height="120" viewBox="0 0 960 120"><path id="fin-storm" d="{STORM}" fill="none" stroke="{YELLOW}" stroke-width="6" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>
  <div class="abs" id="fin-by" style="left:60px;top:1366px;width:960px;display:flex;align-items:center;gap:20px">
    <img src="avatar_end.jpg" class="ava" style="width:84px;height:84px" alt="" />
    <div><div class="by2" style="font-size:40px">Dr Azren <span style="font-size:30px">· Doktor Psikiatri</span></div><div class="credit" style="font-size:22px;margin-top:4px">Sumber: Assalamualaikum · TV AlHijrah</div></div>
  </div>
  <div class="abs glass fhelp" id="fin-help" style="left:60px;top:1466px;width:960px">Perlukan sokongan? <b>Talian HEAL 15555</b> · Befrienders KL <b>03-7627 2929</b></div>
</div>
""", f"""
.fsm{{font-weight:700;font-size:44px;color:{MUTED};}}
.fbig{{font-weight:800;font-size:96px;line-height:1.02;letter-spacing:-.03em;}}
.fbig b{{font-size:178px;letter-spacing:-.02em;line-height:1;display:inline-block;}} .cy{{color:{CYAN};}} .ye{{color:{YELLOW};}}
.fmid{{display:flex;align-items:center;gap:22px;font-weight:700;font-size:50px;color:{WHITE};}}
.fmid em{{font-family:{SERIF};font-style:italic;font-size:70px;color:{WHITE};}}
#fin-mtxt, #fin-b1a, #fin-b1b, #fin-by, #fin-help{{opacity:0;}} #fin-b1a{{display:inline-block;}}
.fhelp{{padding:16px 22px;font-weight:700;font-size:27px;text-align:center;border-radius:20px;color:{MUTED};}} .fhelp b{{color:{WHITE};font-weight:800;}}
""")
c.show("#fin", t_fin, None)
c.js(f"tl.fromTo('#fin-chip, #fin-a0, #fin-a1', {{opacity:0, y:40}}, {{opacity:1, y:0, duration:0.42, ease:'power3.out', stagger:0.06}}, {t_fin});",
     f"tl.to('#fin-pulse', {{strokeDashoffset:0, duration:0.7, ease:'power2.inOut'}}, {qf(t_fin + 0.15)});",
     f"tl.to('#fin-arrow', {{strokeDashoffset:0, duration:0.45, ease:'power3.out'}}, {qf(T('D3:99') - 0.55)});",
     f"tl.fromTo('#fin-mtxt', {{opacity:0, x:-24}}, {{opacity:1, x:0, duration:0.4, ease:'power3.out'}}, {qf(T('D3:99') - 0.5)});",
     f"tl.fromTo('#fin-b1a', {{opacity:0, y:40}}, {{opacity:1, y:0, duration:0.4, ease:'power3.out'}}, {T('D3:100', LEAD)});",
     f"tl.fromTo('#fin-b1b', {{opacity:0, y:60, scale:0.8}}, {{opacity:1, y:0, scale:1, duration:0.5, ease:'back.out(1.8)', transformOrigin:'0% 100%'}}, {T('D3:101', LEAD)});",
     f"tl.to('#fin-storm', {{strokeDashoffset:0, duration:1.1, ease:'power2.inOut'}}, {T('D3:101')});",
     f"tl.fromTo('#fin-by', {{opacity:0, y:26}}, {{opacity:1, y:0, duration:0.45, ease:'power3.out'}}, {qf(c.speech_end + 0.35)});",
     f"tl.fromTo('#fin-help', {{opacity:0, y:26}}, {{opacity:1, y:0, duration:0.45, ease:'power3.out'}}, {qf(c.speech_end + 0.75)});")
c.sfx(t_fin - 0.9, "riser")
c.sfx(t_fin, "hit")
c.sfx(T("D3:101", LEAD), "hit")
c.sfx(c.speech_end + 0.35, "pop", 0.6)

c.write()
for p in pages:
    print(f"  {p['start']:6.2f}-{p['end']:6.2f} {p['pos']:5s} {p['text']}")
