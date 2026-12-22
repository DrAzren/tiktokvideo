"""Build the Clonazepam explainer (series #4) composition (public/index.html) from audio/words.json.

Visual language for this episode: plum / amber / mint / cream, Bricolage Grotesque + Figtree, with its own
cards (ECG hook, caution tape, ID badge, medicine label, icon arrays, flip cards, taper ramp), transitions
(iris, doors, diag, drop) and marker-pen captions. Every element is anchored to a spoken word.
Writes sfx_cues.json for the audio mix.
"""
import json, re, html, subprocess, math, sys
from pathlib import Path

HERE = Path(__file__).parent
W = json.load(open(HERE.parent / "audio/words.json"))["words"]
DUR = round(W[-1]["end"] + 1.1, 2)
norm = lambda s: re.sub(r"[^\w]", "", s.lower())
E = html.escape


def at(word, after=0.0):
    for w in W:
        if norm(w["text"]) == norm(word) and w["start"] >= after - 1e-6:
            return round(w["start"], 3)
    raise KeyError(f"{word!r} after {after}")


def fq(t):
    return round(round(t * 30) / 30, 4)


def fit_clip(src, need, start=0.0, whole=False):
    """30 fps B-roll of `need` s from broll/<src>.mp4: slowed (or, with whole, retimed to use the rest of the clip)."""
    raw = HERE.parent / f"broll/{src}.mp4"
    if not raw.exists():
        return None
    have = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(raw)])) - start
    need += 0.1
    f = need / (have - 0.05) if whole or need > have - 0.05 else 1.0
    if 1 < f < 1.05: f = 1.0   # a few missing frames: hold the last one rather than warp every frame
    out = f"{src}_{start:.2f}_{f:.3f}_{need:.2f}"
    path = HERE / f"public/broll/{out}.mp4"
    if not path.exists() and "--draft" in sys.argv:
        return None
    if not path.exists():
        fps = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", str(raw)], text=True).strip()
        smooth = "" if fps == "30/1" and abs(f - 1) < 0.01 else ",minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-i", str(raw), "-vf",
                        f"setpts={f}*(PTS-STARTPTS){smooth},scale=1080:1920:flags=lanczos,tpad=stop_mode=clone:stop_duration=1",
                        "-t", str(need), "-r", "30", "-an", "-c:v", "libx264", "-crf", "17", "-g", "15", "-pix_fmt", "yuv420p", str(path.with_suffix(".part.mp4"))], check=True)
        path.with_suffix(".part.mp4").rename(path)
    return out


SFX, JS, BODY, SC = [], [], [], []

# ---------------------------------------------------------------- anchors
t_bila = at("Bila"); t_tapi = at("Tapi"); t_nama = at("Namanya"); t_c = at("CLONAZEPAM")
t_hai = at("Hai"); t_c1 = at("Clonazepam", t_hai); t_ia = at("Ia", t_c1); t_guna = at("Ia", at("otak"))
t_dos = at("Untuk", t_guna + 1.5); t_bahagi = at("dibahagi"); t_selepas = at("Selepas")
t_sawan = at("Untuk", t_selepas); t_selalu = at("Selalunya"); t_dalam = at("Dalam"); t_62 = at("62")
t_kesan = at("Kesan", t_62); t_meng = at("mengantuk"); t_jadi = at("Jadi", t_meng); t_kalau1 = at("kalau", t_jadi)
t_warga = at("Warga"); t_paling = at("Yang", t_warga); t_lama0 = at("kalau", t_paling); t_jangan = at("Jangan", t_lama0)
t_henti = at("Bila", t_jangan); t_turun = at("turunkan"); t_video = at("Video"); t_stop = at("Jangan", t_video)
t_jika = at("Jika", t_stop); t_dapat = at("dapatkan", t_jika); t_buku = at("Saya", at("Nilai")); t_kalau = at("Kalau", t_buku)


# ---------------------------------------------------------------- helpers
def scene(sid, kind, st, en, enter, html_, anim, **p):
    SC.append(dict(id=sid, kind=kind, st=fq(st), en=fq(en), enter=enter, html=html_, anim=anim, p=p))


def svg(body, cls="ico", vb="0 0 24 24"):
    return f'<svg viewBox="{vb}" class="{cls}">{body}</svg>'


