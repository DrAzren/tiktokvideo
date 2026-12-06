"""TVALHIJRAH_SHORT_02 — "Kenapa sanggup menanggung sakit fizikal?" (source 8:14-11:25)."""

# ---- forced-alignment islands: id -> (source start, source end, [hypotheses]) -------------------
_H1 = ("Mungkin, mungkin doktor boleh kongsikan juga, doktor, kan, tentang, orang kata, kenapa seseorang sanggup menanggung "
       "sakit fizikal semata-mata nak menutup rasa sedih tu. Nak tutup rasa macam tertekan, rasa kosong, macam, mungkin tak tahu "
       "nak luahkan macam mana.")
_D1 = ("Sebenarnya banyak punca yang boleh mendorong kepada mereka ini melakukan kecederaan fizikal ini. "
       "Sebenarnya kita tak boleh nak pukul rata lah kata semua ada penyakit mental ke tertentu. Tidak.")
_D1b = _D1.replace("melakukan kecederaan", "melakukan * kecederaan")
_D2 = ("Sebenarnya pengalaman-pengalaman ini boleh terbentuk daripada contoh kalau seorang itu ada pengalaman trauma, "
       "seperti kehilangan kan. Dia tak dapat nak tampung emosi dia. Jadi mungkin kesakitan fizikal ni adalah satu jalan yang "
       "paling mudah dan senang untuk dilakukan kan. Itu satulah, trauma.")
_D2b = _D2.replace("daripada contoh kalau", "daripada contoh * kalau")
_D3 = ("Ataupun kalau ada masalah kesihatan mental tertentu lah, macam depression ataupun anxiety. Yang ketiga, ataupun mereka "
       "tak tahu macam mana cara nak menguruskan emosi dengan baik. Mungkin daripada cara dia dibesarkan.")
_D4a = ("Yang keempat, mungkin even ada juga kes-kes yang tertentu yang saya tengok, especially dalam kalangan pelajar sekolah "
        "rendah,")
_D4b = "dia ikut kawan dia."            # then a false start ("dia trend,") that is cut
_D4t = "Trend ikut kawan."
_D4c = ("Ada juga macam tu. Kadang-kadang mungkin dia nampak kawan dia buat, kawan "
        "dia hulur sikit, jomlah buat sekali kan, macam best je kan, dia rasa benda tu macam trend, dia pun buat. Itu pun ada juga.")
_D5 = ("Sebenarnya punca-punca ni kita kena explore dulu lah untuk tengok apa yang menyebabkan terjadi macam tu. Tapi mungkin "
       "kalau kita ada satu tekanan kan, bebanan, kita boleh, saya boleh bagi analogi macam sebuah belon lah. Belon yang kita "
       "masukkan air. "
       "Air tu umpama kita punya stres lah, masalah keluarga ke, masalah kat tempat kerja ke, kehilangan orang tersayang ke, "
       "benda tu keep on masuk, keep on masuk, sampai belon tu bila dia dah besar, dia tak mampu nak tampung lagi, akhirnya dia "
       "meletup. Bila dia meletup tu lah kadang-kadang kita mengalami kesukaran untuk kawal impuls emosi kita.")
_D7 = ("Dari sudut klinikal, dari sudut neuroscience tu, bila kita ada perbuatan mencederakan diri ni sebenarnya, contoh kita "
       "cederakan tangan kita kan, badan kita ni dia akan menghasilkan satu kimia yang kita panggil sebagai endorfin. Endorfin ni "
       "dia dihasilkan dengan sangat banyak sekali. Endorfin ni dia bind, maksudnya dia akan lekat dengan opioid punya reseptor. "
       "Maksudnya dia akan menghasilkan efek ketagihan. "
       "So bila kita cederakan diri tu kita akan rasa lega sekejap. Memang ada kajian boleh menunjukkan dia rasa lega. Dekat dalam "
       "tubuh badan kita, mood kita akan tiba-tiba jadi boost sekejap. Tapi masalah tak hilang pun. Sebab kelegaan tu hanyalah "
       "sementara sahaja.")
_D9 = ("So kajian juga menunjukkan bahawa tindakan cederakan diri ni sebenarnya dia boleh bagi kesan yang sama dengan pengambilan "
       "bahan terlarang. Rasa ketagihan tu. And then bila contoh pada masa akan datang, bila dia stres lagi, dia stres lagi, ada "
       "masalah lagi, jadi dia akan pilih untuk buat lagi benda tu. Sebab dia tahu benda tu boleh mendatangkan kelegaan dekat dia. "
       "Tapi sebenarnya tidak. Sangat-sangat tidak sihat. Dan boleh datangkan masalah lain pula pada masa akan datang. "
       "Masalah tak settle, masalah ketagihan pula yang muncul. *")

ISLANDS = {
    "H1": (494.55, 508.42, [_H1, _H1.replace("Nak tutup", "Nak menutup")]),
    "D1": (517.50, 530.30, [_D1, _D1b]),
    "D2": (530.25, 550.32, [_D2, _D2b]),
    "D3": (550.30, 561.40, [_D3]),
    "D4a": (561.30, 568.42, [_D4a]),
    "D4b": (568.40, 569.53, [_D4b]),
    "D4t": (570.18, 571.20, [_D4t]),
    "D4c": (571.15, 582.70, [_D4c]),
    "D5": (582.50, 615.75, [_D5]),
    "D7": (615.60, 656.30, [_D7]),
    "D9": (656.00, 686.00, [_D9]),
}

