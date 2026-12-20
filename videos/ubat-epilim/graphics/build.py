"""Build the Epilim explainer composition (public/index.html) from audio/words.json.

Every scene, card element, caption and SFX cue is anchored to a spoken word, so a new
voice take only needs a new words.json. Writes sfx_cues.json for the audio mix.
"""
import json, re, html, subprocess
from pathlib import Path

HERE = Path(__file__).parent
W = json.load(open(HERE.parent / "audio/words.json"))["words"]
VO_END = W[-1]["end"]
DUR = round(VO_END + 1.0, 2)
norm = lambda s: re.sub(r"[^\w]", "", s.lower())


def at(word, after=0.0, end=False):
    """Start (or end) time of the first spoken `word` at or after `after` seconds."""
    for w in W:
        if norm(w["text"]) == norm(word) and w["start"] >= after - 1e-6:
            return round(w["end"] if end else w["start"], 3)
    raise KeyError(f"{word!r} after {after}")


def fq(t):  # snap to the 30 fps grid
    return round(round(t * 30) / 30, 4)



def fit_clip(src, need, have=5.15):
    """Return a B-roll file at least `need` s long: slow it down (motion-interpolated) if needed."""
    if need <= have:
        return src
    f = round(need / have + 0.02, 3)
    out = f"{src}_x{f}"
    path = HERE / f"public/broll/{out}.mp4"
    if not path.exists():
        vf = f"setpts={f}*PTS" + (",minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir" if f > 1.12 else ",fps=30")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(HERE.parent / f"broll/{src}.mp4"), "-vf", vf, "-an",
                        "-c:v", "libx264", "-crf", "17", "-g", "15", "-pix_fmt", "yuv420p", str(path)], check=True)
    return out

E = html.escape
SFX = []          # (time, kind)
JS = []           # timeline lines
BODY = []         # scene markup
# ---------------------------------------------------------------- anchors
t_hook2 = at("Ya")
t_name = at("Namanya")
t_epi = at("EPILIM")
t_hai = at("Hai")
t_e1 = at("Epilim", t_hai)
t_dalam = at("Dalam", t_e1)
t_iajuga = at("Ia", at("berulang"))
t_dos = at("Dos")
t_malam_s = at("selalunya", t_dos)
t_kemud = at("Kemudian")
t_ujian = at("berpandukan")
t_satu = at("Satu")
t_mendapati = at("mendapati")
t_kesan = at("Kesan")
t_paling = at("Yang", at("anda", at("pantau")))
t_epi2 = at("Epilim", t_paling)
t_video = at("Video")
t_jika2 = at("Jika", at("doktor", at("nasihat")))
t_dapatkan = at("dapatkan", t_jika2)
t_saya_buku = at("Saya", at("Nilai"))
t_kalau = at("Kalau")

# ---------------------------------------------------------------- scenes
# (id, kind, start, end, enter, payload)
SC = []


def scene(sid, kind, st, en, enter, payload):
    SC.append(dict(id=sid, kind=kind, st=fq(st), en=fq(en), enter=enter, p=payload))


def chip(cid, text, cls="chip"):
    return f'<div class="{cls}" id="{cid}">{text}</div>'


ICON = {
    "warn": '<svg viewBox="0 0 24 24" class="ico"><path d="M12 2 1 21h22L12 2zm0 6 1 .9-.5 6.1h-1L11 8.9 12 8zm0 9.2a1.2 1.2 0 1 1 0 2.4 1.2 1.2 0 0 1 0-2.4z" fill="currentColor"/></svg>',
    "moon": '<svg viewBox="0 0 24 24" class="ico"><path d="M20 15.5A8.5 8.5 0 0 1 8.5 4 8.5 8.5 0 1 0 20 15.5z" fill="currentColor"/></svg>',
    "drop": '<svg viewBox="0 0 24 24" class="ico"><path d="M12 2s7 8 7 13a7 7 0 0 1-14 0c0-5 7-13 7-13z" fill="currentColor"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" class="ico"><path d="M12 2a7 7 0 0 0-7 7c0 5.3 7 13 7 13s7-7.7 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z" fill="currentColor"/></svg>',
    "chat": '<svg viewBox="0 0 24 24" class="ico"><path d="M4 3h16a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H9l-5 4v-4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z" fill="currentColor"/></svg>',
    "check": '<svg viewBox="0 0 24 24" class="ico"><path d="M9 16.2 4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4z" fill="currentColor"/></svg>',
    "book": '<svg viewBox="0 0 24 24" class="ico"><path d="M4 4.5A2.5 2.5 0 0 1 6.5 2H20v17H6.5a1.5 1.5 0 0 0 0 3H20v-1H6.5" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
}

