"""Build the Quetiapine explainer (series #3) composition (public/index.html) from audio/words.json.

New visual language for this episode (indigo / coral / sky / cream, Archivo Black + DM Sans):
dial gauge for dose, progress rings for the study, glass checklist, metabolic icon tiles,
and a new transition set (stack, blinds, spin, glitch). Every element is anchored to a spoken
word, so a new voice take only needs a new words.json. Writes sfx_cues.json for the audio mix.
"""
import json, re, html, subprocess, math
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
t_tapi = at("Tapi")
t_name = at("Namanya")
t_q = at("QUETIAPINE")
t_hai = at("Hai")
t_q1 = at("Quetiapine", t_hai)
t_guna = at("Ia", at("otak"))
t_dos = at("Dos")
t_malam_s = at("selalunya", t_dos)
t_kemud = at("Kemudian")
t_untuk1 = at("Untuk", t_kemud)
t_800 = at("800")
t_dalam = at("Dalam", t_800)
t_58 = at("58")
t_kesan = at("Kesan")
t_jadi = at("Jadi", t_kesan)
t_paling = at("Yang", t_jadi)
t_qwarn = at("quetiapine", t_paling)
t_doktor = at("Doktor", t_qwarn)
t_gula2 = at("gula", t_doktor)
t_video = at("Video")
t_jika2 = at("Jika", at("nasihat"))
t_dapatkan = at("dapatkan", t_jika2)
t_kalau = at("Kalau")

# ---------------------------------------------------------------- helpers
SC = []


def scene(sid, kind, st, en, enter, payload):
    SC.append(dict(id=sid, kind=kind, st=fq(st), en=fq(en), enter=enter, p=payload))


def chip(cid, text, cls="chip"):
    return f'<div class="{cls}" id="{cid}">{text}</div>'


def hl(cid, text, cls="hl"):
    return f'<div class="{cls}" id="{cid}"><span class="hlbar"></span><span class="hltx">{text}</span></div>'


ICON = {
    "moon": '<svg viewBox="0 0 24 24" class="ico"><path d="M20 15.5A8.5 8.5 0 0 1 8.5 4 8.5 8.5 0 1 0 20 15.5z" fill="currentColor"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" class="ico"><path d="M12 2a7 7 0 0 0-7 7c0 5.3 7 13 7 13s7-7.7 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z" fill="currentColor"/></svg>',
    "chat": '<svg viewBox="0 0 24 24" class="ico"><path d="M4 3h16a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H9l-5 4v-4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z" fill="currentColor"/></svg>',
    "check": '<svg viewBox="0 0 24 24" class="ico"><path d="M9 16.2 4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4z" fill="currentColor"/></svg>',
    "book": '<svg viewBox="0 0 24 24" class="ico"><path d="M4 4.5A2.5 2.5 0 0 1 6.5 2H20v17H6.5a1.5 1.5 0 0 0 0 3H20v-1H6.5" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "up": '<svg viewBox="0 0 24 24" class="ico"><path d="M12 4l7 8h-4.5v8h-5v-8H5z" fill="currentColor"/></svg>',
    "scale": '<svg viewBox="0 0 24 24" class="ico"><rect x="3" y="3" width="18" height="18" rx="4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8 9a5 5 0 0 1 8 0l-3 3h-2z" fill="currentColor"/></svg>',
    "drop": '<svg viewBox="0 0 24 24" class="ico"><path d="M12 2s7 8 7 13a7 7 0 0 1-14 0c0-5 7-13 7-13z" fill="currentColor"/></svg>',
    "heart": '<svg viewBox="0 0 24 24" class="ico"><path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z" fill="currentColor"/></svg>',
    "alert": '<svg viewBox="0 0 24 24" class="ico"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M11 6h2v8h-2zM11 16h2v2h-2z" fill="currentColor"/></svg>',
    "hand": '<svg viewBox="0 0 24 24" class="ico"><path d="M7 11V5.5a1.5 1.5 0 0 1 3 0V10h.5V3.5a1.5 1.5 0 0 1 3 0V10h.5V4.5a1.5 1.5 0 0 1 3 0V12h.5V8.5a1.5 1.5 0 0 1 3 0V15a7 7 0 0 1-7 7h-1a7 7 0 0 1-6-3.4L4 14.5a1.5 1.5 0 0 1 2.6-1.5z" fill="currentColor"/></svg>',
    "lab": '<svg viewBox="0 0 24 24" class="ico"><path d="M9 2h6v2h-1v5l5.5 9.5A2 2 0 0 1 17.8 21H6.2a2 2 0 0 1-1.7-2.5L10 9V4H9z" fill="currentColor"/></svg>',
}


