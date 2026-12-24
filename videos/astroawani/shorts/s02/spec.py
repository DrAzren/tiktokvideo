"""ASTROAWANI_SHORT_02 — "Apakah perbezaan antara pesakit yang benar-benar pulih ...?" (AWANI Pagi, source 3:32-5:26).

Answer: pulih itu subjektif -> tiga istilah: symptom control, remission, recovery.

The cut is written into the transcript itself: words inside [ ] are spoken but dropped, everything else is kept.
`shown|spoken` gives the caption spelling and what the aligner should listen for; `*` is an unknown sound.
`word{<t}` / `word{>t}` pins the cut-in before / the cut-out after that word to source time t (read off the level
envelope where the aligned edge and the audible edge differ; each was checked with pipeline/hear_cut.py).
`/` splits a run without dropping a word, so the pause there can be pinned.
"""
import re

# ---- island: (source start, source end, marked-up text) -------------------------------------------------
_TEXT = {
    # host (Ikhwan Zafran): two-shot until 219.24 s, then his single
    "H1": (212.2, 225.9,
           "[*] apakah{<212.59} sebenarnya perbezaan antara pesakit yang benar-benar pulih, pesakit yang pulih buat sementara dan juga "
           "pesakit yang berjaya{>220.47} / pulih [untuk orang kata] dalam tempoh yang panjang ataupun selamanya?"),
    # the answer starts on the two-shot; Dr Azren's single comes in at 231.60 s
    "D1": (228.6, 233.15,
           "[Okay sebenarnya] Kalau kita tengok, pulih dari penyakit mental ini [sebenarnya] subjektif. [lah]"),
    "D2": (232.9, 246.5,
           "[Sebenarnya] Kalau{>233.89} / saya sebagai doktor psikiatri, saya akan tengok dari segi pelbagai skop. [* yang] Dalam istilah "
           "psikiatri ini, kita ada{>241.28} / istilah yang memberi maksud yang sama, tapi [sebenarnya] ianya berbeza-beza."),
    "D3": (246.0, 269.75,
           "Yang{<246.84} pertama adalah symptom|simtom control.|kontrol Symptom|simtom control|kontrol tu maksudnya kawalan simptom dia, "
           "di mana apabila doktor jumpa dengan pesakit, doktor tengok dia punya gejala tu dah berkurang sikit. Contohnya kalau "
           "sebelum ni dia murung sampai tahap tidur dia terganggu,{>260.94} / selera makan dia terganggu, tapi sekarang dia dah start|stat "
           "boleh tidur, [okey and|en] makan{<265.81} dia pun dah kembali terjaga.{>268.06} [lah * Itu ada symptom|simtom control|kontrol]"),
    "D4": (269.45, 283.2,
           "Yang{<269.59} kedua adalah remission.|remisyen [kita panggil] Remission|remisyen ni adalah bila mana simptom dia dah berkurang "
           "dengan sangat ketara, [sangat ketara] sampai dia punya simptom tu tak lagi memenuhi kriteria of depression,|dipresyen "
           "contoh kalau kemurungan lah."),
    "D5": (282.8, 297.45,
           "Contohnya{>283.89} [macam] dia dah ada minat untuk buat benda-benda yang dia suka,{>287.37} / emosi dia [macam] kalau sedih pun / dua{<290.19} tiga "
           "hari je sedih, lepas tu dah okey balik. [And|en then|den dia punya] Fokus dia dah kembali okey. [* dan lain-lain lagi lah]"),
    "D6": (297.3, 300.6,
           "Dan yang ketiga,{>298.30} [* ketiga ni] paling{<298.82} penting, kita panggil sebagai recovery.|rikaveri"),
    "D7": (300.6, 311.25,
           "Recovery|rikaveri ni bukan setakat simptom dia menurun secara signifikan, tapi dia punya fungsi harian dia. Maksudnya "
           "dari segi fokus dia bekerja dah kembali okey, kembali bagus."),
    "D8": (311.1, 326.7,
           "Hubungan dia dengan orang lain dah kembali jadi better|beter daripada sebelum ni. [Lepas tu] Keupayaan dia untuk "
           "menyelesaikan masalah, motivasi dia untuk pergi kerja tu dah semuanya [dari nya dia] dah kembali asal macam sebelum ni. [*] Itu "
           "dah kita nak capai, [sebenarnya] recovery|rikaveri{<325.71} tu."),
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
NO_SHRINK = {("D3", 56)}     # "kembali | terjaga": an unidentified short burst sits in this pause; keep it whole
TAIL_HOLD = 3.4        # end card lands on a held last frame

DROP = set()
MAX_PAUSE = 0.10       # any gap longer than this is closed up ...
MIN_SAVE = 0.05        # ... if the cut saves at least this
MICRO = 0.22
MAX_SNAP = 0.16        # a word's tail may run this far past its aligned end before the cut
MAX_SNAP_IN = 0.09     # keep at most this much lead-in ("emm" / a loud breath) before a word
SNAP_FALLBACK = (0.16, 0.05)   # voiced gap ("aaa", a drawn vowel): cut on the deepest dip inside these windows
STRICT_EDGES = True
ONSET_GUARD = 0.03     # a range never starts closer than this to its first word: the 30 ms fade-in would eat the consonant
QUIET_DB = -38.5
TAIL_COMMA, TAIL_STOP = 0.02, 0.06
