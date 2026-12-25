"""ASTROAWANI_SHORT_05 — "Apa perubahan awal yang perlu dilihat kepada pesakit ini ... daripada segi perubahan emosi ke?" (AWANI Pagi, source 11:38-14:05).

Answer: diri kita mungkin tak dapat detect, orang lain yang detect dulu -> tiga kumpulan: 01 emosi (perubahan yang
sangat-sangat drastik: sedih berpanjangan / gembira yang berlebih-lebihan / cepat marah) -> 02 pemikiran (berfikiran
negatif, fokus terganggu) -> 03 tingkah laku (perubahan yang ekstrem; skizofrenia, anxiety, kemurungan) ->
cepat-cepat dapatkan bantuan daripada profesional kesihatan mental.

The cut is written into the transcript itself: words inside [ ] are spoken but dropped, everything else is kept.
`shown|spoken` gives the caption spelling and what the aligner should listen for; `*` is an unknown sound.
`word{<t}` / `word{>t}` pins the cut-in before / the cut-out after that word to source time t (read off the level
envelope where the aligned edge and the audible edge differ; each was checked with pipeline/hear_cut.py).
`/` splits a run without dropping a word, so the pause there can be pinned.
"""
import re

# ---- island: (source start, source end, marked-up text) -------------------------------------------------
_TEXT = {
    # host (Ikhwan Zafran): the wide two-shot until 711.28 s, then his single; only the core of his question is kept
    "H1": (698.05, 701.55,
           "apa{>698.615} [mungkin] perubahan{<698.995} awal yang perlu dilihat kepada pesakit ini,"),
    "H2": (715.56, 717.7,
           "daripada{<715.80} segi perubahan emosi ke?"),
    # the answer starts on the wide two-shot (from 718.72 s); Dr Azren's single comes in at 721.72 s
    "D0": (718.73, 722.76,
           "[sebenarnya] kalau{<719.04} kita tengok perubahan yang kita alami, mungkin diri kita"),
    "D1": (723.76, 727.75,
           "tak dapat detect|ditek [lah apa yang perubahan yang dialami,] mungkin{<725.905} orang lain yang detect|ditek dulu.{>727.44} [kan]"),
    # the station's wipe (730.16-731.00) falls on "bahagikan kepada tiga kumpulan"
    "D2": (727.65, 732.3,
           "Mungkin{<727.92} antara perubahan yang kita boleh tengok [adalah,] saya akan bahagikan kepada tiga kumpulan, iaitu"),
    # the station's own split screen (Dr Azren in a window on the left) from 731.04 to the wipe at 801.12
    "D3": (732.28, 737.35,
           "dari segi emosi dia, pemikiran dia dan juga tingkah laku dia."),
    "D4": (737.35, 743.7,
           "Emosi ni mungkin kita boleh nampak dari segi{>739.56} [*] dia mengalami perubahan emosi yang sangat-sangat drastik."),
    "D5": (743.68, 750.25,
           "Contoh, sebelum ni okey je, tak ada masalah, / tiba-tiba{<746.36} dalam 2|dua minggu kebelakangan ni sedih je,"),
    "D6": (750.24, 755.56,
           "[everyday,|evridei] almost|olmos{<751.20} everyday|evridei dia sedih je berpanjangan, sampai tahap dah tak ada minat nak buat "
           "benda-benda yang dia suka,"),
    "D7": (755.54, 762.45,
           "[*] dia{<756.205} rasa diri macam tak ada harapan ataupun pemikiran tentang kematian. Ni adalah perubahan emosi yang "
           "drastik.{>762.165} [lah]"),
    "D8": (762.45, 768.2,
           "Ataupun dia bukan setakat|takat sedih. Mungkin seseorang tu [dia mengalami,] dia jadi happy,|hepi gembira yang "
           "berlebih-lebihan."),
    "D9": (768.2, 771.9,
           "Sampai tahap berbelanja berlebih-lebihan, shopping|syoping spree,|spri"),
    "D10": (771.88, 776.45,
            "memandu|mandu laju. [kan tiba-tiba] Dulu{<773.59} elok je, tak ada apa pun, tiba-tiba jadi cepat marah."),
    "D11": (776.45, 778.35,
            "Itu pun perubahan emosi yang drastik.{>778.16} [lah]"),
    "D12": (778.3, 782.45,
            "[Ini satu kriteria lah yang kita tengok. Yang] Kriteria{<780.04} yang kedua adalah dari segi pemikiran dia, di mana"),
    "D13": (782.4, 785.8,
            "mereka ini selalu{>783.84} [*] berfikiran negatif."),
    "D14": (785.78, 790.1,
            "[*] Fokus mereka terganggu. Concentration|konsentresyen terganggu.{>788.64} [Fokus pun jadi affected.|efekted]"),
    "D15": (790.6, 794.3,
            "[And|en then|den] Yang{<791.095} ketiga adalah tingkah laku. Perubahan tingkah laku yang ekstrem,|ekstrim"),
    "D16": (794.28, 798.75,
            "perubahan tingkah laku yang sangat drastik. Contohnya, sebelum ni elok je, okey je, tapi tiba-tiba"),
    # the station's wipe back to his single (801.12-802.00) falls on "pintu kat rumah"
    "D17": (798.7, 802.96,
            "sejak kebelakangan ni{>799.80} [*] tumbuk pintu kat rumah.{>801.80} [*]"),
    # Dr Azren's single from 802.00
    "D18": (802.96, 805.35,
            "Kalau orang yang ada [apa] skizofrenia pula,"),
    "D19": (805.3, 812.55,
            "[*] curiga dekat|kat orang lain,{>807.20} [kan] dia ada rasa macam diri dia tak selamat, jadi dia pergi serang jiran{>810.68} / sebelah rumah "
            "dia, contoh."),
    "D20": (812.55, 816.3,
            "Ataupun kalau orang yang ada anxiety,|enzaiti{>814.37} [*] tingkah laku dia lebih kepada"),
    "D21": (816.3, 822.65,
            "mengelakkan diri daripada situasi-situasi yang boleh menyebabkan dia jadi{>820.24} [anxiety,|enzaiti] anxious.|engsyes{<820.56} [kan] Ataupun kemurungan,"),
    "D22": (822.65, 827.95,
            "tingkah laku dia lebih kepada,{>824.04} [*] sebelum ni dia boleh keluar jalan-jalan dengan kawan-kawan, sekarang ni dah "
            "mula menyendiri."),
    "D23": (827.9, 830.35,
            "[*] Kita akan|kan nilai perubahan-perubahan tersebut."),
    "D24": (830.35, 835.1,
            "[*] Apabila kita mengalami perubahan-perubahan sebegini, kita kena cepat-cepat"),
    "D25": (835.05, 837.75,
            "dapatkan bantuan daripada profesional kesihatan mental. [lah]"),
    "D26": (837.72, 845.6,
            "[*] Ataupun kita nampak ada kawan-kawan, kenalan yang ada gejala-gejala macam ni, cepat-cepat galakkan mereka untuk "
            "[dapatkan] dapatkan|medapatke{<844.83} rawatan.{>845.56}"),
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