F = 'fill="currentColor"'
S = 'fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
ICON = {
    "sun": svg(f'<circle cx="12" cy="12" r="4.6" {F}/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2" {S}/>'),
    "moon": svg(f'<path d="M20 15.5A8.5 8.5 0 0 1 8.5 4 8.5 8.5 0 1 0 20 15.5z" {F}/>'),
    "pin": svg(f'<path d="M12 2a7 7 0 0 0-7 7c0 5.3 7 13 7 13s7-7.7 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z" {F}/>'),
    "zzz": svg(f'<path d="M4 6h7l-7 8h7M14 10h5l-5 6h5" {S}/>'),
    "spiral": svg(f'<path d="M12 12a1.5 1.5 0 1 1 1.6 1.5 3.4 3.4 0 1 1 2-3.4A5.6 5.6 0 1 1 9 7.2 8 8 0 0 1 20 12" {S}/>'),
    "wobble": svg(f'<circle cx="15.5" cy="4" r="2.2" {F}/><path d="M14 8l-3 6 3 3-1 5M11 14l-5 5M13.5 9.5l5 2.5M13 9L8 9" {S}/><path d="M3 8c1.2 1.2 1.2 2.8 0 4" {S}/>'),
    "focus": svg(f'<path d="M3 8V4h4M17 4h4v4M21 16v4h-4M7 20H3v-4" {S}/><path d="M8 10.5c1.4-1.6 2.6 1.6 4 0s2.6-1.6 4 0M8 14c1.4-1.6 2.6 1.6 4 0s2.6-1.6 4 0" {S}/>'),
    "tab": svg(f'<circle cx="10" cy="13" r="7.5" {S}/><path d="M5 18L15 8" {S}/><path d="M19 3v6M16 6h6" {S}/>'),
    "glass": svg(f'<path d="M5 3h14l-1.5 8a5.6 5.6 0 0 1-11 0zM12 16v5M8 21h8" {S}/><path d="M6 8h12l-.6 3a5.5 5.5 0 0 1-10.8 0z" {F}/>'),
    "caps": svg(f'<path d="M4.5 19.5a4.6 4.6 0 0 1 0-6.5L13 4.500a4.6 4.6 0 0 1 6.500 6.500L11 19.500a4.6 4.600 0 0 1-6.500 0z" {S}/><path d="M8.700 8.700l6.500 6.500" {S}/>'),
    "link": svg(f'<path d="M10 14a4.500 4.500 0 0 0 6.400 0l3.200-3.200a4.500 4.500 0 0 0-6.400-6.400L12 5.600M14 10a4.500 4.500 0 0 0-6.400 0l-3.200 3.200a4.500 4.500 0 0 0 6.400 6.400L12 18.400" {S}/>'),
    "chat": svg(f'<path d="M4 3h16a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H9l-5 4v-4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z" {F}/>'),
    "heart": svg(f'<path d="M12 21s-8-5.200-8-11a4.500 4.500 0 0 1 8-2.800A4.500 4.500 0 0 1 20 10c0 5.800-8 11-8 11z" {F}/>'),
    "bang": svg(f'<path d="M12 2.500L22.500 21h-21z" {F}/><path d="M12 9v6M12 17.800v.2" fill="none" stroke="#FFB02E" stroke-width="2.400" stroke-linecap="round"/>'),
}


def tag(i, text, cls=""):
    return f'<div class="tag {cls}" id="{i}">{text}</div>'


def big(i, text, cls=""):
    return f'<div class="big {cls}" id="{i}">{text}</div>'