# 1 hook: pills
scene("s01", "broll", 0, t_hook2, "cut", dict(src="b1", ai=True, html=
      '<div class="hook"><div class="hk-a" id="s01a">UBAT SAWAN…</div>'
      '<div class="hk-b" id="s01b">UNTUK SAKIT MENTAL?</div></div>',
      anim=[("#s01a", 0.05, "slam"), ("#s01b", at("untuk"), "slam")]))
# 2 hook: brain storm -> calm
scene("s02", "broll", t_hook2, t_name, "zoom", dict(src="b2", ai=True, html=
      '<div class="hook"><div class="hk-s" id="s02a">Tenangkan mood yang</div>'
      '<div class="hk-b" id="s02b">MELAMBUNG TINGGI</div></div>',
      anim=[("#s02a", at("menenangkan"), "rise"), ("#s02b", at("melambung"), "slam")]))
# 3 title slam
scene("s03", "mg", t_name, t_hai + 0.3, "flash", dict(html=
      '<div class="center col"><div class="kicker" id="s03k">Siri Ubat Psikiatri · #1</div>'
      '<div class="title" id="s03t">' + "".join(f'<span class="ltr">{c}</span>' for c in "EPILIM") + '</div>'
      '<div class="sub" id="s03s">sodium valproate</div></div>',
      anim=[("#s03k", t_name, "rise"), ("#s03t .ltr", t_epi - 0.1, "letters"), ("#s03s", t_epi + 0.35, "rise")]))
# 4 intro
scene("s04", "mg", t_hai + 0.3, t_e1, "whip", dict(html=
      '<div class="center col"><div class="sub" id="s04a">Hai, saya</div>'
      '<div class="name" id="s04b">Dr Azren</div>'
      '<div class="pill" id="s04c">Doktor Psikiatri</div></div>',
      anim=[("#s04a", t_hai + 0.3, "rise"), ("#s04b", at("Azren", t_hai), "slam"), ("#s04c", at("Azren", t_hai) + 0.3, "pop")]))
# 5 what is it
scene("s05", "broll", t_e1, t_dalam, "zoom", dict(src="b3", ai=True, html=
      '<div class="stack top">' + chip("s05a", "Sodium Valproate", "chip big") +
      chip("s05b", "Penstabil Mood", "chip mint") + chip("s05c", "Mood Stabiliser", "chip") + '</div>',
      anim=[("#s05a", at("sodium"), "pop"), ("#s05b", at("penstabil"), "pop"), ("#s05c", at("stabiliser"), "pop")]))
# 6 mania / bipolar
scene("s06", "broll", t_dalam, t_iajuga, "whip", dict(src="b4", ai=True, html=
      '<div class="stack top"><div class="hk-b" id="s06a">MANIA</div>' + chip("s06b", "dalam Bipolar", "chip big") +
      chip("s06c", "Cegah mood naik turun", "chip mint") + '</div>',
      anim=[("#s06a", at("mania"), "slam"), ("#s06b", at("bipolar"), "pop"), ("#s06c", at("mencegah", t_dalam), "pop")]))
# 7 also seizures / migraine
scene("s07", "broll", t_iajuga, t_dos, "zoom", dict(src="b5", ai=True, html=
      '<div class="stack top"><div class="sub light" id="s07z">Juga untuk</div><div class="row">' +
      chip("s07a", "Sawan", "chip big") + chip("s07b", "Migrain", "chip big") + '</div></div>',
      anim=[("#s07z", t_iajuga, "rise"), ("#s07a", at("sawan", t_iajuga), "pop"), ("#s07b", at("migrain"), "pop")]))
