"""TVALHIJRAH_SHORT_03 — "Apa faktor seseorang mudah cederakan diri?" (source 14:34-16:50)."""

# ---- forced-alignment islands: id -> (source start, source end, [hypotheses]) -------------------
_H1 = ("Tapi mungkin doktor boleh kongsikan juga berkaitan dengan faktor-faktor yang turut menjadi pendorong utama, "
       "seseorang mudah bertindak mencederakan diri.")
_D1 = ("Okey, sebenarnya kalau kita tengok data dan statistik lah, kebanyakan tindakan mencederakan diri ni adalah di kalangan "
       "young adults, remaja dan juga kanak-kanak sebenarnya.")
_D2 = ("Antara faktor-faktor lah yang kita kata boleh mencenderungkan mereka ni melakukan tindakan sedemikian adalah dengan satu, "
       "trauma pada masa lalu lah, di mana of course kalau kita ada like keluarga yang kucar-kacir ke ataupun ibu ayah yang "
       "bercerai-berai kan,")
_D2b = ("ataupun penderaan tertentu, mereka boleh tak tahu siapa tempat nak meluah, tak ada safe space dekat satu kawasan itu, "
        "mereka akan menggunakan cenderung untuk menggunakan tindakan kesakitan fizikal ini. Itu satu. Yang kedua adalah mungkin")
_D3 = ("mereka mengalami masalah kesihatan mental tertentu ataupun seperti depression ataupun anxiety, macam isu neuroperkembangan "
       "yang kita kata macam neurodevelopmental. Contohnya macam ADHD|eidiecdi, mereka mungkin mengalami kesukaran untuk kawal dia punya "
       "emosi, impulsiviti, hiperaktif. Jadi mereka mungkin menggunakan tindakan cederakan diri itu untuk alihkan perhatian mereka.")
_D4 = ("Ataupun autism, autism ni macam contoh sensory overload, tak dapat nak tahan dengan pengalaman sensory yang yang deria yang terlalu kuat, "
       "ataupun tak dapat nak kesukaran untuk berkomunikasi dengan baik dengan orang lain, perubahan rutin.")
_D4b = ("Jadi mereka akan mengalami distress yang sangat kuat. Jadi mereka menggunakan kesakitan fizikal untuk ni. Tapi fungsi "
        "pengalaman untuk orang autism ni dia berbeza sikit lah dengan pengalaman yang kita kata suicidal tadi tu kan.")
_D5 = ("Jadi kita kena tengok dulu mana satu punca dia. Kita tak boleh kata orang yang non-suicidal|nosuicidal self-injury ni hanya buat "
       "untuk trauma semata-mata. Sebab orang yang trauma tak semestinya akan self-injury. Orang yang self-injury pun tak "
       "semestinya disebabkan oleh trauma. Boleh jadi disebabkan oleh masalah neuroperkembangan tadi ataupun masalah kesihatan "
       "mental tertentu, cara nak alihkan perhatian, kesukaran diri dia untuk mengawal emosi.")

ISLANDS = {
    "H1": (873.70, 882.40, [_H1, _H1.replace("pendorong", "penduduk")]),
    "D1": (893.70, 904.12, [_D1, _D1.replace("Okey, sebenarnya", "Okey, * sebenarnya"), _D1.replace("statistik lah,", "statistik,")]),
    "D2": (904.05, 919.12, [_D2.replace("lalu lah, di mana", "lalu lah, * di mana"),
                            _D2.replace("lalu lah, di mana", "lalu lah, * di mana").replace("tindakan sedemikian", "tindakan cederakan diri"),
                            _D2.replace("lalu lah, di mana", "lalu lah, * di mana").replace("tindakan sedemikian", "tindakan sedemikian ni")]),
    "D2b": (919.05, 934.20, [_D2b.replace("boleh tak tahu", "boleh tak * tahu").replace("adalah mungkin", "adalah"),
                             _D2b.replace("boleh tak tahu", "boleh tak * tahu").replace("adalah mungkin", "adalah").replace("Itu satu.", "Itu satulah."),
                             _D2b.replace("boleh tak tahu", "boleh tak * tahu").replace("adalah mungkin", "adalah").replace("Itu satu.", "Itu satulah.")]),
    # "ADHD" is spelled the way it is said (ei-di-eic-di): aligned as letters, its last syllable fell outside the word
    # and into the cut. All hypotheses have the same word count, so the ids below hold whichever wins.
    "D3": (934.45, 958.25, ["mungkin mereka ni " + _D3[len("mereka "):],
                            "mungkin mereka ni " + _D3[len("mereka "):].replace("eidiecdi", "edihesdi"),
                            "mungkin mereka ni " + _D3[len("mereka "):].replace("eidiecdi", "eidieicdi")]),
    # he says "sensory yang, yang ... deria yang terlalu kuat": three "yang"
    "D4": (958.20, 973.50, [_D4]),
    "D4b": (973.10, 984.92, [_D4b, _D4b.replace("kita kata suicidal", "kita kata * suicidal"), _D4b.replace("suicidal", "non-suicidal")]),
    # ends after the last vowel of "emosi" (1010.14); he goes straight on to "Sebab tu ..." at 1010.24
    "D5": (984.75, 1010.16, [_D5, _D5.replace("non-suicidal|nosuicidal", "non-suicidal|nonsuicidal")]),
}

