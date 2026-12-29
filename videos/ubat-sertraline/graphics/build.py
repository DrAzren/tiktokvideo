"""Build the Sertraline explainer (series #7) composition (public/index.html) from audio/words.json.

Visual language for this episode: daybreak, because the key message is "give it time". Peach-to-blue dawn skies,
night navy, sun orange, Unbounded + Sora; labels shaped like scored tablets, sun discs, horizon bands, weather
chart, sunrise sentences. Transitions: rising sun, cloud bank, horizon blinds, tablet iris. All clips are MAGI-2
1080p (broll/m1-m14, v2); the dose scale and the week count are drawn here. Every element is anchored
to a spoken word. Writes sfx_cues.json for the audio mix.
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
t_dlm = A("dalam"); t_pada = A("pada"); t_nama = A("Namanya"); t_hai = A("Hai"); t_ser = A("Sertraline", t_hai); t_di = A("Di", t_ser); t_kan = A("Kandungan")
t_ia = A("Ia", t_kan); t_ia2 = A("Ia", t_ia + 1); t_u1 = A("Untuk", A("sosial")); t_u2 = A("Untuk", t_u1 + 1); t_jk = A("Jika"); t_ia3 = A("Ia", t_jk); t_kaj = A("Dalam", t_ia3)
t_mel = A("melibatkan"); t_rasa = A("rasa", t_mel); t_tapi = A("Tapi", t_rasa); t_jadi = A("Jadi"); t_kes = A("Kesan", t_jadi); t_men = A("menggeletar"); t_yang = A("Yang", t_men)
t_mood = A("mood"); t_kel = A("Keluarga"); t_seg = A("segera"); t_ber = A("Beritahu"); t_vid = A("Video"); t_j1 = A("Jika", t_vid); t_jgn = A("Jangan", t_j1); t_j2 = A("Jika", t_jgn)
t_dap = A("dapatkan"); t_bsm = A("bersama", t_dap); t_buk = A("Saya", A("Nilai")); t_kom = A("Kalau", t_buk)


# ---------------------------------------------------------------- helpers
def scene(sid, kind, st, en, enter, html_, anim, **p):
    SC.append(dict(id=sid, kind=kind, st=fq(st), en=fq(en), enter=enter, html=html_, anim=anim, p=p))


def svg(body, cls="", vb="0 0 24 24", extra=""):
    return f'<svg viewBox="{vb}" class="{cls}" {extra}>{body}</svg>'


NV, SU, GO, CR, SK = "#0E2148", "#FF6B1A", "#FFC53D", "#FFF8EE", "#6DB9EE"
PIN = svg('<path d="M12 2a7 7 0 0 0-7 7c0 5.3 7 13 7 13s7-7.7 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z" fill="currentColor"/>')
tb = lambda i, t, c="": f'<div class="tb {c}" id="{i}">{t}</div>'                 # scored-tablet label
big = lambda i, t, c="": f'<div class="big {c}" id="{i}">{t}</div>'
kick = lambda i, t: f'<div class="kick" id="{i}">{t}</div>'
mid = lambda *x: '<div class="mid">' + "".join(x) + "</div>"
top = lambda *x: '<div class="top">' + "".join(x) + "</div>"
low = lambda *x: '<div class="low">' + "".join(x) + "</div>"
sun = lambda i, y, s=760, c="": f'<div class="sun {c}" id="{i}" style="left:{540 - s // 2}px;top:{y}px;width:{s}px;height:{s}px"></div>'
TICK = lambda i: f'<path id="{i}" d="M24 62L52 90L98 34" fill="none" stroke="{CR}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>'

# ---------------------------------------------------------------- scenes
scene("s01", "broll", 0, t_dlm, "cut", top(tb("s01a", "UBAT", "md"), tb("s01b", "KEMURUNGAN", "or")) + low(big("s01c", "TAPI…", "cr")),
      [("#s01a", 0.12, "tab"), ("#s01b", A("kemurungan") - 0.05, "tab"), ("#s01c", A("tapi"), "slam")], src="m1")
RAYS = "".join(f'<path d="M540 560L{540 + 1500 * math.cos(a):.0f} {560 + 1500 * math.sin(a):.0f}L{540 + 1500 * math.cos(a + .13):.0f} {560 + 1500 * math.sin(a + .13):.0f}z" fill="{GO}" opacity=".2"/>' for a in [k * math.pi / 8 for k in range(16)])
scene("s02", "mg", t_dlm, t_pada, "blinds", svg(RAYS, "rays", "0 0 1080 1920", 'id="s02r"') + mid(tb("s02k", "Dalam satu kajian", "sm"), big("s02a", "KESAN AWAL", ""), big("s02b", "PALING JELAS", "or"), big("s02c", "PADA APA?", "")),
      [("#s02r", t_dlm, "turn:50"), ("#s02k", t_dlm + 0.1, "tab"), ("#s02a", A("kesan"), "rise"), ("#s02b", A("paling"), "slam"), ("#s02c", A("jelas"), "pop")], bg="dawn")
scene("s03", "broll", t_pada, t_nama, "sun", top(tb("s03k", "rasa", "sm")) + low(big("s03a", "CEMAS!", "xl go")),
      [("#s03k", A("rasa"), "tab"), ("#s03a", A("CEMAS"), "slam"), ("#s03a", A("CEMAS") + 0.3, "shake")], src="m2")
scene("s04", "broll", t_nama, t_hai, "cloud", top(tb("s04k", "Siri Ubat Psikiatri · #7", "nv sm")) + low(tb("s04a", "SERTRALINE", "or xl")),
      [("#s04k", t_nama + 0.15, "tab"), ("#s04a", A("SERTRALINE"), "tab")], src="m3", start=0.6)
scene("s05", "mg", t_hai, t_ser, "blinds", sun("s05s", 300, 780) + mid(kick("s05k", "Hai, saya"), big("s05n", "Dr Azren", "lg"), tb("s05t", "Doktor Psikiatri", "nv")),
      [("#s05s", t_hai, "sunup"), ("#s05k", t_hai + 0.05, "rise"), ("#s05n", A("Dr", t_hai) - 0.05, "slam"), ("#s05t", A("Azren", t_hai) + 0.15, "tab")], bg="dawn")
row = lambda i, a, b: f'<div class="fr" id="{i}"><em>{a}</em><b>{b}</b></div>'
scene("s06", "mg", t_ser, t_di, "cloud", mid(big("s06h", "SERTRALINE", "md"), '<div class="fc">' + row("s06a", "Kumpulan", "Antidepresan") + row("s06b", "Jenis", "SSRI") + "</div>"),
      [("#s06h", t_ser, "slam"), ("#s06a", A("antidepresan"), "rise"), ("#s06b", A("SSRI"), "rise")], bg="day")
bx = lambda i, n, c: f'<div class="bx {c}" id="{i}"><u></u><small>sertraline</small><b>{n}</b><i></i></div>'
scene("s07", "mg", t_di, t_kan, "blinds", mid(tb("s07k", "Jenama di Malaysia", "or"), bx("s07a", "ZOLOFT", "c1"), bx("s07b", "SERLIFT", "c2"), bx("s07c", "SETROF", "c3"), kick("s07d", "…dan lain-lain")).replace('class="mid"', 'class="mid g26"'),
      [("#s07k", A("Malaysia"), "tab"), ("#s07a", A("Zoloft"), "slideL"), ("#s07b", A("Serlift"), "slideR"), ("#s07c", A("Setrof"), "slideL"), ("#s07d", A("lainlain"), "rise")], bg="night")
TABS = '<rect x="30" y="70" width="640" height="300" rx="150" fill="#fff" stroke="#E6D9C8" stroke-width="8"/><path d="M350 78V362" stroke="#E0D2BF" stroke-width="14"/><path d="M110 170Q140 120 220 116" stroke="#fff" stroke-width="20" stroke-linecap="round" fill="none"/>'
scene("s08", "mg", t_kan, t_ia, "iris", mid('<div class="mini" id="s08m"><span>Zoloft</span><span>Serlift</span><span>Setrof</span></div>', big("s08e", "=", "xl or"), svg(TABS + f'<text x="350" y="242" class="tt" text-anchor="middle">sertraline</text>', "tbl", "0 0 700 440", 'id="s08t"'), big("s08a", "KANDUNGAN", "sm"), big("s08b", "AKTIF SAMA", "or")).replace('class="mid"', 'class="mid g26"'),
      [("#s08m", t_kan, "rise"), ("#s08a", t_kan + 0.1, "rise"), ("#s08b", A("aktifnya"), "slam"), ("#s08e", A("sama"), "pop"), ("#s08t", A("sertraline", t_kan) - 0.1, "drop")], bg="dawn")
scene("s09", "broll", t_ia, t_ia2, "cloud", top(tb("s09k", "Meningkatkan", "sm")) + low(tb("s09a", "SEROTONIN ↑", "or"), tb("s09b", "di dalam otak", "nv sm")),
      [("#s09k", A("meningkatkan"), "tab"), ("#s09a", A("serotonin"), "tab"), ("#s09b", A("dalam", A("serotonin")), "tab")], src="m4", start=1.0)
use = [("Kemurungan", A("kemurungan", t_ia2)), ("OCD", A("OCD")), ("Gangguan panik", A("gangguan")), ("PTSD", A("PTSD")), ("Anxiety sosial", A("anxiety"))]
scene("s10", "mg", t_ia2, t_u1, "blinds", mid(kick("s10k", "Digunakan untuk"), '<div class="hz">' + "".join(f'<div class="hr" id="s10r{k}" style="background:{c}"><i></i>{n}</div>' for k, ((n, _), c) in enumerate(zip(use, ("#FFB37A", "#FF9A55", "#FF7F33", "#F4581A", "#D93F12")))) + "</div>"),
      [("#s10k", A("digunakan"), "rise")] + [(f"#s10r{k}", t, "band") for k, (_, t) in enumerate(use)], bg="day")
HALF = lambda i, half: svg(('<g id="%sg"><path d="M350 70H180a150 150 0 0 0 0 300H350z" fill="#fff" stroke="#E6D9C8" stroke-width="8"/>' % i) + '<path d="M110 170Q140 120 220 116" stroke="#FFF1E0" stroke-width="22" stroke-linecap="round" fill="none"/></g>' +
       (f'<path d="M350 70H520a150 150 0 0 1 0 300H350" fill="none" stroke="{CR}" stroke-width="9" stroke-dasharray="24 20" opacity=".75"/>' if half else '<path d="M350 70H520a150 150 0 0 1 0 300H350z" fill="#fff" stroke="#E6D9C8" stroke-width="8"/><path d="M350 78V362" stroke="#E0D2BF" stroke-width="14"/>'), "tbl", "0 0 700 440", f'id="{i}"')
scene("s11", "mg", t_u1, t_u2, "sun", mid(tb("s11k", "Kemurungan &amp; OCD", "nv"), kick("s11h", "Dos permulaan biasanya"), HALF("s11t", 0), '<div class="ds" id="s11d"><b id="s11n">50</b><i>mg<br/>sehari</i></div>'),
      [("#s11k", A("kemurungan", t_u1), "tab"), ("#s11h", A("dos"), "rise"), ("#s11t", A("permulaan"), "drop"), ("#s11d", A("50") - 0.02, "slam")], bg="dawn")
scene("s12", "mg", t_u2, t_jk, "cloud", mid('<div class="tri">' + tb("s12a", "Panik", "or sm") + tb("s12b", "PTSD", "or sm") + tb("s12c", "Anxiety sosial", "or sm") + "</div>", kick("s12h", "Dos permulaan"), HALF("s12t", 1), '<div class="ds" id="s12d"><b id="s12n">25</b><i>mg<br/>sehari</i></div>'),
      [("#s12a", A("gangguan", t_u2), "tab"), ("#s12b", A("PTSD", t_u2), "tab"), ("#s12c", A("anxiety", t_u2), "tab"), ("#s12h", A("sosial", t_u2) + 0.1, "rise"), ("#s12t", A("sosial", t_u2) + 0.25, "drop"), ("#s12d", A("25") - 0.02, "slam")], bg="night")
DP = lambda v: round((v - 25) / 1.75, 2)
DOSE = ('<div class="dz" id="s13c"><p><b id="s13n">25</b><em>mg<br/>sehari</em></p><div class="tk"><u id="s13f"></u><i id="s13t"></i></div><div class="mk">' + "".join(f'<span style="left:{DP(v)}%">{v}</span>' for v in (25, 50, 100, 200)) + "</div></div>")
scene("s13", "broll", t_jk, t_ia3, "iris", top(tb("s13a", "NAIK PERLAHAN", "or"), DOSE),
      [("#s13c", A("perlu", t_jk), "pop"), ("#s13a", A("naikkan"), "tab"), ("#s13", A("naikkan") + 0.1, f"dose:{A('200') + 0.35 - A('naikkan'):.2f}")], src="m5")
PLATE = '<circle cx="190" cy="190" r="176" fill="#fff"/><circle cx="190" cy="190" r="120" fill="none" stroke="#E6D9C8" stroke-width="10"/>'
RICE = '<path d="M108 214C104 130 150 104 190 104S276 130 272 214C240 240 140 240 108 214z" fill="#FFD79A"/><circle cx="240" cy="232" r="26" fill="#FF6B1A"/><circle cx="146" cy="236" r="20" fill="#4E9A57"/>'
pc = lambda i, inner, t: f'<div class="pcd" id="{i}">{svg(PLATE + inner, "", "0 0 380 380")}<svg class="ok" viewBox="0 0 122 122"><circle cx="61" cy="61" r="58" fill="{SU}"/>{TICK(i + "k")}</svg><p>{t}</p></div>'
scene("s14", "mg", t_ia3, t_kaj, "blinds", mid(big("s14h", "BOLEH AMBIL", "sm"), '<div class="two">' + pc("s14a", RICE, "Dengan<br/>makanan") + pc("s14b", "", "Tanpa<br/>makanan") + "</div>"),
      [("#s14h", A("diambil"), "rise"), ("#s14a", A("dengan", t_ia3), "drop"), ("#s14ak", A("dengan", t_ia3) + 0.3, "draw:0.25"), ("#s14b", A("tanpa", t_ia3), "drop"), ("#s14bk", A("makanan", t_ia3), "draw:0.25")], bg="day")
scene("s15", "broll", t_kaj, t_mel, "sun", top(tb("s15a", "KAJIAN PANDA", "or")) + low(big("s15b", "2019", "lg cr"), tb("s15c", "Lewis dkk., Lancet Psychiatry", "sm")),
      [("#s15a", A("kajian", t_kaj), "tab"), ("#s15b", A("2019"), "slam"), ("#s15c", A("2019") + 0.35, "tab")], src="m6")
DOTS = "".join(f'<i style="background:{(SU, GO, CR)[(c * 7 + r * 3) % 3]}"></i>' for r in range(8) for c in range(20))
scene("s16", "mg", t_mel, t_rasa, "blinds", mid(f'<div class="dots" id="s16g">{DOTS}</div>', big("s16n", "0", "xl go"), big("s16a", "PESAKIT", ""), tb("s16b", "di United Kingdom", "or")),
      [("#s16g", t_mel + 0.05, "dots"), ("#s16n", A("655") - 0.1, "count:655:0.8"), ("#s16a", A("pesakit", t_mel), "slam"), ("#s16b", A("UK"), "tab")], bg="night")
WKS = '<div class="wks"><em id="s17k">Minggu</em>' + "".join(f'<b id="s17w{k}" class="{"on" if k == 6 else ""}">{k}</b>' for k in range(1, 7)) + "</div>"
t_k6 = A("keenam", t_rasa)
scene("s17", "broll", t_rasa, t_tapi, "cloud", top(tb("s17a", "RASA CEMAS ↓", "or")) + WKS + '<div class="under">' + tb("s17b", "lebih berkurang berbanding plasebo", "sm") + "</div>",
      [("#s17k", t_rasa + 0.3, "rise")] + [(f"#s17w{k}", t_rasa + 0.5 + (t_k6 - t_rasa - 0.5) * (k - 1) / 5, "fill") for k in range(1, 7)] + [("#s17a", A("cemas", t_rasa), "tab"), ("#s17b", A("berkurang"), "tab")], src="m7")
CH = (f'<path d="M70 40V560H850" fill="none" stroke="{NV}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>' + "".join(f'<path d="M70 {y}H850" stroke="{NV}" stroke-width="3" opacity=".14"/>' for y in (170, 300, 430))
      + f'<path d="M110 150C300 154 520 170 780 186" fill="none" stroke="#8FA3BF" stroke-width="14" stroke-dasharray="8 26" stroke-linecap="round" id="s18p"/><path id="s18c" d="M110 150C300 150 500 330 780 420" fill="none" stroke="{SU}" stroke-width="22" stroke-linecap="round"/>')
wk = lambda i, n, st, c: f'<div class="wk {c}" id="{i}"><em>{n}</em><b>{st}</b></div>'
UMB = f'<path d="M60 190a130 130 0 0 1 260 0z" fill="{SK}"/><path d="M190 60V40M190 190V300a30 30 0 0 0 60 0" fill="none" stroke="{NV}" stroke-width="16" stroke-linecap="round"/>'
CLD = lambda c: f'<path d="M96 250a66 66 0 0 1 6-132 96 96 0 0 1 184-22 78 78 0 0 1 10 154z" fill="{c}"/>'
SUNI = f'<circle cx="150" cy="150" r="74" fill="{GO}"/>' + "".join(f'<path d="M{150 + 98 * math.cos(q):.0f} {150 + 98 * math.sin(q):.0f}L{150 + 134 * math.cos(q):.0f} {150 + 134 * math.sin(q):.0f}" stroke="{GO}" stroke-width="18" stroke-linecap="round"/>' for q in [k * math.pi / 4 for k in range(8)])
wx = lambda i, ic, n, s, c: f'<div class="wx" id="{i}">{svg(ic, "", "0 0 380 300")}<div><em>{n}</em><b class="{c}">{s}</b></div></div>'
scene("s18", "mg", t_tapi, t_jadi, "blinds", mid(big("s18h", "MINGGU KE-6", "sm"), wx("s18a", f'<g transform="translate(40 0)">{SUNI}</g>', "Rasa cemas", "Berkurang", "o"), wx("s18b", CLD("#A9BBD3"), "Kemurungan", "Belum jelas berubah", ""), '<div class="foot" id="s18f">berbanding plasebo · Lewis dkk. 2019</div>'),
      [("#s18h", t_tapi, "rise"), ("#s18a", t_tapi + 0.12, "slideL"), ("#s18b", A("kemurungan", t_tapi), "slideR"), ("#s18f", A("waktu"), "fade")], bg="day")
scene("s19", "broll", t_jadi, t_kes, "sun", top(tb("s19a", "BERI UBAT INI", "md"), tb("s19b", "MASA", "or xl")) + low(tb("s19c", "Jangan putus asa terlalu awal", "nv sm")),
      [("#s19a", A("beri"), "tab"), ("#s19b", A("masa"), "tab"), ("#s19c", A("Jangan", t_jadi), "tab")], src="m8", whole=True)
se = lambda i, ic, n: f'<div class="se" id="{i}">{svg(ic, "", "0 0 120 120")}<b>{n}</b></div>'
W1 = f'<path d="M14 44q15-22 30 0t30 0 30 0M14 80q15-22 30 0t30 0 30 0" fill="none" stroke="{SU}" stroke-width="13" stroke-linecap="round"/>'
W2 = f'<path d="M60 12C78 40 94 56 94 76a34 34 0 0 1-68 0C26 56 42 40 60 12z" fill="{SK}"/><path d="M60 12C78 40 94 56 94 76" fill="none" stroke="{NV}" stroke-width="0"/>'
W3 = f'<path d="M34 16H86L78 104H42z" fill="none" stroke="{NV}" stroke-width="11" stroke-linejoin="round"/><path d="M44 88H76L74 102H46z" fill="{SK}"/>'
scene("s20", "mg", t_kes, t_men, "cloud", mid(big("s20h", "KESAN SAMPINGAN", "xs"), tb("s20k", "yang biasa", "or sm"), se("s20a", W1, "Loya"), se("s20b", W2, "Cirit-birit"), se("s20c", W3, "Mulut kering")).replace('class="mid"', 'class="mid g30"'),
      [("#s20h", t_kes, "rise"), ("#s20k", A("biasa", t_kes), "tab"), ("#s20a", A("loya"), "slideL"), ("#s20b", A("ciritbirit"), "slideR"), ("#s20c", A("mulut"), "slideL")], bg="dawn")
scene("s21", "broll", t_men, t_yang, "iris", top(tb("s21a", "MENGGELETAR", "or")) + low(tb("s21b", "BERPELUH", "md2"), tb("s21c", "perubahan keinginan intim", "nv sm")),
      [("#s21-w", A("menggeletar") + 0.1, "tremble:1.4"), ("#s21a", t_men, "tab"), ("#s21a", t_men + 0.5, "shake"), ("#s21b", A("berpeluh"), "tab"), ("#s21c", A("perubahan"), "tab")], src="m9")
scene("s22", "mg", t_yang, t_mood, "blinds", sun("s22s", 420, 640, "nt") + mid(tb("s22k", "PALING PENTING", "or"), big("s22a", "Orang muda", "md cr"), big("s22b", "&lt;25", "xxl go"), big("s22c", "TAHUN", "cr")),
      [("#s22k", t_yang + 0.1, "tab"), ("#s22s", A("orang", t_yang), "sunup"), ("#s22a", A("orang", t_yang), "rise"), ("#s22b", A("25", t_yang), "slam"), ("#s22c", A("tahun", t_yang), "slam")], bg="night")
scene("s23", "broll", t_mood, t_kel, "cloud", top(tb("s23k", "minggu-minggu awal", "nv sm")) + low(tb("s23a", "MOOD BOLEH", "md2"), tb("s23b", "LEBIH TERUK", "or")),
      [("#s23a", t_mood, "tab"), ("#s23b", A("lebih", t_mood), "tab"), ("#s23k", A("mingguminggu"), "tab")], src="m10", start=0.6, whole=True)
HOME = f'<path d="M40 250L300 50L560 250" fill="none" stroke="{SU}" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/><path d="M100 236V500H500V236L300 84z" fill="{CR}"/><rect x="236" y="330" width="128" height="170" rx="64" fill="{SU}"/><rect id="s24w" x="150" y="262" width="76" height="76" rx="14" fill="{GO}"/><rect id="s24v" x="374" y="262" width="76" height="76" rx="14" fill="{GO}"/>'
scene("s24", "mg", t_kel, t_seg, "sun", mid(svg(HOME, "home", "0 0 600 520", 'id="s24h"'), big("s24a", "KELUARGA", "cr"), tb("s24b", "perlu pantau", "or")),
      [("#s24h", t_kel, "drop"), ("#s24a", t_kel + 0.05, "slam"), ("#s24b", A("perlu", t_kel), "tab")], bg="night")
scene("s25", "broll", t_seg, t_ber, "blinds", top(tb("s25a", "SEGERA JUMPA DOKTOR", "or md2")) + low(tb("s25k", "jika ada perubahan", "sm"), tb("s25c", "TINGKAH LAKU", "md2")),
      [("#s25a", t_seg, "tab"), ("#s25k", A("jika", t_seg), "tab"), ("#s25c", A("tingkah"), "tab")], src="m11")
DROP = f'<path d="M260 30C340 150 420 230 420 340a160 160 0 0 1-320 0C100 230 180 150 260 30z" fill="{SU}"/><path d="M160 350a100 100 0 0 0 74 96" fill="none" stroke="#fff" stroke-width="24" stroke-linecap="round" opacity=".75"/><g id="s26e"><circle cx="420" cy="420" r="96" fill="{NV}"/><path d="M420 368v62M420 466v2" stroke="{GO}" stroke-width="28" stroke-linecap="round"/></g>'
scene("s26", "mg", t_ber, t_vid, "iris", mid(kick("s26k", "Beritahu doktor jika anda ambil"), svg(DROP, "drp", "0 0 540 530", 'id="s26d"'), big("s26a", "UBAT", "md"), big("s26b", "CAIR DARAH", "or")).replace('class="mid"', 'class="mid g26"'),
      [("#s26k", t_ber + 0.1, "rise"), ("#s26d", A("jika", t_ber), "drop"), ("#s26a", A("ubat", t_ber), "slam"), ("#s26b", A("cair"), "slam"), ("#s26e", A("darah"), "fill")], bg="dawn")
scene("s27", "mg", t_vid, t_j1, "cloud", mid('<div class="nota" id="s27n"><em>PENAFIAN</em><b>Pendidikan<br/>sahaja</b></div>', tb("s27b", "Bukan untuk diagnosis", "or")),
      [("#s27n", t_vid, "drop"), ("#s27b", A("bukan", t_vid), "tab")], bg="day")
DAYS = "".join(f'<div class="dy" id="s28d{k}"><em>{d}</em><svg viewBox="0 0 122 122"><circle cx="61" cy="61" r="58" fill="{SU}"/>{TICK(f"s28k{k}")}</svg></div>' for k, d in enumerate(("Isn", "Sel", "Rab", "Kha", "Jum", "Sab", "Aha")))
scene("s28", "mg", t_j1, t_jgn, "blinds", mid(kick("s28h", "Jika sedang mengambil ubat ini"), f'<div class="dys">{DAYS}</div>', big("s28a", "TERUSKAN", "or"), tb("s28b", "seperti biasa", "nv")),
      [("#s28h", t_j1 + 0.05, "rise")] + [(f"#s28d{k}", t_j1 + 0.3 + k * 0.17, "fill") for k in range(7)] + [(f"#s28k{k}", t_j1 + 0.45 + k * 0.17, "draw:0.15") for k in range(7)] + [("#s28a", A("teruskan"), "slam"), ("#s28b", A("seperti"), "tab")], bg="dawn")
scene("s29", "mg", t_jgn, t_j2, "sun", mid('<div class="stp" id="s29o">JANGAN</div>', big("s29a", "BERHENTI", "cr"), big("s29m", "MENGEJUT", "go"), tb("s29b", "tanpa nasihat doktor", "")),
      [("#s29o", t_jgn, "slam"), ("#s29a", A("berhenti", t_jgn), "slam"), ("#s29m", A("mengejut"), "slam"), ("#s29o", A("mengejut"), "shake"), ("#s29b", A("tanpa", t_jgn), "tab")], bg="night")
sym = [("Kemurungan", A("kemurungan", t_j2)), ("Anxiety", A("anxiety", t_j2)), ("Perubahan tingkah laku", A("perubahan", t_j2)), ("Masalah tidur", A("masalah"))]
scene("s30", "broll", t_j2, t_dap, "cloud", '<div class="syl">' + kick("s30h", "Anda mengalami gejala ini?") + "".join(f'<div class="sy" id="s30p{k}"><i></i>{n}</div>' for k, (n, _) in enumerate(sym)) + "</div>",
      [("#s30h", t_j2 + 0.1, "rise")] + [(f"#s30p{k}", t, "slideL") for k, (_, t) in enumerate(sym)], src="m12")
scene("s31", "broll", t_dap, t_bsm, "blinds", top(tb("s31a", "Konsultasi &amp; saringan", "sm")) + low(tb("s31b", "KESIHATAN", "or"), tb("s31c", "MENTAL", "or")),
      [("#s31a", A("konsultasi"), "tab"), ("#s31b", A("kesihatan", t_dap), "tab"), ("#s31c", A("mental", t_dap), "tab")], src="m13")
scene("s32", "broll", t_bsm, t_buk, "iris", top(tb("s32a", "bersama Dr Azren", "nv md2")) + low(f'<div class="map" id="s32c">{PIN}<div><i>Klinik di</i><b>NILAI</b></div></div>'),
      [("#s32a", A("Azren", t_bsm) - 0.4, "tab"), ("#s32c", A("klinik"), "pop")], src="m14")
scene("s33", "mg", t_buk, t_kom, "sun", sun("s33s", 300, 860) +
      mid(big("s33k", "BUKU SAYA", "md"), '<div class="scene3d"><div class="book" id="s33b"><div class="face front"><img src="books/book1.jpg"/><div class="gloss" id="s33g"></div></div><div class="face back"></div>'
          '<div class="face spine"><span>Dr, Saya Boleh Sembuh Ke?</span></div><div class="face pages"></div><div class="face ptop"></div><div class="face pbot"></div></div></div>',
          tb("s33a", "Bacaan ringan · kisah pesakit", "sm"), tb("s33c", "Dapatkan di LINK BIO", "nv")).replace('class="mid"', 'class="mid g26"'),
      [("#s33s", t_buk, "sunup"), ("#s33k", t_buk + 0.15, "rise"), ("#s33b", t_buk + 0.25, "book"), ("#s33a", A("bacaan"), "tab"), ("#s33c", A("pendidikan", A("bacaan")), "tab")], bg="dawn")
scene("s34", "mg", t_kom, DUR, "cloud",
      mid('<div class="cm" id="s34a"><small>Ruangan komen</small><p id="s34w">Pengalaman saya dengan…</p></div>', tb("s34b", "Kongsi di komen", "nv"), '<div class="flw" id="s34f">+ FOLLOW</div>', kick("s34s", "untuk siri ubat psikiatri seterusnya"), big("s34t", "TAKE CARE!", "or")),
      [("#s34a", t_kom + 0.1, "drop"), ("#s34w", A("pernah", t_kom), "write:0.9"), ("#s34b", A("kongsikan"), "tab"), ("#s34f", A("Follow"), "slam"), ("#s34f", A("Follow") + 0.5, "beat"), ("#s34s", A("siri", t_kom), "rise"), ("#s34t", A("Take"), "slam")], bg="day")


# ---------------------------------------------------------------- animation primitives
def ft(sel, a, b, t):
    return f"tl.fromTo({json.dumps(sel)},{a},{b},{fq(t)});"


def anim(sel, t, kind):
    t = fq(t); k, _, arg = kind.partition(":"); J = json.dumps(sel)
    snd = dict(tab="tap", slam="hit", pop="pop", drop="thud", write="pen", slideL="swish", slideR="swish", fill="pop", book="whoosh", count="rise", band="swish", sunup="shimmer", dots="pop").get(k)
    if snd: SFX.append((t, snd))
    if k == "rise": return [ft(sel, "{opacity:0,y:70,clipPath:'inset(0% -10% 100% -10%)'}", "{opacity:1,y:0,clipPath:'inset(-20% -10% -30% -10%)',duration:0.5,ease:'power3.out'}", t)]
    if k == "fade": return [ft(sel, "{opacity:0}", "{opacity:0.8,duration:0.3,ease:'power2.out'}", t)]
    if k == "tab": return [ft(sel, "{opacity:0}", "{opacity:1,duration:0.08,ease:'power1.out'}", t - 0.06), ft(sel, "{y:150,rotationX:-110,transformPerspective:900}", "{y:0,rotationX:0,transformPerspective:900,duration:0.6,ease:'back.out(1.9)'}", t - 0.06)]
    if k == "slam": return [ft(sel, "{opacity:0,scale:1.8}", "{opacity:1,scale:1,duration:0.26,ease:'power4.in'}", t - 0.12)]
    if k == "pop": return [ft(sel, "{opacity:0,scale:0.5}", "{opacity:1,scale:1,duration:0.42,ease:'back.out(2.2)'}", t)]
    if k == "drop": return [ft(sel, "{opacity:0}", "{opacity:1,duration:0.08,ease:'power1.out'}", t - 0.08), ft(sel, "{y:-560,rotation:-9}", "{y:0,rotation:0,duration:0.62,ease:'back.out(1.15)'}", t - 0.08)]
    if k == "slideL": return [ft(sel, "{opacity:0,x:-1000}", "{opacity:1,x:0,duration:0.5,ease:'back.out(1.1)'}", t - 0.05)]
    if k == "slideR": return [ft(sel, "{opacity:0,x:1000}", "{opacity:1,x:0,duration:0.5,ease:'back.out(1.1)'}", t - 0.05)]
    if k == "band": return [ft(sel, "{opacity:0,scaleX:0.05,transformOrigin:'50% 50%'}", "{opacity:1,scaleX:1,transformOrigin:'50% 50%',duration:0.45,ease:'back.out(1.4)'}", t - 0.05)]
    if k == "sunup": return [ft(sel, "{y:1100,scale:0.8}", "{y:0,scale:1,duration:1.0,ease:'power3.out'}", t)]
    if k == "turn": return [ft(sel, "{rotation:0,transformOrigin:'50% 29.17%'}", f"{{rotation:{arg},transformOrigin:'50% 29.17%',duration:3.9,ease:'sine.inOut'}}", t)]
    if k == "dots": return [ft(sel + " i", "{scale:0}", "{scale:1,duration:0.3,ease:'back.out(2)',stagger:{amount:0.9,grid:[8,20],from:'center'}}", t)]
    if k == "draw":
        return [f"(function(){{const p=document.querySelector({J}),n=p.getTotalLength()+2;tl.set(p,{{strokeDasharray:n,strokeDashoffset:n,opacity:0}},0);tl.set(p,{{opacity:1}},{t});tl.fromTo(p,{{strokeDashoffset:n}},{{strokeDashoffset:0,duration:{arg},ease:'power1.inOut',immediateRender:false}},{t});}})();"]
    if k == "write": return [ft(sel, "{clipPath:'inset(-20% 100% -20% 0%)'}", f"{{clipPath:'inset(-20% -4% -20% 0%)',duration:{arg},ease:'power1.inOut'}}", t)]
    if k == "fill": return [ft(sel, "{opacity:0,scale:0.3,transformOrigin:'50% 50%'}", "{opacity:1,scale:1,transformOrigin:'50% 50%',duration:0.3,ease:'back.out(2)'}", t)]
    if k == "shake": return [f"tl.fromTo({J},{{x:0}},{{x:16,duration:0.05,yoyo:true,repeat:7,ease:'sine.inOut',immediateRender:false}},{t});"]
    if k == "tremble": return [f"tl.fromTo({J},{{x:-5,y:2}},{{x:5,y:-2,duration:0.055,yoyo:true,repeat:{int(float(arg) / .055) // 2 * 2 + 1},ease:'sine.inOut',immediateRender:false}},{t});"]
    if k == "beat": return [f"tl.fromTo({J},{{scale:1}},{{scale:1.07,duration:0.28,yoyo:true,repeat:5,ease:'sine.inOut',immediateRender:false}},{t});"]
    if k == "dose":   # the number climbs while the tablet slides along the scale
        i = sel[1:]; e = f"duration:{arg},ease:'power1.inOut'"; SFX.append((t, "rise")); SFX.append((fq(t + float(arg)), "ding"))
        return [f"(function(){{const o={{v:25}},e=document.getElementById('{i}n');tl.fromTo(o,{{v:25}},{{v:200,{e},onUpdate:()=>{{e.textContent=Math.round(o.v/5)*5;}}}},{t});}})();",
                f"tl.fromTo('#{i}t',{{left:'0%'}},{{left:'100%',{e}}},{t});tl.fromTo('#{i}f',{{scaleX:0.001,transformOrigin:'0% 50%'}},{{scaleX:1,{e}}},{t});"]
    if k == "count":
        v, d = arg.split(":"); SFX.append((fq(t + float(d)), "ding"))
        return [f"(function(){{const o={{v:0}},e=document.querySelector({J});tl.to(o,{{v:{v},duration:{d},ease:'power1.inOut',onUpdate:()=>{{e.textContent=Math.round(o.v);}}}},{t});}})();"]
    if k == "book":
        return [ft(sel, "{rotationX:0,rotationY:-200,y:120,opacity:0,scale:0.6}", "{rotationX:0,rotationY:-24,y:0,opacity:1,scale:1,duration:1.1,ease:'back.out(1.3)'}", t),
                f"tl.to({J},{{rotationY:26,duration:2.6,ease:'sine.inOut'}},{fq(t + 1.3)});", f"tl.to({J},{{rotationY:-22,duration:3.0,ease:'sine.inOut'}},{fq(t + 3.9)});",
                ft("#s33g", "{xPercent:-120}", "{xPercent:120,duration:1.2,ease:'power2.inOut'}", t + 1.6)]
    raise ValueError(kind)


NB = 9


def blinds(q):   # horizon slats: each band opens from its own centre line
    pts = []; h = 100 / NB
    for k in range(NB):
        c = (k + .5) * h; a, b = round(c - h * q / 2 - (.06 if q >= 1 else 0), 3), round(c + h * q / 2 + (.06 if q >= 1 else 0), 3)
        pts += [f"0% {a}%", f"100% {a}%", f"100% {b}%", f"0% {b}%"]
    return "polygon(" + ",".join(pts) + ")"


def enter(kind, i, prev, t):
    if kind == "sun":      # a sun comes up over the old scene, floods the frame, then opens on the new one
        return (f"tl.fromTo('#wsun',{{y:1500,scale:0.35}},{{y:0,scale:1.25,duration:0.34,ease:'power2.in',immediateRender:false}},{fq(t - 0.3)});tl.set('#wsun',{{opacity:1}},{fq(t - 0.3)});"
                f"tl.fromTo('#wsun',{{y:0,opacity:1}},{{y:-2500,opacity:1,duration:0.42,ease:'power2.inOut',immediateRender:false}},{fq(t + 0.06)});tl.set('#wsun',{{opacity:0}},{fq(t + 0.5)});")
    if kind == "cloud":    # a cloud bank rolls through
        return (f"tl.set('#wcl',{{opacity:1}},{fq(t - 0.34)});tl.fromTo('#wcl',{{x:-2500}},{{x:-420,duration:0.36,ease:'power1.in',immediateRender:false}},{fq(t - 0.34)});"
                f"tl.fromTo('#wcl',{{x:-420}},{{x:1300,duration:0.42,ease:'power1.out',immediateRender:false}},{fq(t + 0.03)});tl.set('#wcl',{{opacity:0}},{fq(t + 0.47)});")
    if kind == "blinds":
        return f"tl.fromTo('#{i}-in',{{clipPath:'{blinds(0)}'}},{{clipPath:'{blinds(1)}',duration:0.42,ease:'power2.inOut'}},{t});tl.to('#{prev}-in',{{scale:1.06,duration:0.42,ease:'power2.in'}},{t});"
    if kind == "iris":     # opens through a tablet outline
        return f"tl.fromTo('#{i}-in',{{clipPath:'inset(47% 44% 47% 44% round 120px)'}},{{clipPath:'inset(-1% -1% -1% -1% round 0px)',duration:0.46,ease:'power3.inOut'}},{t});tl.fromTo('#{i}-in',{{opacity:0}},{{opacity:1,duration:0.05,ease:'power1.out'}},{t});tl.to('#{prev}-in',{{filter:'brightness(0.6)',duration:0.4,ease:'power2.out'}},{t});"
    return ""


SEAM = {"sun": "bloom", "cloud": "wind", "blinds": "slats", "iris": "whoosh"}
KB = {"night": "k-nt"}
missing = []
from concurrent.futures import ThreadPoolExecutor   # convert the clips side by side, then lay the scenes out
with ThreadPoolExecutor(4) as ex:
    list(ex.map(lambda q: fit_clip(q[0]["p"]["src"], round(fq((q[1]["st"] + 0.52) if q[1] else q[0]["en"]) - q[0]["st"], 3), q[0]["p"].get("start", 0), q[0]["p"].get("whole", False)), [(s, SC[z + 1] if z + 1 < len(SC) else None) for z, s in enumerate(SC) if s["kind"] != "mg"]))
for z, s in enumerate(SC):
    i, p = s["id"], s["p"]; st = s["st"]; nxt = SC[z + 1] if z + 1 < len(SC) else None
    if nxt: s["en"] = nxt["st"]
    en = s["en"]; hold = fq(en + (0.52 if nxt else 0))
    if s["kind"] != "mg":
        d = round(hold - st, 3); src = fit_clip(p["src"], d, p.get("start", 0), p.get("whole", False))
        if src: media = f'<video class="clip fsv" id="{i}-v" src="broll/{src}.mp4" muted playsinline data-start="{st}" data-duration="{d}" data-track-index="{2 + z % 2}"></video>'
        else: missing.append(p["src"]); media = f'<div class="fsv" id="{i}-v" style="background:#9fb0c8"></div>'
        inner = f'<div class="vw" id="{i}-w">{media}</div>' + ('<div class="shade"></div>' if p.get("shade") else "") + '<div class="ai-tag">Ilustrasi AI</div>' + s["html"]; cls = "fs-in"
        JS.append(f"tl.fromTo('#{i}-w',{{scale:1.0}},{{scale:1.07,duration:{d},ease:'sine.inOut'}},{st});")
    else:
        inner = f'<img class="bg" src="{p["bg"]}.png"/>' + s["html"]; cls = "fs-in " + KB.get(p["bg"], "")
    BODY.append(f'<div class="fs" id="{i}" style="z-index:{10 + z}"><div class="{cls}" id="{i}-in">{inner}</div></div>')
    JS.append(f"tl.set('#{i}',{{opacity:1}},{st});")
    if s["enter"] != "cut":
        JS.append(enter(s["enter"], i, SC[z - 1]["id"], st)); SFX.append((max(0, fq(st - (0.28 if s["enter"] in ("sun", "cloud") else 0.04))), SEAM[s["enter"]]))
    if nxt: JS.append(f"tl.set('#{i}',{{opacity:0}},{fq(en + 0.02) if nxt['enter'] in ('sun', 'cloud') else hold});")
    for sel, t, kind in s["anim"]:
        JS.extend(anim(sel, t if kind.split(":")[0] in ("draw", "shake", "beat") else max(t, st + (0.12 if z else 0)), kind))

# ---------------------------------------------------------------- captions: outlined words, the spoken one sits on an orange tablet
phr, cur = [], []
for w in W:
    cur.append(w)
    if re.search(r"[,.?!:…]\"?$", w["text"]) and w["text"] not in ("Dr.", "Dr,"):
        phr.append(cur); cur = []
groups = []
for ph in phr + ([cur] if cur else []):   # balanced lines of at most 3 words / 22 characters, no lone leftovers
    n = max(1, math.ceil(len(ph) / 3))
    while True:
        cut = [round(k * len(ph) / n) for k in range(n + 1)]; parts = [ph[x:y] for x, y in zip(cut, cut[1:]) if y > x]
        if n >= len(ph) or max(len(" ".join(w["text"] for w in q)) for q in parts) <= 21: break
        n += 1
    groups += parts
CAP = []
for gi, g in enumerate(groups):
    gs = max(0, fq(g[0]["start"] - 0.05)); ge = fq(groups[gi + 1][0]["start"] - 0.05) if gi + 1 < len(groups) else DUR
    ge = min(ge, fq(g[-1]["end"] + 0.7)); sp = []
    for wi, w in enumerate(g):
        t = re.sub(r"[,.:…]+(\"?)$", r"\1", w["text"]) if w["text"] != "Dr." else "Dr."
        sp.append(f'<span class="w"><i id="p{gi}_{wi}"></i><b id="c{gi}_{wi}">{E(t)}</b></span>')
        a, b = fq(w["start"]), fq(max(w["end"], w["start"] + 0.14))
        JS.append(f"tl.fromTo('#p{gi}_{wi}',{{opacity:0,scaleX:0.55}},{{opacity:1,scaleX:1,duration:0.1,ease:'power2.out'}},{a});tl.to('#p{gi}_{wi}',{{opacity:0,duration:0.1,ease:'power1.out'}},{b});")
    CAP.append(f'<div class="cap" id="g{gi}"><div class="cbx" id="b{gi}">{"".join(sp)}</div></div>')
    JS.append(f"tl.set('#g{gi}',{{opacity:1}},{gs});tl.fromTo('#b{gi}',{{scale:0.9,y:26}},{{scale:1,y:0,duration:0.18,ease:'back.out(2)'}},{gs});tl.set('#g{gi}',{{opacity:0}},{ge});")

NL = "\n"
page = f"""<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>Ubat Psikiatri #7 — Sertraline</title>
<script src="gsap.min.js"></script>
<style>{(HERE / "style.css").read_text()}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{DUR}">
<div class="ground"></div>
{NL.join(BODY)}
<div id="wsun"></div><img id="wcl" src="cloud.png"/>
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
for s in SC: print(f"  {s['id']} {s['kind']:5} {s['st']:6.2f}-{s['en']:6.2f} ({s['en'] - s['st']:.2f}s) {s['enter']:6} {s['p'].get('src', '')}")