def dial(did, labels, v0=0):
    """Semicircle dose gauge 0..800 mg."""
    ticks = "".join(
        f'<text x="{350 + 360 * math.cos(math.pi - math.pi * v / 800):.1f}" y="{360 - 360 * math.sin(math.pi * v / 800):.1f}" '
        f'class="tick">{v}</text>' for v in (0, 200, 400, 600, 800))
    return (f'<div class="dial" id="{did}"><svg viewBox="-40 -40 780 440" class="dsvg">'
            '<path d="M50 350 A300 300 0 0 1 650 350" class="dtrack"/>'
            f'<path d="M50 350 A300 300 0 0 1 650 350" class="dprog" id="{did}p"/>'
            f'{ticks}<g id="{did}n"><line x1="350" y1="350" x2="110" y2="350" class="dneedle"/>'
            '<circle cx="350" cy="350" r="26" class="dhub"/></g></svg>'
            f'<div class="dval"><b id="{did}v">{v0}</b><span>mg/hari</span></div>' + labels + '</div>')


def ring(rid, label, color):
    return (f'<div class="ring" id="{rid}"><svg viewBox="0 0 340 340"><circle cx="170" cy="170" r="150" class="rtrack"/>'
            f'<circle cx="170" cy="170" r="150" class="rprog" id="{rid}p" style="stroke:{color}"/></svg>'
            f'<div class="rval"><b id="{rid}v">0%</b></div><div class="rlbl">{label}</div></div>')


# ---------------------------------------------------------------- scenes
# 1 hook: nightstand
scene("s01", "broll", 0, t_tapi, "cut", dict(src="b1", html=
      '<div class="hook">' + hl("s01a", "UBAT TIDUR?", "hl xl") +
      '<div class="hk-s" id="s01b">…ramai orang ingat begitu</div></div>',
      anim=[("#s01a", 0.05, "hl"), ("#s01b", at("Ramai"), "up")]))
# 2 hook: pills spilling
scene("s02", "broll", t_tapi, t_name, "blinds", dict(src="b2", html=
      '<div class="hook"><div class="hk-s" id="s02a">Sebenarnya ia ubat</div>' + hl("s02b", "ANTIPSIKOTIK", "hl lg") +
      chip("s02c", "untuk penyakit mental yang serius", "chip sky") + '</div>',
      anim=[("#s02a", at("sebenarnya", t_tapi), "up"), ("#s02b", at("antipsikotik"), "hl"), ("#s02c", at("penyakit"), "pop")]))
# 3 title
scene("s03", "mg", t_name, t_hai + 0.3, "glitch", dict(html=
      '<div class="center col"><div class="kicker" id="s03k">Siri Ubat Psikiatri · #3</div>'
      '<div class="title" id="s03t">' + "".join(f'<span class="ltr">{c}</span>' for c in "QUETIAPINE") + '</div>'
      '<div class="uline" id="s03u"></div><div class="sub" id="s03s">Seroquel · antipsikotik</div></div>',
      anim=[("#s03k", t_name, "up"), ("#s03t .ltr", t_q - 0.1, "drop"), ("#s03u", t_q + 0.35, "line"), ("#s03s", t_q + 0.5, "up")]))
# 4 intro
scene("s04", "mg", t_hai + 0.3, t_q1, "stack", dict(html=
      '<div class="center col"><div class="avatar" id="s04v">DA</div><div class="sub" id="s04a">Hai, saya</div>'
      '<div class="name" id="s04b">Dr Azren</div>'
      '<div class="pill" id="s04c">Doktor Psikiatri</div></div>',
      anim=[("#s04v", t_hai + 0.3, "pop"), ("#s04a", t_hai + 0.4, "up"), ("#s04b", at("Azren", t_hai), "slide"),
            ("#s04c", at("Azren", t_hai) + 0.3, "pop")]))
