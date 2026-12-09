"""TVALHIJRAH_SHORT_04 — "Sejauh mana rawatan psikiatri membantu?" (source 23:47-26:14)."""

# ---- forced-alignment islands: id -> (source start, source end, [hypotheses]) -------------------
_H1 = ("So * sejauh mana rawatan perubatan * sokongan psikiatri|saikiatri ini bantu membantu mereka untuk memulihkan * mungkin keadaan "
       "emosi mereka doktor")
_D1 = ("Itulah sebab kadang-kadang kalau kita tengok mereka yang mengalami tindakan yang mencederakan tubuh badan mereka ini, "
       "mereka susah nak dapatkan bantuan daripada profesional kesihatan mental sebab macam saya beritahu tadi kebanyakannya "
       "di kalangan kanak-kanak ataupun")
_D2 = ("pelajar sekolah menengah. Jadi mereka mungkin berfikir bahawa mereka kena dapatkan apa panggil persetujuan daripada ibu bapa "
       "dulu untuk pergi kan. Tapi setengah ibu bapa pula mereka memang tak nak, kata * anak aku tak gila, anak aku tak gila, "
       "tak nak rekod semua masuk dekat sekolah, nanti susah nak dapat kerja.")
_D3 = ("Jadi sebenarnya kita kena faham bahawa rawatan dekat psikiatri|saikiatri ni kita tak adalah simpan apa release|rilis rekod-rekod "
       "anak-anak kepada sesiapa tanpa kebenaran waris lah sebenarnya.")
_D4 = ("Dan apa yang doktor akan assess|eses bila doktor tengok seseorang pesakit tu, doktor akan duduk sit down|daun dengan patient|pesen "
       "selama satu hingga dua jam untuk kita tanya, * sebelum dia mengalami * apa tu kesakitan fizikal tu, tanya apa episod yang "
       "berlaku sebelum dia buat benda tu. Ada apa-apa tak yang berlaku, trigger|triger dia kan.")
_D5 = ("Lepas tu kita tanya gejala-gejala anxiety|enzaiti ataupun depression|dipresyen yang menyebabkan jadinya macam tu. Ada tak trauma "
       "pada masa lalu? Ada apa panggil masalah neuroperkembangan ke? Dan lain-lain lagi lah, banyak benda doktor akan tanya "
       "sebenarnya, daripada kecik punya zaman lagi. And|en then|den")
_D6 = ("kita akan provide|provaid like|laik some|sam psikoterapi|saikoterapi, * terapi-terapi tertentu seperti CBT|sibiti. * CBT|sibiti ni "
       "maksudnya Cognitive|kognitif Behavioural|bihavioral Therapy|terapi lah, di mana kita akan ajar patient-patient|pesenpesen bahawa tindakan "
       "tersebut tidak sihat, dan pemikiran mereka tu kita akan cuba")
_D7 = ("* ubah daripada pemikiran negatif kepada alternative|alternatif thoughts|tots yang lebih sihat lah, supaya mereka dapat perbuatan "
       "mereka tu akan menjadi lebih sihat pada masa akan datang. Tapi dia adalah structured|strakcer structured|strakcer yang terbuat. "
       "Itu adalah satulah.")
_D8 = ("And|en then|den of course|kos kita akan melibatkan juga orang sekeliling dia, sebab remaja ni dia tak boleh dia sorang je. Dia bukan "
       "individualis macam dewasa. * Remaja ni mestilah melibatkan keseluruhan struktur dekat dia punya *")
_D9 = ("Contohnya ibu bapa, kawan-kawan dia, organisasi sekolah dan lain-lain lagi lah. Yang tu antara kepentingan lah * kepentingan "
       "rawatan tu sebenarnya. Jadi penting kepada ibu bapa lah untuk aware|ewer bahawa jika gejala-gejala ini tidak dirawat, ia boleh "
       "mendatangkan komplikasi yang lebih berbahaya kepada kanak-kanak dan boleh bawa kepada dewasa nanti sebenarnya.")

