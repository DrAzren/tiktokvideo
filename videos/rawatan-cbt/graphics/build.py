"""Build the CBT explainer (series #5) composition (public/index.html) from audio/words.json.

Visual language for this episode: a CBT workbook. Grid paper, cobalt / lemon / pink / ink, Baloo 2 + Nunito +
Caveat handwriting, cut-paper labels over footage, sticky notes, worksheet, stamps, beakers, balance scale;
transitions: page turn, paper tear, marker scribble, pop card. Every element is anchored to a spoken word.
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
A = at
t_utk = A("Untuk"); t_ada = A("Ada"); t_nama = A("Namanya"); t_hai = A("Hai"); t_cbt = A("CBT", t_hai); t_ialah = A("ialah")
t_dalam = A("Dalam"); t_con = A("Contohnya"); t_terus = A("Terus"); t_jadi = A("Anda", t_terus + 1); t_ajar = A("CBT", t_jadi)
t_tanya = A("dan", A("sekejap")); t_guna = A("CBT", A("bukti")); t_bias = A("Biasanya"); t_lat = A("Anda", t_bias + 5)
t_lat2 = A("Latihan", A("rumah")); t_ana = A("Dalam", t_lat2); t_simp = A("simptom"); t_jangka = A("Dalam", A("kawalan"))
t_tapi = A("Tapi"); t_pada = A("Pada"); t_ia = A("Ia", t_pada); t_pal = A("Yang", t_ia); t_buat = A("buat", t_pal)
t_gab = A("Untuk", t_buat); t_dok = A("Doktor", t_gab); t_video = A("Video"); t_jika1 = A("Jika", t_video); t_jangan = A("Jangan", t_jika1)
t_jika2 = A("Jika", t_jangan); t_dapat = A("dapatkan"); t_buku = A("Saya", A("Nilai")); t_kalau = A("Kalau", t_buku)


# ---------------------------------------------------------------- helpers
def scene(sid, kind, st, en, enter, html_, anim, **p):
    SC.append(dict(id=sid, kind=kind, st=fq(st), en=fq(en), enter=enter, html=html_, anim=anim, p=p))


def svg(body, cls="", vb="0 0 24 24", extra=""):
    return f'<svg viewBox="{vb}" class="{cls}" {extra}>{body}</svg>'


F = 'fill="currentColor"'
S = 'fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"'
TICK = svg(f'<path d="M5 12.5l5 5L19.500 7" {S.replace("2.6", "3.8")}/>')
PIN = svg(f'<path d="M12 2a7 7 0 0 0-7 7c0 5.3 7 13 7 13s7-7.7 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z" {F}/>')
FIND = svg(f'<circle cx="10.5" cy="10.5" r="6.5" {S}/><path d="M15.500 15.500L21 21" {S}/>')
CUR = '<svg viewBox="0 0 24 24" class="cur" id="{i}"><path d="M5 2.500l14.500 8.300-6.300 1.700-3 6.200z" fill="#1B1B3A" stroke="#fff" stroke-width="1.600" stroke-linejoin="round"/></svg>'
lab = lambda i, t, c="": f'<div class="lab {c}" id="{i}">{t}</div>'
big = lambda i, t, c="": f'<div class="big {c}" id="{i}">{t}</div>'
kick = lambda i, t: f'<div class="kick" id="{i}">{t}</div>'
chip = lambda i, t, c="": f'<div class="chip {c}" id="{i}">{t}</div>'
hl = lambda i, t: f'<span class="hl"><i id="{i}"></i><b>{t}</b></span>'
mid = lambda *x: '<div class="mid">' + "".join(x) + "</div>"

# ---------------------------------------------------------------- scenes
scene("s01", "broll", 0, t_utk, "cut",
      '<div class="low">' + lab("s01a", "SAKIT MENTAL", "pk") + lab("s01b", "dirawat…", "r md") + lab("s01c", "TANPA UBAT?", "lem xl") + "</div>",
      [("#s01a", 0.05, "slap"), ("#s01b", A("dirawat"), "slap"), ("#s01c", A("tanpa"), "slap")], src="v1", whole=True)
scene("s02", "mg", t_utk, t_ada, "scrib",
      mid(kick("s02k", "Untuk sesetengah orang…"), '<div class="ovw">' + svg('<path id="s02o" d="M60 150C40 30 380 -10 620 20s260 200 40 260S60 300 40 170 200 20 420 14"/>', "oval", "0 0 760 300", 'preserveAspectRatio="none"') + big("s02a", "BOLEH!", "xl lem") + "</div>"),
      [("#s02k", t_utk + 0.1, "up"), ("#s02a", A("boleh", t_utk), "slam"), ("#s02o", A("boleh", t_utk) + 0.25, "draw:0.55")], bg="cob")
HEAD = "M250 600V500C130 500 120 470 120 400L70 380C50 372 52 350 64 336L112 262C112 110 220 30 350 30C500 30 600 130 600 270C600 370 540 420 520 480V600"
MESS = "M250 250C180 130 380 90 400 210S230 330 210 230 380 130 470 200 420 370 320 340 190 200 300 150 520 180 480 300 300 380 260 300 330 160 420 260 380 380 260 370"
scene("s03", "mg", t_ada, t_nama, "page",
      mid(svg(f'<path class="o" d="{HEAD}"/><path class="s" id="s03m" d="{MESS}"/><g id="s03n"><path class="n" id="s03x" d="M200 200H500"/><path class="n" id="s03y" d="M200 265H500"/><path class="n" id="s03z" d="M200 330H430"/></g>', "head", "0 0 660 620", 'id="s03h"'),
          kick("s03k", "Melatih anda mengubah cara"), '<div class="two">' + chip("s03a", "BERFIKIR", "cob") + chip("s03b", "BERTINDAK") + "</div>"),
      [("#s03h", t_ada + 0.1, "pop"), ("#s03m", t_ada + 0.35, "scrawl:1.5"), ("#s03k", A("melatih"), "up"), ("#s03m", A("cara", t_ada), "undraw:0.55"),
       ("#s03x", A("cara", t_ada) + 0.35, "draw:0.35"), ("#s03y", A("cara", t_ada) + 0.55, "draw:0.35"), ("#s03z", A("cara", t_ada) + 0.75, "draw:0.3"),
       ("#s03a", A("berfikir"), "pop"), ("#s03b", A("bertindak"), "pop")])
tile = lambda i, c, k: f'<div class="tile t{k}" id="{i}">{c}</div>'
scene("s04", "mg", t_nama, t_hai, "tear",
      mid(kick("s04k", "Siri Rawatan Psikiatri · #5"), '<div class="tiles">' + "".join(tile(f"s04t{k}", c, k) for k, c in enumerate("CBT")) + "</div>", big("s04a", "TERAPI, BUKAN UBAT", "md")),
      [("#s04k", t_nama + 0.1, "up")] + [(f"#s04t{k}", A("CBT", t_nama) - 0.05 + k * 0.13, "tumble") for k in range(3)] + [("#s04a", A("CBT", t_nama) + 0.4, "up")])
scene("s05", "mg", t_hai, t_cbt, "zoom",
      mid('<div class="stk" id="s05s"><div class="sh">HAI, SAYA</div><div class="sn"><span id="s05n" style="display:inline-block">Dr Azren</span></div><div class="sf">Doktor Psikiatri</div></div>'),
      [("#s05s", t_hai, "stick"), ("#s05n", A("Dr") - 0.1, "write:0.7")], bg="lem")
scene("s06", "mg", t_cbt, t_ialah, "page",
      mid('<div class="rows">' + "".join(f'<div class="row" id="s06r{k}">{tile(f"s06t{k}", w[0], k)}<span id="s06w{k}">{w[1:]}</span></div>' for k, w in enumerate(("Cognitive", "Behavioural", "Therapy"))) + "</div>"),
      [(f"#s06t{k}", t_cbt + 0.05 + k * 0.12, "tumble") for k in range(3)] + [(f"#s06w{k}", A(w), "write:0.4") for k, w in enumerate(("Cognitive", "Behavioural", "Therapy"))])
scene("s07", "broll", t_ialah, t_dalam, "tear",
      '<div class="low">' + lab("s07a", "TERAPI PERBUALAN", "cob md") + lab("s07b", "yang berstruktur", "r sm") + "</div>",
      [("#s07a", A("terapi", t_ialah), "slap"), ("#s07b", A("berstruktur"), "slap")], src="v3")
scene("s08", "broll", t_dalam, t_con, "scrib",
      '<div class="top">' + lab("s08a", "CBT tengok kaitan antara…", "sm") + "</div>"
      '<div class="on3" id="s08x" style="left:360px;top:586px">FIKIRAN</div><div class="on3" id="s08y" style="left:58px;top:1064px">PERASAAN</div><div class="on3 dk" id="s08z" style="left:662px;top:1040px">TINGKAH<br/>LAKU</div>',
      [("#s08a", A("tengok"), "slap"), ("#s08x", A("fikiran"), "pop"), ("#s08y", A("perasaan"), "pop"), ("#s08z", A("tingkah"), "pop")], src="o1")
scene("s09", "broll", t_con, t_terus, "zoom",
      '<div class="top">' + lab("s09a", "KAWAN TAK BALAS", "pk md") + lab("s09b", "MESEJ…", "r md") + "</div>",
      [("#s09a", A("kawan"), "slap"), ("#s09b", A("mesej"), "slap")], src="o2")
scene("s10", "broll", t_terus, t_jadi, "page",
      '<div class="low"><div class="think" id="s10a">“Mesti dia<br/>marah saya…”</div></div>', [("#s10a", A("mesti"), "pop")], src="v2", start=0.6)
scene("s11", "broll", t_jadi, t_tanya, "tear",
      '<div class="top" id="s11g">' + lab("s11a", "SEDIH", "pk") + lab("s11b", "MENGELAK", "r cob") + "</div>"
      '<div class="top">' + lab("s11c", "BERHENTI SEKEJAP", "lem md") + "</div>",
      [("#s11a", A("sedih"), "slap"), ("#s11b", A("mengelak"), "slap"), ("#s11g", t_ajar - 0.05, "away"), ("#s11c", A("berhenti", t_ajar), "slap")], src="o3")
scene("s12", "broll", t_tanya, t_guna, "zoom",
      '<div class="top">' + lab("s12a", "Betul ke fikiran ni?", "md") + "</div>" + '<div class="low">' + lab("s12b", "ADA BUKTI KE?", "r lem") + "</div>",
      [("#s12a", A("betul"), "slap"), ("#s12b", A("Ada", A("betul")), "slap")], src="o4")
nt = [("Kemurungan", A("kemurungan", t_guna), -3), ("Anxiety", A("anxiety"), 2), ("OCD", A("OCD"), 3), ("PTSD", A("PTSD"), -2), ("Susah tidur", A("masalah", t_guna), 1.5)]
scene("s13", "mg", t_guna, t_bias, "page",
      mid(kick("s13k", "CBT digunakan untuk"), '<div class="notes">' + "".join(f'<div class="nt n{k}" id="s13n{k}" style="--r:{r}deg">{n}</div>' for k, (n, _, r) in enumerate(nt)) + "</div>"),
      [("#s13k", t_guna + 0.1, "up")] + [(f"#s13n{k}", t, "stick") for k, (_, t, _) in enumerate(nt)])
t5, t15 = A("5"), A("15")
scene("s14", "mg", t_bias, t_lat, "scrib",
      mid('<div class="numr"><div class="num" id="s14a">5</div><div class="num" id="s14b">–<em>15</em></div><span id="s14c">sesi</span></div>',
          '<div class="seats">' + "".join(f'<div class="seat"><i id="s14s{k}" style="--c:{"var(--cob)" if k < 5 else "var(--pk)"}">{TICK}</i></div>' for k in range(15)) + "</div>",
          chip("s14d", "bergantung kepada masalah anda")),
      [(f"#s14s{k}", t5 - 0.55 + k * 0.12, "fill") for k in range(5)] + [("#s14a", t5, "slam"), ("#s14b", t15, "slam")] +
      [(f"#s14s{k}", t15 + (k - 5) * 0.09, "fill") for k in range(5, 15)] + [("#s14c", A("sesi"), "up"), ("#s14d", A("bergantung"), "pop")])
scene("s15", "broll", t_lat, t_lat2, "tear",
      '<div class="low">' + lab("s15a", "LATIHAN", "cob") + lab("s15b", "DI RUMAH", "r lem") + "</div>", [("#s15a", A("latihan"), "slap"), ("#s15b", A("di", t_lat), "slap")], src="v4", start=0.2)
scene("s16", "mg", t_lat2, t_ana, "page",
      mid('<div class="sheet" id="s16s"><h3>LEMBARAN LATIHAN CBT</h3><div class="ln"><small>Fikiran saya</small><p id="s16a">“Dia marah saya”</p></div><div class="ln"><small>Ada bukti?</small><p id="s16b">Tak ada…</p></div>'
          '<div class="ln"><small>Fikiran lain</small><p class="g" id="s16c">Mungkin dia sibuk</p></div><div class="stamp" id="s16d">BERKESAN</div></div>'),
      [("#s16s", t_lat2, "stick"), ("#s16a", t_lat2 + 0.25, "write:0.4"), ("#s16b", t_lat2 + 0.75, "write:0.35"), ("#s16c", t_lat2 + 1.2, "write:0.5"), ("#s16d", A("berkesan"), "stamp")])
t409 = A("409")
dots = "".join(f'<circle cx="{19 + (k % 24) * 37.5:.1f}" cy="{17 + (k // 24) * 35}" r="12"/>' for k in range(409))
scene("s17", "mg", t_ana, t_simp, "scrib",
      mid(kick("s17k", "Analisis besar · tahun 2023"), '<div class="numr"><div class="num" id="s17n">0</div>' + big("s17a", "KAJIAN") + "</div>", svg(dots, "dots", "0 0 900 640", 'id="s17d"'), chip("s17b", "tentang kemurungan", "lem")),
      [("#s17k", A("analisis"), "up"), ("#s17n", A("menggabungkan"), "count:409:1.7"), ("#s17d", A("menggabungkan"), "dots:1.8"), ("#s17a", A("kajian", t409), "up"), ("#s17b", A("tentang", t409), "pop")], bg="cob")
def jar(i, v, c, name):
    ticks = "".join(f'<div class="tick" style="bottom:{q}%"></div>' for q in (25, 50, 75))
    return f'<div class="jar" id="{i}"><div class="jv" style="color:{c}"><span id="{i}v">0</span>%</div><div class="glass"><div class="liq" id="{i}l" style="height:{v}%;background:{c}"></div>{ticks}</div><div class="jl">{name}</div></div>'
scene("s18", "mg", t_simp, t_jangka, "page",
      mid('<div class="kick" id="s18k">Pesakit yang simptomnya<br/>berkurang separuh atau lebih</div>', '<div class="jars">' + jar("s18a", 42, "#2F5BFF", "CBT") + jar("s18b", 19, "#8D91B5", "Kawalan") + "</div>",
          '<div class="foot" id="s18f">Cuijpers dkk. 2023, World Psychiatry</div>'),
      [("#s18a", t_simp + 0.15, "up"), ("#s18b", t_simp + 0.3, "up"), ("s18a", A("42"), "pour:42"), ("#s18k", t_simp + 0.2, "up"), ("s18b", A("19") - 0.05, "pour:19"), ("#s18f", A("kumpulan"), "up")])
pan = lambda x, t, c: f'<path class="w" d="M{x} 110L{x - 120} 350M{x} 110L{x + 120} 350"/><path d="M{x - 160} 350H{x + 160}C{x + 150} 430 {x + 80} 450 {x} 450S{x - 150} 430 {x - 160} 350z" fill="#1B1B3A"/><rect x="{x - 125}" y="205" width="250" height="145" rx="26" fill="{c}"/><text x="{x}" y="312">{t}</text>'
scene("s19", "mg", t_jangka, t_tapi, "tear",
      mid(kick("s19k", "Dalam jangka pendek"), svg('<path class="l" d="M450 90V590M300 600H600"/><g id="s19b"><path class="l" d="M170 110H730"/><g id="s19p">' + pan(170, "CBT", "#2F5BFF") + '</g><g id="s19q">' + pan(730, "UBAT", "#FF4F83") + '</g></g><circle cx="450" cy="100" r="30" fill="#FFD93B" stroke="#1B1B3A" stroke-width="12"/>', "scale", "0 0 900 620"),
          big("s19a", "SETANDING")),
      [("#s19k", t_jangka + 0.1, "up"), ("s19", t_jangka, "balance"), ("#s19a", A("setanding"), "slam")])
scene("s20", "mg", t_tapi, t_pada, "zoom",
      mid(big("s20a", "BUKAN", "lg"), big("s20b", "JALAN PINTAS", "md lem"), svg('<path class="rd1" id="s20r" d="M60 500C300 520 330 380 180 340S60 180 260 170 520 330 640 300 560 90 840 70"/><path class="rd2" id="s20s" d="M90 460L800 110"/><path class="rx" id="s20x" d="M390 210L510 360M510 210L390 360"/><circle cx="60" cy="500" r="32" fill="#FFD93B"/><path d="M840 70V-60L930 -25 840 10" fill="#FFD93B" stroke="#1B1B3A" stroke-width="10" stroke-linejoin="round"/>', "road", "0 -40 960 580")),
      [("#s20a", A("bukan"), "slam"), ("#s20b", A("jalan"), "slam"), ("#s20s", t_tapi + 0.2, "fade"), ("#s20x", A("bukan") + 0.25, "draw:0.25"), ("#s20r", A("jalan"), "draw:0.9")], bg="pk")
scene("s21", "broll", t_pada, t_ia, "page",
      '<div class="top" id="s21g">' + lab("s21a", "Peringkat awal", "sm") + lab("s21b", "RASA TAK SELESA", "r pk md") + "</div>"
      '<div class="top">' + lab("s21c", "BERDEPAN", "lem") + lab("s21d", "perkara yang anda elak", "r sm") + "</div>",
      [("#s21a", A("peringkat"), "slap"), ("#s21b", A("rasa", t_pada), "slap"), ("#s21g", A("sebab"), "away"), ("#s21c", A("berdepan"), "slap"), ("#s21d", A("perkara"), "slap")], src="o5")
CLK = svg('<circle cx="50" cy="50" r="42" fill="#FFF9EC" stroke="#1B1B3A" stroke-width="8"/><path d="M50 50V24" stroke="#FF4F83" stroke-width="8" stroke-linecap="round" id="s22h"/><path d="M50 50L68 58" stroke="#1B1B3A" stroke-width="8" stroke-linecap="round"/>', "", "0 0 100 100")
FLAG = svg('<path d="M10 88L40 34 56 60 68 42 92 88z" fill="#2F5BFF"/><path d="M40 34V10L62 18 40 26" fill="#FF4F83" stroke="#1B1B3A" stroke-width="5" stroke-linejoin="round"/>', "", "0 0 100 100")
scene("s22", "mg", t_ia, t_pal, "scrib",
      mid(kick("s22k", "CBT perlukan"), f'<div class="card2" id="s22a">{CLK}<b>MASA</b></div>', f'<div class="card2" id="s22b">{FLAG}<b>KOMITMEN</b></div>'),
      [("#s22k", t_ia + 0.1, "up"), ("#s22a", A("masa", t_ia), "slidel"), ("#s22h", A("masa", t_ia), "spin"), ("#s22b", A("komitmen"), "slider")], bg="lem")
import math as _m
ray = "".join(f'<path d="M50 50L{50 + 70 * _m.cos(a):.2f} {50 + 70 * _m.sin(a):.2f}L{50 + 70 * _m.cos(a + .19):.2f} {50 + 70 * _m.sin(a + .19):.2f}z"/>' for a in [k * 2 * _m.pi / 16 for k in range(16)])
scene("s23", "mg", t_pal, t_buat, "zoom",
      svg(ray, "burst", "0 0 100 100", 'id="s23r"') + mid(big("s23a", "PALING", "lg"), big("s23b", "PENTING!", "lg lem")),
      [("#s23r", t_pal, "rays"), ("#s23a", t_pal + 0.05, "slam"), ("#s23b", A("penting"), "slam")], bg="pk")
scene("s24", "mg", t_buat, t_gab, "tear",
      mid('<div class="blk a" id="s24a">BUAT CBT</div>', '<div class="neq" id="s24n">≠</div>', '<div class="blk b" id="s24b">BERHENTI UBAT</div>'),
      [("#s24a", t_buat, "slidel"), ("#s24n", A("tidak", t_buat), "slam"), ("#s24b", A("berhenti", t_buat), "slider")])
scene("s25", "broll", t_gab, t_dok, "zoom",
      '<div class="top" id="s25g">' + lab("s25a", "Untuk sesetengah pesakit", "sm") + lab("s25b", "GABUNGAN", "r") + "</div>"
      '<div class="top">' + lab("s25c", "LEBIH BERKESAN", "lem md") + lab("s25d", "daripada ubat sahaja", "r sm") + "</div>",
      [("#s25a", A("sesetengah", t_gab), "slap"), ("#s25b", A("gabungan"), "slap"), ("#s25g", A("lebih", t_gab) - 0.25, "away"), ("#s25c", A("lebih", t_gab), "slap"), ("#s25d", A("daripada", A("lebih", t_gab)), "slap")], src="o6")
opt = lambda k, t: f'<div class="opt" id="s26o{k}"><i></i><b>{t}</b><u id="s26u{k}"></u></div>'
scene("s26", "mg", t_dok, t_video, "page",
      mid(kick("s26k", "Doktor akan bantu anda pilih"), '<div class="opts">' + opt(0, "UBAT") + opt(1, "CBT") + opt(2, "UBAT + CBT") + CUR.format(i="s26c") + "</div>", chip("s26z", "rawatan yang sesuai untuk ANDA", "cob")),
      [("#s26k", t_dok + 0.1, "up")] + [(f"#s26o{k}", t_dok + 0.15 + k * 0.12, "slider") for k in range(3)] + [("s26", A("bantu"), "pick"), ("#s26z", A("sesuai") - 0.1, "pop")])
scene("s27", "mg", t_video, t_jika1, "scrib",
      mid('<div class="docp" id="s27d"><h3>Penafian</h3><p></p><p></p><p style="width:70%"></p><div class="stamp" id="s27s">PENDIDIKAN<br/>SAHAJA</div><div class="nod" id="s27n">✕ Bukan untuk diagnosis</div></div>'),
      [("#s27d", t_video, "stick"), ("#s27s", A("pendidikan", t_video), "stamp"), ("#s27n", A("bukan", t_video), "up")])
wk = ["Isn", "Sel", "Rab", "Kha", "Jum", "Sab", "Ahd"]
scene("s28", "mg", t_jika1, t_jangan, "page",
      mid(kick("s28k", "Jika sedang mengambil ubat"), big("s28a", hl("s28h", "TERUSKAN")), '<div class="week">' + "".join(f'<div class="wd" id="s28d{k}"><b>{d}</b><span id="s28t{k}">{TICK}</span></div>' for k, d in enumerate(wk)) + "</div>", '<div class="hand" id="s28b">seperti biasa</div>'),
      [("#s28k", t_jika1 + 0.1, "up")] + [(f"#s28d{k}", t_jika1 + 0.25 + k * 0.08, "up") for k in range(7)] + [("#s28a", A("teruskan"), "slam"), ("#s28h", A("teruskan") + 0.2, "mark")] +
      [(f"#s28t{k}", A("teruskan") + 0.15 + k * 0.13, "fill") for k in range(7)] + [("#s28b", A("seperti"), "write:0.5")])
scene("s29", "mg", t_jangan, t_jika2, "tear",
      mid(big("s29a", "JANGAN", "xl lem"), big("s29b", "BERHENTI<br/>MENGEJUT"), chip("s29c", "tanpa nasihat doktor", "wh")),
      [("#s29a", t_jangan, "slam"), ("#s29b", A("berhenti", t_jangan), "slam"), ("#s29a", A("mengejut"), "shake"), ("#s29c", A("tanpa", t_jangan), "pop")], bg="pk")
sym = [("kemurungan", A("kemurungan", t_jika2)), ("anxiety", A("anxiety", t_jika2)), ("perubahan tingkah laku", A("perubahan")), ("masalah tidur", A("masalah", t_jika2))]
scene("s30", "mg", t_jika2, t_dapat, "scrib",
      mid(kick("s30k", "Jika anda mengalami gejala"), '<div class="bars">' + "".join(f'<div class="sb" id="s30b{k}">{FIND}<b><span id="s30t{k}" style="display:inline-block">{n}</span></b></div>' for k, (n, _) in enumerate(sym)) + "</div>"),
      [("#s30k", t_jika2 + 0.1, "up")] + [x for k, (_, t) in enumerate(sym) for x in ((f"#s30b{k}", t - 0.15, "pop"), (f"#s30t{k}", t + 0.02, "type:0.55"))], bg="cob")
scene("s31", "broll", t_dapat, t_buku, "zoom",
      '<div class="top">' + lab("s31a", "Konsultasi &amp; saringan", "sm") + lab("s31b", "KESIHATAN MENTAL", "r cob md") + f'<div class="map" id="s31c">{PIN}<div><i>bersama Dr Azren</i><b>Klinik di Nilai</b></div></div></div>',
      [("#s31a", A("konsultasi"), "slap"), ("#s31b", A("kesihatan", t_dapat), "slap"), ("#s31c", A("Azren", t_dapat), "pop")], src="o7")
STAR = "M50 8l10 30h30L66 56l9 30-25-18-25 18 9-30L10 38h30z"
doo = "".join(svg(f'<path id="s32d{k}" d="{d}"/>', "doo", "0 0 100 100", f'style="left:{x}px;top:{y}px;width:{w}px;height:{w}px"') for k, (d, x, y, w) in enumerate(
    ((STAR, 90, 330, 130), ("M10 60C30 20 50 90 70 40s20 0 24 10", 830, 380, 150), ("M50 84C10 56 14 22 34 22c10 0 16 10 16 16 0-6 6-16 16-16 20 0 24 34-16 62z", 850, 800, 140), ("M12 50h70M60 26l24 24-24 24", 70, 820, 140))))
scene("s32", "mg", t_buku, t_kalau, "page",
      doo + mid(kick("s32k", "Buku saya"), '<div class="scene3d"><div class="book" id="s32b"><div class="face front"><img src="books/book1.jpg"/><div class="gloss" id="s32g"></div></div><div class="face back"></div>'
          '<div class="face spine"><span>Dr, Saya Boleh Sembuh Ke?</span></div><div class="face pages"></div><div class="face ptop"></div><div class="face pbot"></div></div></div>',
          chip("s32a", "Bacaan ringan · kisah pesakit", "wh"), chip("s32c", "Dapatkan di LINK BIO", "lem")),
      [("#s32k", t_buku + 0.1, "up"), ("#s32b", t_buku + 0.1, "book")] + [(f"#s32d{k}", A("buku") + 0.2 + k * 0.25, "draw:0.6") for k in range(4)] +
      [("#s32a", A("bacaan"), "pop"), ("#s32c", A("pendidikan", A("bacaan")), "pop")], bg="cob")
scene("s33", "mg", t_kalau, DUR, "tear",
      mid('<div class="cm" id="s33a"><small>Ruangan komen</small><p id="s33w">Pengalaman CBT saya…</p></div>', chip("s33b", "Kongsi di komen", "cob send"), '<div class="flw" id="s33f">+ FOLLOW</div>',
          '<div class="sub" id="s33s">untuk siri rawatan psikiatri seterusnya</div>', '<div class="hand" id="s33t" style="font-size:190px;color:#2F5BFF">Take care!</div>'),
      [("#s33a", t_kalau + 0.1, "stick"), ("#s33w", A("pernah", t_kalau), "write:0.9"), ("#s33b", A("kongsikan"), "pop"), ("#s33f", A("Follow"), "slam"), ("#s33f", A("Follow") + 0.5, "beat"),
       ("#s33s", A("siri", t_kalau), "up"), ("#s33t", A("Take") - 0.05, "write:0.6")])


# ---------------------------------------------------------------- animation primitives
def ft(sel, a, b, t):
    return f"tl.fromTo({json.dumps(sel)},{a},{b},{fq(t)});"


def anim(sel, t, kind):
    t = fq(t); k, _, arg = kind.partition(":"); J = json.dumps(sel)
    snd = dict(slap="hit", slam="hit", pop="pop", stamp="boom", stick="paper", tumble="pop", scrawl="pen", write="pen", type="pen", slidel="swish", slider="swish", fill="pop",
               book="whoosh", count="rise", rays="rise", mark="swish", away="swish").get(k)
    if snd: SFX.append((t, snd))
    if k == "up": return [ft(sel, "{opacity:0,y:44}", "{opacity:1,y:0,duration:0.45,ease:'power3.out'}", t)]
    if k == "fade": return [ft(sel, "{opacity:0}", "{opacity:1,duration:0.3,ease:'power2.out'}", t)]
    if k == "slap": return [ft(sel, "{opacity:0,scale:1.7,rotation:9}", "{opacity:1,scale:1,rotation:0,duration:0.26,ease:'power4.in'}", t - 0.1), ft(sel, "{y:0}", "{y:9,duration:0.07,yoyo:true,repeat:1,ease:'power1.inOut'}", t + 0.16)]
    if k == "slam": return [ft(sel, "{opacity:0,scale:1.9}", "{opacity:1,scale:1,duration:0.28,ease:'power4.in'}", t - 0.12)]
    if k == "stamp": return [ft(sel, "{opacity:0,scale:2.6}", "{opacity:1,scale:1,duration:0.22,ease:'power4.in'}", t - 0.05)]
    if k == "pop": return [ft(sel, "{opacity:0,scale:0.5}", "{opacity:1,scale:1,duration:0.42,ease:'back.out(2.2)'}", t)]
    if k == "stick": return [ft(sel, "{opacity:0,y:-150,rotationX:-70,rotation:8,transformPerspective:1200,transformOrigin:'50% 0%'}", "{opacity:1,y:0,rotationX:0,rotation:0,duration:0.5,ease:'back.out(1.5)'}", t - 0.05)]
    if k == "tumble": return [ft(sel, "{opacity:0,y:-420,rotation:-50}", "{opacity:1,y:0,rotation:0,duration:0.55,ease:'bounce.out'}", t - 0.15)]
    if k in ("draw", "scrawl", "undraw"):
        a, b = ("n", "0") if k != "undraw" else ("0", "-n")
        return [f"(function(){{const p=document.querySelector({J}),n=p.getTotalLength()+2;" + ("tl.set(p,{strokeDasharray:n,strokeDashoffset:n},0);" if k != "undraw" else "") +
                f"tl.fromTo(p,{{strokeDashoffset:{a}}},{{strokeDashoffset:{b},duration:{arg},ease:'power1.inOut',immediateRender:false}},{t});}})();"]
    if k in ("write", "type"): return [ft(sel, "{clipPath:'inset(-20% 100% -20% 0%)'}", f"{{clipPath:'inset(-20% -4% -20% 0%)',duration:{arg},ease:'{'power1.inOut' if k == 'write' else 'steps(14)'}'}}", t)]
    if k == "slidel": return [ft(sel, "{opacity:0,x:-1000}", "{opacity:1,x:0,duration:0.5,ease:'power4.out'}", t)]
    if k == "slider": return [ft(sel, "{opacity:0,x:1000}", "{opacity:1,x:0,duration:0.5,ease:'power4.out'}", t)]
    if k == "fill": return [ft(sel, "{opacity:0,scale:0.3}", "{opacity:1,scale:1,duration:0.26,ease:'back.out(2.4)'}", t)]
    if k == "away": return [f"tl.to({J},{{opacity:0,x:-220,rotation:-7,duration:0.24,ease:'power3.in'}},{t});"]
    if k == "mark": return [ft(sel, "{scaleX:0}", "{scaleX:1,duration:0.4,ease:'power2.out'}", t)]
    if k == "shake": return [f"tl.fromTo({J},{{x:0}},{{x:16,duration:0.05,yoyo:true,repeat:7,ease:'sine.inOut',immediateRender:false}},{t});"]
    if k == "beat": return [f"tl.fromTo({J},{{scale:1}},{{scale:1.07,duration:0.28,yoyo:true,repeat:5,ease:'sine.inOut',immediateRender:false}},{t});"]
    if k == "spin": return [ft(sel, "{rotation:0,svgOrigin:'50 50'}", "{rotation:360,svgOrigin:'50 50',duration:1.3,ease:'power2.inOut'}", t)]
    if k == "rays": return [ft(sel, "{rotation:0,scale:0.4,opacity:0}", "{rotation:40,scale:1,opacity:1,duration:1.8,ease:'power2.out'}", t)]
    if k == "count":
        v, d = arg.split(":"); SFX.append((fq(t + float(d)), "ding"))
        return [ft(sel, "{opacity:0,scale:0.7}", "{opacity:1,scale:1,duration:0.35,ease:'back.out(1.8)'}", t), f"(function(){{const o={{v:0}},e=document.querySelector({J});tl.to(o,{{v:{v},duration:{d},ease:'power1.inOut',onUpdate:()=>{{e.textContent=Math.round(o.v);}}}},{t});}})();"]
    if k == "dots": return [f"tl.fromTo('{sel} circle',{{opacity:0.12}},{{opacity:1,duration:0.1,stagger:{float(arg) / 409:.5f}}},{t});"]
    if k == "pour":
        SFX.append((t, "rise")); SFX.append((fq(t + 0.95), "ding"))
        return [f"tl.fromTo('#{sel}l',{{scaleY:0}},{{scaleY:1,duration:1.0,ease:'power2.inOut'}},{t});",
                f"(function(){{const o={{v:0}},e=document.getElementById('{sel}v');tl.to(o,{{v:{arg},duration:1.0,ease:'power2.inOut',onUpdate:()=>{{e.textContent=Math.round(o.v);}}}},{t});}})();"]
    if k == "balance":
        q = fq(A("setanding") - 0.55); out = []
        for el, o, s in (("b", "450 110", 1), ("p", "170 110", -1), ("q", "730 110", -1)):
            out.append(f"tl.fromTo('#{sel}{el}',{{rotation:{-11 * s},svgOrigin:'{o}'}},{{rotation:{9 * s},svgOrigin:'{o}',duration:0.75,ease:'sine.inOut'}},{fq(t + 0.2)});tl.to('#{sel}{el}',{{rotation:0,svgOrigin:'{o}',duration:0.8,ease:'back.out(3)'}},{q});")
        return out
    if k == "pick":
        out = [f"tl.fromTo('#{sel}c',{{x:120,y:-90,opacity:0}},{{x:0,y:0,opacity:1,duration:0.35,ease:'power2.out'}},{t});"]
        for n in range(3):
            q = fq(t + 0.4 + n * 0.45); SFX.append((q, "pop"))
            if n: out.append(f"tl.to('#{sel}c',{{y:{n * 186},duration:0.25,ease:'power2.inOut'}},{fq(q - 0.25)});")
            out.append(f"tl.fromTo('#{sel}u{n}',{{opacity:0}},{{opacity:1,duration:0.08}},{q});" + (f"tl.to('#{sel}u{n}',{{opacity:0,duration:0.1}},{fq(q + 0.4)});" if n < 2 else ""))
        return out
    if k == "book":
        return [ft(sel, "{rotationX:78,rotationY:0,y:260,opacity:0,scale:0.7}", "{rotationX:0,rotationY:-24,y:0,opacity:1,scale:1,duration:1.1,ease:'back.out(1.4)'}", t),
                f"tl.to({J},{{rotationY:28,duration:2.6,ease:'sine.inOut'}},{fq(t + 1.3)});", f"tl.to({J},{{rotationY:-22,duration:3.2,ease:'sine.inOut'}},{fq(t + 3.9)});",
                ft("#s32g", "{xPercent:-120}", "{xPercent:120,duration:1.2,ease:'power2.inOut'}", t + 1.6)]
    raise ValueError(kind)


import random as _r
_r.seed(5); JAG = [(round(k * 100 / 18, 2), round(_r.uniform(-1.6, 1.6), 2)) for k in range(19)]
def jag(y): return "polygon(" + ",".join(f"{x}% {round(y + d, 2)}%" for x, d in JAG) + ",100% 112%,0% 112%)"


def enter(kind, i, prev, t):
    if kind == "page":
        return (f"tl.set('#{prev}',{{zIndex:80}},{t});tl.fromTo('#{prev}-in',{{rotationY:0,transformOrigin:'0% 50%',transformPerspective:2400}},{{rotationY:-101,transformOrigin:'0% 50%',transformPerspective:2400,duration:0.5,ease:'power2.in',immediateRender:false}},{t});"
                f"tl.fromTo('#{i}-in',{{filter:'brightness(0.72)'}},{{filter:'brightness(1)',duration:0.5,ease:'power2.in'}},{t});")
    if kind == "tear":
        return (f"tl.fromTo('#{i}-in',{{clipPath:'{jag(108)}'}},{{clipPath:'{jag(-6)}',duration:0.46,ease:'power3.inOut'}},{t});tl.fromTo('#{i}-tw',{{clipPath:'{jag(105)}'}},{{clipPath:'{jag(-9)}',duration:0.46,ease:'power3.inOut'}},{t});"
                f"tl.to('#{prev}-in',{{y:-120,duration:0.46,ease:'power2.in'}},{t});")
    if kind == "zoom":
        return (f"tl.fromTo('#{i}-in',{{scale:0.35,rotation:-7,borderRadius:'90px'}},{{scale:1,rotation:0,borderRadius:'0px',duration:0.42,ease:'back.out(1.15)'}},{t});tl.fromTo('#{i}-in',{{opacity:0}},{{opacity:1,duration:0.1,ease:'power1.out'}},{t});tl.to('#{prev}-in',{{scale:1.18,duration:0.42,ease:'power2.out'}},{t});")
    if kind == "scrib":
        return "".join(f"tl.fromTo('#sb{k}',{{scaleX:0,transformOrigin:'0% 50%'}},{{scaleX:1,transformOrigin:'0% 50%',duration:0.2,ease:'power2.out',immediateRender:false}},{fq(t - 0.26 + k * 0.02)});"
                       f"tl.fromTo('#sb{k}',{{scaleX:1,transformOrigin:'100% 50%'}},{{scaleX:0,transformOrigin:'100% 50%',duration:0.24,ease:'power2.in',immediateRender:false}},{fq(t + 0.06 + k * 0.025)});" for k in range(7))
    return ""


SEAM = {"page": "paper", "tear": "tear", "zoom": "whoosh", "scrib": "pen"}
BG = {None: ("paper", ""), "cob": ("cob", "k-cob"), "lem": ("lem", "k-lem"), "pk": ("pk", "k-pk")}
missing = []
for z, s in enumerate(SC):
    i, p = s["id"], s["p"]; st = s["st"]; nxt = SC[z + 1] if z + 1 < len(SC) else None
    if nxt: s["en"] = nxt["st"]
    en = s["en"]; hold = fq(en + (0.52 if nxt else 0))
    if s["kind"] == "broll":
        d = round(hold - st, 3); src = fit_clip(p["src"], d, p.get("start", 0), p.get("whole", False))
        if src: media = f'<video class="clip fsv" id="{i}-v" src="broll/{src}.mp4" muted playsinline data-start="{st}" data-duration="{d}" data-track-index="{2 + z % 2}"></video>'
        else: missing.append(p["src"]); media = f'<div class="fsv" id="{i}-v" style="background:#9fb0d8"></div>'
        inner = f'<div class="vw" id="{i}-w">{media}</div><div class="ai-tag">Ilustrasi AI</div>' + s["html"]; cls = "fs-in"
        JS.append(f"tl.fromTo('#{i}-w',{{scale:1.0}},{{scale:1.06,duration:{d},ease:'sine.inOut'}},{st});")
    else:
        b, c = BG[p.get("bg")]; inner = f'<img class="bg" src="{b}.png"/>' + s["html"]; cls = "fs-in " + c
    tw = f'<div class="tw" id="{i}-tw"></div>' if s["enter"] == "tear" else ""
    BODY.append(f'<div class="fs" id="{i}" style="z-index:{10 + z}">{tw}<div class="{cls}" id="{i}-in">{inner}</div></div>')
    JS.append(f"tl.set('#{i}',{{opacity:1}},{st});")
    if s["enter"] != "cut":
        JS.append(enter(s["enter"], i, SC[z - 1]["id"], st)); SFX.append((max(0, fq(st - (0.24 if s["enter"] == "scrib" else 0.05))), SEAM[s["enter"]]))
    if nxt: JS.append(f"tl.set('#{i}',{{opacity:0}},{fq(en + 0.02) if nxt['enter'] == 'scrib' else hold});")
    for sel, t, kind in s["anim"]:
        JS.extend(anim(sel, t if kind.split(":")[0] in ("draw", "undraw", "away", "shake", "beat", "stamp") else max(t, st + (0.12 if z else 0)), kind))

# ---------------------------------------------------------------- captions: ink pill, the spoken word turns lemon and lifts
phr, cur = [], []
for w in W:
    cur.append(w)
    if re.search(r"[,.?!:…]\"?$", w["text"]) and w["text"] not in ("Dr.", "Dr,"):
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
    gs = max(0, fq(g[0]["start"] - 0.05)); ge = fq(groups[gi + 1][0]["start"] - 0.05) if gi + 1 < len(groups) else DUR
    ge = min(ge, fq(g[-1]["end"] + 0.7)); sp = []
    for wi, w in enumerate(g):
        t = re.sub(r"[,.:…]+(\"?)$", r"\1", w["text"]) if w["text"] != "Dr." else "Dr."
        t = t.replace("Ke?", "Ke?"); sp.append(f'<span class="w"><b id="c{gi}_{wi}">{E(t)}</b></span>')
        a, b = fq(w["start"]), fq(max(w["end"], w["start"] + 0.14))
        JS.append(f"tl.fromTo('#c{gi}_{wi}',{{color:'#ffffff',y:0,scale:1}},{{color:'#FFD93B',y:-5,scale:1.08,duration:0.09,ease:'power2.out'}},{a});tl.to('#c{gi}_{wi}',{{color:'#ffffff',y:0,scale:1,duration:0.12}},{b});")
    CAP.append(f'<div class="cap" id="g{gi}"><div class="cbx" id="b{gi}">{"".join(sp)}</div></div>')
    JS.append(f"tl.set('#g{gi}',{{opacity:1}},{gs});tl.fromTo('#b{gi}',{{scale:0.88,y:14}},{{scale:1,y:0,duration:0.16,ease:'back.out(2)'}},{gs});tl.set('#g{gi}',{{opacity:0}},{ge});")

NL = "\n"
SCOL = ["#2F5BFF", "#FFD93B", "#FF4F83", "#2F5BFF", "#FFD93B", "#FF4F83", "#2F5BFF"]
page = f"""<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Rawatan Psikiatri #5 — CBT</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{(HERE / "style.css").read_text()}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{DUR}">
<div class="ground"></div>
{NL.join(BODY)}
{"".join(f'<div class="sbr" id="sb{k}" style="top:{-60 + k * 290}px;background:{c}"></div>' for k, c in enumerate(SCOL))}
<div class="caps">{NL.join(CAP)}</div>
<div class="brand"><div class="bp"><b>Dr Azren</b><i></i><span>Spread Positivity</span></div></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
gsap.set(".sbr", {{ scaleX: 0 }});
{NL.join(JS)}
window.__timelines["main"] = tl;
</script>
</body></html>"""
(HERE / "public/index.html").write_text(page)
json.dump(sorted(SFX), open(HERE / "sfx_cues.json", "w"))
print(f"duration {DUR}s, {len(SC)} scenes, {len(groups)} captions, {len(SFX)} cues; missing b-roll: {missing}")
for s in SC: print(f"  {s['id']} {s['kind']:5} {s['st']:6.2f}-{s['en']:6.2f} ({s['en'] - s['st']:.2f}s) {s['enter']:5} {s['p'].get('src', '')}")