# 5 what is it: particle head
scene("s05", "broll", t_q1, t_guna, "spin", dict(src="b3", html=
      '<div class="stack top">' + chip("s05a", "Seroquel", "chip big") +
      chip("s05b", "Antipsikotik generasi ke-2", "chip coral") +
      '<div class="balance" id="s05c"><span class="bl" id="s05d">Dopamine</span><span class="bx">⇄</span>'
      '<span class="bl sky" id="s05e">Serotonin</span></div></div>',
      anim=[("#s05a", at("Seroquel"), "pop"), ("#s05b", at("generasi"), "pop"), ("#s05c", at("mengimbangkan"), "up"),
            ("#s05d", at("dopamine"), "pop"), ("#s05e", at("serotonin"), "pop")]))
# 6 uses: double exposure
scene("s06", "broll", t_guna, t_dos, "stack", dict(src="b4", html=
      '<div class="stack top"><div class="kicker light" id="s06z">Digunakan untuk</div>' +
      chip("s06a", "Skizofrenia", "chip big") + chip("s06b", "Episod mania", "chip big") +
      chip("s06c", "Kemurungan bipolar", "chip big coral") + '</div>',
      anim=[("#s06z", at("digunakan", t_guna), "up"), ("#s06a", at("skizofrenia"), "slide"),
            ("#s06b", at("mania", t_guna), "slide"), ("#s06c", at("kemurungan", t_guna), "slide")]))
# 7 starting dose dial
scene("s07", "mg", t_dos, t_malam_s, "blinds", dict(html=
      '<div class="center col"><div class="kicker" id="s07k">DOS PERMULAAN</div>' +
      dial("d1", '<div class="dlbl" id="s07l">selalunya waktu malam</div>') + '</div>',
      anim=[("#s07k", t_dos, "up"), ("d1", at("50"), "needle:0:50"), ("#s07l", at("sehari", t_dos), "up")]))
# 8 at night: peaceful sleep
scene("s08", "broll", t_malam_s, t_kemud, "spin", dict(src="b5", html=
      '<div class="stack top">' + chip("s08a", ICON["moon"] + " Waktu malam", "chip big") + '</div>',
      anim=[("#s08a", at("malam", t_malam_s), "pop")]))
# 9 titration: glass stairs
scene("s09", "broll", t_kemud, t_untuk1, "stack", dict(src="b6", html=
      '<div class="stack top">' + hl("s09a", "NAIK<br>PERLAHAN-LAHAN", "hl md") +
      chip("s09b", "dalam beberapa hari", "chip big") + '</div>',
      anim=[("#s09a", at("naikkan"), "hl"), ("#s09b", at("beberapa"), "pop")]))
# 10 target doses dial
scene("s10", "mg", t_untuk1, t_dalam, "blinds", dict(html=
      '<div class="center col"><div class="kicker" id="s10k">DOS BIASA</div>' +
      dial("d2", v0=50, labels='<div class="dlbl" id="s10a"><i class="dot coral"></i>Kemurungan bipolar: <b>300 mg</b></div>'
                 '<div class="dlbl" id="s10b"><i class="dot sky"></i>Skizofrenia &amp; mania: <b>hingga 750–800 mg</b></div>') + '</div>',
      anim=[("#s10k", t_untuk1, "up"), ("d2", t_untuk1, "needle0:0:50"), ("d2", at("300"), "needle:50:300"),
            ("#s10a", at("300"), "slide"), ("d2", at("750"), "needle:300:800"), ("#s10b", at("750"), "slide")]))
# 11 research: lab
scene("s11", "broll", t_dalam, t_58, "spin", dict(src="b7", html=
      '<div class="stack top"><div class="kicker light" id="s11k">' + ICON["lab"] + ' KAJIAN BOLDER</div>'
      '<div class="journal" id="s11a"><span>American Journal of Psychiatry</span><b>2005</b></div></div>',
      anim=[("#s11k", t_dalam, "up"), ("#s11a", at("American"), "stamp")]))
# 12 progress rings
scene("s12", "mg", t_58, t_kesan, "glitch", dict(html=
      '<div class="center col"><div class="kicker" id="s12k">Bertambah baik · bipolar</div><div class="rings">' +
      ring("r1", "Quetiapine", "#FF7A59") + ring("r2", "Plasebo", "#8b90c9") +
      '</div><div class="foot" id="s12f">Calabrese et al., Am J Psychiatry 2005 (BOLDER I) · 8 minggu</div></div>',
      anim=[("#s12k", t_58, "up"), ("r1", t_58, "ring:58"), ("r2", at("36"), "ring:36"), ("#s12f", at("36") + 0.5, "up")]))
