"""Build the Lurasidone explainer (series #6) composition (public/index.html) from audio/words.json.

Visual language for this episode: a kedai makan, because the key message is "take it with food". Tablecloth
checks, tomato / bottle green / butter / cream, Bowlby One + Outfit + Space Mono; menu card, plates, nasi lemak,
receipt chart, order ticket, service bell, enamel signs over footage; transitions: tablecloth tiles, receipt print,
menu hinge, tray slide. B-roll is reused from the 1080p MAGI-2 clips of episodes 1-3 (e_ f_ q_ prefixes), some
mirrored or framed. Every element is anchored to a spoken word. Writes sfx_cues.json for the audio mix.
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
t_bad = A("badan"); t_ram = A("Ramai"); t_nama = A("Namanya"); t_hai = A("Hai"); t_lur = A("Lurasidone", t_hai); t_ia = A("Ia", t_lur); t_ia2 = A("Ia", t_ia + 1)
t_utk = A("Untuk", A("bipolar")); t_dok = A("Doktor", t_utk); t_yang = A("Yang", t_dok); t_seg = A("Segelas"); t_kaj = A("Dalam", t_seg); t_skor = A("skor")
t_kes = A("Kesan"); t_loya = A("loya"); t_kal = A("Kalau", t_loya); t_ber = A("Berita"); t_ken = A("kenaikan"); t_tapi = A("Tapi"); t_elak = A("Elakkan"); t_dan = A("dan", t_elak)
t_vid = A("Video"); t_j1 = A("Jika", t_vid); t_jgn = A("Jangan", t_j1); t_j2 = A("Jika", t_jgn); t_dap = A("dapatkan"); t_buk = A("Saya", A("Nilai")); t_kom = A("Kalau", t_buk)


# ---------------------------------------------------------------- helpers
def scene(sid, kind, st, en, enter, html_, anim, **p):
    SC.append(dict(id=sid, kind=kind, st=fq(st), en=fq(en), enter=enter, html=html_, anim=anim, p=p))


def svg(body, cls="", vb="0 0 24 24", extra=""):
    return f'<svg viewBox="{vb}" class="{cls}" {extra}>{body}</svg>'


GR, TO, BU, CR = "#12392F", "#F4502E", "#FFD76A", "#FFF6E3"
PIN = svg('<path d="M12 2a7 7 0 0 0-7 7c0 5.3 7 13 7 13s7-7.7 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z" fill="currentColor"/>')
sg = lambda i, t, c="": f'<div class="sg {c}" id="{i}">{t}</div>'
big = lambda i, t, c="": f'<div class="big {c}" id="{i}">{t}</div>'
kick = lambda i, t: f'<div class="kick" id="{i}">{t}</div>'
chip = lambda i, t, c="": f'<div class="chip {c}" id="{i}">{t}</div>'
mid = lambda *x: '<div class="mid">' + "".join(x) + "</div>"
top = lambda *x: '<div class="top">' + "".join(x) + "</div>"
low = lambda *x: '<div class="low">' + "".join(x) + "</div>"
XX = lambda i, x, y, s: f'<path id="{i}" d="M{x - s} {y - s}L{x + s} {y + s}M{x + s} {y - s}L{x - s} {y + s}" fill="none" stroke="{TO}" stroke-width="30" stroke-linecap="round"/>'

# ---------------------------------------------------------------- scenes
scene("s01", "broll", 0, t_bad, "cut", top(sg("s01a", "MAKAN UBAT NI", "gr md"), sg("s01b", "PERUT KOSONG?", "xl")),
      [("#s01a", 0.35, "swing"), ("#s01b", A("perut"), "swing")], src="e_b6")
TABL = (f'<circle cx="280" cy="296" r="226" fill="rgba(0,0,0,.22)"/><path d="M280 60A220 220 0 0 0 280 500z" fill="#fff"/><path id="s02r" d="M280 60A220 220 0 0 1 280 500z" fill="#fff"/>'
        f'<path d="M280 60A220 220 0 0 1 280 500" fill="none" stroke="{BU}" stroke-width="10" stroke-dasharray="26 20"/><path d="M280 78V482" stroke="#D9D2BF" stroke-width="10"/>')
scene("s02", "mg", t_bad, t_ram, "hinge", mid(kick("s02k", "Badan mungkin serap"), svg(TABL, "tab", "0 0 560 560", 'id="s02t"'), big("s02a", "SEPARUH", "lg bu"), chip("s02b", "sahaja!", "cr")),
      [("#s02k", t_bad + 0.1, "up"), ("#s02t", t_bad + 0.15, "drop"), ("#s02r", A("separuh") - 0.1, "vanish"), ("#s02a", A("separuh"), "slam"), ("#s02b", A("sahaja"), "pop")], bg="gr")
rowz = "".join(f'<div class="rowz" id="s03z{k}" style="top:{120 + k * 235}px">TAK TAHU TAK TAHU TAK TAHU</div>' for k in range(8))
scene("s03", "mg", t_ram, t_nama, "tray", rowz + mid(big("s03a", "RAMAI YANG"), big("s03b", "TAK TAHU!", "lg bu")),
      [(f"#s03z{k}", t_ram, f"drift:{-160 if k % 2 else 160}") for k in range(8)] + [("#s03a", t_ram, "slam"), ("#s03b", A("tak", t_ram), "slam"), ("#s03b", A("tahu", t_ram) + 0.25, "shake")], bg="to")
scene("s04", "broll", t_nama, t_hai, "cloth", top(sg("s04k", "Siri Ubat Psikiatri · #6", "cr sm")) + low(sg("s04a", "LURASIDONE", "xl")),
      [("#s04k", t_nama + 0.15, "swing"), ("#s04a", A("LURASIDONE"), "slam")], src="e_b1", start=0.3)
scene("s05", "mg", t_hai, t_lur, "print", mid('<div class="tent" id="s05t"><div class="a">HAI, SAYA</div><div class="b" id="s05n">Dr Azren</div><div class="c">Doktor Psikiatri</div></div>'),
      [("#s05t", t_hai, "serve"), ("#s05n", A("Dr", t_hai) - 0.05, "slam")], bg="bu")
mi = lambda i, a, b: f'<div class="mi" id="{i}">{a}<s></s><b>{b}</b></div>'
scene("s06", "mg", t_lur, t_ia, "hinge", mid('<div class="menu" id="s06m"><h3>MENU HARI INI</h3><h2 id="s06h">LURASIDONE</h2>' + mi("s06a", "Jenama", "Latuda") + mi("s06b", "Jenis", "Antipsikotik") + mi("s06c", "Generasi", "Kedua") + "</div>"),
      [("#s06m", t_lur - 0.05, "serve"), ("#s06h", t_lur + 0.15, "slam"), ("#s06a", A("Latuda") - 0.1, "write:0.4"), ("#s06b", A("antipsikotik"), "write:0.4"), ("#s06c", A("generasi"), "write:0.4")], bg="gr")
scene("s07", "broll", t_ia, t_ia2, "tray", top(sg("s07k", "Dipercayai mengimbangkan…", "cr sm")) + low(sg("s07a", "DOPAMINE", ""), sg("s07b", "SEROTONIN", "bu")),
      [("#s07k", A("dipercayai"), "swing"), ("#s07a", A("dopamine"), "swing"), ("#s07b", A("serotonin"), "swing")], src="f_b3")
scene("s08", "broll", t_ia2, t_utk, "cloth", top(sg("s08k", "Digunakan untuk", "cr sm")) + low(sg("s08a", "SKIZOFRENIA", ""), sg("s08b", "KEMURUNGAN BIPOLAR", "gr md")),
      [("#s08k", A("digunakan"), "swing"), ("#s08a", A("skizofrenia"), "swing"), ("#s08b", A("kemurungan"), "swing")], src="q_b4", flip=True)
pl = lambda i, n, t: f'<div class="pl" id="{i}"><div class="pc"><b id="{i}n">{n}</b><i>mg sehari</i></div><span>{t}</span></div>'
scene("s09", "mg", t_utk, t_dok, "print", mid(big("s09h", "DOS PERMULAAN", "sm"), '<div class="pls">' + pl("s09a", 40, "Skizofrenia") + pl("s09b", 20, "Kemurungan<br/>bipolar") + "</div>"),
      [("#s09a", A("skizofrenia", t_utk), "serve"), ("#s09h", A("dos", t_utk), "up"), ("#s09an", A("40"), "slam"), ("#s09b", A("kemurungan", t_utk), "serve"), ("#s09bn", A("20"), "slam")])
scene("s10", "broll", t_dok, t_yang, "tray", top(sg("s10a", "DOS BOLEH NAIK", "bu md")) + low(sg("s10b", "ikut keperluan anda", "cr sm")),
      [("#s10a", A("naikkan"), "swing"), ("#s10b", A("ikut", t_dok), "swing")], src="q_b6", flip=True)
CUC = "".join(f'<g transform="translate({x} {y}) rotate({r})"><circle r="44" fill="#5DA85B"/><circle r="36" fill="#DDF0C2"/><circle r="17" fill="#C5E3A0"/></g>' for x, y, r in ((196, 398, 0), (252, 446, 20), (322, 474, 40)))
MEAL = (f'<ellipse cx="350" cy="350" rx="330" ry="270" fill="rgba(18,57,47,.18)" transform="translate(0 26)"/><ellipse cx="350" cy="340" rx="330" ry="270" fill="#fff"/><ellipse cx="350" cy="340" rx="258" ry="206" fill="#F6EFDD"/>'
        '<g id="s11r"><path d="M214 340C196 190 280 130 350 130S508 190 488 340C440 372 262 372 214 340z" fill="#fff" stroke="#E4DBC4" stroke-width="7"/><path d="M280 210q14-14 28 0M352 180q14-14 28 0M410 236q14-14 28 0M300 280q14-14 28 0M380 296q14-14 28 0" stroke="#D8CDB2" stroke-width="8" fill="none" stroke-linecap="round"/></g>'
        f'<g id="s11c">{CUC}</g><g id="s11e"><ellipse cx="498" cy="410" rx="74" ry="58" fill="#fff" stroke="#E4DBC4" stroke-width="6"/><circle cx="502" cy="408" r="33" fill="#FFB52E"/></g><path id="s11s" d="M356 402c36-22 78 2 72 36s-66 44-86 18 -8-42 14-54z" fill="#C5301A"/>'
        f'<g id="s11p"><ellipse cx="628" cy="560" rx="66" ry="50" fill="#E9DFC7"/><ellipse cx="628" cy="546" rx="66" ry="50" fill="#fff" stroke="{TO}" stroke-width="7"/><path d="M588 546h80" stroke="#D9D2BF" stroke-width="8"/></g>')
scene("s11", "mg", t_yang, t_seg, "cloth", mid(big("s11a", "AMBIL BERSAMA", "sm"), big("s11b", "MAKANAN", "md2 to"), svg(MEAL, "meal", "0 60 700 560", 'id="s11m"'), chip("s11z", "sekurang-kurangnya", ""), '<div class="cal" id="s11k"><b id="s11n">0</b><i>kalori</i></div>').replace('class="mid"', 'class="mid tight"'),
      [("#s11m", t_yang + 0.05, "serve"), ("#s11r", t_yang + 0.35, "fill"), ("#s11c", t_yang + 0.55, "fill"), ("#s11e", t_yang + 0.7, "fill"), ("#s11s", t_yang + 0.85, "fill"), ("#s11a", A("ambil"), "slam"), ("#s11b", A("makanan"), "slam"),
       ("#s11p", A("bersama") - 0.05, "drop"), ("#s11z", A("sekurangkurangnya"), "pop"), ("#s11k", A("350") - 0.2, "up"), ("#s11n", A("350") - 0.1, "count:350:0.7")], bg="bu")
GLASS = '<path d="M80 20L104 300Q106 318 124 318H196Q214 318 216 300L240 20z" fill="#EAF6F3" stroke="#12392F" stroke-width="12" stroke-linejoin="round"/><path d="M92 110L108 296Q110 306 122 306H198Q210 306 212 296L228 110z" fill="#8FD0E8"/>'
BISC = '<circle cx="160" cy="170" r="140" fill="#D99A4E" stroke="#12392F" stroke-width="12"/><circle cx="160" cy="170" r="112" fill="#E8B26B"/>' + "".join(f'<circle cx="{160 + 66 * math.cos(q):.0f}" cy="{170 + 66 * math.sin(q):.0f}" r="11" fill="#A86F2C"/>' for q in [k * math.pi / 3 for k in range(6)]) + '<circle cx="160" cy="170" r="11" fill="#A86F2C"/>'
scene("s12", "mg", t_seg, t_kaj, "print", mid('<div class="two"><div class="tc" id="s12a">' + svg(GLASS + XX("s12x", 160, 170, 110), "", "0 0 320 340") + '<p>Segelas air</p></div><div class="tc" id="s12b">' + svg(BISC + XX("s12y", 160, 170, 110), "", "0 0 320 340") + "<p>Sekeping biskut</p></div></div>", big("s12c", "TAK CUKUP!", "bu")),
      [("#s12a", t_seg, "serve"), ("#s12b", A("sekeping"), "serve"), ("#s12x", A("tak", t_seg) - 0.1, "draw:0.2"), ("#s12y", A("tak", t_seg) + 0.05, "draw:0.2"), ("#s12c", A("cukup"), "slam")], bg="gr")
scene("s13", "broll", t_kaj, t_skor, "tray", top(sg("s13a", "KAJIAN 2014", "")) + low(sg("s13b", "500+ PESAKIT", "bu xl"), sg("s13c", "kemurungan bipolar", "cr sm")),
      [("#s13a", A("kajian"), "swing"), ("#s13b", A("500") - 0.05, "swing"), ("#s13c", A("kemurungan", t_kaj), "swing")], src="e_b8")
ZIG = svg('<path d="M0 0H860' + "".join(f'L{860 - 21.5 * (k + 1):.1f} {30 if k % 2 == 0 else 0}' for k in range(40)) + 'z" fill="#fff"/>', "z", "0 0 860 30", 'preserveAspectRatio="none"')
bar = lambda i, n, v, h, c, f: f'<div class="br"><em>{n}</em><div id="{i}" style="height:{h}px;background:{c};color:{f}"><b>-{v}</b></div></div>'
scene("s14", "mg", t_skor, t_kes, "print",
      mid('<div class="rec" id="s14r"><h4>SKOR KEMURUNGAN<br/>purata turun</h4><hr/><div class="bars">' + bar("s14a", "Lurasidone", 15, 390, TO, CR) + bar("s14b", "Plasebo", 11, 271, "#B9C4BD", GR) + '</div><hr/><div class="ct" id="s14f">selepas 6 minggu</div><div class="ct" style="font-size:28px;opacity:.75;margin-top:12px">Loebel dkk. 2014, Am J Psychiatry</div>' + ZIG + "</div>"),
      [("#s14r", t_skor - 0.05, "paper:0.9"), ("#s14a", A("15") - 0.1, "fall"), ("#s14b", A("11") - 0.1, "fall"), ("#s14f", A("selepas"), "pop")], bg="to")
scene("s15", "broll", t_kes, t_loya, "hinge", top(sg("s15k", "Kesan sampingan biasa", "cr sm")) + low(sg("s15a", "MENGANTUK", "xl")),
      [("#s15k", t_kes + 0.15, "swing"), ("#s15a", A("mengantuk"), "swing")], src="q_b8", flip=True)
ICO = lambda d: svg(f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/>')
li = lambda i, d, b, s="": f'<div class="li" id="{i}">{ICO(d)}<div><b>{b}</b>{f"<small>{s}</small>" if s else ""}</div></div>'
scene("s16", "win", t_loya, t_kal, "tray", '<div class="lst">' + li("s16a", "M3 9q3-4 6 0t6 0 6 0M3 16q3-4 6 0t6 0 6 0", "LOYA") + li("s16b", "M12 3v18M7 6h10M7 18h10M9 6v12M15 6v12", "BADAN KAKU") + li("s16c", "M4 13l4-8 4 14 4-12 4 6", "GELISAH", "tak boleh duduk diam") + "</div>",
      [("#s16a", t_loya, "slider"), ("#s16b", A("badan", t_loya), "slider"), ("#s16c", A("gelisah"), "slider")], src="q_b9", small=True)
BELL = f'<g id="s17b"><path d="M90 340C90 200 170 110 280 110S470 200 470 340z" fill="{TO}" stroke="{GR}" stroke-width="14"/><path d="M150 310C156 230 200 176 262 166" stroke="#fff" stroke-width="16" stroke-linecap="round" fill="none" opacity=".7"/><rect x="252" y="62" width="56" height="48" rx="16" fill="{GR}"/></g><rect x="50" y="344" width="460" height="56" rx="28" fill="{GR}"/><path id="s17w" d="M66 130Q20 180 26 244M494 130Q540 180 534 244" fill="none" stroke="{TO}" stroke-width="18" stroke-linecap="round"/>'
scene("s17", "mg", t_kal, t_ber, "cloth", mid(kick("s17k", "Kalau jadi macam ni…"), svg(BELL, "bell", "0 0 560 460"), big("s17a", "BERITAHU"), big("s17c", "DOKTOR", "lg to")),
      [("#s17k", t_kal + 0.1, "up"), ("#s17b", A("beritahu"), "ring"), ("#s17w", A("beritahu"), "draw:0.3"), ("#s17a", A("beritahu"), "slam"), ("#s17c", A("doktor", t_kal), "slam")], bg="bu")
scene("s18", "plate", t_ber, t_ken, "print", low(sg("s18a", "BERITA BAIK", "gr"), sg("s18b", "kajian jangka pendek", "cr sm")), [("#s18a", t_ber + 0.05, "swing"), ("#s18b", A("jangka"), "swing")], src="q_b10")
wr = lambda i, n, v, w, c: f'<div class="wr" id="{i}"><em>{n}</em><div class="wb"><div id="{i}b" style="width:{w}px;background:{c}"></div><b id="{i}v">+{v} kg</b></div></div>'
scene("s19", "mg", t_ken, t_tapi, "hinge", mid(big("s19h", "PURATA BERAT NAIK", "sm"), '<div class="wt">' + wr("s19a", "Lurasidone", "0.4", 62, TO) + wr("s19b", "Olanzapine", "4.2", 600, "#9DB3A6") + wr("s19c", "Quetiapine XR", "2.1", 300, "#9DB3A6") + "</div>", '<div class="foot" id="s19f">Kajian jangka pendek skizofrenia · label FDA Latuda</div>'),
      [("#s19h", t_ken, "up"), ("#s19a", A("badannya"), "up"), ("#s19ab", A("lebih", t_ken), "grow"), ("#s19av", A("rendah"), "pop"), ("#s19b", A("olanzapine") - 0.1, "up"), ("#s19bb", A("olanzapine"), "grow"), ("#s19bv", A("olanzapine") + 0.35, "pop"),
       ("#s19c", A("quetiapine") - 0.1, "up"), ("#s19cb", A("quetiapine"), "grow"), ("#s19cv", A("quetiapine") + 0.3, "pop"), ("#s19f", A("berbanding", t_ken), "fade")])
scene("s20", "broll", t_tapi, t_elak, "tray", top(sg("s20a", "BERAT", "bu md"), sg("s20b", "GULA", "bu md"), sg("s20c", "KOLESTEROL", "bu md")) + low(sg("s20d", "PERLU DIPANTAU", "")),
      [("#s20a", A("berat", t_tapi), "swing"), ("#s20b", A("gula"), "swing"), ("#s20c", A("kolesterol"), "swing"), ("#s20d", A("perlu", t_tapi), "swing")], src="e_b7")
seg = "".join(f'<path d="M310 310L{310 + 212 * math.cos(q + .07):.0f} {310 + 212 * math.sin(q + .07):.0f}A212 212 0 0 1 {310 + 212 * math.cos(q + .71):.0f} {310 + 212 * math.sin(q + .71):.0f}z" fill="#FF6F61" stroke="#FFD9CF" stroke-width="12" stroke-linejoin="round"/>' for q in [k * math.pi / 4 for k in range(8)])
FRU = f'<circle cx="310" cy="310" r="286" fill="#FF9F43"/><circle cx="310" cy="310" r="252" fill="#FFE9DC"/><g id="s21s">{seg}</g><circle cx="310" cy="310" r="20" fill="#FFE9DC"/><path id="s21x" d="M70 70L550 550M550 70L70 550" fill="none" stroke="{GR}" stroke-width="46" stroke-linecap="round"/>'
scene("s21", "mg", t_elak, A("semua"), "cloth", mid(big("s21a", "ELAKKAN", ""), svg(FRU, "fruit", "0 0 620 620", 'id="s21f"'), big("s21b", "GRAPEFRUIT", "md to")),
      [("#s21a", t_elak, "slam"), ("#s21f", t_elak + 0.1, "roll"), ("#s21b", A("grapefruit"), "slam"), ("#s21x", A("grapefruit") + 0.05, "draw:0.3")], bg="bu")
scene("s22", "broll", A("semua"), t_vid, "print", top(sg("s22a", "BERITAHU DOKTOR", "gr md")) + low(sg("s22b", "SEMUA UBAT LAIN", ""), sg("s22c", "yang anda ambil", "cr sm")),
      [("#s22a", A("semua"), "swing"), ("#s22b", A("semua"), "swing"), ("#s22c", A("yang", A("lain", t_dan)), "swing")], src="q_b2", start=0.8)
scene("s23", "mg", t_vid, t_j1, "tray", mid('<div class="hang" id="s23h">' + svg(f'<path d="M440 14L110 252M440 14L770 252" stroke="{BU}" stroke-width="10"/><circle cx="440" cy="20" r="20" fill="{BU}"/>', "", "0 0 880 260") + "<i>PENAFIAN</i><b>PENDIDIKAN<br/>SAHAJA</b></div>", chip("s23b", "✕ Bukan untuk diagnosis", "bu")),
      [("#s23h", t_vid, "swingbig"), ("#s23b", A("bukan", t_vid), "pop")], bg="gr")
CLK = (f'<circle cx="270" cy="270" r="254" fill="#fff" stroke="{GR}" stroke-width="22"/>' + "".join(f'<path d="M{270 + 206 * math.cos(q):.0f} {270 + 206 * math.sin(q):.0f}L{270 + 226 * math.cos(q):.0f} {270 + 226 * math.sin(q):.0f}" stroke="{GR}" stroke-width="12" stroke-linecap="round"/>' for q in [k * math.pi / 6 for k in range(12)])
       + f'<path id="s24m" d="M270 270V96" stroke="{TO}" stroke-width="16" stroke-linecap="round"/><path id="s24j" d="M270 270L372 330" stroke="{GR}" stroke-width="22" stroke-linecap="round"/><circle cx="270" cy="270" r="22" fill="{GR}"/>')
scene("s24", "mg", t_j1, t_jgn, "print", mid(kick("s24k", "Jika sedang mengambil ubat ini"), svg(CLK, "clock", "0 0 540 540", 'id="s24c"'), big("s24a", "TERUSKAN", "to"), chip("s24b", "seperti biasa")),
      [("#s24k", t_j1 + 0.1, "up"), ("#s24c", t_j1 + 0.15, "serve"), ("#s24m", t_j1 + 0.4, "hand:1080"), ("#s24j", t_j1 + 0.4, "hand:90"), ("#s24a", A("teruskan"), "slam"), ("#s24b", A("seperti"), "pop")])
scene("s25", "mg", t_jgn, t_j2, "hinge", mid('<div class="octo" id="s25o"><div>JANGAN</div></div>', big("s25a", "BERHENTI MENGEJUT", "sm"), chip("s25b", "tanpa nasihat doktor", "bu")),
      [("#s25o", t_jgn, "slam"), ("#s25o", A("mengejut"), "shake"), ("#s25a", A("berhenti", t_jgn), "slam"), ("#s25b", A("tanpa", t_jgn), "pop")], bg="gr")
sym = [("Kemurungan", A("kemurungan", t_j2)), ("Anxiety", A("anxiety", t_j2)), ("Perubahan tingkah laku", A("perubahan")), ("Masalah tidur", A("masalah", t_j2))]
scene("s26", "broll", t_j2, t_dap, "cloth", top('<div class="ord" id="s26o"><h4>Anda mengalami gejala ini?</h4>' + "".join(f'<p id="s26p{k}"><i></i>{n}</p>' for k, (n, _) in enumerate(sym)) + "</div>"),
      [("#s26o", t_j2 + 0.1, "paper:0.5")] + [(f"#s26p{k}", t, "write:0.35") for k, (_, t) in enumerate(sym)], src="f_b2")
scene("s27", "broll", t_dap, t_buk, "tray", top(sg("s27a", "Konsultasi &amp; saringan", "cr sm"), sg("s27b", "KESIHATAN MENTAL", "md"), f'<div class="map" id="s27c">{PIN}<div><i>bersama Dr Azren</i><b>Klinik di Nilai</b></div></div>'),
      [("#s27a", A("konsultasi"), "swing"), ("#s27b", A("kesihatan", t_dap), "swing"), ("#s27c", A("Azren", t_dap), "pop")], src="q_b12", flip=True)
scene("s28", "mg", t_buk, t_kom, "print",
      '<div class="disc" id="s28d"></div>' + mid(big("s28k", "BUKU SAYA", "md"), '<div class="scene3d"><div class="book" id="s28b"><div class="face front"><img src="books/book1.jpg"/><div class="gloss" id="s28g"></div></div><div class="face back"></div>'
          '<div class="face spine"><span>Dr, Saya Boleh Sembuh Ke?</span></div><div class="face pages"></div><div class="face ptop"></div><div class="face pbot"></div></div></div>',
          chip("s28a", "Bacaan ringan · kisah pesakit", "cr"), chip("s28c", "Dapatkan di LINK BIO", "bu")),
      [("#s28d", t_buk, "serve"), ("#s28k", t_buk + 0.15, "up"), ("#s28b", t_buk + 0.25, "book"), ("#s28a", A("bacaan"), "pop"), ("#s28c", A("pendidikan", A("bacaan")), "pop")], bg="to")
scene("s29", "mg", t_kom, DUR, "cloth",
      mid('<div class="cm" id="s29a"><small>Ruangan komen</small><p id="s29w">Pengalaman saya dengan…</p></div>', chip("s29b", "Kongsi di komen"), '<div class="flw" id="s29f">+ FOLLOW</div>', kick("s29s", "untuk siri ubat psikiatri seterusnya"), big("s29t", "TAKE CARE!", "to")),
      [("#s29a", t_kom + 0.1, "serve"), ("#s29w", A("pernah", t_kom), "write:0.9"), ("#s29b", A("kongsikan"), "pop"), ("#s29f", A("Follow"), "slam"), ("#s29f", A("Follow") + 0.5, "beat"), ("#s29s", A("siri", t_kom), "up"), ("#s29t", A("Take"), "slam")], bg="cr")


# ---------------------------------------------------------------- animation primitives
def ft(sel, a, b, t):
    return f"tl.fromTo({json.dumps(sel)},{a},{b},{fq(t)});"


def anim(sel, t, kind):
    t = fq(t); k, _, arg = kind.partition(":"); J = json.dumps(sel)
    snd = dict(swing="clink", swingbig="clink", slam="hit", pop="pop", serve="swish", drop="pop", write="pen", slider="swish", fill="pop", fall="hit", book="whoosh", count="rise", grow="swish", paper="print", ring="bell", roll="whoosh", vanish="swish").get(k)
    if snd: SFX.append((t, snd))
    if k == "up": return [ft(sel, "{opacity:0,y:44}", "{opacity:1,y:0,duration:0.45,ease:'power3.out'}", t)]
    if k == "fade": return [ft(sel, "{opacity:0}", "{opacity:1,duration:0.3,ease:'power2.out'}", t)]
    if k == "swing": return [ft(sel, "{opacity:0}", "{opacity:1,duration:0.08,ease:'power1.out'}", t - 0.06), ft(sel, "{y:-90,rotation:-13,transformOrigin:'12% 0%'}", "{y:0,rotation:0,transformOrigin:'12% 0%',duration:0.75,ease:'elastic.out(1,0.5)'}", t - 0.06)]
    if k == "swingbig": return [ft(sel, "{opacity:0}", "{opacity:1,duration:0.08,ease:'power1.out'}", t), ft(sel, "{rotation:26,transformOrigin:'50% -250px'}", "{rotation:0,transformOrigin:'50% -250px',duration:1.9,ease:'elastic.out(1,0.34)'}", t)]
    if k == "slam": return [ft(sel, "{opacity:0,scale:1.9}", "{opacity:1,scale:1,duration:0.28,ease:'power4.in'}", t - 0.12)]
    if k == "pop": return [ft(sel, "{opacity:0,scale:0.5}", "{opacity:1,scale:1,duration:0.42,ease:'back.out(2.2)'}", t)]
    if k == "serve": return [ft(sel, "{opacity:0,y:520,rotation:7}", "{opacity:1,y:0,rotation:0,duration:0.6,ease:'back.out(1.25)'}", t - 0.05)]
    if k == "drop": return [ft(sel, "{opacity:0,y:-420}", "{opacity:1,y:0,duration:0.6,ease:'bounce.out'}", t - 0.1)]
    if k == "vanish": return [f"tl.fromTo({J},{{x:0,y:0,rotation:0,opacity:1}},{{x:190,y:70,rotation:26,opacity:0,duration:0.55,ease:'power2.in',immediateRender:false}},{t});"]
    if k == "drift": return [ft(sel, f"{{x:{-int(arg) // 2}}}", f"{{x:{int(arg) // 2},duration:2.1,ease:'sine.inOut'}}", t)]
    if k == "draw":
        return [f"(function(){{const p=document.querySelector({J}),n=p.getTotalLength()+2;tl.set(p,{{strokeDasharray:n,strokeDashoffset:n,opacity:0}},0);tl.set(p,{{opacity:1}},{t});tl.fromTo(p,{{strokeDashoffset:n}},{{strokeDashoffset:0,duration:{arg},ease:'power1.inOut',immediateRender:false}},{t});}})();"]
    if k == "write": return [ft(sel, "{clipPath:'inset(-20% 100% -20% 0%)'}", f"{{clipPath:'inset(-20% -4% -20% 0%)',duration:{arg},ease:'power1.inOut'}}", t)]
    if k == "paper": return [ft(sel, "{clipPath:'inset(0% 0% 100% 0%)',y:-60}", f"{{clipPath:'inset(0% 0% -8% 0%)',y:0,duration:{arg},ease:'steps(9)'}}", t)]
    if k == "slider": return [ft(sel, "{opacity:0,x:1000}", "{opacity:1,x:0,duration:0.5,ease:'power4.out'}", t)]
    if k == "fill": return [ft(sel, "{opacity:0,scale:0.3,transformOrigin:'50% 50%'}", "{opacity:1,scale:1,transformOrigin:'50% 50%',duration:0.3,ease:'back.out(2)'}", t)]
    if k == "fall": return [ft(sel, "{scaleY:0}", "{scaleY:1,duration:0.6,ease:'bounce.out'}", t)]
    if k == "grow": return [ft(sel, "{scaleX:0}", "{scaleX:1,duration:0.6,ease:'power3.out'}", t)]
    if k == "ring": return [ft(sel, "{rotation:-13,svgOrigin:'280 344'}", "{rotation:0,svgOrigin:'280 344',duration:1.0,ease:'elastic.out(1.2,0.18)'}", t)]
    if k == "roll": return [ft(sel, "{opacity:0,x:-900,rotation:-300}", "{opacity:1,x:0,rotation:0,duration:0.6,ease:'power3.out'}", t)]
    if k == "hand": return [ft(sel, "{rotation:0,svgOrigin:'270 270'}", f"{{rotation:{arg},svgOrigin:'270 270',duration:2.2,ease:'power2.inOut'}}", t)]
    if k == "shake": return [f"tl.fromTo({J},{{x:0}},{{x:16,duration:0.05,yoyo:true,repeat:7,ease:'sine.inOut',immediateRender:false}},{t});"]
    if k == "beat": return [f"tl.fromTo({J},{{scale:1}},{{scale:1.07,duration:0.28,yoyo:true,repeat:5,ease:'sine.inOut',immediateRender:false}},{t});"]
    if k == "count":
        v, d = arg.split(":"); SFX.append((fq(t + float(d)), "ding"))
        return [f"(function(){{const o={{v:0}},e=document.querySelector({J});tl.to(o,{{v:{v},duration:{d},ease:'power1.inOut',onUpdate:()=>{{e.textContent=Math.round(o.v);}}}},{t});}})();"]
    if k == "book":
        return [ft(sel, "{rotationX:0,rotationY:-200,y:120,opacity:0,scale:0.6}", "{rotationX:0,rotationY:-24,y:0,opacity:1,scale:1,duration:1.1,ease:'back.out(1.3)'}", t),
                f"tl.to({J},{{rotationY:26,duration:2.6,ease:'sine.inOut'}},{fq(t + 1.3)});", f"tl.to({J},{{rotationY:-22,duration:3.0,ease:'sine.inOut'}},{fq(t + 3.9)});",
                ft("#s28g", "{xPercent:-120}", "{xPercent:120,duration:1.2,ease:'power2.inOut'}", t + 1.6)]
    raise ValueError(kind)


def teeth(y):   # receipt edge: everything above y %, cut in even teeth
    return "polygon(0% -10%,100% -10%," + ",".join(f"{100 - k * 5}% {round(y + (1.5 if k % 2 else 0), 2)}%" for k in range(21)) + ")"


COL, ROW = 6, 10


def enter(kind, i, prev, t):
    if kind == "cloth":
        return (f"tl.fromTo('.cloth i',{{scale:0}},{{scale:1.02,duration:0.16,ease:'power2.out',stagger:{{amount:0.16,grid:[{ROW},{COL}],from:'start'}},immediateRender:false}},{fq(t - 0.3)});"
                f"tl.fromTo('.cloth i',{{scale:1.02}},{{scale:0,duration:0.18,ease:'power2.in',stagger:{{amount:0.18,grid:[{ROW},{COL}],from:'start'}},immediateRender:false}},{fq(t + 0.04)});")
    if kind == "print":
        return f"tl.fromTo('#{i}-in',{{clipPath:'{teeth(-4)}'}},{{clipPath:'{teeth(103)}',duration:0.5,ease:'power2.inOut'}},{t});tl.to('#{prev}-in',{{y:160,duration:0.5,ease:'power2.in'}},{t});"
    if kind == "hinge":
        return (f"tl.fromTo('#{i}-in',{{rotationX:-96,transformOrigin:'50% 0%',transformPerspective:2200}},{{rotationX:0,transformOrigin:'50% 0%',transformPerspective:2200,duration:0.5,ease:'back.out(1.1)'}},{t});tl.fromTo('#{i}-in',{{opacity:0}},{{opacity:1,duration:0.05,ease:'power1.out'}},{t});"
                f"tl.to('#{prev}-in',{{filter:'brightness(0.55)',duration:0.4,ease:'power2.out'}},{t});")
    if kind == "tray":
        return f"tl.fromTo('#{i}-in',{{x:1130,rotation:5}},{{x:0,rotation:0,duration:0.46,ease:'power4.out'}},{t});tl.to('#{prev}-in',{{x:-620,scale:0.9,duration:0.46,ease:'power3.out'}},{t});"
    return ""


SEAM = {"cloth": "cloth", "print": "print", "hinge": "whoosh", "tray": "swish"}
BG = {None: ("cr", ""), "cr": ("cr", ""), "gr": ("gr", "k-gr"), "bu": ("bu", "k-bu"), "to": ("to", "k-to")}
missing = []
from concurrent.futures import ThreadPoolExecutor   # convert the clips side by side, then lay the scenes out
with ThreadPoolExecutor(4) as ex:
    list(ex.map(lambda q: fit_clip(q[0]["p"]["src"], round(fq((q[1]["st"] + 0.52) if q[1] else q[0]["en"]) - q[0]["st"], 3), q[0]["p"].get("start", 0)), [(s, SC[z + 1] if z + 1 < len(SC) else None) for z, s in enumerate(SC) if s["kind"] != "mg"]))
for z, s in enumerate(SC):
    i, p = s["id"], s["p"]; st = s["st"]; nxt = SC[z + 1] if z + 1 < len(SC) else None
    if nxt: s["en"] = nxt["st"]
    en = s["en"]; hold = fq(en + (0.52 if nxt else 0))
    if s["kind"] != "mg":
        d = round(hold - st, 3); src = fit_clip(p["src"], d, p.get("start", 0), p.get("whole", False))
        if src: media = f'<video class="clip fsv" id="{i}-v" src="broll/{src}.mp4" muted playsinline data-start="{st}" data-duration="{d}" data-track-index="{2 + z % 2}"></video>'
        else: missing.append(p["src"]); media = f'<div class="fsv" id="{i}-v" style="background:#9fb0a8"></div>'
        vw = f'<div class="vw{" flip" if p.get("flip") else ""}" id="{i}-w">{media}</div>'; cloth = '<img class="bg" src="cr.png"/>'
        if s["kind"] == "win": vw = cloth + f'<div class="win{" sm" if p.get("small") else ""}">{vw}</div>'
        if s["kind"] == "plate": vw = '<img class="bg" src="to.png"/>' + f'<div class="plt" id="{i}-p"><div class="hole">{vw}</div></div>'; JS.append(ft(f"#{i}-p", "{scale:0.8,rotation:-8}", "{scale:1,rotation:0,duration:0.7,ease:'back.out(1.4)'}", st + 0.05))
        inner = vw + '<div class="ai-tag">Ilustrasi AI</div>' + s["html"]; cls = "fs-in"
        JS.append(f"tl.fromTo('#{i}-w',{{scale:1.08}},{{scale:1.0,duration:{d},ease:'sine.inOut'}},{st});")
    else:
        b, c = BG[p.get("bg")]; inner = f'<img class="bg" src="{b}.png"/>' + s["html"]; cls = "fs-in " + c
    BODY.append(f'<div class="fs" id="{i}" style="z-index:{10 + z}"><div class="{cls}" id="{i}-in">{inner}</div></div>')
    JS.append(f"tl.set('#{i}',{{opacity:1}},{st});")
    if s["enter"] != "cut":
        JS.append(enter(s["enter"], i, SC[z - 1]["id"], st)); SFX.append((max(0, fq(st - (0.26 if s["enter"] == "cloth" else 0.04))), SEAM[s["enter"]]))
    if nxt: JS.append(f"tl.set('#{i}',{{opacity:0}},{fq(en + 0.02) if nxt['enter'] == 'cloth' else hold});")
    for sel, t, kind in s["anim"]:
        JS.extend(anim(sel, t if kind.split(":")[0] in ("draw", "shake", "beat", "vanish") else max(t, st + (0.12 if z else 0)), kind))

# ---------------------------------------------------------------- captions: outlined words, the spoken one turns butter and tips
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
        if n >= len(ph) or max(len(" ".join(w["text"] for w in q)) for q in parts) <= 22: break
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
        JS.append(f"tl.fromTo('#c{gi}_{wi}',{{color:'#FFF6E3',y:0,scale:1,rotation:0}},{{color:'#FFC933',y:-6,scale:1.1,rotation:-2,duration:0.09,ease:'power2.out'}},{a});tl.to('#c{gi}_{wi}',{{color:'#FFF6E3',y:0,scale:1,rotation:0,duration:0.12}},{b});")
    CAP.append(f'<div class="cap" id="g{gi}"><div class="cbx" id="b{gi}">{"".join(sp)}</div></div>')
    JS.append(f"tl.set('#g{gi}',{{opacity:1}},{gs});tl.fromTo('#b{gi}',{{scale:0.88,y:14}},{{scale:1,y:0,duration:0.16,ease:'back.out(2)'}},{gs});tl.set('#g{gi}',{{opacity:0}},{ge});")

NL = "\n"
TILES = "".join(f'<i style="left:{c * 180}px;top:{r * 192}px;background:{(TO, CR)[(r + c) % 2]}"></i>' for r in range(ROW) for c in range(COL))
page = f"""<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Ubat Psikiatri #6 — Lurasidone</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{(HERE / "style.css").read_text()}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{DUR}">
<div class="ground"></div>
{NL.join(BODY)}
<div class="cloth">{TILES}</div>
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
