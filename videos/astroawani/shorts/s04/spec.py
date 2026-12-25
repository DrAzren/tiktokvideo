"""ASTROAWANI_SHORT_04 — "Sejauh mana peluang pemulihan itu: tempoh rawatan, keperluan ubat, risiko penyakit?" (AWANI Pagi, source 8:09-11:20).

Answer: semua orang yang ada penyakit mental ada illness trajectory dia -> 01 kemurungan (mild / moderate to severe,
antidepressant, 2 hingga 6 minggu) -> 02 anxiety (terapi) -> 03 bipolar (mania / kemurungan, mood stabilizer) ->
04 skizofrenia (antipsikotik, jangka masa sangat panjang; WHO: satu daripada tiga ada peluang pulih sepenuhnya).

The cut is written into the transcript itself: words inside [ ] are spoken but dropped, everything else is kept.
`shown|spoken` gives the caption spelling and what the aligner should listen for; `*` is an unknown sound.
`word{<t}` / `word{>t}` pins the cut-in before / the cut-out after that word to source time t (read off the level
envelope where the aligned edge and the audible edge differ; each was checked with pipeline/hear_cut.py).
`/` splits a run without dropping a word, so the pause there can be pinned.
"""
import re

# ---- island: (source start, source end, marked-up text) -------------------------------------------------
_TEXT = {
    # host (Ikhwan Zafran): his single until 496.40 s, then the wide two-shot; only the core of his question is kept
    "H1": (489.3, 496.55,
           "[Jadi,] kita{<489.86} nak tahu, [mengetahui daripada skop itu] sejauh mana{>491.95} [sebenarnya] peluang pemulihan itu "
           "[sebab tentunya mungkin ada cara yang berbeza-beza.]"),
    "H2": (496.5, 506.25,
           "[Jadi, bagaimana dengan mungkin] daripada segi tempoh rawatan, keperluan ubat dan juga risiko penyakit "
           "[yang perlu dilihat sebenarnya, Doktor?]"),
    # the answer starts on the two-shot; Dr Azren's single comes in at 508.76 s. The station's wipe (518.52-519.36)
    # falls inside the dropped self-correction "ataupun semua penyakit mental".
    "D1": (506.2, 517.95,
           "[Okey, sebenarnya] kalau kita tengok dari penyakit-penyakit tadi tu, [kan] macam kemurungan, anxiety,|enzaiti "
           "bipolar,|baipolar skizofrenia, [sebenarnya] semua orang yang ada penyakit mental ni [ataupun]"),
    # the station's own split screen (Dr Azren in a window on the left) from 519.40 to the wipe at 575.92
    "D1b": (517.95, 523.82,
            "[semua penyakit mental] ada dia punya illness|ilnes trajectory|trejektori dia."),
    "D2": (523.76, 529.3,
           "Maksudnya perjalanan kehidupan mereka berbeza-beza [berbanding pesakit,] berbanding penyakit yang mereka alami."),
    "D3": (529.2, 541.74,
           "Contoh macam kemurungan. / Kemurungan{<531.90} ni selalunya doktor akan|kan [ekses doktor akan|kan] nilai mereka,{>535.40} [sama ada, adakah] "
           "tahap keterukan dia tu, [boleh kata] sama ada dia mild,|maild moderate|moderet ataupun severe.|sevier"),
    "D4": (541.66, 552.3,
           "Kalau mild|maild itu ringan, kemungkinan besar doktor tak bagi ubat pun. Kita hanya ajar pengurusan stres, "
           "pengurusan emosi ataupun buat terapi-terapi yang tertentu. [amalan kendiri ya betul]"),
    "D5": (552.2, 560.85,
           "[And|en then|den] Kalau macam moderate|moderet to|tu severe|sevier tu, mungkin kita memerlukan ubat antidepressant|antidipresen "
           "untuk bantu mereka pulih. [lah] Dan mereka mestilah patuh kepada ubat yang telah diberikan. [lah]"),
    "D6": (560.75, 571.3,
           "Sebab ubat antidepressant|antidipresen ni, efek dia bukanlah kita ambil terus, dia terus okey emosi tu. Tidak. "
           "Sebab dia memerlukan jangka masa panjang sikit, kira-kira 2|dua hingga 6|enam minggu. [sebenarnya]"),
    # station wipe 575.92-576.76 ("lebih lama lah dia punya" is spoken under it), then the wide two-shot until 582.84
    "D7": (571.2, 579.05,
           "Dan kalau macam severe|sevier tu, mungkin lebih lama [lah] dia punya pemulihan tu, [itu ka kal] kalau{<578.50} kemurungan."),
    # Dr Azren's single 582.84-633.88
    "D8": (579.0, 594.7,
           "Kalau anxiety|enzaiti pula, kita akan lebih fokus kepada terapi.{>583.36} / Terapi{<583.64} tu maksudnya [macam] kita ajar mereka pengurusan "
           "stres, macam mana nak mengendalikan anxiety,|enzaiti mengendalikan panik, macam mana nak{>591.19} [nak] bertenang{<591.43} dalam situasi yang "
           "genting. [kan itu anxiety|enzaiti]"),
    # "dan kita akan mempunyai (medium model: membuat) pemantauan yang lebih lanjut" is mumbled across a drawn-out hesitation:
    # the clause is left out and flagged to the user
    "D9": (594.5, 601.4,
           "Dan ada juga patient-patient|pesyenpesyen anxiety|enzaiti yang memerlukan rawatan ubat-ubatan. [lah dan kita akan mempunyai "
           "pemantauan yang lebih lanjut lah]"),
    "D10": (601.3, 611.55,
            "[And|en then|den] Kalau{<602.155} macam bipolar|baipolar ni pula, [* bipolar|baipolar ni] dia berbeza sikit daripada kemurungan, "
            "anxiety,|enzaiti sebab bipolar|baipolar ni seseorang itu dia akan [*] ada [fasa daripada kita kata] fasa{<610.79} mania,|menia"),
    "D11": (611.45, 622.1,
            "[mania|menia] di mana dia gembira yang berlebih-lebihan sampai tahap tidur dia jadi terganggu, tenaga dia jadi "
            "berlebih-lebihan, idea dia datang mencurah-curah, dia rasa macam nak marah."),
    "D12": (622.0, 629.2,
            "Lepas tu bila dah sampai tahap tu, tiba-tiba dalam satu fasa tu kemurungan pula. Dia turun ke bawah, jadi kemurungan "
            "pula.{>628.34} / Itu{<628.38} bipolar.|baipolar"),
    # wide two-shot 633.88-649.92
    "D13": (629.15, 639.35,
            "[bipolar|baipola a dan bipolar|baipolar ni] Kita kena bagi [mood|mud] ubat mood|mud stabilizer|stebilaizer [ubat mood|mud stabilizer|stebilaizer] "
            "untuk menstabilkan dua pola emosi dia tu. [sebenarnya]"),
    "D14": (639.25, 645.1,
            "Dan kemungkinan ubat mood|mud stabilizer|stebilaizer itu diperlukan untuk jangka masa yang lebih panjang [lah] dan "
            "follow|folo up.|ap"),
    # Dr Azren's single from 649.92
    "D15": (645.0, 655.75,
            "Kalau skizofrenia pula, [yang tadi kata skizofrenia tu,] seseorang itu mengalami psikosis, gangguan seperti halusinasi, "
            "delusi|dilusi tu, mereka memerlukan rawatan seperti antipsikotik."),
    "D16": (655.65, 664.8,
            "Antipsikotik untuk kita bantu mereka mengurangkan gejala-gejala itu. Dan kita akan ajar juga kemahiran-kemahiran "
            "tertentu [lah] supaya mereka dapat berfungsi dengan baik dalam kehidupan."),
    "D17": (664.7, 671.1,
            "Dan selalunya [lah] kalau skizofrenia ni perlukan rawatan untuk jangka masa yang sangat panjang.{>670.61} [sebenarnya]"),
    # "WHO dia (menyenaraikan? menyedari?)": the verb cannot be decoded, "dia *" is left out
    "D18": (671.0, 681.3,
            "Tapi kalau kita tengok data dan statistik, orang yang ada skizofrenia ni pun, WHO,|dabelyueco{>675.63} [dia *] 1|satu daripada 3|tiga "
            "orang yang ada skizofrenia ni ada peluang untuk pulih sepenuhnya."),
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