# 13 side effects: glass checklist over drowsy worker
fx = [("Mengantuk", at("mengantuk")), ("Mulut kering", at("mulut")), ("Sembelit", at("sembelit")),
      ("Pening bila bangun mengejut", at("pening"))]
scene("s13", "broll", t_kesan, t_jadi, "stack", dict(src="b8", html=
      '<div class="stack top"><div class="glass" id="s13g"><div class="kicker dark" id="s13k">KESAN SAMPINGAN BIASA</div>' +
      "".join(f'<div class="crow" id="s13r{i}"><span class="cbox" id="s13c{i}">{ICON["check"]}</span>{n}</div>'
              for i, (n, _) in enumerate(fx)) + '</div></div>',
      anim=[("#s13g", t_kesan, "pop")] + [(f"s13{i}", t, "check") for i, (_, t) in enumerate(fx)]))
# 14 get up slowly
scene("s14", "broll", t_jadi, t_paling, "spin", dict(src="b9", html=
      '<div class="stack top">' + hl("s14a", "BANGUN<br>PERLAHAN-LAHAN", "hl md") + '</div>',
      anim=[("#s14a", at("bangun", t_jadi), "hl")]))
# 15 most important: coral alert
scene("s15", "mg", t_paling, t_qwarn, "glitch", dict(alert=True, html=
      '<div class="center col"><div class="pulse" id="s15p"></div><div class="alertico" id="s15i">' + ICON["alert"] + '</div>'
      '<div class="hk-x" id="s15a">PALING PENTING</div></div>',
      anim=[("#s15i", t_paling, "pin"), ("#s15p", t_paling + 0.2, "ripple"), ("#s15a", at("penting", t_paling), "slam")]))
# 16 metabolic tiles
mt = [("Berat badan", "scale", at("berat", t_qwarn)), ("Gula", "drop", at("gula", t_qwarn)),
      ("Kolesterol", "heart", at("kolesterol"))]
scene("s16", "mg", t_qwarn, t_doktor, "blinds", dict(html=
      '<div class="center col"><div class="kicker" id="s16k">Boleh menaikkan</div><div class="mtiles">' +
      "".join(f'<div class="mtile" id="s16t{i}"><div class="mico">{ICON[ic]}</div><div class="mname">{n}</div>'
              f'<div class="mup">{ICON["up"]}</div></div>' for i, (n, ic, _) in enumerate(mt)) +
      '</div><div class="sub" id="s16s">dalam darah</div></div>',
      anim=[("#s16k", t_qwarn, "up")] + [(f"#s16t{i}", t, "tile") for i, (_, _, t) in enumerate(mt)] +
           [("#s16s", at("darah", t_qwarn), "up")]))
# 17 doctor monitors: scale
scene("s17", "broll", t_doktor, t_gula2, "stack", dict(src="b10", html=
      '<div class="stack top"><div class="kicker light" id="s17k">Doktor akan pantau</div>' +
      chip("s17a", ICON["scale"] + " Berat badan", "chip big") + '</div>',
      anim=[("#s17k", t_doktor, "up"), ("#s17a", at("berat", t_doktor), "pop")]))
# 18 glucose / lipids
scene("s18", "broll", t_gula2, t_video, "spin", dict(src="b11", html=
      '<div class="stack top">' + chip("s18a", ICON["drop"] + " Gula &amp; lemak darah", "chip big") +
      hl("s18b", "SECARA BERKALA", "hl md") + '</div>',
      anim=[("#s18a", t_gula2, "pop"), ("#s18b", at("berkala"), "hl")]))
# 19 disclaimer
scene("s19", "mg", t_video, t_jika2, "stack", dict(html=
      '<div class="center col"><div class="row gap2">' + chip("s19a", "Pendidikan sahaja", "chip") +
      chip("s19b", "Bukan diagnosis", "chip") + '</div>'
      '<div class="okbox" id="s19c">' + ICON["check"] + ' Teruskan ubat seperti biasa</div>'
      '<div class="dont" id="s19d"><div class="dico">' + ICON["hand"] + '</div><div class="dtx">JANGAN BERHENTI<br/>SECARA MENGEJUT</div></div></div>',
      anim=[("#s19a", t_video, "pop"), ("#s19b", at("bukan", t_video), "pop"), ("#s19c", at("teruskan"), "slide"),
            ("#s19d", at("Jangan", t_video), "slam")]))
