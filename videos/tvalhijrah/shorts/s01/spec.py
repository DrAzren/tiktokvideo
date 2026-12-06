"""TVALHIJRAH_SHORT_01 — "Apa definisi sebenar perbuatan mencederakan diri?" (source 2:27-4:45)."""

# ---- forced-alignment islands: id -> (source start, source end, [hypotheses]) -------------------
# Display text carries punctuation/case; "shown|spoken" gives the aligner a spoken form.
_H1 = ("* Jadi doktor, mungkin doktor boleh kongsikan kepada kami sebagai permulaan berkaitan dengan tajuk kita pada hari ini. "
       "Mungkin ada kita menganggapkan mereka yang suka mencederakan diri di kalangan remaja ini, "
       "kadang-kadang melabelkan macam itulah kan, ataupun ada kata mengada-ngada, dan sebagainya.")
_H2 = ("Mungkin doktor boleh kongsikan dari sudut klinikal psikiatri itu sendiri, apa definisi sebenar perbuatan ini? "
       "Dan bagaimana kita nak bezakan antara melepaskan emosi dengan niat untuk mungkin menamatkan hidup?")
_D1 = ("Okey, bismillahirrahmanirrahim. Okey, sebenarnya mungkin akan ada satu stigma yang saya nak highlight kat sini, "
       "yang mungkin masyarakat semua perlu tahu, bahawa tindakan untuk mencederakan diri ini tidak semestinya dengan niat nak "
       "mengada-ngada, ataupun nak perhatian, ataupun dengan niat nak mengakhiri riwayatnya.")
_D2 = ("Sebab kadang-kadang kalau dalam istilah psikiatri ini, tindakan sebegini kita panggil sebagai non-suicidal self-injury, "
       "NSSI.|* Kalau kita nak data dan statistik lah, dekat Malaysia ni, 1|satu daripada 10|sepuluh remaja di kalangan pelajar sekolah rendah "
       "dan sekolah menengah ada perbuatan ni. Dan majoriti di kalangan young adults lah, dalam Morbidity|morbidity Survey|survey "
       "2022|dua ribu|# dua|# puluh|# dua|# kan.")
_D3 = ("Non-suicidal self-injury ini merujuk kepada tindakan mencederakan tubuh badan sendiri dengan sengaja, tanpa niat untuk "
       "mengakhiri riwayat. Itu maksudnya, dengan pelbagai cara-cara tertentu. Tapi selalunya kalau kita tengok dalam kes macam ini, "
       "mereka mungkin mengalami satu fasa di mana mengalami fasa emosi yang sangat kuat, yang mereka tak dapat nak kontrol diri mereka itu, "
       "ataupun tak ada tempat nak meluahkan, ataupun rasa macam diri mereka feels like a rejection ke, like a failure ke. "
       "Jadi bila mereka terjadi macam itu, mungkin tak ada cara yang mereka boleh buat untuk menanganinya. "
       "Mereka menggunakan kesakitan fizikal itu sebagai halangan untuk dia mengalihkan kesakitan emosi dia itu. Itu antara definisi dia sebenarnya.")

ISLANDS = {
    "H1": (147.00, 168.90, [_H1]),
    "H2": (168.60, 182.30, [_H2]),
    "D1": (182.30, 202.45, [_D1]),
    "D2": (202.45, 229.90, [_D2]),
    "D3": (229.90, 285.60, [_D3]),
}

# ---- the cut: word runs that survive (island, first, last) ---------------------------------------
KEEP = [
    ("H1", 20, 32),    # host: "kita menganggapkan mereka yang suka mencederakan diri ... kadang-kadang melabelkan"
    ("H1", 36, 39),    #       "ataupun ada kata mengada-ngada"            (drops "macam itulah kan", "dan sebagainya")
    ("H2", 10, 14),    #       "apa definisi sebenar perbuatan ini?"
    ("D1", 3, 41),     # "Sebenarnya mungkin akan ada satu stigma ... mengakhiri riwayatnya."   (drops "Okey, bismillahirrahmanirrahim. Okey,")
    ("D2", 3, 14),     # "dalam istilah psikiatri ini ... non-suicidal self-injury, NSSI."   (drops "Sebab kadang-kadang kalau")
    ("D2", 22, 50),    # "dekat Malaysia ni, 1 daripada 10 remaja ... Morbidity Survey 2022"  (drops "Kalau kita nak data dan statistik lah", "kan")
    ("D3", 0, 16),     # definition                                              (drops "Itu maksudnya, dengan pelbagai cara-cara tertentu.")
    ("D3", 23, 33),    # "Tapi selalunya ... mereka mungkin"                     (drops false start "mengalami satu fasa di mana")
    ("D3", 39, 94),    # "mengalami fasa emosi yang sangat kuat ... Mereka menggunakan kesakitan fizikal itu"
    ("D3", 97, 103, {"end": 281.72}),   # (an "aaa" starts at 281.75)
    # "untuk dia mengalihkan kesakitan emosi dia itu."        (drops hesitant "sebagai halangan"; and the tail "Itu antara definisi dia sebenarnya.")
]
# the "pause" after "untuk dia" holds the onset of "mengalihkan" (aligner onset is late there)
NO_SHRINK = {("D3", 98)}
TAIL_HOLD = 2.6        # end card lands on a held last frame