ISLANDS = {
    "H1": (1427.00, 1435.80, [_H1, _H1.replace("So * sejauh", "So sejauh"), _H1.replace("bantu membantu", "bantu * membantu")]),
    "D1": (1436.20, 1449.40, [_D1, _D1.replace("mereka ini,", "mereka ni,"), _D1.replace("mereka ini,", "mereka ni, *")]),
    "D2": (1449.30, 1466.05, [_D2, _D2.replace("kata * anak", "kata anak"), _D2.replace("nanti susah nak dapat", "nanti susah dapat")]),
    "D3": (1465.95, 1476.42, [_D3, _D3.replace("simpan apa", "simpan apa *")]),
    "D4": (1476.30, 1494.45, [_D4, _D4.replace("mengalami * apa tu", "mengalami * * apa tu"), _D4.replace("mengalami * apa tu", "mengalami apa tu")]),
    "D5": (1494.35, 1510.05, [_D5, _D5.replace("Ada apa panggil", "Ada * apa panggil"), _D5.replace("zaman lagi.", "zaman lagi lah.")]),
    "D6": (1509.95, 1525.85, [_D6, _D6.replace("psikoterapi|saikoterapi, *", "psikoterapi|saikoterapi,"),
                              _D6.replace("CBT|sibiti. *", "CBT|sibiti.")]),
    "D7": (1525.60, 1539.60, [_D7, _D7.replace("structured|strakcer structured|strakcer", "structure|strakce structured|strakced"),
                              _D7.replace("structured|strakcer structured|strakcer", "struktur struktur")]),
    "D8": (1539.50, 1552.90, [_D8, _D8.replace("dewasa. *", "dewasa."), _D8.replace("punya *", "punya")]),
    "D9": (1552.80, 1574.75, [_D9, _D9.replace("kepentingan lah *", "kepentingan lah"), _D9.replace("Yang tu", "Itu")]),
}
# ---- the cut: word runs that survive (island, first, last[, pinned edges]) -------------------------------
# Pins are read off the level envelope where a word's aligned edge and its audible edge differ (a drawn vowel,
# a filler glued to the word); each was checked with pipeline/hear_cut.py.
KEEP = [
    ("H1", 2, 5, {"end": 1429.44}),      # host: "sejauh mana rawatan perubatan,"            (a long "aaa" follows)
    ("H1", 7, 8, {"end": 1431.41}),      # "sokongan psikiatri"      (drops "ini bantu-": she restarts the verb; the source
                                         #    changes camera at 1431.73, inside the gap, so the join is a real cut)
    ("H1", 12, 15, {"start": 1431.82, "end": 1434.00}),   # "membantu mereka untuk memulihkan"   (drops a quiet "ah, mungkin")
    ("H1", 18, 21, {"start": 1434.465}),                   # "keadaan emosi mereka, doktor?"
    ("D1", 2, 15, {"start": 1436.975}),  # "kadang-kadang kalau kita tengok mereka yang mengalami tindakan yang mencederakan
                                         #    tubuh badan mereka ni,"     (drops "Itulah sebab": it points back at the other guest's story)
    ("D1", 17, 26),                      # "mereka susah nak dapatkan bantuan daripada profesional kesihatan mental sebab"
    ("D1", 31, 35),                      # "kebanyakannya di kalangan kanak-kanak ataupun"     (drops "macam saya beritahu tadi")
    ("D2", 0, 10),                       # "pelajar sekolah menengah. Jadi mereka mungkin berfikir bahawa mereka kena dapatkan"
    ("D2", 13, 19),                      # "persetujuan daripada ibu bapa dulu untuk pergi"    (drops "apa panggil", "kan")
    ("D2", 21, 30, {"end": 1460.61}),    # "Tapi setengah ibu bapa pula mereka memang tak nak, kata"   ("kata" is drawn into "aaa")
    ("D2", 36, 50, {"start": 1462.20}),  # "anak aku tak gila, tak nak rekod semua masuk dekat sekolah, nanti susah dapat kerja."
                                         #    (he says "anak aku tak gila" twice; the second runs straight on)
    ("D3", 0, 0, {"end": 1466.25}),                  # "Jadi"                                              (drops "sebenarnya")
    ("D3", 2, 12),                       # "kita kena faham bahawa rawatan dekat psikiatri ni kita tak adalah"
    ("D3", 16, 23, {"end": 1475.275}),   # "release rekod-rekod anak-anak kepada sesiapa tanpa kebenaran waris"
                                         #    (drops the false start "simpan, apa" and "lah sebenarnya")
    ("D4", 0, 26),                       # "Dan apa yang doktor akan assess bila doktor tengok seseorang pesakit tu, doktor akan duduk
                                         #    sit down dengan patient selama satu hingga dua jam untuk kita tanya,"
    ("D4", 28, 30),                      # "sebelum dia mengalami"                             (drops "aa ... apa tu")
    ("D4", 35, 37, {"start": 1488.49}),                  # "kesakitan fizikal tu,"                             (drops a second "tanya")
    ("D4", 39, 47),                      # "apa episod yang berlaku sebelum dia buat benda tu."
    ("D4", 48, 53, {"end": 1493.63}),    # "Ada apa-apa tak yang berlaku, trigger"             (drops "dia kan")
    ("D5", 0, 19, {"end": 1502.42}),     # "Lepas tu kita tanya gejala-gejala anxiety ataupun depression yang menyebabkan jadinya macam tu.
                                         #    Ada tak trauma pada masa lalu? Ada"              ("Ada" is drawn into "aaa, apa panggil")
    ("D5", 23, 25),                      # "masalah neuroperkembangan ke?"                     (drops "Dan lain-lain lagi lah")
    ("D5", 30, 34),                      # "banyak benda doktor akan tanya"                    (drops "sebenarnya")
    ("D5", 36, 40),                      # "daripada kecik punya zaman lagi."                  (drops "And then")
    ("D6", 0, 2, {"start": 1510.36}),                        # "kita akan provide"                                 (drops "like some")
    ("D6", 5, 5),                        # "psikoterapi,"
    ("D6", 7, 10),                       # "terapi-terapi tertentu seperti CBT."
    ("D6", 12, 14, {"end": 1516.55}),
    ("D6", 15, 17, {"start": 1516.89}),                      # "CBT ni maksudnya Cognitive Behavioural Therapy"    (drops "lah")
    ("D6", 19, 36),                      # "di mana kita akan ajar patient-patient bahawa tindakan tersebut tidak sihat, dan pemikiran
                                         #    mereka tu kita akan cuba"
    ("D7", 1, 10),                       # "ubah daripada pemikiran negatif kepada alternative thoughts yang lebih sihat"   (drops "lah")
    ("D7", 12, 12),                      # "supaya"                                            (drops the false start "mereka dapat")
    ("D7", 15, 25),                      # "perbuatan mereka tu akan menjadi lebih sihat pada masa akan datang."
                                         #    (drops "Tapi dia adalah structure, structured yang terbuat. Itu adalah satulah.": unclear)
    ("D8", 4, 24),                       # "kita akan melibatkan juga orang sekeliling dia, sebab remaja ni dia tak boleh dia sorang je.
                                         #    Dia bukan individualis macam dewasa."            (drops "And then of course")
    ("D8", 26, 33, {"end": 1551.765}),   # "Remaja ni mestilah melibatkan keseluruhan struktur dekat dia"   (drops "punya ...")
    ("D9", 0, 6),                        # "Contohnya ibu bapa, kawan-kawan dia, organisasi sekolah"        (drops "dan lain-lain lagi lah")
    ("D9", 11, 13),                      # "Yang tu antara"
    ("D9", 17, 19, {"end": 1562.17}),                      # "kepentingan rawatan tu"                            (drops "kepentingan lah, a", "sebenarnya")
    ("D9", 21, 25),                      # "Jadi penting kepada ibu bapa"                      (drops "lah")
    ("D9", 27, 49, {"end": 1573.90}),    # "untuk aware bahawa jika gejala-gejala ini tidak dirawat, ia boleh mendatangkan komplikasi yang
                                         #    lebih berbahaya kepada kanak-kanak dan boleh bawa kepada dewasa nanti"   (drops "sebenarnya")
]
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