# 8 starting dose
scene("s08", "mg", t_dos, t_malam_s, "wipe", dict(html=
      '<div class="center col"><div class="kicker" id="s08k">DOS PERMULAAN</div>'
      '<div class="row gap"><div class="dose" id="s08a"><b>200</b><span>mg</span></div>'
      '<div class="or" id="s08o">atau</div>'
      '<div class="dose" id="s08b"><b>500</b><span>mg</span></div></div>'
      '<div class="note" id="s08n">sehari · ikut jenis diagnosis &amp; keperluan</div></div>',
      anim=[("#s08k", t_dos, "rise"), ("#s08a", at("200"), "pop"), ("#s08o", at("atau", at("200")), "rise"),
            ("#s08b", at("500"), "pop"), ("#s08n", at("bergantung"), "rise")]))
# 9 at night
scene("s09", "broll", t_malam_s, t_kemud, "zoom", dict(src="b6", ai=True, html=
      '<div class="stack top">' + chip("s09a", ICON["moon"] + " Waktu malam", "chip big") + '</div>',
      anim=[("#s09a", at("waktu", t_malam_s), "pop")]))
# 10 titration ramp
scene("s10", "mg", t_kemud, t_ujian, "whip", dict(html=
      '<div class="center col"><div class="kicker" id="s10k">NAIK PERLAHAN-LAHAN</div>'
      '<div class="ramp" id="s10r">' + "".join(f'<div class="step" id="s10s{i}"></div>' for i in range(5)) + '</div>'
      '<div class="dose wide" id="s10d"><b>1000–2000</b><span>mg/hari</span></div></div>',
      anim=[("#s10k", t_kemud, "rise"), ("#s10r .step", at("naikkan"), "steps"), ("#s10d", at("1000"), "pop")]))
# 11 blood test
scene("s11", "broll", t_ujian, t_satu, "zoom", dict(src="b7", ai=True, html=
      '<div class="stack top">' + chip("s11a", ICON["drop"] + " Ujian darah", "chip big red") + '</div>',
      anim=[("#s11a", at("ujian"), "pop")]))
# 12 research
scene("s12", "broll", t_satu, t_mendapati, "wipe", dict(src="b8", ai=True, html=
      '<div class="stack top"><div class="kicker" id="s12k">KAJIAN</div>'
      '<div class="stamp" id="s12a">JAMA · 1994</div></div>',
      anim=[("#s12k", t_satu, "rise"), ("#s12a", at("JAMA"), "stamp")]))
# 13 bar chart
bars = [("Valproate", 48, "#B79CFF", at("SEPARUH")), ("Litium", 49, "#5EEAD4", at("setanding")),
        ("Plasebo", 25, "#8a9aa0", at("berbanding"))]
scene("s13", "mg", t_mendapati, t_kesan, "flash", dict(html=
      '<div class="center col"><div class="kicker" id="s13k">Pesakit mania bertambah baik</div><div class="chart">' +
      "".join(f'<div class="bar-col"><div class="bar-val" id="s13v{i}">0%</div><div class="bar-track">'
              f'<div class="bar" id="s13b{i}" style="height:{v * 1.4}%;background:{c}"></div></div>'
              f'<div class="bar-lbl">{n}</div></div>' for i, (n, v, c, _) in enumerate(bars)) +
      '</div><div class="foot" id="s13f">Bowden et al., JAMA 1994 · mania akut, 3 minggu</div></div>',
      anim=[("#s13k", t_mendapati, "rise")] + [(i, t, "bar") for i, (_, _, _, t) in enumerate(bars)] +
           [("#s13f", bars[0][3] + 0.4, "rise")]))
# 14 side effects
fx = [("Loya", at("loya")), ("Mengantuk", at("mengantuk")), ("Tangan menggeletar", at("tangan", t_kesan)),
      ("Berat badan naik", at("berat")), ("Rambut gugur", at("rambut"))]