# 20 symptoms over clinic desk
sym = [("Kemurungan", at("kemurungan", t_jika2)), ("Anxiety", at("anxiety")),
       ("Perubahan tingkah laku", at("perubahan", t_jika2)), ("Masalah tidur", at("masalah", t_jika2))]
scene("s20", "broll", t_jika2, t_dapatkan, "blinds", dict(src="b12", html=
      '<div class="stack top"><div class="kicker light" id="s20z">Jika anda alami…</div>' +
      "".join(chip(f"s20c{i}", n, "chip big") for i, (n, _) in enumerate(sym)) + '</div>',
      anim=[("#s20z", t_jika2, "up")] + [(f"#s20c{i}", t, "slide") for i, (_, t) in enumerate(sym)]))
# 21 clinic CTA card with pin drop
scene("s21", "still", t_dapatkan, at("tulis"), "spin", dict(src="broll/b12_last.jpg", html=
      '<div class="center col"><div class="card" id="s21a"><div class="pinwrap"><div class="pinico" id="s21p">' + ICON["pin"] +
      '</div><div class="pinshadow" id="s21s"></div></div><div class="kicker dark">KONSULTASI &amp; SARINGAN</div>'
      '<div class="card-h">Kesihatan Mental</div><div class="card-n" id="s21b">bersama Dr Azren</div>'
      '<div class="pill coral" id="s21c">Klinik di Nilai</div></div></div>',
      anim=[("#s21a", t_dapatkan, "pop"), ("#s21b", at("Azren", t_dapatkan), "up"), ("#s21p", at("klinik", t_dapatkan), "pin"),
            ("#s21c", at("Nilai"), "pop")]))
# 22 book (3D) with rotating rays
book = ('<div class="scene3d"><div class="rays" id="s22r"></div><div class="book" id="s22book">'
        '<div class="face front"><img src="books/book1.jpg"/><div class="gloss"></div></div>'
        '<div class="face back"></div><div class="face spine"><span>Dr, Saya Boleh Sembuh Ke?</span></div>'
        '<div class="face pages"></div><div class="face ptop"></div><div class="face pbot"></div></div>'
        '<div class="shadow" id="s22sh"></div></div>')
scene("s22", "mg", at("tulis"), t_kalau, "glitch", dict(html=
      '<div class="center col bookcol"><div class="kicker" id="s22k">' + ICON["book"] + ' BUKU SAYA</div>' + book +
      '<div class="pill cream sm" id="s22a">Kisah pesakit + pendidikan kesihatan mental</div>'
      '<div class="pill coral" id="s22b">Dapatkan di LINK BIO</div></div>',
      anim=[("#s22k", at("tulis"), "up"), ("#s22book", at("tulis"), "book"), ("#s22a", at("bacaan"), "pop"),
            ("#s22b", at("pendidikan", at("bacaan")), "pop")]))
# 23 comment + follow + take care
scene("s23", "mg", t_kalau, DUR, "stack", dict(html=
      '<div class="center col"><div class="chatq" id="s23a"><div class="typing" id="s23t"><i></i><i></i><i></i></div>'
      '<div class="cq-h" id="s23h">' + ICON["chat"] + ' Pernah diberi Quetiapine?</div>'
      '<div class="cq-t" id="s23m">Kongsi pengalaman di komen</div></div>'
      '<div class="followbtn" id="s23b"><span>+ FOLLOW</span><i class="ripple" id="s23r"></i></div>'
      '<div class="sub" id="s23c">untuk siri ubat psikiatri seterusnya</div>'
      '<div class="tcare" id="s23d">Take care!</div></div>',
      anim=[("#s23a", t_kalau, "pop"), ("s23", at("kongsikan"), "typing"), ("#s23b", at("Follow"), "pop"),
            ("#s23r", at("Follow") + 0.25, "ripple"), ("#s23c", at("siri"), "up"), ("#s23d", at("Take"), "slam")]))


# ---------------------------------------------------------------- animation primitives
ARC = 942.48  # semicircle length (r=300)
CIRC = 942.48  # ring circumference (r=150)


