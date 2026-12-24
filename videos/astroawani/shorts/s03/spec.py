"""ASTROAWANI_SHORT_03 — "Apakah faktor yang menyebabkan semangatnya naik, boleh kembali bekerja?" (AWANI Pagi, source 5:34-7:51).

Answer: faktor-faktor yang mempengaruhi pemulihan -> kepatuhan ubat -> keluarga / support system -> stressor di luar
-> gaya hidup (tidur).

The cut is written into the transcript itself: words inside [ ] are spoken but dropped, everything else is kept.
`shown|spoken` gives the caption spelling and what the aligner should listen for; `*` is an unknown sound.
`word{<t}` / `word{>t}` pins the cut-in before / the cut-out after that word to source time t (read off the level
envelope where the aligned edge and the audible edge differ; each was checked with pipeline/hear_cut.py).
`/` splits a run without dropping a word, so the pause there can be pinned.
"""
import re

# ---- island: (source start, source end, marked-up text) -------------------------------------------------
_TEXT = {
    # host (Ikhwan Zafran), wide two-shot throughout; only the core of his question is kept
    "H1": (334.3, 340.1,
           "apakah faktor yang menyebabkan, [macam Doktor kata, bahawa] semangatnya telah pun naik, boleh kembali bekerja dan sebagainya?{>340.07}"),
    # the answer starts on the two-shot; Dr Azren's single comes in at 349.96 s
    "D1": (346.0, 355.0,
           "[Okay sebenarnya] Kalau{<347.09} kita tengok dari segi pemulihan ni, [kan] faktor-faktor yang mempengaruhi pemulihan seseorang "
           "adalah [of|of course|kos lah] kepatuhan seseorang dengan ubat."),
    "D2": (355.1, 366.95,
           "Contoh [lah] apabila seseorang itu telah didiagnose|didaiagnos dengan penyakit-penyakit mental yang tertentu seperti "
           "bipolar,|baipolar skizofrenia, kemurungan ataupun anxiety,|enzaiti doktor akan menilai sama ada seseorang pesakit itu "
           "memerlukan ubat ataupun tidak."),
    "D3": (366.7, 379.6,
           "Kadang-kadang{<367.10} ada je pesakit yang dah ambil ubat sikit, lepas tu dia dah tak ada simptom, dia kata, takpelah, aku dah "
           "okey ni, dah sihat ni, aku off|of lah ubat. / Tapi{<376.43} seminggu dua minggu lepas tu, simptom dia berlaku semula."),
    "D4": (379.3, 394.1,
           "[Sebenarnya sebenarnya simptom apa orang panggil] Ubat ni kita tak boleh stop macam tu je. Dia ada cara. [sebenarnya] "
           "Kalau cara nak stop tu, dia tak boleh [kata macam] dah okey terus stop, sebab kadang-kadang ubat ni dia melindungi "
           "kita daripada gejala tu berlaku semula pada masa akan datang."),
    "D5": (393.9, 402.3,
           "Ni salah satu faktor. [lah] Yang kedua,{>395.94} [of|of course|kos] kita tengok juga [apa orang panggil] dia punya keluarga, "
           "[keluarga] ataupun support|sapot system|sistem dia."),
    # station wipe 407.88-408.84, then its own split screen (Dr Azren in a window on the left) until 472.48
    "D6": (402.1, 418.3,
           "[Of|of course|kos] Dia makan ubat, dia tahu cara menguruskan emosi dengan baik, tapi pada masa yang sama, kalau dia "
           "balik rumah dalam keadaan family|femili dia keep|kip on marah-marah dia, [kan] cakap, [eh] kau ni tak ada apa-apa, [ni] "
           "tak payahlah makan ubat. [kan tak jadi macam tu kan]"),
    "D7": (418.2, 432.6,
           "[Memang] Memang pemulihan tu dia akan sangkut sikit, terjejas sikit kat situ. Ataupun kita tengok dari segi [apa orang "
           "panggil] stressor|stresor dia dekat luar, [apa orang panggil] dia punya benda-benda yang menyebabkan dia stress|stres tu "
           "masih berlaku lagi tak, adakah berpanjangan berbanding biasa."),
    "D8": (432.3, 444.6,
           "Contoh{<432.65} kalau dia ada masalah kewangan, [kan kalau dia masalah kewangan] kalau masalah kewangan tu berpanjangan dan "
           "berlarutan, sedikit sebanyak boleh menjejaskan dia punya fungsi, [apa orang panggil] menjejaskan tahap pemulihan dia "
           "juga. [sebenarnya]"),
    "D9": (444.3, 457.2,
           "[Of|of course|kos] Yang terakhir adalah gaya hidup. [lah gaya hidup kita tengok kalau dari segi] Contoh macam "
           "bipolar,|baipolar{>450.35} [kan] bipolar|baipolar{<450.52} kita tahu seseorang itu boleh mengalami fasa mania dan juga depression.|dipresyen "
           "Antara aspek yang perlu dijaga adalah tidur.{>456.99} [lah]"),
    "D10": (457.15, 471.7,
            "Kadang-kadang{<457.25} bila rasa [apa orang panggil] dah pulih, kita pun start|stat tak jaga tidur balik, start|stat tidur lewat, "
            "[start|stat apa orang panggil] tak jaga tidur pada waktu malam, tidur waktu siang lama.{>468.60} [kan] Ini{<469.04} pun boleh menjejaskan "
            "pemulihan seseorang juga. [sebenarnya]"),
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
