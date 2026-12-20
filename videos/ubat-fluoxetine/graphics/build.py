"""Build the Fluoxetine explainer composition (public/index.html) from audio/words.json.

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
t_tapi = at("Tapi")
t_name = at("Namanya")
t_flx = at("FLUOXETINE")
t_hai = at("Hai")
t_f1 = at("Fluoxetine", t_hai)
t_guna = at("Ia", at("otak"))
t_dos = at("Dos")
t_pagi_s = at("selalunya", t_dos)
t_jika1 = at("Jika", t_dos)
t_ingat = at("Ingat")
t_kajian = at("Kajian")
t_mendapati = at("mendapati")
t_dan = at("Dan", t_mendapati)
t_kesan = at("Kesan")
t_biasa2 = at("Biasanya", t_kesan)
t_paling = at("Yang", at("berkurang"))
t_pada = at("pada", t_paling)
t_kel = at("Keluarga")
t_video = at("Video")
t_jika2 = at("Jika", at("nasihat"))
t_dapatkan = at("dapatkan", t_jika2)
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
    "sun": '<svg viewBox="0 0 24 24" class="ico"><circle cx="12" cy="12" r="5" fill="currentColor"/><g stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 1v3M12 20v3M1 12h3M20 12h3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/></g></svg>',
    "pin": '<svg viewBox="0 0 24 24" class="ico"><path d="M12 2a7 7 0 0 0-7 7c0 5.3 7 13 7 13s7-7.7 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z" fill="currentColor"/></svg>',
    "chat": '<svg viewBox="0 0 24 24" class="ico"><path d="M4 3h16a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H9l-5 4v-4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z" fill="currentColor"/></svg>',
    "check": '<svg viewBox="0 0 24 24" class="ico"><path d="M9 16.2 4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4z" fill="currentColor"/></svg>',
    "book": '<svg viewBox="0 0 24 24" class="ico"><path d="M4 4.5A2.5 2.5 0 0 1 6.5 2H20v17H6.5a1.5 1.5 0 0 0 0 3H20v-1H6.5" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "eye": '<svg viewBox="0 0 24 24" class="ico"><path d="M12 5C6 5 2 12 2 12s4 7 10 7 10-7 10-7-4-7-10-7zm0 11a4 4 0 1 1 0-8 4 4 0 0 1 0 8z" fill="currentColor"/></svg>',
}

# 1 hook: capsules
scene("s01", "broll", 0, t_tapi, "cut", dict(src="b1", ai=True, html=
      '<div class="hook"><div class="hk-a" id="s01a">PIL BAHAGIA?</div>'
      '<div class="hk-s" id="s01b">…kata ramai orang</div></div>',
      anim=[("#s01a", 0.05, "slam"), ("#s01b", at("Ramai"), "rise")]))
# 2 hook: rainy window -> morning light
scene("s02", "broll", t_tapi, t_name, "zoom", dict(src="b2", ai=True, html=
      '<div class="hook"><div class="hk-s" id="s02a">Bukan pil untuk rasa “happy”</div>'
      '<div class="hk-b" id="s02b">RAWAT KEMURUNGAN</div>'
      '<div class="chip mint" id="s02c">supaya kembali berfungsi</div></div>',
      anim=[("#s02a", at("bukan"), "rise"), ("#s02b", at("rawat"), "slam"), ("#s02c", at("berfungsi"), "pop")]))
# 3 title slam
scene("s03", "mg", t_name, t_hai + 0.3, "flash", dict(html=
      '<div class="center col"><div class="kicker" id="s03k">Siri Ubat Psikiatri · #2</div>'
      '<div class="title long" id="s03t">' + "".join(f'<span class="ltr">{c}</span>' for c in "FLUOXETINE") + '</div>'
      '<div class="sub" id="s03s">antidepresan SSRI</div></div>',
      anim=[("#s03k", t_name, "rise"), ("#s03t .ltr", t_flx - 0.1, "letters"), ("#s03s", t_flx + 0.45, "rise")]))
# 4 intro
scene("s04", "mg", t_hai + 0.3, t_f1, "whip", dict(html=
      '<div class="center col"><div class="sub" id="s04a">Hai, saya</div>'
      '<div class="name" id="s04b">Dr Azren</div>'
      '<div class="pill" id="s04c">Doktor Psikiatri</div></div>',
      anim=[("#s04a", t_hai + 0.3, "rise"), ("#s04b", at("Azren", t_hai), "slam"), ("#s04c", at("Azren", t_hai) + 0.3, "pop")]))
# 5 what is it: synapse
scene("s05", "broll", t_f1, t_guna, "zoom", dict(src="b3", ai=True, html=
      '<div class="stack top">' + chip("s05a", "Prozac", "chip big") +
      chip("s05b", "Antidepresan SSRI", "chip mint") + chip("s05c", "↑ Serotonin di otak", "chip") + '</div>',
      anim=[("#s05a", at("Prozac"), "pop"), ("#s05b", at("SSRI"), "pop"), ("#s05c", at("serotonin"), "pop")]))
# 6 uses: untangling yarn
scene("s06", "broll", t_guna, t_dos, "whip", dict(src="b4", ai=True, html=
      '<div class="stack top"><div class="sub light" id="s06z">Digunakan untuk</div>' +
      chip("s06a", "Kemurungan", "chip big") + chip("s06b", "OCD", "chip big") +
      chip("s06c", "Gangguan panik", "chip big") + '</div>',
      anim=[("#s06z", at("digunakan", t_guna), "rise"), ("#s06a", at("kemurungan", t_guna), "pop"),
            ("#s06b", at("OCD"), "pop"), ("#s06c", at("gangguan"), "pop")]))
# 7 starting dose
scene("s07", "mg", t_dos, t_pagi_s, "wipe", dict(html=
      '<div class="center col"><div class="kicker" id="s07k">DOS PERMULAAN</div>'
      '<div class="dose" id="s07a"><b>20</b><span>mg</span></div>'
      '<div class="note" id="s07n">sehari</div></div>',
      anim=[("#s07k", t_dos, "rise"), ("#s07a", at("20"), "pop"), ("#s07n", at("sehari", t_dos), "rise")]))
# 8 morning
scene("s08", "broll", t_pagi_s, t_jika1, "zoom", dict(src="b5", ai=True, html=
      '<div class="stack top">' + chip("s08a", ICON["sun"] + " Waktu pagi", "chip big") + '</div>',
      anim=[("#s08a", at("pagi", t_pagi_s), "pop")]))
# 9 titration ramp
scene("s09", "mg", t_jika1, t_ingat, "whip", dict(html=
      '<div class="center col"><div class="kicker" id="s09k">NAIK PERLAHAN-LAHAN</div>'
      '<div class="ramp" id="s09r">' + "".join(f'<div class="step" id="s09s{i}"></div>' for i in range(5)) + '</div>'
      '<div class="dose wide" id="s09d"><b>hingga 60</b><span>mg/hari</span></div></div>',
      anim=[("#s09k", t_jika1, "rise"), ("#s09r .step", at("naikkan"), "steps"), ("#s09d", at("60"), "pop")]))
# 10 2-4 weeks: seedling
scene("s10", "broll", t_ingat, t_kajian, "zoom", dict(src="b6", ai=True, html=
      '<div class="stack top"><div class="hk-b" id="s10a">2–4 MINGGU</div>' +
      chip("s10b", "untuk mula berkesan", "chip big") +
      chip("s10c", "Jangan putus asa di minggu pertama", "chip mint") + '</div>',
      anim=[("#s10a", at("dua", t_ingat), "slam"), ("#s10b", at("berkesan", t_ingat), "pop"), ("#s10c", at("putus"), "pop")]))
# 11 research: journal
scene("s11", "broll", t_kajian, t_mendapati, "wipe", dict(src="r_journal", ai=True, html=
      '<div class="stack top"><div class="kicker" id="s11k">KAJIAN BESAR</div>'
      '<div class="stamp sm" id="s11a">THE LANCET · 2018</div>' +
      chip("s11b", "116,000+ pesakit", "chip big") + '</div>',
      anim=[("#s11k", t_kajian, "rise"), ("#s11a", at("Lancet"), "stamp"), ("#s11b", at("116"), "pop")]))
# 12 all 21 better than placebo
scene("s12", "mg", t_mendapati, t_dan, "flash", dict(html=
      '<div class="center col"><div class="hk-b" id="s12a">SEMUA 21</div>'
      '<div class="sub" id="s12b">antidepresan yang dikaji</div>'
      '<div class="okbox" id="s12c">' + ICON["check"] + ' Lebih berkesan berbanding plasebo</div>'
      '<div class="foot" id="s12f">Cipriani et al., The Lancet 2018 · 522 kajian</div></div>',
      anim=[("#s12a", at("SEMUA"), "slam"), ("#s12b", at("antidepresan", t_mendapati), "rise"),
            ("#s12c", at("lebih", t_mendapati), "pop"), ("#s12f", at("plasebo", t_mendapati), "rise")]))
# 13 TADS bar chart
bars = [("Fluoxetine", 61, "#B79CFF", at("61")), ("Fluoxetine + CBT", 71, "#5EEAD4", at("71")),
        ("Plasebo", 35, "#8a9aa0", at("35"))]
scene("s13", "mg", t_dan, t_kesan, "wipe", dict(html=
      '<div class="center col"><div class="kicker" id="s13k">KAJIAN TADS · remaja murung bertambah baik</div><div class="chart">' +
      "".join(f'<div class="bar-col"><div class="bar-val" id="s13v{i}">0%</div><div class="bar-track">'
              f'<div class="bar" id="s13b{i}" style="height:{v * 1.3}%;background:{c}"></div></div>'
              f'<div class="bar-lbl">{n}</div></div>' for i, (n, v, c, _) in enumerate(bars)) +
      '</div><div class="foot" id="s13f">TADS, JAMA 2004 · remaja 12–17 tahun, 12 minggu</div></div>',
      anim=[("#s13k", t_dan, "rise")] + [(i, t, "bar") for i, (_, _, _, t) in enumerate(bars)] +
           [("#s13f", bars[0][3] + 0.4, "rise")]))
# 14 side effects
fx = [("Loya", at("loya")), ("Sakit kepala", at("sakit", t_kesan)), ("Susah tidur", at("susah")),
      ("Rasa resah", at("resah")), ("Keinginan intim berubah", at("keinginan"))]
scene("s14", "mg", t_kesan, t_biasa2, "flash", dict(html=
      '<div class="center col"><div class="kicker" id="s14k">KESAN SAMPINGAN BIASA</div><div class="grid">' +
      "".join(f'<div class="tile" id="s14t{i}"><span class="num">{i + 1}</span>{n}</div>' for i, (n, _) in enumerate(fx)) +
      '</div></div>',
      anim=[("#s14k", t_kesan, "rise")] + [(f"#s14t{i}", t, "pop") for i, (_, t) in enumerate(fx)]))
# 15 usually fades: night
scene("s15", "broll", t_biasa2, t_paling, "zoom", dict(src="b8", ai=True, html=
      '<div class="stack top">' + chip("s15a", ICON["check"] + " Biasanya berkurang", "chip big mint") +
      chip("s15b", "selepas beberapa minggu", "chip") + '</div>',
      anim=[("#s15a", at("berkurang"), "pop"), ("#s15b", at("beberapa", t_biasa2), "pop")]))
# 16 most important (red flash)
scene("s16", "mg", t_paling, t_pada, "flash", dict(red=True, html=
      '<div class="center col"><div class="warnico" id="s16i">' + ICON["warn"] + '</div>'
      '<div class="hk-b" id="s16a">PALING PENTING</div></div>',
      anim=[("#s16i", t_paling, "stamp"), ("#s16a", at("penting", t_paling), "slam")]))
# 17 under 25s
scene("s17", "mg", t_pada, t_kel, "whip", dict(html=
      '<div class="center col"><div class="sub" id="s17z">Orang muda</div>'
      '<div class="hk-b" id="s17a">BAWAH 25 TAHUN</div>'
      '<div class="warnbox wrap" id="s17b">' + ICON["warn"] + ' Mood &amp; fikiran negatif boleh jadi lebih teruk</div>' +
      chip("s17c", "di minggu-minggu awal", "chip big") + '</div>',
      anim=[("#s17z", at("muda"), "rise"), ("#s17a", at("25"), "slam"), ("#s17b", at("mood", t_pada), "stamp"),
            ("#s17c", at("minggu-minggu"), "pop")]))
# 18 family watch: teen + parent
scene("s18", "broll", t_kel, t_video, "zoom", dict(src="b7", ai=True, html=
      '<div class="stack top">' + chip("s18a", ICON["eye"] + " Keluarga perlu pantau", "chip big") +
      '<div class="warnbox wrap" id="s18b">Segera jumpa doktor jika tingkah laku berubah</div></div>',
      anim=[("#s18a", at("Keluarga"), "pop"), ("#s18b", at("segera"), "stamp")]))
# 19 disclaimer
scene("s19", "mg", t_video, t_jika2, "whip", dict(html=
      '<div class="center col"><div class="row gap2">' + chip("s19a", "Pendidikan sahaja", "chip") +
      chip("s19b", "Bukan diagnosis", "chip") + '</div>'
      '<div class="okbox" id="s19c">' + ICON["check"] + ' Teruskan ubat seperti biasa</div>'
      '<div class="stop" id="s19d"><div class="oct">STOP</div><div class="stoptx">JANGAN BERHENTI<br/>SECARA MENGEJUT</div></div></div>',
      anim=[("#s19a", t_video, "pop"), ("#s19b", at("bukan", t_video), "pop"), ("#s19c", at("teruskan"), "pop"),
            ("#s19d", at("Jangan", t_video), "slam")]))
# 20 symptoms over clinic room
sym = [("Kemurungan", at("kemurungan", t_jika2)), ("Anxiety", at("anxiety")), ("Perubahan tingkah laku", at("perubahan", t_jika2)),
       ("Masalah tidur", at("masalah", t_jika2))]
scene("s20", "broll", t_jika2, t_dapatkan, "wipe", dict(src="r_clinic", ai=True, html=
      '<div class="stack top"><div class="sub light" id="s20z">Jika anda alami…</div>' +
      "".join(chip(f"s20c{i}", n, "chip big") for i, (n, _) in enumerate(sym)) + '</div>',
      anim=[("#s20z", t_jika2, "rise")] + [(f"#s20c{i}", t, "pop") for i, (_, t) in enumerate(sym)]))
# 21 clinic CTA panel
scene("s21", "still", t_dapatkan, at("tulis"), "zoom", dict(src="broll/r_clinic_last.jpg", html=
      '<div class="center col"><div class="card" id="s21a"><div class="kicker dark">KONSULTASI &amp; SARINGAN</div>'
      '<div class="card-h">Kesihatan Mental</div><div class="card-n" id="s21b">bersama Dr Azren</div>'
      '<div class="pill yellow" id="s21c">' + ICON["pin"] + ' Klinik di Nilai</div></div></div>',
      anim=[("#s21a", t_dapatkan, "pop"), ("#s21b", at("Azren", t_dapatkan), "rise"), ("#s21c", at("klinik", t_dapatkan), "stamp")]))
# 22 book (3D)
book = ('<div class="scene3d"><div class="book" id="s22book">'
        '<div class="face front"><img src="books/book1.jpg"/><div class="gloss"></div></div>'
        '<div class="face back"></div><div class="face spine"><span>Dr, Saya Boleh Sembuh Ke?</span></div>'
        '<div class="face pages"></div><div class="face ptop"></div><div class="face pbot"></div></div>'
        '<div class="shadow" id="s22sh"></div></div>')
scene("s22", "mg", at("tulis"), t_kalau, "flash", dict(navy=True, html=
      '<div class="center col bookcol"><div class="kicker yel" id="s22k">' + ICON["book"] + ' BUKU SAYA</div>' + book +
      '<div class="pill yellow sm" id="s22a">Kisah pesakit + pendidikan kesihatan mental</div>'
      '<div class="pill white" id="s22b">Dapatkan di LINK BIO</div></div>',
      anim=[("#s22k", at("tulis"), "rise"), ("#s22book", at("tulis"), "book"), ("#s22a", at("bacaan"), "pop"),
            ("#s22b", at("pendidikan", at("bacaan")), "pop")]))
# 23 comment + follow + take care
scene("s23", "mg", t_kalau, DUR, "whip", dict(html=
      '<div class="center col"><div class="bubble" id="s23a"><div class="bub-h">' + ICON["chat"] +
      ' Pernah diberi Fluoxetine?</div><div class="bub-t">Kongsi pengalaman di komen</div></div>'
      '<div class="follow" id="s23b">FOLLOW</div><div class="sub light" id="s23c">untuk siri ubat psikiatri seterusnya</div>'
      '<div class="title tc" id="s23d">Take care!</div></div>',
      anim=[("#s23a", at("kongsikan"), "pop"), ("#s23b", at("Follow"), "slam"), ("#s23c", at("siri"), "rise"),
            ("#s23d", at("Take"), "slam")]))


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
        return ["tl.fromTo('#s22book',{rotationY:-200,rotationX:18,y:-260,scale:0.55},"
                f"{{rotationY:-28,rotationX:8,y:0,scale:1,duration:1.1,ease:'power3.out'}},{t});",
                f"tl.fromTo('#s22sh',{{opacity:0,scaleX:0.3}},{{opacity:0.55,scaleX:1,duration:1.1,ease:'power3.out'}},{t});",
                f"tl.to('#s22book',{{rotationY:-8,y:-14,duration:2.4,ease:'sine.inOut'}},{fq(t + 1.1)});"]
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
EMPH = {"fluoxetine", "prozac", "ssri", "semua", "20", "60", "21", "61", "71", "35", "116", "2018", "lancet", "tads", "25", "nilai"}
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
<title>Ubat Psikiatri #2 — Fluoxetine</title>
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