def anim(sel, t, kind):
    t = fq(t)
    q = json.dumps(sel)
    if kind == "slam":
        SFX.append((t, "hit"))
        return [f"tl.fromTo({q},{{opacity:0,scale:1.7,y:-30}},{{opacity:1,scale:1,y:0,duration:0.3,ease:'power4.out'}},{t});"]
    if kind == "up":
        return [f"tl.fromTo({q},{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.45,ease:'power3.out'}},{t});"]
    if kind == "slide":
        SFX.append((t, "pop"))
        return [f"tl.fromTo({q},{{opacity:0,x:-120}},{{opacity:1,x:0,duration:0.42,ease:'power3.out'}},{t});"]
    if kind == "pop":
        SFX.append((t, "pop"))
        return [f"tl.fromTo({q},{{opacity:0,scale:0.7,y:24}},{{opacity:1,scale:1,y:0,duration:0.4,ease:'back.out(2)'}},{t});"]
    if kind == "hl":
        SFX.append((t, "swish"))
        return [f"tl.fromTo({json.dumps(sel + ' .hlbar')},{{scaleX:0}},{{scaleX:1,duration:0.38,ease:'power3.inOut'}},{t});",
                f"tl.fromTo({json.dumps(sel + ' .hltx')},{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3,ease:'power3.out'}},{fq(t + 0.12)});"]
    if kind == "drop":
        SFX.append((t, "boom"))
        return [f"tl.fromTo({q},{{opacity:0,y:-240}},{{opacity:1,y:0,duration:0.55,ease:'bounce.out',stagger:0.05}},{t});"]
    if kind == "line":
        return [f"tl.fromTo({q},{{scaleX:0}},{{scaleX:1,duration:0.5,ease:'power3.inOut'}},{t});"]
    if kind == "stamp":
        SFX.append((t, "hit"))
        return [f"tl.fromTo({q},{{opacity:0,scale:2.2,rotation:8}},{{opacity:1,scale:1,rotation:2,duration:0.3,ease:'power4.in'}},{t});"]
    if kind == "pin":
        SFX.append((t, "hit"))
        return [f"tl.fromTo({q},{{opacity:0,y:-220}},{{opacity:1,y:0,duration:0.6,ease:'bounce.out'}},{t});"]
    if kind == "ripple":
        return [f"tl.fromTo({q},{{opacity:0.8,scale:0.3}},{{opacity:0,scale:2.2,duration:0.9,ease:'power2.out'}},{t});"]
    if kind == "tile":
        SFX.append((t, "rise"))
        return [f"tl.fromTo({q},{{opacity:0,y:80,scale:0.8}},{{opacity:1,y:0,scale:1,duration:0.45,ease:'back.out(1.8)'}},{t});",
                f"tl.fromTo({json.dumps(sel + ' .mup')},{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.35,ease:'power3.out'}},{fq(t + 0.3)});"]
    if kind == "book":
        SFX.append((t, "whoosh"))
        return ["tl.fromTo('#s22book',{rotationY:-160,rotationX:50,y:420,scale:0.5,opacity:0},"
                f"{{rotationY:-26,rotationX:6,y:0,scale:1,opacity:1,duration:1.2,ease:'power3.out'}},{t});",
                f"tl.fromTo('#s22sh',{{opacity:0,scaleX:0.3}},{{opacity:0.5,scaleX:1,duration:1.2,ease:'power3.out'}},{t});",
                f"tl.fromTo('#s22r',{{opacity:0,rotation:0}},{{opacity:1,rotation:40,duration:{round(t_kalau - t + 0.5, 2)},ease:'none'}},{t});",
                f"tl.to('#s22book',{{rotationY:-6,y:-12,duration:2.4,ease:'sine.inOut'}},{fq(t + 1.2)});"]
    raise ValueError(kind)