# ---- the cut: word runs that survive (island, first, last[, pinned edges]) -------------------------------
# Edges are pinned where the forced aligner's word end runs early and the automatic snap would cut into the
# word (QC round 1: "ADHD" came out as "ADH", "rutin" as "ruti", "emosi" as "emos"). Each pin was read off the
# level envelope and checked with pipeline/hear_cut.py.
KEEP = [
    ("H1", 2, 8),                        # host: "doktor boleh kongsikan juga berkaitan dengan faktor-faktor"
    ("H1", 14, 18, {"end": 882.39}),     # "seseorang mudah bertindak mencederakan diri."
                                         #   (drops "yang turut menjadi penduduk utama": a slip of the tongue for "pendorong";
                                         #    the source also changes camera inside that gap, so the join is a real cut)
    ("D1", 3, 23),                       # "kalau kita tengok data dan statistik, kebanyakan ... young adults, remaja dan juga kanak-kanak"
    ("D2", 0, 28, {"end": 914.64}),      # (pinned: "ada" is drawn out into "aaa" before the dropped "like")
    ("D2", 30, 38),                      # "Antara faktor-faktor yang boleh mencenderungkan mereka ni ... satu, trauma pada masa lalu, kalau kita
                                         #    ada keluarga yang kucar-kacir ataupun ibu ayah yang bercerai-berai"
    ("D2b", 0, 2, {"end": 921.76}),      # "ataupun penderaan tertentu,"   (pinned: "tertentu" runs into a long "aaa")
    ("D2b", 3, 21, {"start": 922.03, "end": 929.155}),   # " penderaan tertentu, mereka tak tahu siapa tempat nak meluah, tak ada safe space, mereka akan"
                                         #   (the "n" of "akan" runs into the false start "menggunakan")
    ("D2b", 23, 34),                     # "cenderung untuk menggunakan tindakan kesakitan fizikal ini. Itu satulah. Yang kedua adalah"
    ("D3", 0, 21, {"end": 945.535}),     # "mungkin mereka ni mengalami masalah kesihatan mental tertentu seperti depression ataupun anxiety,
                                         #    isu neuroperkembangan, neurodevelopmental. Contohnya"
    ("D3", 23, 23, {"start": 945.715, "end": 946.43}),   # "ADHD," whole, up to the dip before the "aa" that follows   (drops "macam")
    ("D3", 24, 46),                      # "mereka mungkin mengalami kesukaran ... untuk alihkan perhatian mereka."
    ("D4", 0, 1, {"end": 959.79}),       # "Ataupun autism,"       (he repeats "autism ni macam contoh": the first one is the clean one)
    ("D4", 6, 15, {"end": 964.66}),      # "sensory overload, tak dapat nak tahan dengan pengalaman sensory yang"
    ("D4", 19, 34, {"start": 966.595, "end": 973.46}),   # "terlalu kuat, ataupun kesukaran untuk berkomunikasi ... perubahan rutin."
    ("D4b", 0, 14),                      # "Jadi mereka akan mengalami distress yang sangat kuat. Jadi mereka menggunakan kesakitan fizikal untuk ni."
                                         #   (drops "Tapi fungsi pengalaman untuk orang autism ni dia berbeza sikit ... suicidal tadi tu kan":
                                         #    it points back to a part of the interview that is not in this short)
    ("D5", 0, 51),                       # "Jadi kita kena tengok dulu mana satu punca dia. ... masalah kesihatan mental tertentu,"
    ("D5", 52, 61, {"start": 1006.775, "end": 1010.14}),  # "cara nak alihkan perhatian, kesukaran diri dia untuk mengawal emosi."
                                         #   (starts after a short "a"; he goes straight on to the school screening programme: not in this short)
]
NO_SHRINK = set()
TAIL_HOLD = 3.4        # end card lands on a held last frame

# ---- padding words, cut one by one (Short 02 QC round 2; Short 03 QC round 1) ---------------------------
DROP = {
    ("D1", 9),                                   # "lah,"
    ("D2", 2),                                   # "lah"
    ("D2", 4), ("D2", 5),                        # "kita kata" (in "yang kita kata boleh mencenderungkan")
    *[("D2", i) for i in range(20, 26)],         # "lah, (breath) di mana of course"
    ("D2", 29),                                  # "like"
    ("D2", 33),                                  # "ke" (after "kucar-kacir")
    ("D2b", 4),                                  # "boleh" (before "tak tahu")
    *[("D2b", i) for i in range(16, 20)],        # "dekat satu kawasan itu,"
    ("D3", 8),                                   # "ataupun" (before "seperti")
    ("D3", 13),                                  # "macam" (before "isu neuroperkembangan")
    *[("D3", i) for i in range(16, 20)],         # "yang kita kata macam" (before "neurodevelopmental")
    ("D4", 22), ("D4", 23), ("D4", 24),          # "tak dapat nak" (false start before "kesukaran")
}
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
