"""ASTROAWANI_SHORT_08 — "Kenapa perkara sedemikian kembali berulang kepada mereka?"
(AWANI Pagi, source 20:51-23:00).

Answer: gejala berulang ni kita panggil relapse -> simptom yang dah tak ada berlaku balik, kadang-kadang lagi teruk
-> saya akan minta dia datang balik jumpa doktor yang merawat -> faktor dia banyak: tidak patuh kepada rawatan ubat
(rasa dah okey; persepsi negatif: takut bergantung, takut dikata gila) -> support system (tekanan daripada ibu bapa,
suruh stop ubat; bos yang tidak memahami, MC) -> penggunaan bahan terlarang -> faktor-faktor yang saya explore dulu.

The cut is written into the transcript itself: words inside [ ] are spoken but dropped, everything else is kept.
`shown|spoken` gives the caption spelling and what the aligner should listen for; `*` is an unknown sound.
`word{<t}` / `word{>t}` pins the cut-in before / the cut-out after that word to source time t (read off the level
envelope where the aligned edge and the audible edge differ; each was checked with pipeline/hear_cut.py).
`/` splits a run without dropping a word, so the pause there can be pinned.
"""
import re

# ---- island: (source start, source end, marked-up text) -------------------------------------------------
_TEXT = {
    # host (Ikhwan Zafran), on the wide two-shot (1233.76-1268.68): one line of context and the core of his question
    "H1": (1250.9, 1255.7,
           "episod [mungkin] kemurungan dia, keresahan, [dan sebagainya] kembali berulang. [jadi]"),
    "H2": (1262.9, 1266.45,
           "[tetapi|kitapi] kenapa perkara sedemikian kembali berulang kepada mereka"),
    # Dr Azren: the first sentence starts on the two-shot, his single runs 1268.68-1381.60
    "D0": (1266.3, 1269.25,
           "[oke sebenarnya|seminanya] gejala berulang ni kita panggil sebagai relapse.|relaps [lah]"),
    "D1": (1269.1, 1275.54,
           "[*] Relapse|relaps maksudnya gejala, simptom-simptom|simtom-simtom yang mereka pernah alami sebelum ni dah tak ada dah sekarang."),
    "D2": (1275.5, 1278.0,
           "Tapi|tape{<1275.52} at|et a|e certain|seten point|poin of time|taim berlaku|belaku balik."),
    "D3": (1277.9, 1284.5,
           "Bila dia berlaku|belaku balik, kadang-kadang ada kes juga yang saya pernah jumpa, dia berlaku|belaku lagi teruk daripada sebelum ni."),
    "D4": (1284.4, 1287.55,
           "Sampai tahap mungkin dia rasa macam dah tak nak hidup dah."),
    "D5": (1287.4, 1289.8,
           "Rasa macam nak mengakhiri riwayat dia."),
    "D6": (1289.7, 1292.1,
           "Rasa macam nak cederakan orang lain."),
    "D7": (1292.0, 1294.0,
           "Sampai tahap macam tu pun saya pernah jumpa."),
    "D8": (1293.85, 1296.95,
           "Kalau kes macam ni, saya akan|kan minta dia datang balik,"),
    "D9": (1297.2, 1299.3,
           "jumpa dengan doktor|dokte yang merawat,"),
    "D10": (1299.2, 1303.15,
            "jumpa balik dengan profesional kesihatan mental. Kita akan|kan tanya beberapa soalan."),
    "D11": (1303.0, 1306.2,
            "Sebab [antara faktor|faktu dia] faktor|faktu dia banyak tau|to yang menyebabkan relapse|rilaps ni."),
    "D12": (1306.05, 1311.45,
            "Yang pertama, [of course|kos] tidak patuh kepada rawatan ubat, rawatan yang telah diberikan."),
    "D13": (1311.3, 1317.5,
            "[macam tadilah saya|sa kata kalau] Kadang-kadang|kekadang{<1313.26} kita rasa dah okey,|oke dah kembali berfungsi, tak payahlah makan ubat."),
    "D14": (1317.4, 1320.4,
            "Ataupun ada persepsi yang negatif dengan ubat-ubatan."),
    "D15": (1320.3, 1326.2,
            "Contohnya, rasa macam [apa orang|on panggil] takut bergantung|begantong dengan ubat. [lah kan]"),
    "D16": (1326.1, 1329.66,
            "Takut orang|wang kata kalau aku makan ubat psikiatri|seketeri ni, aku ni gila.|gile{>1329.62}"),
    "D17": (1329.6, 1331.75,
            "[lah|laaa] Takut|aku{<1329.92} dengan perspektif macam tu."),
    "D18": (1331.6, 1334.5,
            "[and|ane yang|ha] Seterusnya{<1332.05} adalah support|sapot system.|sistem"),
    "D19": (1334.4, 1337.9,
            "Dia makan ubat, patuh dengan rawatan yang doktor|dokte berikan. [kan]"),
    "D20": (1337.8, 1344.3,
            "[*] Support|sapot system|sistem dia pula,|pulak [yang katakan macam] hari-hari balik rumah tekanan daripada ibu bapa."),
    "D21": (1344.2, 1350.75,
            "[ataupun apa orang|a panggil] Ibu bapa kadang-kadang,|kadang{>1347.96} [certain|seten] especially|espesili remaja, [lah] suruh stop|stok ubat. [lah]"),
    "D22": (1350.55, 1353.95,
            "Kata kau tak gila pun, tak payah makan ubat. Sampai tahap macam tu."),
    "D23": (1353.8, 1357.95,
            "Support|sapot system|sistem dekat|deka tempat kerja, mungkin ada bos yang tidak memahami.{>1357.96}"),
    "D24": (1357.75, 1362.6,
            "Kadang-kadang|kekadang{<1358.05} kalau patient|pesen ni dapat rawatan ataupun tengah relapse,|relaps simptom|simtem mereka mungkin memerlukan MC.|emsi"),
    "D25": (1362.4, 1367.2,
            "Tapi bila bagi MC|emsi dekat|deka bos, alah|allah kau|ko ni mengada-ngada|mengenanga je ni, tak payah MC.|emsi [* tak pa sebenarnya|semnanya]"),
    "D26": (1367.3, 1370.5,
            "Benda|bene tu boleh menyebabkan simptom|simtem relapse|relaps tu berlaku|belaku semula. [lah]"),
    "D27": (1370.3, 1375.6,
            "Kadang-kadang|kekadang ada juga [yang ambil|ambik bahan] penggunaan bahan terlarang pun boleh jadi juga. [sebenarnya|semunanya]"),
    "D28": (1375.6, 1380.0,
            "Yang ni antara faktor-faktor|faktu-faktu{>1377.30} / yang selalunya saya akan|kan explore|eksplo dulu.{>1379.35} [sebenarnya|semena]"),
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
NO_SHRINK = {("D20", 10), ("D2", 0)}   # "balik rumah / tekanan": his own short pause, a cut there leaves a vowel stub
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