def special(key, t, kind):
    t = fq(t)
    if kind.startswith("needle"):
        _, a, b = kind.split(":")
        a, b = int(a), int(b)
        if kind.startswith("needle0"):  # put a fresh dial at value b without motion
            return [f"tl.set('#{key}n',{{rotation:{180 * b / 800},svgOrigin:'350 350'}},{t});",
                    f"tl.set('#{key}p',{{strokeDashoffset:{round(ARC * (1 - b / 800), 1)}}},{t});"]
        SFX.append((t, "rise"))
        return [f"tl.fromTo('#{key}n',{{rotation:{180 * a / 800},svgOrigin:'350 350'}},{{rotation:{180 * b / 800},svgOrigin:'350 350',duration:0.9,ease:'power3.out',immediateRender:false}},{t});",
                f"tl.fromTo('#{key}p',{{strokeDashoffset:{round(ARC * (1 - a / 800), 1)}}},{{strokeDashoffset:{round(ARC * (1 - b / 800), 1)},duration:0.9,ease:'power3.out',immediateRender:false}},{t});",
                f"(function(){{const el=document.getElementById('{key}v');const o={{v:{a}}};tl.fromTo(o,{{v:{a}}},{{v:{b},duration:0.9,ease:'power3.out',immediateRender:false,"
                f"onUpdate:()=>{{el.textContent=Math.round(o.v);}}}},{t});}})();"]
    if kind.startswith("ring"):
        v = int(kind.split(":")[1])
        SFX.append((t, "rise"))
        SFX.append((fq(t + 1.0), "ding"))
        return [f"tl.fromTo('#{key}',{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.35,ease:'back.out(2)'}},{t});",
                f"tl.fromTo('#{key}p',{{strokeDashoffset:{CIRC}}},{{strokeDashoffset:{round(CIRC * (1 - v / 100), 1)},duration:1.0,ease:'power3.out'}},{t});",
                f"(function(){{const o={{v:0}};tl.to(o,{{v:{v},duration:1.0,ease:'power3.out',onUpdate:()=>{{document.getElementById('{key}v').textContent=Math.round(o.v)+'%';}}}},{t});}})();"]
    if kind == "check":
        i = key[-1]
        SFX.append((t, "ding"))
        return [f"tl.fromTo('#s13r{i}',{{opacity:0,x:60}},{{opacity:1,x:0,duration:0.4,ease:'power3.out'}},{t});",
                f"tl.fromTo('#s13c{i}',{{scale:0}},{{scale:1,duration:0.45,ease:'elastic.out(1,0.5)'}},{fq(t + 0.15)});"]
    if kind == "typing":
        return [f"tl.fromTo('#{key}t i',{{y:0}},{{y:-14,duration:0.25,ease:'power2.out',yoyo:true,repeat:3,stagger:0.08}},{fq(t - 1.2)});",
                f"tl.to('#{key}t',{{opacity:0,height:0,duration:0.2}},{t});",
                f"tl.fromTo('#{key}h',{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.35,ease:'power3.out'}},{t});",
                f"tl.fromTo('#{key}m',{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.35,ease:'power3.out'}},{fq(t + 0.2)});"]
    raise ValueError(kind)


ENTER = {
    "cut": "",
    "stack": "tl.fromTo('#{i}-in',{{yPercent:100,rotation:3}},{{yPercent:0,rotation:0,duration:0.5,ease:'power4.out'}},{t});",
    "blinds": "tl.fromTo('#{i}-in',{{clipPath:'inset(50% 0% 50% 0%)'}},{{clipPath:'inset(0% 0% 0% 0%)',duration:0.5,ease:'power3.inOut'}},{t});",
    "spin": "tl.fromTo('#{i}-in',{{rotationY:-75,scale:0.85,transformPerspective:1600,opacity:0}},{{rotationY:0,scale:1,opacity:1,duration:0.5,ease:'power3.out'}},{t});",
    "glitch": "tl.fromTo('#{i}-in',{{x:-70,skewX:18,opacity:0}},{{x:0,skewX:0,opacity:1,duration:0.3,ease:'steps(6)'}},{t});",
}
EXIT = {  # outgoing motion matched to the next scene's entrance
    "stack": "tl.to('#{i}-in',{{scale:0.9,yPercent:-6,duration:0.45,ease:'power2.in'}},{t});",
    "blinds": "tl.to('#{i}-in',{{scale:1.06,duration:0.4,ease:'power3.in'}},{t});",
    "spin": "tl.to('#{i}-in',{{rotationY:30,scale:0.92,transformPerspective:1600,duration:0.35,ease:'power3.in'}},{t});",
    "glitch": "tl.to('#{i}-in',{{x:50,skewX:-12,duration:0.2,ease:'steps(4)'}},{t});",
}
SEAM_SFX = {"stack": "swish", "blinds": "whoosh", "spin": "whoosh", "glitch": "hit"}