scene("s14", "mg", t_kesan, t_paling, "wipe", dict(html=
      '<div class="center col"><div class="kicker" id="s14k">KESAN SAMPINGAN BIASA</div><div class="grid">' +
      "".join(f'<div class="tile" id="s14t{i}"><span class="num">{i + 1}</span>{n}</div>' for i, (n, _) in enumerate(fx)) +
      '</div><div class="pill mint" id="s14p">' + ICON["check"] + ' Doktor pantau fungsi hati &amp; darah</div></div>',
      anim=[("#s14k", t_kesan, "rise")] + [(f"#s14t{i}", t, "pop") for i, (_, t) in enumerate(fx)] +
           [("#s14p", at("pantau"), "pop")]))
# 15 most important (red flash)
scene("s15", "mg", t_paling, t_epi2, "flash", dict(red=True, html=
      '<div class="center col"><div class="warnico" id="s15i">' + ICON["warn"] + '</div>'
      '<div class="hk-b" id="s15a">PALING PENTING</div></div>',
      anim=[("#s15i", t_paling, "stamp"), ("#s15a", at("penting", t_paling), "slam")]))
# 16 pregnancy warning
scene("s16", "broll", t_epi2, t_video, "zoom", dict(src="b9", ai=True, html=
      '<div class="stack top"><div class="warnbox" id="s16a">' + ICON["warn"] + ' Risiko kecacatan pada bayi</div>'
      '<div class="chip big" id="s16b">Wanita boleh hamil:</div>'
      '<div class="hk-b small" id="s16c">WAJIB BINCANG DENGAN DOKTOR</div></div>',
      anim=[("#s16a", at("kecacatan"), "stamp"), ("#s16b", at("Wanita"), "pop"), ("#s16c", at("WAJIB"), "slam")]))
# 17 disclaimer
scene("s17", "mg", t_video, t_jika2, "whip", dict(html=
      '<div class="center col"><div class="row gap2">' + chip("s17a", "Pendidikan sahaja", "chip") +
      chip("s17b", "Bukan diagnosis", "chip") + '</div>'
      '<div class="okbox" id="s17c">' + ICON["check"] + ' Teruskan ubat seperti biasa</div>'
      '<div class="stop" id="s17d"><div class="oct">STOP</div><div class="stoptx">JANGAN BERHENTI<br/>SECARA MENGEJUT</div></div></div>',
      anim=[("#s17a", t_video, "pop"), ("#s17b", at("bukan", t_video), "pop"), ("#s17c", at("teruskan"), "pop"),
            ("#s17d", at("Jangan"), "slam")]))
# 18 symptoms over clinic room
sym = [("Kemurungan", at("kemurungan")), ("Anxiety", at("anxiety")), ("Perubahan tingkah laku", at("perubahan")),
       ("Masalah tidur", at("masalah"))]
scene("s18", "broll", t_jika2, t_dapatkan, "wipe", dict(src="b10", ai=True, html=
      '<div class="stack top"><div class="sub light" id="s18z">Jika anda alami…</div>' +
      "".join(chip(f"s18c{i}", n, "chip big") for i, (n, _) in enumerate(sym)) + '</div>',
      anim=[("#s18z", t_jika2, "rise")] + [(f"#s18c{i}", t, "pop") for i, (_, t) in enumerate(sym)]))
# 19 clinic CTA panel
scene("s19", "still", t_dapatkan, at("tulis"), "zoom", dict(src="broll/b10_last.jpg", html=
      '<div class="center col"><div class="card" id="s19a"><div class="kicker dark">KONSULTASI &amp; SARINGAN</div>'
      '<div class="card-h">Kesihatan Mental</div><div class="card-n" id="s19b">bersama Dr Azren</div>'
      '<div class="pill yellow" id="s19c">' + ICON["pin"] + ' Klinik di Nilai</div></div></div>',
      anim=[("#s19a", t_dapatkan, "pop"), ("#s19b", at("Azren", t_dapatkan), "rise"), ("#s19c", at("klinik", t_dapatkan), "stamp")]))
# 20 book (3D)
book = ('<div class="scene3d"><div class="book" id="s20book">'
        '<div class="face front"><img src="books/book1.jpg"/><div class="gloss"></div></div>'
        '<div class="face back"></div><div class="face spine"><span>Dr, Saya Boleh Sembuh Ke?</span></div>'
        '<div class="face pages"></div><div class="face ptop"></div><div class="face pbot"></div></div>'
        '<div class="shadow" id="s20sh"></div></div>')
