"""ASTROAWANI_SHORT_07 — "Adakah ketiadaan simptom sudah mencukupi untuk menganggap seseorang itu pulih?"
(AWANI Pagi, source 18:03-20:30).

Answer: banyak elemen yang doktor tengok -> sit down satu hingga dua jam, tanya everything (masalah personal,
bahan terlarang, waktu kecil) -> kaitkan dengan simptom -> mental status examination, by observation (nangis-nangis:
kemurungan; pandang sekeliling, curiga: psikosis) -> ubat yang sewajarnya, appointment seterusnya -> penilaian:
simptom yang sebelum ni (masih berlaku? berkurang?) -> keupayaan tidur -> fokus dan motivation -> fungsi harian
(tekanan di tempat kerja, rutin di rumah) -> hubungan dengan orang lain.

The cut is written into the transcript itself: words inside [ ] are spoken but dropped, everything else is kept.
`shown|spoken` gives the caption spelling and what the aligner should listen for; `*` is an unknown sound.
`word{<t}` / `word{>t}` pins the cut-in before / the cut-out after that word to source time t (read off the level
envelope where the aligned edge and the audible edge differ; each was checked with pipeline/hear_cut.py).
`/` splits a run without dropping a word, so the pause there can be pinned.
"""
import re

# ---- island: (source start, source end, marked-up text) -------------------------------------------------
_TEXT = {
    # host (Ikhwan Zafran), on his single (1082.68-1101.32): only the core of his question is kept
    "H1": (1083.3, 1093.0,
           "[jadi] adakah [kita nak mengetahui *] ketiadaan simptom|simtem [terhadap mungkin perubahan seseorang|sesorang itu] sudah{<1088.96} "
           "mencukupi untuk menganggap seseorang|sesorang itu pulih [ataupun doktor|dokte menilai]"),
    # the answer starts on the wide two-shot (1101.32-1106.00); Dr Azren's single runs from 1106.00 to the wipe at 1232.84
    "D0": (1100.9, 1109.2,
           "[oke sebenarnya] banyak elemen [lah] yang doktor|dokte tengok apabila|pebila doktor|dokte jumpa dengan patient|pesen "
           "[* pesakit ni * suatu pesakit ni]"),
    "D1": (1109.15, 1113.35,
           "doktor|dokte akan sit|sik down|daun dengan dia, duduk kira-kira dalam satu hingga dua jam."),
    "D2": (1113.3, 1118.25,
           "[ya] doktor|dokte{<1113.44} akan tanya everything|evriting [dari] daripada masalah personal|pesenal dia,"),
    "D3": (1118.2, 1122.9,
           "[*] sejarah pengambilan bahan terlarang ke, sejarah dia waktu kecil dulu macam mana."),
    "D4": (1122.8, 1125.45,
           "[*] everything|evriting kita akan|kan tengok. [*]"),
    "D5": (1125.38, 1133.2,
           "kita cuba kaitkan sama ada, adakah perubahan-perubahan benda-benda|bene-bena yang dia alami dalam kehidupan dia ni "
           "menyebabkan sesuatu simptom|simtem tersebut berlaku.|belaku"),
    "D6": (1133.15, 1137.1,
           "Dan kalau kita dah dapat dia punya linkage|lingkij tu,{>1135.41} [history|histeri dia] sejarah dia,"),
    "D7": (1137.05, 1139.68,
           "kita akan|kan buat penilaian seperti mental|mentel status|stetus examination.|ezaminesyen"),
    "D8": (1139.64, 1143.25,
           "Maksudnya|maksanya doktor|dote akan [*] tengok pesakit|saket tu depan-depan.|depadepan"),
    "D9": (1143.2, 1146.3,
           "Kita tengok, buat penilaian [sama ada apa yang]"),
    "D10": (1146.2, 1152.0,
            "perubahan bentuk|betuk badan dia by|bai observation.|obzervesyen [lah] Kalau|lalu dia nampak macam nangis-nangis{>1149.56} [apa semua tu] "
            "mungkin bagi petanda dekat|deka saya bahawa dia"),
    "D11": (1151.95, 1153.75,
            "sedang|seda mengalami kemurungan. [kan]"),
    "D12": (1153.65, 1158.85,
            "Ada pesakit yang pandang sekeliling, rasa curiga dengan keadaan semasa.{>1158.30}"),
    "D13": (1158.8, 1164.85,
            "Itu mungkin [boleh bagi petanda dekat|ka saya] bagi petanda dekat|deka doktor|dota bahawa seorang tu mengalami "
            "psikosis.|sikosis [dan lain-lain lagi lah]"),
    "D14": (1164.8, 1167.7,
            "[*] doktor|dota akan bagi ubat yang sewajarnya. [lah]"),
    "D15": (1167.65, 1171.3,
            "Bila kita bagi ubat, selalunya kita akan bagi appointment|epoimen yang seterusnya,"),
    "D16": (1171.25, 1174.05,
            "[kita bagi temu janji seterusnya] patient|pesen akan datang."),
    "D17": (1174.0, 1177.56,
            "Selepas dia makan ubat, kita akan buat penilaian dari segi dia punya"),
    "D18": (1177.45, 1181.3,
            "simptom|simtom yang sebelum ni. [* simptom|skim yang sebelum ni] Contohlah,"),
    "D19": (1181.25, 1186.05,
            "bila dia ada kemurungan{>1182.21} [kan] rasa{<1182.41} sedih yang berpanjangan, adakah masih berlaku|belaku lagi dalam dua|do minggu "
            "kebelakangan ni,"),
    "D20": (1186.0, 1189.55,
            "selepas kita berikan ubat, adakah ianya berkurang."),
    "D21": (1189.5, 1192.9,
            "Itu satulah. [and|en] Yang{<1190.20} kedua adalah keupayaan dia untuk tidur.|tido"),
    "D22": (1192.85, 1195.75,
            "Selalu juga|ga kita akan|kan menilai benda|bene ni."),
    "D23": (1195.7, 1198.2,
            "Selalunya bila ada penyakit-penyakit mental tertentu,"),
    "D24": (1198.15, 1202.0,
            "kebanyakan simptom|simtom yang akan|kan affect|efek adalah seperti gangguan tidur,|tido"),
    "D25": (1201.9, 1207.9,
            "[*] di mana mereka kerap terjaga malam, susah nak initiate|inisiet tidur.|tido [*] Kita akan|kan tengok juga "
            "performance|pefomens tidur|tido dia macam mana."),
    "D26": (1207.86, 1212.15,
            "[and|ena] Yang seterusnya adalah [fokus] fokus dan juga motivation|motivesyen dia, [lah]"),
    "D27": (1212.1, 1216.05,
            "[*] sama ada dia dah boleh fokus buat tugas-tugasan harian dia."),
    "D28": (1216.0, 1218.65,
            "[*] Seterusnya{>1216.50} [of|of course|kos] fungsi|funsi harian dia,"),
    "D29": (1218.55, 1224.1,
            "dah mula [*] tahu|tau macam mana nak menguruskan|meguruskan tekanan di tempat kerja,"),
    "D30": (1224.0, 1226.75,
            "boleh menjalankan|mejalanka rutin harian seperti biasa di rumah."),
    "D31": (1226.7, 1230.15,
            "[and|en] Hubungan dia dengan orang lain pun kita akan|kan tengok juga macam mana."),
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
NO_SHRINK = {("D8", 4), ("D8", 6)}   # "tengok / pesakit tu / depan-depan": soft speech, keep his own rhythm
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