for z, s in enumerate(SC):
    i, st, en, p = s["id"], s["st"], s["en"], s["p"]
    nxt = SC[z + 1] if z + 1 < len(SC) else None
    hold = fq(en + (0.5 if nxt and nxt["enter"] != "cut" else 0))
    if s["kind"] == "broll":
        d = round(hold - st, 3)
        src = fit_clip(p["src"], d)
        media = (f'<video class="clip fsv" id="{i}-v" src="broll/{src}.mp4" muted playsinline '
                 f'data-start="{st}" data-duration="{d}" data-track-index="{2 + z % 2}"></video>'
                 '<div class="shade"></div><div class="ai-tag">Ilustrasi AI</div>')
        JS.append(f"tl.fromTo('#{i}-v',{{scale:1.1,xPercent:-2}},{{scale:1.0,xPercent:2,duration:{d},ease:'sine.inOut'}},{st});")
        inner = media + p["html"]
        cls = "fs-in"
    elif s["kind"] == "still":
        inner = (f'<img class="fsv" id="{i}-img" src="{p["src"]}"/><div class="shade heavy"></div>' + p["html"])
        JS.append(f"tl.fromTo('#{i}-img',{{scale:1.06,filter:'blur(5px)'}},{{scale:1.16,filter:'blur(5px)',duration:{round(hold - st, 3)},ease:'none'}},{st});")
        cls = "fs-in"
    else:
        inner = '<div class="dots-bg"></div><div class="orb"></div>' + p["html"]
        cls = "fs-in mgbg" + (" alert" if p.get("alert") else "")
    BODY.append(f'<div class="fs" id="{i}" style="z-index:{10 + z}"><div class="{cls}" id="{i}-in">{inner}</div></div>')
    JS.append(f"tl.set('#{i}',{{opacity:1}},{st});")
    if s["enter"] != "cut":
        JS.append(ENTER[s["enter"]].format(i=i, t=st))
        SFX.append((max(0, fq(st - 0.12)), SEAM_SFX[s["enter"]]))
        if s["enter"] == "glitch":
            JS.append(f"tl.fromTo('#gbar',{{opacity:0.9,scaleY:1,yPercent:-60}},{{opacity:0,scaleY:0.2,yPercent:60,duration:0.3,ease:'steps(5)',immediateRender:false}},{st});")
    if nxt and nxt["enter"] in EXIT:
        JS.append(EXIT[nxt["enter"]].format(i=i, t=fq(en - 0.3)))
    JS.append(f"tl.set('#{i}',{{opacity:0}},{hold});")
    for sel, t, kind in p["anim"]:
        t = max(t, st + 0.12) if not kind.startswith("needle0") else t
        if sel.startswith("#"):
            JS.extend(anim(sel, t, kind))
        else:
            JS.extend(special(sel, t, kind))

# ---------------------------------------------------------------- captions (boxed, coral active word)
EMPH = {"quetiapine", "seroquel", "antipsikotik", "50", "300", "750", "800", "58", "36", "2005", "bolder",
        "dopamine", "serotonin", "nilai", "berkala"}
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
        JS.append(f"tl.set('#c{gi}w{wi}',{{backgroundColor:'#FF7A59',color:'#14163A'}},{fq(w['start'])});")
        JS.append(f"tl.set('#c{gi}w{wi}',{{backgroundColor:'rgba(255,122,89,0)',color:'{'#7DD3FC' if emph else '#FFFFFF'}'}},{fq(max(w['end'], w['start'] + 0.12))});")
    CAP.append(f'<div class="cap" id="cg{gi}"><div class="capbox">{"".join(spans)}</div></div>')
    JS.append(f"tl.set('#cg{gi}',{{opacity:1}},{gs});")
    JS.append(f"tl.fromTo('#cg{gi} .capbox',{{y:24,opacity:0}},{{y:0,opacity:1,duration:0.14,ease:'power3.out'}},{gs});")
    JS.append(f"tl.set('#cg{gi}',{{opacity:0}},{ge});")

# ---------------------------------------------------------------- page
CSS = (HERE / "style.css").read_text()
page = f"""<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Ubat Psikiatri #3 — Quetiapine</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{DUR}">
<div class="ground"></div>
{chr(10).join(BODY)}
<div id="gbar"></div>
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