scene("s20", "mg", at("tulis"), t_kalau, "flash", dict(navy=True, html=
      '<div class="center col bookcol"><div class="kicker yel" id="s20k">' + ICON["book"] + ' BUKU SAYA</div>' + book +
      '<div class="pill yellow sm" id="s20a">Kisah pesakit + pendidikan kesihatan mental</div>'
      '<div class="pill white" id="s20b">Dapatkan di LINK BIO</div></div>',
      anim=[("#s20k", at("tulis"), "rise"), ("#s20book", at("tulis"), "book"), ("#s20a", at("bacaan"), "pop"),
            ("#s20b", at("pendidikan", at("bacaan")), "pop")]))
# 21 comment + follow + take care
scene("s21", "mg", t_kalau, DUR, "whip", dict(html=
      '<div class="center col"><div class="bubble" id="s21a"><div class="bub-h">' + ICON["chat"] +
      ' Pernah diberi Epilim?</div><div class="bub-t">Kongsi pengalaman di komen</div></div>'
      '<div class="follow" id="s21b">FOLLOW</div><div class="sub light" id="s21c">untuk siri ubat psikiatri seterusnya</div>'
      '<div class="title tc" id="s21d">Take care!</div></div>',
      anim=[("#s21a", at("kongsikan"), "pop"), ("#s21b", at("Follow"), "slam"), ("#s21c", at("siri"), "rise"),
            ("#s21d", at("Take"), "slam")]))


# ---------------------------------------------------------------- animation primitives
def anim(sel, t, kind):
    t = fq(t)
    q = json.dumps(sel)
    if kind == "slam":
        SFX.append((t, "hit"))
        return [f"tl.fromTo({q},{{opacity:0,scale:1.9,filter:'blur(14px)'}},{{opacity:1,scale:1,filter:'blur(0px)',duration:0.32,ease:'power4.out'}},{t});"]
    if kind == "rise":
        return [f"tl.fromTo({q},{{opacity:0,y:50}},{{opacity:1,y:0,duration:0.45,ease:'power3.out'}},{t});"]
    if kind == "pop":
        SFX.append((t, "pop"))
        return [f"tl.fromTo({q},{{opacity:0,scale:0.6,y:30}},{{opacity:1,scale:1,y:0,duration:0.42,ease:'back.out(2.2)'}},{t});"]
    if kind == "stamp":
        SFX.append((t, "hit"))
        return [f"tl.fromTo({q},{{opacity:0,scale:2.6,rotation:-12}},{{opacity:1,scale:1,rotation:-4,duration:0.3,ease:'power4.in'}},{t});",
                f"tl.fromTo({q},{{x:-8}},{{x:0,duration:0.25,ease:'elastic.out(1,0.3)'}},{fq(t + 0.3)});"]
    if kind == "letters":
        SFX.append((t, "boom"))
        return [f"tl.fromTo({q},{{opacity:0,yPercent:120,rotationX:-90}},{{opacity:1,yPercent:0,rotationX:0,duration:0.36,ease:'power4.out',stagger:0.04}},{t});",
                f"tl.fromTo('#s03t',{{scale:1.12}},{{scale:1,duration:0.9,ease:'power2.out'}},{t});"]
    if kind == "steps":
        SFX.append((t, "rise"))
        return [f"tl.fromTo({q},{{scaleY:0}},{{scaleY:1,duration:0.4,ease:'power3.out',stagger:0.28}},{t});"]
    if kind == "book":
        SFX.append((t, "whoosh"))
        return ["tl.fromTo('#s20book',{rotationY:-200,rotationX:18,y:-260,scale:0.55},"
                f"{{rotationY:-28,rotationX:8,y:0,scale:1,duration:1.1,ease:'power3.out'}},{t});",
                f"tl.fromTo('#s20sh',{{opacity:0,scaleX:0.3}},{{opacity:0.55,scaleX:1,duration:1.1,ease:'power3.out'}},{t});",
                f"tl.to('#s20book',{{rotationY:-8,y:-14,duration:2.4,ease:'sine.inOut'}},{fq(t + 1.1)});"]
    raise ValueError(kind)


