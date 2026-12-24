"""ASTROAWANI_SHORT_01 — "Apakah yang dimaksudkan dengan penyakit mental?" (AWANI Pagi, source 1:30-3:11).

The cut is written into the transcript itself: words inside [ ] are spoken but dropped, everything else is kept.
`shown|spoken` gives the caption spelling and what the aligner should listen for; `*` is an unknown sound.
`word{<t}` / `word{>t}` pins the cut-in before / the cut-out after that word to source time t (read off the level
envelope where the aligned edge and the audible edge differ; each was checked with pipeline/hear_cut.py).
`/` splits a run without dropping a word, so the pause there can be pinned.
"""
import re

# ---- island: (source start, source end, marked-up text) -------------------------------------------------
_TEXT = {
    # host (Ikhwan Zafran), on the two-shot
    "H1": (89.80, 93.95,
           "Apakah sebenarnya yang mungkin dimaksudkan dengan penyakit mental itu sendiri, doktor?"),
    "D1": (93.80, 99.65,
           "[* Okay sebenarnya bismillahirrahmanirrahim okay sebenarnya] Penyakit{<97.16} mental ni, dia ada banyak jenis.{>99.68}"),
    "D1b": (99.50, 102.25, "[*] Kita{<99.72} tak adalah kata satu penyakit mental tu.{>102.26}"),
    "D2": (102.05, 126.45,
           "[Mungkin] Kalau first|fes time|taim kita dengar perkataan penyakit mental tu, mungkin [dalam] terdetik dalam fikiran "
           "kita mengatakan mereka ini gila lah, ganas lah{>109.72} / ataupun [*] tidak waras lah,{>111.83} [kan] macam-macam persepsi lah yang kita "
           "dapat dengar daripada masyarakat di luar sana. Tapi sebenarnya penyakit mental ni ada banyak dimensi.{>118.62} [* kita kata] "
           "Selalunya dimensi-dimensi dia kita bahagikan dalam bentuk beberapa kelompok{>122.875} [lah] iaitu yang pertama,{>124.05} [*] gangguan / "
           "psikosis.|saikosis{<125.845}"),
    "D4": (126.25, 141.80,
           "Gangguan psikosis|saikosis ni adalah bila mana seseorang itu terputus hubungan dia dengan realiti. Dia tak dapat nak "
           "bezakan apa yang nyata ataupun tidak. [*] Contohnya seseorang itu jadi berhalusinasi, delusi.|dilusi Antara penyakit di "
           "bawah psikosis|saikosis ini adalah skizofrenia. [kalau pernah dengar lah]"),
    "D5": (141.60, 158.80,
           "[And|en then|den yang kedua] Dimensi yang kedua adalah gangguan yang mengganggu mood.|mud [Gangguan mood|mud ini "
           "maksudnya] Contohnya{<148.165} adalah seperti depression,|dipresyen depression|dipresyen ini kemurungan lah.{>151.55} [Apa orang panggil "
           "bipolar|baipolar] Bipolar|baipolar mood|mud disorder,|disode [dia ada] dua jenis{>155.68} [lah] type|taip{<155.80} 1|wan dengan type|taip "
           "2.|tu{>156.88} [dan lain-lain lagi lah] Yang ini yang common.|komen"),
    # he says "anxiety" twice; the first (162.1-162.7) does not decode as clean speech, so the cut runs from "sebagai"
    # straight onto the second one
    "D6a": (158.60, 161.62, "[And|en then|den] Kecelaruan yang ketiga adalah kita panggil sebagai [*]"),
    "D6b": (162.70, 168.55,
            "anxiety|enzaiti ni, [seperti] contoh{<164.49} macam generalized|jeneralais anxiety|enzaiti disorder,|disode panic|penik "
            "disorder,|disode agoraphobia.|agorafobia [dan lain-lain lagi lah]"),
    "D7": (168.35, 182.95,
           "Ada lagi banyak lagi dimensi lain seperti{>170.95} [*] kecelaruan personaliti, kecelaruan identiti, kecelaruan "
           "neurodevelopmental|nurodevelopmental macam autism,|otisem ADHD,|edihesdi kecelaruan pemakanan, kecelaruan "
           "neurodegeneration|nurodijenereisyen macam demensia.{>180.73} [semua itu] Dan banyak lagi sebenarnya.{>182.96}"),
    # 183.1-183.8 is a drawn "oooh" that runs straight into "besar": the cut comes in on the b
    "D8": (183.05, 191.45,
           "[Oh] Besar{<183.77} skop penyakit-penyakit mental ni, dan ada penyakit mental yang memerlukan pemantauan jangka "
           "panjang, ada penyakit mental yang tak perlukan ubat pun sebenarnya.{>191.60}"),
}

def _parse():
    islands, keep = {}, []
    for iid, (a, b, text) in _TEXT.items():
        words, kept, pins, breaks, on = [], [], {}, set(), True
        for tok in text.replace("[", " [ ").replace("]", " ] ").split():
            if tok in "[]":
                on = tok == "]"
                continue
            if tok == "/":
                breaks.add(len(words))
                continue
            m = re.fullmatch(r"(.+?)\{([<>])([\d.]+)\}", tok)
            if m:
                tok = m.group(1)
                pins[len(words)] = ("start" if m.group(2) == "<" else "end", float(m.group(3)))
            kept.append(on)
            words.append(tok)
        islands[iid] = (a, b, [" ".join(words)])
        i = 0
        while i < len(words):
            if kept[i]:
                j = i
                while j + 1 < len(words) and kept[j + 1] and j + 1 not in breaks:
                    j += 1
                assert all(n in (i, j) for n in pins if i <= n <= j), f"{iid}: pin inside the run {words[i:j + 1]}"
                pin = {k: v for n in (i, j) if n in pins for k, v in [pins[n]]
                       if (k == "start" and n == i) or (k == "end" and n == j)}
                keep.append((iid, i, j, pin) if pin else (iid, i, j))
                i = j
            i += 1
    return islands, keep


ISLANDS, KEEP = _parse()
NO_SHRINK = set()
TAIL_HOLD = 3.4        # end card lands on a held last frame

DROP = set()
MAX_PAUSE = 0.16       # any gap longer than this is closed up ...
MIN_SAVE = 0.08        # ... if the cut saves at least this
MICRO = 0.3
MAX_SNAP = 0.16        # a word's tail may run this far past its aligned end before the cut
MAX_SNAP_IN = 0.09     # keep at most this much lead-in ("emm" / a loud breath) before a word
SNAP_FALLBACK = (0.16, 0.05)   # voiced gap ("aaa", a drawn vowel): cut on the deepest dip inside these windows
STRICT_EDGES = True
ONSET_GUARD = 0.03     # a range never starts closer than this to its first word: the 30 ms fade-in would eat the consonant
QUIET_DB = -38.5
TAIL_COMMA, TAIL_STOP = 0.03, 0.10