def people(pid, n, color):
    out = []
    for k in range(100):
        x, y = (k % 10) * 42, (k // 10) * 58
        out.append(f'<g transform="translate({x} {y})" class="{"on" if k < n else "off"}"><circle cx="18" cy="11" r="9"/><path d="M4 48V34a14 12 0 0 1 28 0v14z"/></g>')
    return (f'<div class="parr" id="{pid}"><div class="pval" style="color:{color}"><span id="{pid}v">0</span>%</div>'
            f'<svg viewBox="0 0 416 574" class="psvg" style="--c:{color}">{"".join(out)}</svg>')


ECG = "M0 100h120l18-26 20 26h40l14 22 24-118 26 150 18-54h60l18-26 20 26h40l14 22 24-118 26 150 18-54h60l18-26 20 26h40l14 22 24-118 26 150 18-54h140"

# ---------------------------------------------------------------- scenes
scene("s01", "broll", 0, t_bila, "cut",
      f'<div class="ecgw">{svg(f"""<path id="s01e" d="{ECG}"/>""", "ecg", "0 -30 1080 200")}</div><div class="low">'
      + big("s01a", "JANTUNG LAJU", "am") + big("s01b", "SESAK NAFAS") + big("s01c", "RASA NAK PENGSAN", "md") + "</div>",
      [("#s01e", 0, "draw:2.6"), ("#s01a", 0.02, "punch"), ("#s01b", at("sesak"), "punch"), ("#s01c", at("rasa"), "punch")], src="v1")
scene("s02", "broll", t_bila, t_tapi, "iris",
      '<div class="low">' + tag("s02a", "Bila serangan panik datang…") + big("s02b", "MENENANGKAN", "mt") + tag("s02c", "dengan cepat", "amb") + "</div>",
      [("#s02a", t_bila + 0.2, "up"), ("#s02b", at("menenangkan"), "track"), ("#s02c", at("cepat") - 0.3, "pop")], src="v2")
tape = lambda i, r, y: f'<div class="tape" id="{i}" style="top:{y}px;--r:{r}deg"><span>{"BERHATI-HATI &nbsp;⬥&nbsp; " * 6}</span></div>'
scene("s03", "broll", t_tapi, t_hai, "diag",
      '<div class="top" id="s03h">' + tag("s03a", "Tapi ubat ni perlu digunakan…") + "</div>" + tape("s03t", -9, 560) + tape("s03u", 7, 900) +
      '<div class="ttl"><div class="kick" id="s03k">Siri Ubat Psikiatri · #4</div><div class="title" id="s03n">'
      + "".join(f'<span class="ltr">{c}</span>' for c in "CLONAZEPAM") + "</div></div>",
      [("#s03a", t_tapi + 0.2, "up"), ("#s03t", at("berhati-hati"), "tape:-1"), ("#s03u", at("berhati-hati") + 0.22, "tape:1"),
       ("#s03h", t_nama - 0.2, "away"), ("#s03t", t_nama - 0.1, "snap:-1"), ("#s03u", t_nama - 0.05, "snap:1"),
       ("#s03k", t_nama + 0.1, "up"), ("#s03n .ltr", t_c - 0.06, "flipl")], src="c1", hold_extra=0.3)
scene("s04", "mg", t_hai + 0.3, t_c1, "drop",
      '<div class="lan" id="s04l"><div class="strap"></div><div class="clipm"></div><div class="badge"><div class="bhead">KLINIK · NILAI</div>'
      '<div class="bphoto">DA</div><div class="bname">Dr Azren</div><div class="brole">Doktor Psikiatri</div><div class="bbar"></div></div></div>',
      [("#s04l", t_hai + 0.3, "swing")])
scene("s05", "mg", t_c1, t_ia, "doors",
      '<div class="mid"><div class="label" id="s05l"><div class="lh"><b>℞</b><span>LABEL UBAT</span></div>'
      '<div class="lr"><i>Nama</i><b id="s05a">Clonazepam</b></div><div class="lr"><i>Jenama</i><b id="s05b">Rivotril</b></div>'
      '<div class="lr"><i>Kumpulan</i><b id="s05c">Benzodiazepine</b></div><div class="lbar"></div></div></div>',
      [("#s05l", t_c1, "rise"), ("#s05a", t_c1 + 0.15, "type"), ("#s05b", at("Rivotril"), "type"), ("#s05c", at("benzodiazepine"), "type")])
scene("s06", "broll", t_ia, t_guna, "iris",
      '<div class="top">' + tag("s06a", "Menguatkan kesan") + big("s06b", "GABA", "mt xl") + "</div>"
      '<div class="lowc">' + tag("s06c", "bahan kimia yang menenangkan otak", "amb") + "</div>",
      [("#s06a", at("menguatkan"), "up"), ("#s06b", at("GABA"), "slam"), ("#s06c", at("menenangkan", t_ia), "pop")], src="c2")
scene("s07", "broll", t_guna, t_dos, "diag",
      '<div class="top">' + tag("s07z", "Digunakan untuk") + big("s07a", "GANGGUAN PANIK", "am md") + big("s07b", "SAWAN", "mt") + "</div>",
      [("#s07z", t_guna + 0.1, "up"), ("#s07a", at("gangguan", t_guna), "punch"), ("#s07b", at("sawan", t_guna), "punch")], src="c3", start=0.55, whole=True)
scene("s08", "mg", t_dos, t_bahagi, "drop",
      '<div class="mid"><div class="kick" id="s08k">Gangguan panik · dos permulaan</div><div class="pillbig" id="s08p"><i></i><b></b></div>'
      '<div class="dose" id="s08d"><b>0.5</b><span>mg<br/>sehari</span></div></div>',
      [("#s08k", t_dos + 0.15, "up"), ("#s08p", at("permulaan"), "roll"), ("#s08d", at("0.5"), "slam")])
scene("s09", "broll", t_bahagi, t_selepas, "doors",
      '<div class="top">' + big("s09a", "2 DOS SEHARI", "am md") + "</div>",
      [("#s09a", at("dua") - 0.25, "punch")], src="c4", start=0.0)
scene("s10", "mg", t_selepas, t_sawan, "diag",
      '<div class="mid"><div class="days">' + "".join(f'<div class="day" id="s10d{k}"><i>HARI</i><b>{k + 1}</b></div>' for k in range(3)) + "</div>"
      '<div class="bars"><div class="bcol"><div class="bar b1" id="s10a"><b>0.5 mg</b></div><span>mula</span></div><div class="barr" id="s10r">→</div>'
      '<div class="bcol"><div class="bar b2" id="s10b"><b>1 mg</b></div><span>sehari</span></div></div></div>',
      [(f"#s10d{k}", at("beberapa") - 0.2 + k * 0.28, "flipx") for k in range(3)] +
      [("#s10a", at("doktor", t_selepas), "grow"), ("#s10r", at("naikkan"), "pop"), ("#s10b", at("1", t_selepas) - 0.1, "grow")])
scene("s11", "mg", t_sawan, t_selalu, "iris",
      '<div class="bgw">' + svg(f'<path d="{ECG}" id="s11e"/>', "ecg", "0 -30 1080 200") + '</div><div class="mid"><div class="kick" id="s11k">Untuk sawan</div>'
      + big("s11a", "DOS BERBEZA", "am lg") + tag("s11b", "boleh jadi lebih tinggi", "mint") + "</div>",
      [("#s11e", t_sawan, "draw:2.5"), ("#s11k", t_sawan + 0.1, "up"), ("#s11a", at("berbeza"), "slam"), ("#s11b", at("lebih", t_sawan), "pop")])
panel = lambda i, h, v, c: f'<div class="pan" id="{i}"><i>{h}</i><div class="ptr"><div class="pfl {c}" id="{i}f"></div></div><b>{v}</b></div>'
scene("s12", "mg", t_selalu, t_dalam, "drop",
      '<div class="mid"><div class="kick" id="s12k">Prinsip doktor</div>' + panel("s12a", "DOS", "PALING RENDAH", "am") + panel("s12b", "TEMPOH", "PALING SINGKAT", "mt") + "</div>",
      [("#s12k", t_selalu + 0.1, "up"), ("#s12a", at("dos", t_selalu) - 0.15, "slidel"), ("#s12af", at("rendah"), "shrink"),
       ("#s12b", at("tempoh") - 0.1, "slider"), ("#s12bf", at("singkat"), "shrink")])
scene("s13", "mg", t_dalam, t_62, "diag",
      '<div class="mid"><div class="kick" id="s13k">Kajian klinikal</div><div class="weeks">' + "".join(f'<i id="s13w{k}">{k + 1}</i>' for k in range(6)) +
      "</div>" + big("s13a", "6 MINGGU", "am xl") + "</div>",
      [("#s13k", at("kajian") - 0.1, "up")] + [(f"#s13w{k}", at("kajian") + 0.1 + k * 0.17, "pop") for k in range(6)] + [("#s13a", at("6"), "slam")])
scene("s14", "mg", t_62, t_kesan, "doors",
      '<div class="mid"><div class="kick" id="s14k">Bebas serangan panik penuh</div><div class="pwrap">' + people("p1", 62, "#FFB02E") + '<div class="plab">Clonazepam</div></div>'
      + people("p2", 37, "#B98AA0") + '<div class="plab">Plasebo</div></div></div><div class="foot" id="s14f">Label FDA Klonopin, Kajian 2 · 6 minggu</div></div>',
      [("#s14k", t_62 + 0.1, "up"), ("p1", t_62, "people:62"), ("p2", at("37") - 0.1, "people:37"), ("#s14f", at("plasebo") + 0.2, "up")])
fx = [("Mengantuk", "zzz", t_meng), ("Pening", "spiral", at("pening")), ("Badan tak stabil", "wobble", at("badan")), ("Susah fokus", "focus", at("susah"))]
scene("s15", "mg", t_kesan, t_jadi, "iris",
      '<div class="mid"><div class="kick" id="s15k">Kesan sampingan biasa</div><div class="flips">' +
      "".join(f'<div class="flip" id="s15c{k}">{ICON[ic]}<b>{n}</b></div>' for k, (n, ic, _) in enumerate(fx)) + "</div></div>",
      [("#s15k", t_kesan + 0.1, "up")] + [(f"#s15c{k}", t, "flipx") for k, (_, _, t) in enumerate(fx)])
scene("s16", "broll", t_jadi, t_kalau1, "drop",
      '<div class="top">' + big("s16a", "JANGAN MEMANDU", "rd md") + "</div>", [("#s16a", at("jangan", t_jadi), "slam")], src="c5", start=0.3)
scene("s17", "broll", t_kalau1, t_warga, "diag",
      '<div class="top">' + tag("s17a", ICON["zzz"] + " jika rasa mengantuk", "amb") + "</div>", [("#s17a", t_kalau1 + 0.15, "pop")], src="v3", start=0.9)
scene("s18", "broll", t_warga, t_paling, "iris",
      '<div class="low">' + big("s18a", "WARGA EMAS", "am") + tag("s18b", "lebih berhati-hati") + tag("s18c", "mudah terjatuh", "red") + "</div>",
      [("#s18a", t_warga + 0.1, "punch"), ("#s18b", at("lebih", t_warga), "up"), ("#s18c", at("mudah"), "pop")], src="v4")
scene("s19", "mg", t_paling, t_lama0, "doors",
      '<div class="mid"><div class="bang" id="s19i">' + ICON["bang"] + "</div>" + big("s19a", "PALING PENTING", "dk") + "</div>",
      [("#s19i", t_paling + 0.05, "wob"), ("#s19a", at("paling", t_paling), "slam")], alert=True)
t_lm = at("diambil")
scene("s20", "mg", t_lama0, t_jangan, "drop",
      '<div class="mid"><div class="kick" id="s20k">Jika diambil terlalu lama</div><div class="months">' +
      "".join(f'<i id="s20m{k}" style="--m:{["#8FF0CF", "#8FF0CF", "#8FF0CF", "#D9DE82", "#FFB02E", "#FFB02E", "#FF8A3C", "#FF5A4F"][k]}"></i>' for k in range(8)) +
      '</div><div class="chain" id="s20c">' + ICON["link"] + "</div>" + big("s20a", "BADAN BERGANTUNG<br/>PADA UBAT", "rd sm") + "</div>",
      [("#s20k", t_lama0 + 0.1, "up")] + [(f"#s20m{k}", t_lm + k * 0.13, "fill") for k in range(8)] +
      [("#s20c", at("badan", t_lama0), "pop"), ("#s20a", at("bergantung"), "slam")])
no = [("Tambah dos sendiri", "tab", at("tambah")), ("Campur alkohol", "glass", at("campur")), ("Campur ubat<br/>tahan sakit kuat", "caps", at("tahan") - 0.3)]
scene("s21", "mg", t_jangan, t_henti, "diag",
      '<div class="mid">' + big("s21z", "JANGAN", "rd xl") +
      "".join(f'<div class="nor" id="s21r{k}"><div class="noi">{ICON[ic]}{svg("""<path d="M6 6L94 94"/>""", "strike", "0 0 100 100")}</div><b>{n}</b></div>' for k, (n, ic, _) in enumerate(no)) + "</div>",
      [("#s21z", t_jangan + 0.05, "slam")] + [(f"#s21r{k}", t, "ban") for k, (_, _, t) in enumerate(no)])
scene("s22", "broll", t_henti, t_turun, "iris",
      '<div class="low">' + tag("s22a", "Bila nak berhenti…", "amb") + "</div>", [("#s22a", t_henti + 0.15, "pop")], src="v5", start=0.7)
scene("s23", "broll", t_turun, t_video, "drop",
      '<div class="top">' + big("s23a", "TURUNKAN DOS", "am md") + tag("s23b", "sedikit demi sedikit", "mint") + "</div>",
      [("#s23a", t_turun, "punch"), ("#s23b", at("sedikit") - 0.05, "pop")], src="c6", start=0.5)
scene("s24", "mg", t_video, t_stop, "doors",
      '<div class="mid"><div class="note" id="s24n"><div class="nh">Penafian</div><div class="nl" id="s24a">Untuk <b>pendidikan</b> sahaja</div>'
      '<div class="nl" id="s24b"><b>Bukan</b> untuk diagnosis</div></div><div class="tog" id="s24t"><span>Teruskan ubat<br/>seperti biasa</span>'
      '<div class="sw" id="s24s"><i id="s24k"></i></div></div></div>',
      [("#s24n", t_video, "rise"), ("#s24a", at("pendidikan", t_video) - 0.3, "type"), ("#s24b", at("bukan", t_video), "type"),
       ("#s24t", at("Jika", t_video), "up"), ("s24", at("teruskan"), "toggle")])
scene("s25", "mg", t_stop, t_jika, "drop",
      '<div class="mid">' + big("s25a", "JANGAN BERHENTI<br/>SECARA MENGEJUT", "dk md") +
      '<div class="ramp">' + svg('<path d="M20 60H200V330H400" class="r1" id="s25c"/><path d="M20 60H110L150 118H230L270 176H350L390 234H470L510 292H590L620 330H760" class="r2" id="s25r"/>', "rsvg", "0 0 780 360") +
      '<div class="rl a" id="s25x">✕ mengejut</div><div class="rl b" id="s25y">✓ ikut nasihat doktor</div></div></div>',
      [("#s25a", t_stop + 0.05, "slam"), ("#s25c", at("mengejut") - 0.3, "draw:0.5"), ("#s25x", at("mengejut") + 0.1, "pop"),
       ("#s25r", at("nasihat") - 0.2, "draw:0.9"), ("#s25y", at("nasihat") + 0.3, "pop")], alert=True)
sym = [("KEMURUNGAN", at("kemurungan", t_jika)), ("ANXIETY", at("anxiety")), ("PERUBAHAN<br/>TINGKAH LAKU", at("perubahan", t_jika)), ("MASALAH TIDUR", at("masalah", t_jika))]
scene("s26", "mg", t_jika, t_dapat, "iris",
      '<div class="kick abs" id="s26k">Jika anda mengalami</div><div class="bands">' + "".join(f'<div class="band n{k}" id="s26b{k}"><b>{n}</b></div>' for k, (n, _) in enumerate(sym)) + "</div>",
      [("#s26k", t_jika + 0.1, "up")] + [(f"#s26b{k}", t, "slider" if k % 2 else "slidel") for k, (_, t) in enumerate(sym)])
scene("s27", "broll", t_dapat, t_buku, "doors",
      '<div class="top">' + tag("s27a", "Konsultasi &amp; saringan") + big("s27b", "KESIHATAN MENTAL", "cr md") + "</div>"
      '<div class="lowc"><div class="map" id="s27c"><div class="mpin" id="s27p">' + ICON["pin"] + '</div><div><i>bersama Dr Azren</i><b>Klinik di Nilai</b></div></div></div>',
      [("#s27a", at("konsultasi"), "up"), ("#s27b", at("kesihatan", t_dapat), "punch"), ("#s27c", at("Azren", t_dapat), "rise"), ("#s27p", at("Nilai"), "bounce")], src="c7")
scene("s28", "mg", t_buku, t_kalau, "diag",
      '<div class="spot" id="s28l"></div><div class="mid bk"><div class="kick" id="s28k">Buku saya</div><div class="scene3d"><div class="pod p2"></div><div class="pod p1"></div><div class="book" id="s28b">'
      '<div class="face front"><img src="books/book1.jpg"/><div class="gloss" id="s28g"></div></div><div class="face back"></div><div class="face spine"><span>Dr, Saya Boleh Sembuh Ke?</span></div>'
      '<div class="face pages"></div><div class="face ptop"></div><div class="face pbot"></div></div></div>'
      + tag("s28a", "Bacaan ringan · kisah pesakit") + tag("s28c", "Dapatkan di LINK BIO", "amb") + "</div>",
      [("#s28k", t_buku + 0.1, "up"), ("#s28b", t_buku + 0.1, "book"), ("#s28a", at("bacaan"), "up"), ("#s28c", at("pendidikan", at("bacaan")), "pop")])
scene("s29", "mg", t_kalau, DUR, "iris",
      '<div class="mid"><div class="bub q" id="s29a">Pernah diberi<br/><b>Clonazepam?</b></div><div class="bub r" id="s29b">' + ICON["chat"] + " Kongsi di komen</div>"
      '<div class="hearts">' + "".join(f'<i id="s29h{k}" style="left:{[8, 26, 47, 66, 84][k]}%">{ICON["heart"]}</i>' for k in range(5)) + '</div>'
      '<div class="flw" id="s29f"><span id="s29g">+ FOLLOW</span></div><div class="sub" id="s29s">untuk siri ubat psikiatri seterusnya</div>' + big("s29t", "Take care!", "mt lg") + "</div>",
      [("#s29a", t_kalau + 0.1, "popl"), ("#s29b", at("kongsikan"), "popr"), ("s29", at("kongsikan") + 0.4, "hearts"),
       ("#s29f", at("Follow"), "pop"), ("#s29s", at("siri", t_kalau), "up"), ("#s29t", at("Take"), "slam")])


# ---------------------------------------------------------------- animation primitives
def ft(sel, a, b, t):
    return f"tl.fromTo({json.dumps(sel)},{a},{b},{fq(t)});"


def anim(sel, t, kind):
    t = fq(t); k, _, arg = kind.partition(":")
    snd = dict(punch="hit", slam="hit", pop="pop", popl="pop", popr="pop", flipx="pop", flipl="boom", tape="swish", snap="swish", track="rise", rise="swish",
               swing="whoosh", type="swish", roll="whoosh", grow="rise", slidel="swish", slider="swish", shrink="rise", wob="boom", fill="pop",
               ban="hit", bounce="hit", book="whoosh", people="rise", toggle="ding").get(k)
    if snd: SFX.append((t, snd))
    if k == "up": return [ft(sel, "{opacity:0,y:44}", "{opacity:1,y:0,duration:0.45,ease:'power3.out'}", t)]
    if k == "punch": return [ft(sel, "{opacity:0,scale:0.4,rotation:-5}", "{opacity:1,scale:1,rotation:0,duration:0.38,ease:'back.out(2.4)'}", t)]
    if k == "slam": return [ft(sel, "{opacity:0,scale:1.9}", "{opacity:1,scale:1,duration:0.28,ease:'power4.in'}", t - 0.12)]
    if k == "pop": return [ft(sel, "{opacity:0,scale:0.6,y:30}", "{opacity:1,scale:1,y:0,duration:0.42,ease:'back.out(2)'}", t)]
    if k in ("popl", "popr"):
        o = "0% 100%" if k == "popl" else "100% 100%"
        return [ft(sel, f"{{opacity:0,scale:0.2,transformOrigin:'{o}'}}", f"{{opacity:1,scale:1,transformOrigin:'{o}',duration:0.5,ease:'back.out(1.7)'}}", t)]
    if k == "track": return [ft(sel, "{opacity:0,scale:1.35,filter:'blur(16px)'}", "{opacity:1,scale:1,filter:'blur(0px)',duration:0.8,ease:'power3.out'}", t)]
    if k == "draw": return [f"(function(){{const p=document.querySelector({json.dumps(sel)}),n=p.getTotalLength();tl.fromTo(p,{{strokeDasharray:n,strokeDashoffset:n}},{{strokeDashoffset:0,duration:{arg},ease:'power1.inOut'}},{t});}})();"]
    if k == "tape": return [ft(sel, f"{{opacity:1,xPercent:{110 * int(arg)}}}", "{opacity:1,xPercent:0,duration:0.45,ease:'power4.out'}", t)]
    if k == "snap": return [f"tl.to({json.dumps(sel)},{{xPercent:{-120 * int(arg)},duration:0.32,ease:'power3.in'}},{t});tl.set({json.dumps(sel)},{{opacity:0}},{fq(t + 0.34)});"]
    if k == "away": return [f"tl.to({json.dumps(sel)},{{opacity:0,y:-60,duration:0.3,ease:'power2.in'}},{t});"]
    if k == "flipl": return [ft(sel, "{opacity:0,rotationX:-100,y:60,transformPerspective:900}", "{opacity:1,rotationX:0,y:0,duration:0.5,ease:'back.out(1.6)',stagger:0.045}", t)]
    if k == "flipx": return [ft(sel, "{opacity:0,rotationY:110,transformPerspective:1100}", "{opacity:1,rotationY:0,duration:0.5,ease:'back.out(1.5)'}", t)]
    if k == "rise": return [ft(sel, "{opacity:0,y:260,rotation:4}", "{opacity:1,y:0,rotation:0,duration:0.55,ease:'power4.out'}", t)]
    if k == "swing": return [ft(sel, "{y:-1200,rotation:16}", "{y:0,duration:0.55,ease:'power3.out'}", t), f"tl.to({json.dumps(sel)},{{rotation:-1.5,duration:1.3,ease:'elastic.out(1.1,0.35)'}},{fq(t + 0.2)});"]
    if k == "type": return [ft(sel, "{clipPath:'inset(0 100% 0 0)'}", "{clipPath:'inset(0 0% 0 0)',duration:0.42,ease:'steps(12)'}", t)]
    if k == "roll": return [ft(sel, "{opacity:0,x:-700,rotation:-420}", "{opacity:1,x:0,rotation:-35,duration:0.9,ease:'power3.out'}", t)]
    if k == "grow": return [ft(sel, "{scaleY:0,transformOrigin:'50% 100%'}", "{scaleY:1,duration:0.5,ease:'back.out(1.5)'}", t), ft(sel + " b", "{opacity:0}", "{opacity:1,duration:0.2}", t + 0.25)]
    if k == "slidel": return [ft(sel, "{opacity:0,xPercent:-105}", "{opacity:1,xPercent:0,duration:0.5,ease:'power4.out'}", t)]
    if k == "slider": return [ft(sel, "{opacity:0,xPercent:105}", "{opacity:1,xPercent:0,duration:0.5,ease:'power4.out'}", t)]
    if k == "shrink": return [f"tl.to({json.dumps(sel)},{{scaleX:0.2,duration:0.7,ease:'power3.inOut'}},{t});"]
    if k == "wob": return [ft(sel, "{opacity:0,scale:0.2,rotation:-30}", "{opacity:1,scale:1,rotation:0,duration:0.9,ease:'elastic.out(1.1,0.4)'}", t)]
    if k == "fill": return [ft(sel, "{opacity:0.16,scale:0.8}", "{opacity:1,scale:1,duration:0.25,ease:'back.out(2)'}", t)]
    if k == "ban": return [ft(sel, "{opacity:0,x:-140}", "{opacity:1,x:0,duration:0.4,ease:'power4.out'}", t), ft(sel + " .strike path", "{strokeDasharray:130,strokeDashoffset:130}", "{strokeDashoffset:0,duration:0.25,ease:'power3.in'}", t + 0.35)]
    if k == "bounce": return [ft(sel, "{y:-260,opacity:0}", "{y:0,opacity:1,duration:0.65,ease:'bounce.out'}", t - 0.25)]
    if k == "book":
        return [ft(sel, "{rotationY:80,y:120,opacity:0,scale:0.6}", "{rotationY:-28,y:0,opacity:1,scale:1,duration:1.3,ease:'back.out(1.3)'}", t),
                f"tl.to({json.dumps(sel)},{{rotationY:26,duration:3.6,ease:'sine.inOut'}},{fq(t + 1.6)});", f"tl.to({json.dumps(sel)},{{rotationY:-12,duration:2.4,ease:'sine.inOut'}},{fq(t + 5.2)});",
                ft("#s28g", "{xPercent:-120}", "{xPercent:120,duration:1.2,ease:'power2.inOut'}", t + 1.7), ft("#s28l", "{opacity:0}", "{opacity:1,duration:0.8,ease:'power2.out'}", t + 0.3)]
    if k == "people":
        SFX.append((fq(t + 1.1), "ding"))
        return [ft(f"#{sel}", "{opacity:0,y:50}", "{opacity:1,y:0,duration:0.4,ease:'power3.out'}", t),
                ft(f"#{sel} .on", "{fillOpacity:0.14}", f"{{fillOpacity:1,duration:0.12,stagger:{1.0 / int(arg):.4f}}}", t + 0.15),
                f"(function(){{const o={{v:0}},e=document.getElementById('{sel}v');tl.to(o,{{v:{arg},duration:1.1,ease:'power1.inOut',onUpdate:()=>{{e.textContent=Math.round(o.v);}}}},{fq(t + 0.12)});}})();"]
    if k == "toggle":
        return [f"tl.fromTo('#{sel}k',{{x:0}},{{x:96,duration:0.35,ease:'back.out(1.8)'}},{t});", f"tl.fromTo('#{sel}s',{{backgroundColor:'#7b5468'}},{{backgroundColor:'#27c08f',duration:0.25}},{t});"]
    if k == "hearts":
        return [ln for n in range(5) for ln in (f"tl.fromTo('#{sel}h{n}',{{opacity:0,y:60,scale:0.4,rotation:{(-1) ** n * 18}}},{{opacity:1,y:-60,scale:1,rotation:0,duration:0.5,ease:'power2.out'}},{fq(t + n * 0.14)});",
                                                f"tl.to('#{sel}h{n}',{{opacity:0,y:-260,rotation:{(-1) ** n * -20},duration:0.9,ease:'power1.in'}},{fq(t + n * 0.14 + 0.5)});")]
    raise ValueError(kind)


ENTER = {
    "cut": "",
    "iris": "tl.fromTo('#{i}-in',{{clipPath:'circle(0% at 50% 48%)'}},{{clipPath:'circle(80% at 50% 48%)',duration:0.5,ease:'power3.inOut'}},{t});",
    "doors": "tl.fromTo('#{i}-in',{{clipPath:'inset(0% 50% 0% 50%)'}},{{clipPath:'inset(0% 0% 0% 0%)',duration:0.45,ease:'power4.inOut'}},{t});",
    "diag": "tl.fromTo('#{i}-in',{{clipPath:'polygon(0% 0%,0% 0%,-60% 100%,-60% 100%)'}},{{clipPath:'polygon(0% 0%,170% 0%,110% 100%,-60% 100%)',duration:0.5,ease:'power3.inOut'}},{t});"
            "tl.fromTo('#edge',{{opacity:1,x:-900}},{{opacity:1,x:1500,duration:0.5,ease:'power3.inOut',immediateRender:false}},{t});tl.set('#edge',{{opacity:0}},{t2});",
    "drop": "tl.fromTo('#{i}-in',{{yPercent:-100}},{{yPercent:0,duration:0.5,ease:'power4.out'}},{t});",
}
EXIT = {
    "iris": "tl.to('#{i}-in',{{scale:1.12,duration:0.5,ease:'power2.in'}},{t});",
    "doors": "tl.to('#{i}-in',{{scale:0.93,duration:0.45,ease:'power2.in'}},{t});",
    "diag": "tl.to('#{i}-in',{{x:90,duration:0.45,ease:'power2.in'}},{t});",
    "drop": "tl.to('#{i}-in',{{yPercent:14,duration:0.45,ease:'power2.in'}},{t});",
}
SEAM = {"iris": "whoosh", "doors": "swish", "diag": "whoosh", "drop": "whoosh"}

missing = []
for z, s in enumerate(SC):
    i, p = s["id"], s["p"]
    st = s["st"]; nxt = SC[z + 1] if z + 1 < len(SC) else None
    if nxt: s["en"] = nxt["st"]
    en = s["en"]; hold = fq(en + (0.52 if nxt else 0))
    if s["kind"] == "broll":
        d = round(hold - st, 3); src = fit_clip(p["src"], d, p.get("start", 0), p.get("whole", False))
        if src: media = f'<video class="clip fsv" id="{i}-v" src="broll/{src}.mp4" muted playsinline data-start="{st}" data-duration="{d}" data-track-index="{2 + z % 2}"></video>'
        else: missing.append(p["src"]); media = f'<div class="fsv" id="{i}-v" style="background:#4a2036"></div>'
        inner = f'<div class="vw" id="{i}-w">{media}</div><div class="shade {"hi" if chr(39) not in s["html"] and "class=\"low\"" not in s["html"] else "lo"}"></div><div class="ai-tag">Ilustrasi AI</div>' + s["html"]
        JS.append(f"tl.fromTo('#{i}-w',{{scale:1.0}},{{scale:1.07,duration:{d},ease:'sine.inOut'}},{st});"); cls = "fs-in"
    else:
        inner = f'<img class="rings" src="rings{"_a" if p.get("alert") else ""}.png"/>' + s["html"]; cls = "fs-in mgbg" + (" alert" if p.get("alert") else "")
    BODY.append(f'<div class="fs" id="{i}" style="z-index:{10 + z}"><div class="{cls}" id="{i}-in">{inner}</div></div>')
    JS.append(f"tl.set('#{i}',{{opacity:1}},{st});")
    if s["enter"] != "cut":
        JS.append(ENTER[s["enter"]].format(i=i, t=st, t2=fq(st + 0.5))); SFX.append((max(0, fq(st - 0.08)), SEAM[s["enter"]]))
    if nxt and nxt["enter"] in EXIT: JS.append(EXIT[nxt["enter"]].format(i=i, t=en))
    if nxt: JS.append(f"tl.set('#{i}',{{opacity:0}},{hold});")
    for sel, t, kind in s["anim"]:
        JS.extend(anim(sel, t if kind.split(":")[0] in ("draw", "snap", "away") else max(t, st + (0.12 if z else 0)), kind))

# ---------------------------------------------------------------- captions: cream strip, amber marker grows under the active word
EMPH = {"clonazepam", "rivotril", "benzodiazepine", "gaba", "nilai", "62", "37", "05", "1"}
phr, cur = [], []
for w in W:
    cur.append(w)
    if re.search(r"[,.?!:…]$", w["text"]) and w["text"] != "Dr.":
        phr.append(cur); cur = []
groups = []
for ph in phr + ([cur] if cur else []):   # balanced lines of at most 3 words / 23 characters, no lone leftovers
    n = max(1, math.ceil(len(ph) / 3))
    while True:
        cut = [round(k * len(ph) / n) for k in range(n + 1)]; parts = [ph[x:y] for x, y in zip(cut, cut[1:]) if y > x]
        if n >= len(ph) or max(len(" ".join(w["text"] for w in q)) for q in parts) <= 23: break
        n += 1
    groups += parts
CAP = []
for gi, g in enumerate(groups):
    gs = max(0, fq(g[0]["start"] - 0.05))
    ge = fq(groups[gi + 1][0]["start"] - 0.05) if gi + 1 < len(groups) else DUR
    ge = min(ge, fq(g[-1]["end"] + 0.7)); sp = []
    for wi, w in enumerate(g):
        t = re.sub(r"[,.:…]+$", "", w["text"]) if w["text"] != "Dr." else "Dr."
        sp.append(f'<span class="w{" em" if norm(t) in EMPH else ""}"><i id="m{gi}_{wi}"></i><b id="c{gi}_{wi}">{E(t)}</b></span>')
        a, b = fq(w["start"]), fq(max(w["end"], w["start"] + 0.14))
        JS.append(f"tl.fromTo('#m{gi}_{wi}',{{scaleX:0}},{{scaleX:1,duration:0.12,ease:'power2.out'}},{a});tl.to('#m{gi}_{wi}',{{opacity:0,duration:0.1}},{b});")
        if wi: JS.append(f"tl.fromTo('#c{gi}_{wi}',{{opacity:0.32}},{{opacity:1,duration:0.08}},{a});")
    CAP.append(f'<div class="cap" id="g{gi}"><div class="cbx" id="b{gi}">{"".join(sp)}</div></div>')
    JS.append(f"tl.set('#g{gi}',{{opacity:1}},{gs});tl.fromTo('#b{gi}',{{scale:0.86}},{{scale:1,duration:0.16,ease:'back.out(2)'}},{gs});tl.set('#g{gi}',{{opacity:0}},{ge});")

NL = "\n"
page = f"""<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Ubat Psikiatri #4 — Clonazepam</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{(HERE / "style.css").read_text()}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{DUR}">
<div class="ground"></div>
{NL.join(BODY)}
<div id="edge"></div>
<div class="caps">{NL.join(CAP)}</div>
<div class="brand"><div class="bp"><b>Dr Azren</b><i></i><span>Spread Positivity</span></div></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{NL.join(JS)}
window.__timelines["main"] = tl;
</script>
</body></html>"""
(HERE / "public/index.html").write_text(page)
json.dump(sorted(SFX), open(HERE / "sfx_cues.json", "w"))
print(f"duration {DUR}s, {len(SC)} scenes, {len(groups)} captions, {len(SFX)} cues; missing b-roll: {missing}")
for s in SC: print(f"  {s['id']} {s['kind']:5} {s['st']:6.2f}-{s['en']:6.2f} ({s['en'] - s['st']:.2f}s) {s['enter']:5} {s['p'].get('src', '')}")