def bar_anim(i, t):
    t = fq(t)
    v = bars[i][1]
    SFX.append((t, "rise"))
    SFX.append((fq(t + 0.9), "ding"))
    return [f"tl.fromTo('#s13b{i}',{{scaleY:0}},{{scaleY:1,duration:0.9,ease:'power3.out'}},{t});",
            f"tl.fromTo('#s13v{i}',{{opacity:0}},{{opacity:1,duration:0.2}},{t});",
            f"(function(){{const o={{v:0}};tl.to(o,{{v:{v},duration:0.9,ease:'power3.out',onUpdate:()=>{{document.getElementById('s13v{i}').textContent=Math.round(o.v)+'%';}}}},{t});}})();"]


ENTER = {
    "cut": "",
    "zoom": "tl.fromTo('#{i}-in',{{scale:1.45,filter:'blur(20px)',opacity:0}},{{scale:1,filter:'blur(0px)',opacity:1,duration:0.42,ease:'power4.out'}},{t});",
    "whip": "tl.fromTo('#{i}-in',{{xPercent:105,filter:'blur(16px)'}},{{xPercent:0,filter:'blur(0px)',duration:0.4,ease:'power4.out'}},{t});",
    "wipe": "tl.fromTo('#{i}-in',{{clipPath:'circle(0% at 50% 50%)'}},{{clipPath:'circle(80% at 50% 50%)',duration:0.5,ease:'power3.inOut'}},{t});",
    "flash": "tl.fromTo('#{i}-in',{{scale:1.18,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:'power3.out'}},{t});",
}
EXIT = {  # outgoing velocity matched to the next scene's entrance
    "zoom": "tl.to('#{i}-in',{{scale:1.25,filter:'blur(10px)',duration:0.3,ease:'power4.in'}},{t});",
    "whip": "tl.to('#{i}-in',{{xPercent:-35,filter:'blur(10px)',duration:0.3,ease:'power4.in'}},{t});",
    "wipe": "tl.to('#{i}-in',{{scale:0.92,duration:0.4,ease:'power3.in'}},{t});",
    "flash": "tl.to('#{i}-in',{{scale:1.1,duration:0.25,ease:'power3.in'}},{t});",
}
SEAM_SFX = {"zoom": "whoosh", "whip": "swish", "wipe": "whoosh", "flash": "boom"}

for z, s in enumerate(SC):
    i, st, en, p = s["id"], s["st"], s["en"], s["p"]
    nxt = SC[z + 1] if z + 1 < len(SC) else None
    # keep each scene up until the next one has fully covered it
    hold = fq(en + (0.5 if nxt and nxt["enter"] in ("wipe", "whip", "zoom", "flash") else 0))
    bgcls = "mgbg" + (" red" if p.get("red") else "") + (" yellow" if p.get("yellow") else "") + (" navy" if p.get("navy") else "")
    if s["kind"] == "broll":
        d = round(hold - st, 3)
        src = fit_clip(p["src"], d)
        media = (f'<video class="clip fsv" id="{i}-v" src="broll/{src}.mp4" muted playsinline '
                 f'data-start="{st}" data-duration="{d}" data-track-index="{2 + z % 2}"></video>'
                 '<div class="shade"></div><div class="ai-tag">Ilustrasi AI</div>')
        JS.append(f"tl.fromTo('#{i}-v',{{scale:1.0}},{{scale:1.1,duration:{d},ease:'sine.inOut'}},{st});")
        inner = media + p["html"]
        cls = "fs-in"
    elif s["kind"] == "still":
        inner = (f'<img class="fsv kb" id="{i}-img" src="{p["src"]}"/><div class="shade heavy"></div>' + p["html"])
        JS.append(f"tl.fromTo('#{i}-img',{{scale:1.08,filter:'blur(6px)'}},{{scale:1.18,filter:'blur(6px)',duration:{round(hold - st, 3)},ease:'none'}},{st});")
        cls = "fs-in"
    else:
        inner = '<div class="grid-bg"></div>' + p["html"]
        cls = f"fs-in {bgcls}"
    BODY.append(f'<div class="fs" id="{i}" style="z-index:{10 + z}"><div class="{cls}" id="{i}-in">{inner}</div></div>')
    JS.append(f"tl.set('#{i}',{{opacity:1}},{st});")
    if s["enter"] != "cut":
        JS.append(ENTER[s["enter"]].format(i=i, t=st))
        SFX.append((max(0, fq(st - 0.12)), SEAM_SFX[s["enter"]]))
        if s["enter"] in ("flash", "zoom"):
            JS.append(f"tl.fromTo('#flash',{{opacity:0.75}},{{opacity:0,duration:0.28,ease:'power2.out',immediateRender:false}},{st});")
    if nxt and nxt["enter"] in EXIT:
        JS.append(EXIT[nxt["enter"]].format(i=i, t=fq(en - 0.3)))
    JS.append(f"tl.set('#{i}',{{opacity:0}},{hold});")
    for sel, t, kind in p["anim"]:
        t = max(t, st + 0.12)
        JS.extend(bar_anim(sel, t) if isinstance(sel, int) else anim(sel, t, kind))