# ---- the cut: word runs that survive (island, first, last) ---------------------------------------
KEEP = [
    ("H1", 11, 29, {"end": 506.31}),     # host: "kenapa seseorang sanggup menanggung sakit fizikal ... rasa kosong,"
                                         #   (drops the lead-in and the trailing re-asks; "macam," follows within 20 ms)
    ("D1", 1, 9, {"end": 522.29}),       # "Sebenarnya banyak punca yang boleh mendorong kepada mereka ini melakukan"
    ("D1", 10, 12, {"start": 523.47}),   # "kecederaan fizikal ini."            (drops a stuttered false start before "kecederaan")
    ("D1", 14, 28, {"end": 530.14}),     # "kita tak boleh nak pukul rata ... Tidak."                      (drops a second "Sebenarnya")
    ("D2", 8, 42, {"end": 550.31}),     # "kalau seorang itu ada pengalaman trauma ... dilakukan kan. Itu satulah, trauma."
                       #   (drops "Sebenarnya pengalaman-pengalaman ini boleh terbentuk daripada contoh")
    ("D3", 0, 30, {"start": 550.31}),     # "Ataupun kalau ada masalah kesihatan mental ... Yang ketiga, ataupun mereka tak tahu ... cara dia dibesarkan."
    ("D4a", 0, 1),     # "Yang keempat,"                                                 (drops "mungkin even")
    ("D4a", 4, 17, {"end": 568.42}),                     # "ada juga kes-kes ... pelajar sekolah rendah,"
    ("D4b", 0, 3, {"start": 568.42, "end": 569.53}),     # "dia ikut kawan dia."           (drops the false start "dia trend,")
    ("D4t", 0, 2, {"start": 570.20}),                    # "Trend ikut kawan."
    ("D4c", 23, 31, {"end": 581.38}),    # "dia rasa benda tu macam trend, dia pun buat."   (drops the peer-invitation retelling)
    ("D5", 1, 6, {"end": 586.035}), ("D5", 8, 15, {"start": 586.28}),     # "Sebenarnya punca-punca ni kita kena explore dulu ..."
    ("D5", 18, 24),    # "kalau kita ada satu tekanan kan, bebanan,"                      (drops "Tapi mungkin")
    ("D5", 27, 96),    # "saya boleh bagi analogi macam sebuah belon ... kawal impuls emosi kita."   (drops "kita boleh,")
    ("D7", 0, 13),     # "Dari sudut klinikal, dari sudut neuroscience tu, bila kita ada perbuatan mencederakan diri ni"
    ("D7", 21, 70, {"end": 645.79}),     # "badan kita ni dia akan menghasilkan ... endorfin ... efek ketagihan. So ... rasa lega sekejap."
                       #   (drops "sebenarnya, contoh kita cederakan tangan kita kan," — no method detail in a short)
    ("D7", 91, 101, {"end": 656.40}),    # "Tapi masalah tak hilang pun. Sebab kelegaan tu hanyalah sementara sahaja."   (continuous with the next run)
                       #   (drops "Memang ada kajian ... rasa lega ... mood ... boost sekejap": the relief is stated once, not three times)
    ("D9", 1, 30, {"start": 656.80}),    # "So kajian juga menunjukkan ... bahan terlarang. Rasa ketagihan tu. And then bila contoh pada masa akan datang,"
    ("D9", 35, 83, {"end": 685.42}),     # "dia stres lagi, ada masalah lagi, jadi dia akan pilih ... masalah ketagihan pula yang muncul."
                       #   (drops the first, repeated "bila dia stres lagi,"; the host comes in at 685.44)
]
NO_SHRINK = {("D4b", i) for i in range(4)} | {("D4t", i) for i in range(3)}
TAIL_HOLD = 2.6        # end card lands on a held last frame

# ---- QC round 1: every padding word out, pauses tight -------------------------------------------------
# Words that carry no meaning here (discourse padding), cut one by one. Enclitics that are part of the
# phrase ("belon tu", "kelegaan tu", "keluarga ke") stay: without them the Malay sounds clipped.
DROP = {
    ("D1", 0),                                   # "Sebenarnya"
    ("D1", 20),                                  # "lah"
    ("D2", 16), ("D2", 39),                      # "kan."
    ("D3", 7),                                   # "lah,"
    ("D3", 14),                                  # "ataupun" (after "Yang ketiga,")
    ("D5", 0),                                   # "Sebenarnya"
    ("D5", 7), ("D5", 34), ("D5", 46), ("D5", 86), ("D5", 87),   # "lah" ("tu lah" after "Bila dia meletup")
    ("D5", 23),                                  # "kan,"
    *[("D7", i) for i in range(34, 42)],         # "Endorfin ni dia dihasilkan dengan sangat banyak sekali."
                                                 #   (fact-check: no evidence for "sangat banyak"; user approved)
    ("D7", 60),                                  # "So"
    ("D9", 0),                                   # "So"
    ("D9", 9),                                   # "sebenarnya"
    ("D9", 23), ("D9", 24),                      # "And then"
    ("D9", 26),                                  # "contoh"
}
MAX_PAUSE = 0.16       # any gap longer than this is closed up ...
MIN_SAVE = 0.08        # ... if the cut saves at least this
MICRO = 0.3
MAX_SNAP = 0.16        # a word's tail may run this far past its aligned end before the cut
MAX_SNAP_IN = 0.09     # sentences here often start with 0.2-0.3 s of "emm" / a loud breath: keep at most this lead
SNAP_FALLBACK = (0.16, 0.05)   # voiced gap ("aaa", a drawn vowel): cut on the deepest dip inside these windows
STRICT_EDGES = True
QUIET_DB = -38.5
TAIL_COMMA, TAIL_STOP = 0.03, 0.10
