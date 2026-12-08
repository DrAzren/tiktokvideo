"""TVALHIJRAH_SHORT_03 — "Apa faktor pendorong utama?" (source 14:34-16:50)."""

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
       "yang kita kata macam neurodevelopmental. Contohnya ADHD|eidieicdi, mereka mungkin mengalami kesukaran untuk kawal dia punya "
       "emosi, impulsiviti, hiperaktif. Jadi mereka mungkin menggunakan tindakan cederakan diri itu untuk alihkan perhatian mereka.")
_D4 = ("Ataupun autism, autism ni macam contoh sensory overload, tak dapat nak tahan dengan pengalaman sensory yang terlalu kuat, "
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
                             _D2b.replace("boleh tak tahu", "boleh tak * tahu").replace("adalah mungkin", "adalah").replace("Itu satu.", "Itu satu lah.")]),
    "D3": (934.45, 958.25, ["mungkin " + _D3.replace("ADHD|eidieicdi", "ADHD"), ("mungkin " + _D3.replace("ADHD|eidieicdi", "ADHD")).replace("mungkin mereka mengalami", "mungkin mereka ni mengalami"),
                            ("mungkin " + _D3.replace("ADHD|eidieicdi", "ADHD")).replace("Contohnya ADHD", "Contohnya macam ADHD"),
                            ("mungkin " + _D3.replace("ADHD|eidieicdi", "ADHD")).replace("mungkin mereka mengalami", "mungkin mereka ni mengalami").replace("Contohnya ADHD", "Contohnya macam ADHD")]),
    "D4": (958.20, 973.20, [_D4, _D4.replace("terlalu kuat,", "terlalu * kuat,"), _D4.replace("sensory yang terlalu", "sensory yang deria yang terlalu"), _D4.replace("sensory yang terlalu", "sensory * yang terlalu"),
                           _D4.replace("sensory yang terlalu", "sensory * deria yang terlalu"), _D4.replace("sensory yang terlalu", "sensory * * yang terlalu")]),
    "D4b": (973.10, 984.92, [_D4b, _D4b.replace("kita kata suicidal", "kita kata * suicidal"), _D4b.replace("suicidal", "non-suicidal")]),
    "D5": (984.75, 1009.90, [_D5, _D5.replace("non-suicidal|nosuicidal", "non-suicidal|nonsuicidal"), _D5.replace("mengawal emosi", "mengawalkan emosi")]),
}

# ---- the cut: word runs that survive (island, first, last) ---------------------------------------
KEEP = [
    ("H1", 2, 8),                        # host: "doktor boleh kongsikan juga berkaitan dengan faktor-faktor"
    ("H1", 14, 18, {"end": 882.39}),     # "seseorang mudah bertindak mencederakan diri."
                                         #   (drops "yang turut menjadi penduduk utama": a slip of the tongue for "pendorong";
                                         #    the source also changes camera inside that gap, so the join is a real cut)
    ("D1", 3, 23),                       # "kalau kita tengok data dan statistik, kebanyakan ... young adults, remaja dan juga kanak-kanak"
                                         #   (drops "Okey, sebenarnya" and the trailing "sebenarnya")
    ("D2", 0, 38),                       # "Antara faktor-faktor ... satu, trauma pada masa lalu, kalau kita ada keluarga yang kucar-kacir ke
                                         #    ataupun ibu ayah yang bercerai-berai"
    ("D2b", 0, 34),                      # "ataupun penderaan tertentu, mereka tak tahu siapa tempat nak meluah, tak ada safe space, mereka akan
                                         #    cenderung untuk menggunakan tindakan kesakitan fizikal ini. Itu satu. Yang kedua adalah"
    ("D3", 0, 45),                       # "mungkin mereka mengalami masalah kesihatan mental tertentu seperti depression ataupun anxiety, macam isu
                                         #    neuroperkembangan ... ADHD ... untuk alihkan perhatian mereka."
    ("D4", 0, 33),                       # "Ataupun autism ni, sensory overload ... kesukaran untuk berkomunikasi ... perubahan rutin."
    ("D4b", 0, 14),                      # "Jadi mereka akan mengalami distress yang sangat kuat. Jadi mereka menggunakan kesakitan fizikal untuk ni."
                                         #   (drops "Tapi fungsi pengalaman untuk orang autism ni dia berbeza sikit ... suicidal tadi tu kan":
                                         #    it points back to a part of the interview that is not in this short)
    ("D5", 0, 61, {"end": 1009.86}),     # "Jadi kita kena tengok dulu mana satu punca dia. ... kesukaran diri dia untuk mengawal emosi."
                                         #   (he goes straight on to the school screening programme at 1009.94: not in this short)
]
NO_SHRINK = set()
TAIL_HOLD = 3.4        # end card lands on a held last frame

# ---- padding words, cut one by one (see Short 02 QC round 2) -------------------------------------------
DROP = {
    ("D1", 9),                                   # "lah,"
    ("D2", 2),                                   # "lah"
    *[("D2", i) for i in range(20, 26)],         # "lah, (breath) di mana of course"
    ("D2", 29),                                  # "like"
    ("D2b", 4), ("D2b", 6),                      # "boleh" + the hesitation before "tak tahu"
    *[("D2b", i) for i in range(16, 20)],        # "dekat satu kawasan itu,"
    ("D2b", 22),                                 # "menggunakan" (false start before "cenderung untuk menggunakan")
    ("D3", 8),                                   # "ataupun" (before "seperti")
    ("D3", 19),                                  # "macam" (before "neurodevelopmental")
    ("D4", 1),                                   # "autism," (said twice)
    ("D4", 4), ("D4", 5),                        # "macam contoh"
    ("D4", 16), ("D4", 17),                      # "deria yang" (restart: "sensory yang ... deria yang terlalu kuat")
    ("D4", 21), ("D4", 22), ("D4", 23),          # "tak dapat nak" (false start before "kesukaran")
}
MAX_PAUSE = 0.16       # any gap longer than this is closed up ...
MIN_SAVE = 0.08        # ... if the cut saves at least this
MICRO = 0.3
MAX_SNAP = 0.16        # a word's tail may run this far past its aligned end before the cut
MAX_SNAP_IN = 0.09     # keep at most this much lead-in ("emm" / a loud breath) before a word
SNAP_FALLBACK = (0.16, 0.05)   # voiced gap ("aaa", a drawn vowel): cut on the deepest dip inside these windows
STRICT_EDGES = True
QUIET_DB = -38.5
TAIL_COMMA, TAIL_STOP = 0.03, 0.10
