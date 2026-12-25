"""ASTROAWANI_SHORT_06 — "Apakah faktor perubahan drastik secara mengejut itu?" (AWANI Pagi, source 15:20-17:51).

Answer: penyakit mental bukan satu faktor je, hasil gabungan beberapa faktor yang berinteraksi -> tiga kumpulan:
01 biologikal (genetik / pengambilan bahan terlarang / masalah kesihatan) -> 02 psikologikal (personaliti, daya
tahan diri, cara mengendalikan emosi dan masalah, cara dibesarkan) -> 03 sosial, faktor luaran (konflik rumah
tangga, penderaan, masalah kewangan, persekitaran toksik, tak ada support system) -> digabungkan, risiko lagi
meningkat -> perumpamaan unggun api: genetik + kimia otak = unggun api, masalah kewangan / trauma = pencetus.

The cut is written into the transcript itself: words inside [ ] are spoken but dropped, everything else is kept.
`shown|spoken` gives the caption spelling and what the aligner should listen for; `*` is an unknown sound.
`word{<t}` / `word{>t}` pins the cut-in before / the cut-out after that word to source time t (read off the level
envelope where the aligned edge and the audible edge differ; each was checked with pipeline/hear_cut.py).
`/` splits a run without dropping a word, so the pause there can be pinned.
"""
import re

# ---- island: (source start, source end, marked-up text) -------------------------------------------------
_TEXT = {
    # host (Ikhwan Zafran), on the wide two-shot (902.40-933.56): only the core of his question is kept
    "H1": (918.35, 925.15,
           "[jadi kita juga nak mengetahui sebenarnya] apakah|pekah{<920.44} faktor perubahan drastik secara mengejut itu"),
    # the answer starts on the wide two-shot; Dr Azren's single comes in at 933.56 s
    "D0": (930.65, 934.45,
           "[oke sebenarnya] faktor terjadinya sesuatu penyakit mental ni|ni"),
    "D1": (934.4, 938.0,
           "dia bukanlah [kita kata] satu faktor je yang menyebabkan penyakit mental tu"),
    "D2": (937.9, 942.9,
           "dia{>938.26} [sebenarnya] adalah{<938.62} hasil gabungan beberapa faktor yang berinteraksi [*]"),
    "D3": (942.8, 947.7,
           "antara faktor-faktor dia{>943.87} [selalu] saya akan bahagikan kepada tiga kumpulan [lah] iaitu yang pertama adalah"),
    "D4": (947.6, 951.4,
           "dari segi biologikal.|baiolojikal Biologikal|baiolojikal tu benda yang dalaman kita,"),
    "D5": (951.3, 955.0,
           "contohnya [macam] genetik.|janetik Genetik|janetik ni keturunan. [lah]"),
    "D6": (954.9, 961.3,
           "[* macam] contohnya kalau kedua ibu bapa kita mengalami skizofrenia|skizofrinia [yang saya katakan tadi tu]"),
    "D7": (961.2, 968.0,
           "anak-anak pun ada [beberapa persen|pesen] beberapa peratus [kita kata] faktor risiko juga untuk dapat skizofrenia.|skizofrinia"),
    "D8": (967.9, 972.75,
           "Dan setiap penyakit mental dia ada peratusan-peratusan dia, genetik|janetik dia."),
    "D9": (972.7, 981.05,
           "[And|en then|den] yang kedua adalah [of|of course|kos] pengambilan bahan terlarang [lah apa pengambilan bahan terlarang] pun memang "
           "boleh dikaitkan dengan pembentukan sesuatu penyakit mental tertentu. [lah]"),
    "D10": (981.0, 987.9,
            "[*] yang ketiga adalah masalah kesihatan, ni dalam biologikal|baiolojikal lagi, [*] masalah kesihatan yang tertentu seperti masalah "
            "thyroid|tairod ke,"),
    "D11": (987.8, 992.95,
            "[*] kanser|kense ke [dan lain-lain lagi lah] yang boleh menyebabkan penyakit mental tertentu."),
    "D12": (992.8, 996.95,
            "Yang ni biologikal.|baiolojikal [*] Yang kedua adalah psikologikal.|saikolojikal Psikologikal|saikolojikal tu adalah"),
    "D13": (996.9, 1003.3,
            "dalaman kita juga, psikologi|saikoloji diri kita, iaitu macam mana kita punya personaliti kita,"),
    "D14": (1003.2, 1007.95,
            "daya tahan diri kita, sebab|bab daya tahan diri kita berbeza dengan individu [*] lain."),
    "D15": (1007.6, 1009.97,
            "Setiap orang berbeza."),
    "D16": (1009.9, 1014.1,
            "[*] macam mana kita mengendalikan emosi, macam mana kita mengendali masalah"),
    "D17": (1014.0, 1018.7,
            "dalam kehidupan kita, macam mana cara kita dibesarkan oleh kedua ibu bapa kita. Ini adalah"),
    "D18": (1018.6, 1022.8,
            "faktor psikologikal.|saikolojikal Dan yang ketiga adalah faktor sosial, faktor luaran."),
    "D19": (1022.7, 1025.3,
            "Luaran ni kita tengok contohnya dari segi"),
    "D20": (1025.2, 1029.85,
            "[of|of course|kos] kalau seorang itu mengalami konflik rumah tangga yang berpanjangan,"),
    # the station's wipe (1033.52-1034.40) falls on "masalah kewangan yang sangat teruk"
    "D21": (1029.8, 1033.6,
            "konflik{<1029.65} keluarga, ataupun penderaan,"),
    "D22": (1033.5, 1036.0,
            "masalah kewangan yang sangat teruk,"),
    # the station's own split screen (Dr Azren in a window on the left) from 1034.44 to the wipe at 1070.08
    "D23": (1035.9, 1041.0,
            "persekitaran toksik di tempat kerja, tak ada support|sapot system|sistem yang cukup di sekeliling kita."),
    "D24": (1040.9, 1043.95,
            "Benda-benda ni semua, digabungkan ketiga-tiga ini,"),
    "D25": (1043.9, 1050.45,
            "[*] seorang itu boleh menyebabkan [*] pembentukan|pebetukan sesuatu penyakit mental tu. [lah *] Risiko dia lagi meningkat. [lah sebenarnya]"),
    "D26": (1050.4, 1055.12,
            "Kita boleh anggapkan [macam] perumpamaan dia seperti unggun api. [lah]"),
    "D27": (1055.1, 1061.6,
            "Di mana kita punya genetik|janetik dan juga kita punya perubahan kimia dekat|dekat otak tu adalah seperti unggun api kita."),
    # the station's wipe back to his single (1070.08-1070.96) falls on "supaya menyala"
    "D28": (1061.5, 1068.3,
            "[*] Tapi datang pula|pulak masalah kewangan, [lah] trauma|troma pada masa lalu. [lah] Benda-benda ni semua dia jadi pencetus kepada"),
    "D29": (1068.2, 1071.5,
            "[* *] bara api tu supaya menyala."),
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