# ---------------------------------------------------------------- captions
EMPH = {"epilim", "separuh", "wajib", "mania", "200", "500", "1000", "2000", "1994", "jama", "nilai", "kecacatan"}
groups, cur = [], []
for w in W:
    cur.append(w)
    txt = " ".join(x["text"] for x in cur)
    if re.search(r"[,.?!:…]$", w["text"]) or len(cur) >= 3 or len(txt) > 16:
        groups.append(cur); cur = []
if cur:
    groups.append(cur)
CAP = []
for gi, g in enumerate(groups):
    gs = fq(g[0]["start"] - 0.04)
    ge = fq(groups[gi + 1][0]["start"] - 0.04) if gi + 1 < len(groups) else fq(g[-1]["end"] + 0.6)
    ge = min(ge, fq(g[-1]["end"] + 0.7))
    spans = []
    for wi, w in enumerate(g):
        t = re.sub(r"[,.:…]+$", "", w["text"])
        emph = norm(t) in EMPH
        spans.append(f'<span class="w{" em" if emph else ""}" id="c{gi}w{wi}">{E(t)}</span>')
        JS.append(f"tl.set('#c{gi}w{wi}',{{color:'#FFD23F',scale:1.05}},{fq(w['start'])});")
        if not emph:
            JS.append(f"tl.set('#c{gi}w{wi}',{{color:'#FFFFFF',scale:1}},{fq(max(w['end'], w['start'] + 0.12))});")
    CAP.append(f'<div class="cap" id="cg{gi}">{" ".join(spans)}</div>')
    JS.append(f"tl.set('#cg{gi}',{{opacity:1}},{gs});")
    JS.append(f"tl.fromTo('#cg{gi}',{{scale:0.8,y:16}},{{scale:1,y:0,duration:0.16,ease:'back.out(2.5)'}},{gs});")
    JS.append(f"tl.set('#cg{gi}',{{opacity:0}},{ge});")

# ---------------------------------------------------------------- page
CSS = (HERE / "style.css").read_text()
page = f"""<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Ubat Psikiatri #1 — Epilim</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{DUR}">
<div class="ground"></div>
{chr(10).join(BODY)}
<div id="flash"></div>
<div class="caps">{chr(10).join(CAP)}</div>
<div class="brand"><div class="brand-pill"><b>Dr Azren</b><span class="dot"></span><span>Spread Positivity</span></div></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(JS)}
window.__timelines["main"] = tl;
</script>
</body></html>"""
(HERE / "public/index.html").write_text(page)
json.dump(sorted(SFX), open(HERE / "sfx_cues.json", "w"))
print(f"duration {DUR}s, {len(SC)} scenes, {len(groups)} caption groups, {len(SFX)} sfx cues")
for s in SC:
    print(f"  {s['id']} {s['kind']:6} {s['st']:6.2f}–{s['en']:6.2f} ({s['en'] - s['st']:.2f}s) {s['enter']} {s['p'].get('src', '')}")
