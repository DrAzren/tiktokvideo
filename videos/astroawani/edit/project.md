# Astro AWANI (AWANI Pagi) interview → premium educational shorts

Source: "AWANI Pagi" (Astro AWANI), Dr Azren as studio guest (super: "DR FAKRUL AZREN AZHAR · Doktor Psikiatri &
Pengarah Klinik Nissa"), host Ikhwan Zafran. 27:09, 1920×1080 @ **25 fps**, `raw/interview.mp4` (user's Google
Drive, link-shared). Same brief and standing preferences as `videos/tvalhijrah/edit/project.md`: one host question
+ his answer per short, no fabricated words, every filler out and every word whole, no helplines, question card
without a "Dijawab oleh" row and **without a question number** (user, 24 Dec 2026), music ≈17 dB under the voice, no credits spent without asking.

Deliverables: `exports/ASTROAWANI_SHORT_NN.mp4`, 1080×1920 @25.

## Pipeline

The scripts in `videos/tvalhijrah/pipeline/` now take the project from the short's path and read
`videos/<project>/pipeline.json` (`pipeline/conf.py`: fps, seek bias in frames, source id/path). Here:
`{"fps": 25, "seek_bias_frames": 1, "src_id": "awani"}` — `check_sync` showed a constant +40.0 ms (one 25 fps
frame) with bias 0 and 0.1 ms with it. Short 04 of TV AlHijrah rebuilt byte-identical after the change.

`spec.py` here is a marked-up transcript: `[dropped words]`, `shown|spoken`, `*` unknown sound, `word{<t}` /
`word{>t}` pin a cut-in / cut-out, `/` splits a run. `_parse()` turns it into the usual `ISLANDS` + `KEEP`.

## Source geometry (for reframing)

- Camera changes around question 1 (source pts): 81.60 two-shot (Dr Azren left, host right) · 97.20 Dr Azren
  single · 184.36 two-shot · 197.60 · 202.08.
- Station strap (topic or name super) is up throughout at y 878–950; Astro AWANI logo x 1530–1762, y 90–202.
  Every layout crops the logo out; the strap falls under an opaque foot (full-bleed) or below the window.
- Dr Azren single: face ≈ (991, 370), 255 px wide, looks screen-right → he sits left, graphics right
  (x 694–1046, y 500–900, above TikTok's right rail). Two-shot: Dr ≈ (490, 375), host ≈ (1490, 380); the face
  tracker hops between them, so two-shot layouts use fixed points.

## Shorts

| # | Question (host) | Source | Final | Status |
|---|---|---|---|---|
| 01 | Apakah sebenarnya yang dimaksudkan dengan penyakit mental? (banyak jenis → persepsi gila/ganas/tidak waras → kelompok: psikosis, gangguan mood, anxiety → dimensi lain → ada yang perlu pemantauan jangka panjang, ada yang tak perlukan ubat) | 01:30–03:12 | 1:15 | **v2 (recut + retouch) with user for QC** |
| 02 | Apakah perbezaan antara pesakit yang benar-benar pulih, pulih buat sementara dan pulih dalam tempoh yang panjang? (pulih itu subjektif → istilah yang maksudnya sama tapi berbeza-beza → 01 symptom control → 02 remission → 03 recovery: fungsi harian kembali asal) | 03:32–05:26 | 1:29 | **built, with user for QC** |
| 03 | Apakah faktor yang menyebabkan semangatnya telah pun naik, boleh kembali bekerja? (faktor-faktor yang mempengaruhi pemulihan → 01 kepatuhan dengan ubat → 02 keluarga / support system → 03 stressor dekat luar, masalah kewangan → 04 gaya hidup, tidur) | 05:34–07:51 | 1:40 | **built, with user for QC** |
| 04 | Sejauh mana peluang pemulihan itu, daripada segi tempoh rawatan, keperluan ubat dan juga risiko penyakit? (semua orang yang ada penyakit mental ada illness trajectory dia → 01 kemurungan: mild tak bagi ubat pun, moderate to severe antidepressant, 2 hingga 6 minggu → 02 anxiety: terapi → 03 bipolar: mania / kemurungan, mood stabilizer → 04 skizofrenia: antipsikotik, jangka masa sangat panjang, WHO 1 daripada 3 pulih sepenuhnya) | 08:09–11:21 | 2:15 | **built, with user for QC** |
| 05 | Apa perubahan awal yang perlu dilihat kepada pesakit ini, daripada segi perubahan emosi ke? (diri kita mungkin tak dapat detect, orang lain yang detect dulu → tiga kumpulan → 01 emosi: perubahan yang sangat-sangat drastik (sedih berpanjangan / gembira berlebih-lebihan / cepat marah) → 02 pemikiran: berfikiran negatif, fokus terganggu → 03 tingkah laku: perubahan yang ekstrem; skizofrenia, anxiety, kemurungan → cepat-cepat dapatkan bantuan) | 11:38–14:05 | 1:45 | **built, with user for QC** |
| 06 | Apakah faktor perubahan drastik secara mengejut itu? (penyakit mental bukan satu faktor je, hasil gabungan beberapa faktor yang berinteraksi → tiga kumpulan → 01 biologikal: genetik / pengambilan bahan terlarang / masalah kesihatan → 02 psikologikal: personaliti, daya tahan diri, cara mengendalikan emosi dan masalah, cara dibesarkan → 03 sosial, faktor luaran: konflik, penderaan, masalah kewangan, persekitaran toksik, tak ada support system → digabungkan, risiko lagi meningkat → perumpamaan unggun api) | 15:20–17:51 | 1:56 | **built, with user for QC** |
| 07 | Adakah ketiadaan simptom sudah mencukupi untuk menganggap seseorang itu pulih? (banyak elemen yang doktor tengok → sit down satu hingga dua jam, tanya everything: masalah personal, bahan terlarang, waktu kecil → kaitkan dengan simptom → mental status examination, tengok depan-depan, by observation: nangis-nangis / pandang sekeliling, curiga → ubat yang sewajarnya, appointment seterusnya → penilaian: simptom yang sebelum ni → yang kedua keupayaan tidur → fokus dan motivation → fungsi harian → hubungan dengan orang lain) | 18:03–20:30 | 1:42 | **built, with user for QC** |
| 08 | Kenapa perkara sedemikian kembali berulang kepada mereka? (gejala berulang ni kita panggil relapse → simptom yang dah tak ada berlaku balik at a certain point of time → kadang-kadang lagi teruk daripada sebelum ni → saya akan minta dia datang balik, jumpa doktor yang merawat → faktor dia banyak: yang pertama tidak patuh kepada rawatan ubat (rasa dah okey; persepsi negatif) → seterusnya support system: ibu bapa, tempat kerja, MC → ada juga penggunaan bahan terlarang) | 20:51–23:00 | 1:26 | **v2 after user QC; scheduled** (Metricool, 29 Dec 2026 12:23 MYT) |

### Short 01 — session 1 (24 Dec 2026)

- Transcript: faster-whisper large-v3 on 76–202 s, then MMS_FA forced alignment per island; cut verified by CTC
  letters per range and by large-v3 (no prompt) on the assembled cut.
- Cut: 41 ranges, 77.5 s + 3.4 s end-card hold. Dropped: "Okay sebenarnya, bismillahirrahmanirrahim, okay
  sebenarnya", "Mungkin" (first), false start "dalam", "kan", "kita kata", "lah" after *kelompok* and after *dua
  jenis*, "kalau pernah dengar lah", "And then yang kedua", "Gangguan mood ini maksudnya", "Apa orang panggil
  bipolar", "dia ada", "dan lain-lain lagi lah" ×2, "And then", "seperti", "semua itu", "Oh", drawn hesitations.
  The first "(kecelaruan) anxiety" (161.5–162.1, slurred, undecodable) is cut; the clean "anxiety ni" right after
  it carries the sentence. Kept on purpose: "dia", the list "lah"s, "Tapi sebenarnya", "contoh macam", "Yang ini
  yang common", "Dan banyak lagi sebenarnya", final "sebenarnya".
- Picture: hook title → question card with the host in a framed window → cut to Dr Azren on the source's own
  camera change (pin `Penyakit{<97.16}`) → full-bleed with right-hand stacks (banyak jenis; persepsi struck
  through on "Tapi sebenarnya"; 01 psikosis; 03 anxiety) alternating with split screen panels (kelompok 01–03;
  02 gangguan mood; dimensi lain) → framed window on him for the closing two-shot (host out of frame) → end card
  in his words "Besar skop penyakit-penyakit mental ni."
- Caption pages: `kit.captions` now ends a page no later than the next page's first frame (fast speech had two
  pages up together for 1–2 frames).
- Name lower-third sits at chest height (top 1206): his hands gesture at y 1370–1560 in this framing.
- Lower-third text kept as in the earlier shorts (Dr Azren · Doktor Psikiatri · Mental Health Advocate); the
  station's own super ("Pengarah Klinik Nissa") is not reproduced.

### Short 01 — session 2 (24 Dec 2026): user QC

User asked for: face retouch ("clearer and fair, not too fake, remove all jerawat, improve the jawline, HD like a
professional DSLR"), no question number on the question card, "remove all filler word delay between words", remove
the sentence at 0:07–0:08, louder sound effects.

- **Recut**: 44 ranges, 72.0 s + 3.4 s hold (was 77.5 s). Removed the whole sentence "Kita tak adalah kata satu
  penyakit mental tu." and, word by word, "dia" (before *ada banyak jenis*), "lah" after *gila*, *ganas*, *tidak
  waras* and *persepsi*, "sebenarnya" after *Tapi*, after *Dan banyak lagi* and at the very end (the answer now ends
  on "…tak perlukan ubat pun."). Pause settings tightened: `MAX_PAUSE` 0.16→0.10, `MIN_SAVE` 0.08→0.05, `MICRO`
  0.3→0.22, `TAIL_COMMA/TAIL_STOP` 0.03/0.10→0.02/0.06. Cut-out pins added where a dropped word follows directly
  (`gila,{>108.30}`, `Tapi{>115.57}`, `lagi.{>182.53}`).
- Kept: "lah" in "depression ini kemurungan lah" (the *n* of kemurungan runs into it: cutting before it clipped
  the word), "mungkin", "ni/tu", "contoh macam", "Yang ini yang common", "macam autism / macam demensia".
- Checks on the recut: CTC letters match the intended words on all 44 ranges; large-v3 (no prompt) reads the
  intended text end to end; `check_sync` worst lag 0.1 ms.
- Graphics: the "bukan satu penyakit" note went with its sentence; the stack card now reads "Penyakit mental ni
  ada / Banyak jenis"; question card has no "Soalan 01" chip; name lower-third at top 1164.
- **SFX**: `tools/synth_sfx.py --gain-db` and a 6th `finish.sh` argument (`sfx_db`); this short uses +8 dB.
- **Face retouch**: `tools/retouch_face.py` through `shorts/s01/retouch.sh` (GFPGAN v1.4 restored face blended at
  0.82 on skin / 0.62 elsewhere / less on eyes and glasses, light skin smoothing, small LAB lightness lift, a soft
  shadow under the jaw line; pasted into the ×1.5 upscale). Local and free: no credits. Retouched faces are cached
  per source frame in `edit/retouch_cache/` (git-ignored), so a later recut only computes frames that are new.
  Dependencies live outside the venv (`RETOUCH_SITE`, see the header of the tool).
- Export v2: `exports/ASTROAWANI_SHORT_01.mp4`, 75.4 s, 1080×1920 @25. −14.0 LUFS, peak −1.5 dBFS, music 17.0 dB
  under voice, SFX track peak −11.7 dBFS (was −19.7). Audio offset vs cut 0.0 ms at five points; every layout
  switch lands on its cut frame (frame pairs checked at eight switches).

### Short 02 — session 3 (24 Dec 2026)

User: "sediakan shorts untuk soalan seterusnya". Built with every standing preference from Short 01 (no question
number, word-by-word filler pass, SFX +8 dB, face retouch).

- Source: host question 03:13–03:46 (only its core, 03:32–03:46, is used), answer 03:48–05:26. Camera changes
  (pts): 219.24 host single · 228.12 tighter two-shot · 231.60 Dr Azren single · 327.68 two-shot (after the
  answer). Two-shot points for this stretch: host ≈ (1470, 440) in the wide one, Dr ≈ (444, 380) in the tighter
  one; host single ≈ (920, 309), face 297 px.
- Transcript: large-v3 on 188–344 s → MMS_FA per island → `spec.py`. Cut: 47 ranges, 85.5 s + 3.4 s hold.
- Dropped: the host's lead-in and "untuk orang kata"; "Okay sebenarnya", "sebenarnya" ×4, "lah" after
  *subjektif* and *terjaga*, "yang" false start, "okey and", "kita panggil", the repeated "sangat ketara",
  "macam" ×2, "And then dia punya", "dan lain-lain lagi lah", "ketiga ni" (repeat), "Lepas tu", the false start
  "dari nya dia" after *semuanya*, and the slurred recap "Itu ada symptom control" (alignment 0.15–0.26).
  Kept: "contoh kalau kemurungan lah" (same *n*+lah join as in Short 01), "ni/tu", "start", "better".
- **Uncertain word**: "Itu ___ kita nak capai" — medium heard "dah", large-v3 "je" then "dah", CTC "da(n)".
  Captioned "Itu dah kita nak capai"; flagged to the user.
- Checks: large-v3 (no prompt) reads the intended text end to end on the final cut; `check_sync` worst lag
  0.1 ms. hear_cut drops "Yang" in the isolated range before "kedua" but large-v3 reads "Yang kedua adalah
  remission" every time.
- Picture: hook title → question card with one framed window (host out of the two-shot → his single → Dr Azren
  out of the tighter two-shot as the answer starts) → full-bleed on the source's own cut to his single, with the
  name lower-third and a "Pulih · Subjektif" stack → split panel 01 Symptom control (kawalan simptom; sebelum /
  sekarang) → full-bleed stack 02 Remission (berkurang dengan sangat ketara; tak lagi memenuhi kriteria
  depression; minat, sedih 2–3 hari je, fokus) → split panel 03 Recovery (fungsi harian; four rows; kembali
  asal) → end card in his words "Bukan setakat simptom menurun, fungsi harian." / "Itu dah kita nak capai."
- Face retouch: `shorts/s02/retouch.sh` (Dr Azren in the two-shot window and in his single; the host's shots are
  left alone).
  1887 face frames, landmarks found on all of them.
- Export: `exports/ASTROAWANI_SHORT_02.mp4`, 88.9 s, 1080×1920 @25. −14.0 LUFS, true peak −2.0 dBFS, music 17.0 dB
  under voice, SFX +8 dB. Audio offset vs cut 0.0–0.1 ms at six points; all seven layout switches land on their
  cut frame. The first master read −0.1 dBTP at one spot (an AAC inter-sample overshoot at 0:03.6 with the usual
  −1.5 ceiling), so `finish.sh` takes a 7th argument `tp` and this short uses −2.4.

### Short 02 — thumbnail + description (24 Dec 2026)

User: "hasilkan thumbnail dan simple description. hashtag #spreadpositivity dan 4 hashtag lain" (hashtags are now
wanted: #spreadpositivity plus four others; the earlier TV AlHijrah descriptions had none).

- Thumbnail: `shorts/s02/thumb/thumb.html` (still = retouched cut frame 1127, 45.08 s: the user picked "shot
  33.000000" from the face contact sheet, i.e. cut 45.0 s, hand raised, looking at the host; two frames later so
  the eyes are open. First version used frame 558, to camera) → `exports/ASTROAWANI_SHORT_02_thumbnail.{png,jpg}`. Title "Pulih dari penyakit mental *subjektif.*",
  box "3 istilah psikiatri · symptom control · remission · recovery".
- Description: `exports/ASTROAWANI_SHORT_02_description.txt` (hook question, three terms in his words, source
  line "Petikan temu bual AWANI Pagi, Astro AWANI.", #spreadpositivity #kesihatanmental #mentalhealth #psikiatri
  #recovery).

### Short 02 scheduling (Metricool) — waiting for the MP4 on Drive (24 Dec 2026, ~20:00 MYT)

User: "jadualkan dalam brand Dr Azren IG sahaja dulu. post secepat mungkin". Thumbnail uploaded to the user's Drive
from here (id `15kU8hr-K3Fjwa52373QkYi1ubSLKFSGc`, anyone with the link). The MP4 (81.7 MB) is over the Drive
connector's ~7 MB upload limit, so the user has to upload `ASTROAWANI_SHORT_02.mp4` to Drive; then one Instagram Reel
post in brand 7812551 with the short description + five hashtags and the thumbnail as cover, a few minutes ahead.

### Short 03 — session 4 (24 Dec 2026)

User: "siapkan soalan seterusnya". Built with every standing preference (no question number, word-by-word filler
pass with whole words, SFX +8 dB, face retouch, music 17 dB under the voice).

- Source: host question 05:27–05:46 (only its core, 05:34–05:40, is used), answer 05:46–07:51. Camera changes
  (pts): 327.68 wide two-shot · 349.96 Dr Azren single · **407.92–408.84 the station's own wipe** (full-screen
  "AWANI PAGI" sting, source frames 10198–10221) **into its split screen, up to 472.48**: Dr Azren in a window at
  source x 109–602, y 207–856 (face ≈ (356, 412), box 140 px), archive footage on the right. Two-shot points for
  this stretch: host ≈ (1412, 448), Dr ≈ (467, 405).
- Transcript: large-v3 on 320–478 s → MMS_FA per island → `spec.py`. Cut: 64 ranges, 96.9 s + 3.4 s hold.
- Dropped: the host's lead-in ("apa sebenarnya, Doktor, perbezaan ataupun bukan perbezaan lah … proses yang akan
  menyebabkan bahawa seseorang itu"), his "macam Doktor kata, bahawa" and the tail after "dan sebagainya";
  "Okay sebenarnya", "kan" ×5, "of course (lah)" ×4, "lah" after *Contoh*, *faktor*, *gaya hidup*, *tidur*,
  "sebenarnya" ×5, the false start "Sebenarnya sebenarnya simptom apa orang panggil", "apa orang panggil" ×7,
  "kata macam", the repeated "keluarga", "eh", "ni" after *apa-apa*, the unclear "kan tak jadi macam tu kan", the
  repeated "Memang", "kalau dia masalah kewangan" (repeat), "gaya hidup kita tengok kalau dari segi" (repeat),
  "start apa orang panggil". Kept: "aku off lah ubat" (reported speech), "ni/tu", "start", "je".
- Checks: large-v3 (no prompt) reads the intended text end to end on the assembled cut (it writes
  "perpanjangan" for "berpanjangan" once and "nak ok" for "dah okey" once; the aligner and the letter decode
  both give the intended words); `check_sync` worst lag 0.0 ms.
- Picture: hook title → question card with one framed window (host out of the two-shot → Dr Azren out of the same
  two-shot as the answer starts) → full-bleed on the source's own cut to his single, with the name lower-third and
  the stack "Kepatuhan dengan ubat" → diagnoses + "Doktor akan menilai" → split panel: the patient who stops on
  his own (ambil ubat sikit → tak ada simptom → "aku off lah ubat" → simptom berlaku semula) → full-bleed stack
  "Tak boleh stop macam tu je / Dia ada cara / Melindungi kita" → split panel 02 Keluarga · support system →
  **full-screen kinetic card "Tapi pada masa yang sama," (cut 51.20–52.40): the wipe frames play under it,
  unseen** → from the station's split screen on, **only Dr Azren's window** in a framed window of its own
  (`aw_st`/`aw_st2`, 800×806 at the top, ×1.67–1.78 of source; the archive footage, strap and logo stay out)
  with panels below: family marah-marah → "tak payahlah makan ubat" → pemulihan sangkut; 03 stressor dekat luar;
  masalah kewangan; 04 gaya hidup (bipolar: mania / depression → tidur); tidur lewat / waktu malam / siang lama →
  end card "Faktor-faktor yang mempengaruhi pemulihan." with the four factors.
- `face_dr.json` is tracked on the **source** (`raw/interview.mp4 --start 350 --end 407.84`), not on `cut.mp4`:
  kit samples it by source time.
- Face retouch: `shorts/s03/retouch.sh` (Dr Azren in the two-shot, in his single and inside the station's
  window; the host and the wipe frames are left alone). 2304 face frames, landmarks found on all of them.
  The end card starts no later than the frame after the last speech frame (the hold frames are not retouched).
- End-card avatar: for this short it is a retouched still from this interview (cut 26.32 s) instead of the
  TV AlHijrah one `prep.sh` copies in.
- Export: `exports/ASTROAWANI_SHORT_03.mp4`, 100.4 s, 1080×1920 @25. −14.0 LUFS, true peak −1.7 dBFS, music
  17.2 dB under voice, SFX +8 dB (`finish.sh … -17.5 D 5 8 -2.4`). Audio offset vs cut 0.0–0.1 ms at eight points;
  frame pairs at thirteen switches (28, 105, 170, 265, 530, 809, 1100, 1280, 1296, 1310, 1386, 1553, 2423) land
  on their cut frame and no wipe frame is visible.

### Short 04 — session 5 (25 Dec 2026)

User: "hasilkan video seterusnya". Built with every standing preference (no question number, word-by-word filler
pass with whole words, SFX +8 dB, face retouch, music 17 dB under the voice).

- Source: host question 07:52–08:26 (only its core is used: "kita nak tahu, sejauh mana peluang pemulihan itu" +
  "daripada segi tempoh rawatan, keperluan ubat dan juga risiko penyakit"), answer 08:28–11:21. Camera changes
  (pts; source frames are pts×25): 478.56 host single · 496.40 wide two-shot (frame 12410) · 508.76 Dr Azren
  single (12719) · **station wipe 12963–12984** into its split screen (12985–14397; Dr Azren in a window at
  source x 109–602, y 207–856, face ≈ (356, 412)) · **station wipe 14398–14419** back to the wide two-shot
  (14420) · 582.84 Dr single (14571) · 633.88 two-shot (15847) · 649.92 Dr single (16248) · 681.56 next question.
  Points: host single ≈ (930, 300), 268 px; in the two-shot host ≈ (1452, 447), Dr ≈ (464, 418), 137 px.
- Transcript: large-v3 on 470–684 s → MMS_FA per island → `spec.py`. Cut: 84 ranges, 131.4 s + 3.4 s hold.
- Dropped: the host's "Jadi,", "mengetahui daripada skop itu", "sebenarnya", "sebab tentunya mungkin ada cara
  yang berbeza-beza", "Jadi, bagaimana dengan mungkin" and "yang perlu dilihat sebenarnya, Doktor?"; Dr Azren's
  "Okey, sebenarnya", "sebenarnya" ×4, "kan" ×2, "lah" ×6, "And then" ×2, "ataupun semua penyakit mental"
  (restart), "berbanding pesakit," (slip, he corrects to *penyakit*), the repeated "doktor akan", "sama ada,
  adakah", "boleh kata", the interjection "amalan kendiri / ya betul", the stutter "itu ka- kal-", "macam" before
  *kita ajar*, the doubled "nak", "kan itu anxiety", the repeated "bipolar ni" and "mania", the false start "fasa
  daripada kita kata", the false start "bipolar, a, dan bipolar ni" (no clean onset anywhere, so the sentence
  starts "Kita kena bagi ubat mood stabilizer"), a false-start "mood", the repeated "ubat mood stabilizer",
  "yang tadi kata skizofrenia tu,". Kept: "macam" in "Kalau macam moderate/bipolar" (a cut there lands inside
  continuous speech), "ni/tu", "dia punya", "mungkin", "pula", "Tidak."
- **Dropped because unclear** (to tell the user): "dan kita akan mempunyai/membuat pemantauan yang lebih lanjut
  lah" after *rawatan ubat-ubatan* (mumbled over a drawn hesitation; the letter decode gives "dankitak_p_i"), and
  the verb after "WHO, dia …" (hypotheses *menyenaraikan* .49 / *menyedari* .62, large-v3 "menyerahkan" /
  "menyalahkan"), so the line reads "…skizofrenia ni pun, WHO, 1 daripada 3 orang…".
- Wording checks: "doktor **akan** nilai mereka", not Whisper's "doktor tak akan" (aligner 0.76–0.79 vs 0.74 and
  a single "t" in the letters; it would have inverted the meaning). "WHO" is spelled out (674.76–675.62; first
  aligned as "hu", which clipped it). The host's fast "keperluan ubat" reads "ke peluang ubat" to large-v3 in the
  source too.
- Checks: `hear_cut.py` decodes every range to its intended words; large-v3 (no prompt) reads the intended text
  end to end on the assembled cut (it writes "ke peluang ubat" and drops "idea" in "idea dia datang
  mencurah-curah"; the letters read "idiadiratang"); `check_sync` worst lag 0.1 ms.
- Picture: hook title "Sejauh mana peluang pemulihan itu?" → question card with one framed window (host in his
  single → host out of the two-shot → Dr Azren out of the same two-shot as the answer starts) → full-bleed on
  his single with the name lower-third and the stack (the four illnesses → "Semua orang yang ada penyakit
  mental") → **station split screen: only Dr Azren's window, framed (`aw_st`/`aw_st2`)**, panels below: Illness
  trajectory / perjalanan kehidupan mereka berbeza-beza → 01 Kemurungan: doktor akan nilai mereka, tahap
  keterukan, Mild / Moderate / Severe → Mild: doktor tak bagi ubat pun; pengurusan stres, pengurusan emosi,
  terapi-terapi yang tertentu → Moderate to severe: ubat antidepressant; pulih; patuh kepada ubat → efek dia
  bukanlah ambil terus; 2 hingga 6 minggu → **full-screen kinetic card "mungkin lebih lama dia punya pemulihan
  tu," (cut 54.88–57.00): the second wipe (cut frames 1382–1397) plays under it, unseen**; the first wipe falls
  inside a dropped phrase and is never in the cut (asserted) → the wide two-shot, again only Dr Azren in the
  framed window (`aw_tw`/`aw_tw2`): 02 Anxiety, lebih fokus kepada terapi → split on his single: Terapi, kita
  ajar mereka (four rows) → ada juga patient-patient anxiety, rawatan ubat-ubatan → full-bleed stack 03 Bipolar
  (berbeza sikit; fasa mania) → split: Fasa mania (five signs) → Mania card + Kemurungan card that steps down on
  "turun ke bawah" → "Itu bipolar" → mood stabilizer, dua pola emosi, jangka masa lebih panjang, follow up (the
  panel holds across the source's cut to the two-shot) → 04 Skizofrenia, psikosis → full-bleed stack halusinasi /
  delusi / antipsikotik → split: mengurangkan gejala-gejala, kemahiran-kemahiran tertentu, berfungsi dengan baik →
  full-bleed stack "jangka masa sangat panjang" → split: Data dan statistik, WHO, "1 daripada 3", ada peluang
  untuk pulih sepenuhnya → end card "Perjalanan mereka berbeza-beza." with the four illnesses. The 01–04 labels
  are editorial (he does not number them).
- Captions at the source's mid-range camera changes: the page in progress ends 0.12 s before the change when the
  position changes (seam → top at 105.32), and stays when it does not (seam → seam at 60.40 and 94.80).
- Face tracks: one file per single shot (`face_dr0/1/2.json`, git-ignored; `tools/track_face.py` on
  `raw/interview.mp4` over 508.8–518.44, 582.9–633.84 and 649.96–681.5 s), each its own `c.face_track()` so the
  smoothing does not bleed across shots.
- Face retouch: `shorts/s04/retouch.sh`, 3116 face frames (two-shot, single, station window), landmarks on all;
  ≈2.2 s a frame, 2 h 15 min in seven parts. The host's shots and the wipe frames are left alone.
- `hyperframes render` started with `setsid nohup … &` is cancelled when the launching shell exits
  ("render_cancelled_parent_exited"): export `HYPERFRAMES_RENDER_DETACHED=1` as well.
- Export: `exports/ASTROAWANI_SHORT_04.mp4`, 134.9 s, 1080×1920 @25. −14.0 LUFS, true peak −2.2 dBFS, music
  17.3 dB under voice, SFX +8 dB (`finish.sh … -17.5 D 5 8 -2.4`). Audio offset vs cut 0.00–0.03 ms at ten
  points; frame pairs at sixteen switches (28, 61, 153, 167, 350, 1372, 1425, 1510, 1804, 1962, 2370, 2633, 2752,
  2961, 3091, 3283) land on their cut frame and no wipe frame is visible.
- Length: 2:15, the longest so far (one question = one video). Offered the user a two-part split
  (kemurungan + anxiety / bipolar + skizofrenia) if they want it shorter.

### Short 04 — thumbnail + description (25 Dec 2026)

User: "Buat thumbnail" (the offered thumbnail + description). `shorts/s04/thumb/thumb.html` (same design as Short 02),
shot with playwright at 1080×1920 → `exports/ASTROAWANI_SHORT_04_thumbnail.{png,jpg}`.

- Still: retouched cut frame 1645 (65.80 s): three-quarter face, eyes open, right hand raised. Chosen for the hand
  gesture because the user replaced Short 02's closed-mouth still with a gesturing one.
- Text: "Sejauh mana peluang *pulih?*" + box "4 penyakit mental · kemurungan · anxiety / bipolar · skizofrenia".
- The studio LED wall has a top edge at still y 27 and a wall-panel edge at still x 780–788: the photo is placed so
  the first sits under the solid part of the top gradient and the second is off the left side.
- `exports/ASTROAWANI_SHORT_04_description.txt`: title "Sejauh mana peluang pulih dari penyakit mental? | Dr Azren,
  Doktor Psikiatri", a three-sentence description from his own words, the source line and
  `#spreadpositivity #kesihatanmental #mentalhealth #psikiatri #pemulihan`. Nothing scheduled.

### Short 05 — session 6 (25 Dec 2026)

User: "hasilkan video seterusnya". Built with every standing preference (no question number, word-by-word filler
pass with whole words, SFX +8 dB, face retouch, music 17 dB under the voice).

- Source: host question 11:38–11:57 (only its core is used: "apa perubahan awal yang perlu dilihat kepada pesakit
  ini," + "daripada segi perubahan emosi ke?"), answer 11:59–14:05. Camera changes (pts; source frames are
  pts×25): wide two-shot until 711.28 · host single (frame 17783) · 718.72 wide two-shot (17968) · 721.72
  Dr Azren single (18043) · **station wipe 18254–18276** into its split screen (18277–20027; Dr Azren's window
  at source x 108–603, y 207–855, face ≈ (350, 390)) · **station wipe 20028–20050** · 802.04 Dr single (20051)
  to the end of the answer (845.6). After it the host sums up and goes to a break.
  Points: host single ≈ (975, 300); in the two-shot host ≈ (1452, 447), Dr ≈ (464, 418).
- Transcript: large-v3 on 676–926 s (`edit/s05/`) → MMS_FA per island → `spec.py`. Cut: 63 ranges, 319 words,
  101.28 s + 3.4 s hold.
- Dropped: the host's "mungkin" and the middle of his question ("yang kita tengok, kalau pesakit ini dah berada
  pada tahap sedemikian perlu mendapatkan rawatan, namun kalau ada pada tahap yang mungkin sedikit rendah, hanya
  memerlukan sekadar nasihat. Mungkin apa faktor"); Dr Azren's opener "Faham. Okey, sebenarnya", "lah" ×4 (after
  *detect*, *drastik* ×2, *mental*), "kan" ×4, "apa", "adalah", "And then", "apa yang perubahan yang dialami"
  (redundant), the first "everyday" (he corrects to *almost everyday*), "dia mengalami" (restart), "kan tiba-tiba"
  (false start), "anxiety" before *anxious* (self-correction), the first "dapatkan" of "untuk dapatkan,
  mendapatkan rawatan", and the hesitation sounds. Two sentences that repeat their neighbours: "Ini satu kriteria
  lah yang kita tengok. Yang" (slurred) and "Fokus pun jadi affected." Kept: "Mungkin" (several), "ni/tu", "pula",
  "je", "contoh.", "almost everyday", "happy", "shopping spree", "Concentration".
- **Dropped because unclear** (to tell the user): one short word between "sejak kebelakangan ni" and "tumbuk
  pintu kat rumah".
- Wording checks (timestamped MMS_FA letters, source vs cut): "tiba-tiba jadi cepat marah" reads "bedibe jadi
  cepat mara" in the source too (large-v3 hears "Bila dia berjadi"): his articulation, not the cut. "Kriteria"
  keeps its k (30 ms after the range start). The last range starts inside the m of "mendapatkan" (844.84; moving
  it either way clips the d or adds a vowel blip), so what is heard, and captioned, is "dapatkan rawatan".
  Captions spell "setakat" (he says *takat*), "memandu" (*mandu*) and "dekat" (*kat*).
- Checks: `hear_cut.py` decodes every range to its intended words; large-v3 (no prompt) reads the intended text
  end to end on the assembled cut; `check_sync` worst lag 0.1 ms.
- Picture: hook title "Apa perubahan awal yang perlu dilihat?" → question card with one framed window (host out
  of the two-shot → his single on "daripada segi" → Dr Azren out of the two-shot as the answer starts) →
  full-bleed on his single with the name lower-third and the stack (Mungkin diri kita: tak dapat detect / Mungkin
  orang lain: yang detect dulu) → **kinetic card "saya akan bahagikan kepada tiga kumpulan, iaitu" (cut
  11.96–14.20): the first wipe plays under it** → the station split screen, only his window, framed
  (`aw_st`/`aw_st2`), panels below: Tiga kumpulan 01 Emosi / 02 Pemikiran / 03 Tingkah laku → 01 Emosi:
  perubahan emosi yang sangat-sangat drastik → Contoh: okey je, tak ada masalah / 2 minggu kebelakangan ni /
  Sedih je → Almost everyday, sedih je berpanjangan; sampai tahap (three rows) → "Ni adalah perubahan emosi yang
  drastik" → Bukan setakat sedih; happy, gembira yang berlebih-lebihan → sampai tahap berbelanja, shopping spree,
  memandu laju; tiba-tiba jadi cepat marah → "Itu pun perubahan emosi yang drastik" → 02 Pemikiran (three rows) →
  03 Tingkah laku: ekstrem / sangat drastik → **kinetic card "sejak kebelakangan ni tumbuk pintu kat rumah."
  (cut 64.36–66.56): the second wipe plays under it** → split on his single: Skizofrenia (three rows) →
  full-bleed stack Anxiety → split: Kemurungan, sebelum ni / sekarang ni → full-bleed stack: nilai perubahan →
  cepat-cepat dapatkan bantuan → profesional kesihatan mental → split: kawan-kawan, kenalan → cepat-cepat
  galakkan mereka, dapatkan rawatan → end card "Cepat-cepat dapatkan bantuan." with the three groups. The 01–03
  numbering is his own ("tiga kumpulan… Kriteria yang kedua… Yang ketiga"); the end card's three sub-lines are
  summaries. No video is drawn while a kinetic card is up (camera `off`), so a wipe frame cannot show.
- Full-bleed framing: he is turned further towards the host here than in Short 04, so the face lands at x 378 /
  368 (not 395 / 400) to keep his fringe clear of the side stack.
- `kit.captions(no_start=…)`: word ids that never open the second caption line (particles "ni, tu, je, pun, ke,
  pula", "laku" of *tingkah laku*, "minggu" of *2 minggu*). Words that start within a frame of a layout change
  are held to the change frame so a caption never shows one frame early in the old position.
- Face tracks: `face_dr0/1.json` (721.72–730.12 and 802.04–846.64 s), one `c.face_track()` each.
- Face retouch: `shorts/s05/retouch.sh`, 2307 face frames (two-shot, both singles, station window), landmarks
  on all; ≈2.2 s a frame, 1 h 30 min in five parts. The host's shots, the frames under the two kinetic cards
  and the end hold are left alone.
- Export: `exports/ASTROAWANI_SHORT_05.mp4`, 104.7 s, 1080×1920 @25. −14.0 LUFS, true peak −2.2 dBFS, music
  17.2 dB under voice, SFX +8 dB (`finish.sh … -17.5 D 5 8 -2.4`). Audio offset vs cut 0.00–0.05 ms at eleven
  points; frame pairs at seventeen switches (73, 114, 176, 257, 299, 355, 441, 902, 1609, 1664, 1741, 1861, 2037,
  2180, 2277, 2376, 2532) land on their cut frame.
- No thumbnail/description yet (not asked).

### Short 06 — session 7 (25 Dec 2026)

User: "Hasilkan video soalan seterusnya". The first question after the commercial break. Built with every standing
preference (no question number, word-by-word filler pass with whole words, SFX +8 dB, face retouch, music 17 dB
under the voice).

- Source: the break bumper runs ≈866–880 s; the host comes back at 881 and asks at 15:19–15:30 (only its core is
  used: "apakah faktor perubahan drastik secara mengejut itu"), answer 15:31–17:51. Camera changes (pts; source
  frames are pts×25): host single from 881 · 902.40 wide two-shot (22560) · 933.56 Dr Azren single (23339) ·
  **station wipe 25838–25860** into its split screen (25861–26751; Dr Azren's window at source x 110–604,
  y 206–854) · **station wipe 26752–26774** · 1071.00 Dr single (26775), the host answers "Betul-betul" at 1071.7.
  Points in the two-shot: host ≈ (1470, 440), Dr ≈ (476, 392) (he sits a little higher than before the break).
- Transcript: large-v3 on 878–1178 s (`edit/s06/`) → MMS_FA per island → `spec.py`. Cut: 70 ranges, 308 words,
  112.12 s + 3.4 s hold.
- Dropped: the host's lead-in ("jadi kita juga nak mengetahui sebenarnya") and his follow-up ("jadi adakah ia
  berkait rapat dengan emosi, tingkah laku, fizikal dan sebagainya, Doktor?"); Dr Azren's opener "Okay sebenarnya",
  "kita kata" ×2, "sebenarnya" ×2 (after *dia*, after *meningkat lah*), "selalu", "lah" ×9 (after *kumpulan*,
  *keturunan*, *terlarang*, *tertentu*, *penyakit mental tu*, *meningkat*, *unggun api*, *kewangan*, *masa lalu*),
  "macam" ×3 (before *genetik*, before the second *contohnya*, before *perumpamaan*), "yang saya katakan tadi tu",
  "beberapa persen" (he corrects himself to *beberapa peratus*), "And then" ×3, "of course" ×2, "dan lain-lain lagi
  lah", "apa" ×2, the repeat "pengambilan bahan terlarang" (the first one runs straight into "pun memang boleh
  dikaitkan…"), the false starts "a mas-" before *kanser* and "yang da-" before *Yang kedua adalah psikologikal*,
  a short sound between *individu* and *lain*, and the hesitation "a… a" before *bara api*. Kept: "dia" (several),
  "ni/tu", "je", "pun", "thyroid ke, kanser ke", "sebab daya tahan diri kita" (an elaboration, not a restart),
  "Ini adalah faktor psikologikal".
- Wording checks (timestamped MMS_FA letters, source vs cut): the host's "apakah" is run into "sebenarnya" (the
  range starts on the shared vowel at 920.44); "konflik keluarga" is spoken "ko–nnn–flik" with a drawn nasal (the
  aligner put the word start after the "ko", so the cut-in is pinned to 1029.65); "pembentukan … penyakit mental tu"
  is slurred to "pebetukan" in the source (large-v3 hears "bentukkan" on the cut and "pembentukan" on the source);
  "trauma" has a very soft onset in the source. Captions spell "kanser" (he says the English *cancer*),
  "personaliti", "dekat".
- Checks: `hear_cut.py` decodes every range to its intended words; large-v3 (no prompt) reads the intended text
  end to end on the assembled cut (plus its usual "Terima kasih kerana menonton" hallucination on the silent
  hold); `check_sync` worst lag 0.1 ms.
- Picture: hook title "Apakah faktor perubahan drastik secara mengejut itu?" → question card with one framed
  window (host out of the two-shot → Dr Azren out of the two-shot as the answer starts) → full-bleed on his single
  with the name lower-third and the stack (Dia bukanlah satu faktor je / hasil gabungan / beberapa faktor yang
  berinteraksi) → split: "Saya akan bahagikan kepada tiga kumpulan" with three numbered cards (only 01 gets its
  label, when he says it) → 01 Biologikal: benda yang dalaman kita; contohnya genetik; genetik ni keturunan →
  full-bleed stack 01 Genetik (kedua ibu bapa: skizofrenia / anak-anak: beberapa peratus faktor risiko / setiap
  penyakit mental ada peratusan dia) → split: yang kedua, pengambilan bahan terlarang → full-bleed stack: yang
  ketiga, masalah kesihatan (thyroid, kanser) → split: 02 Psikologikal (dalaman kita juga, psikologi diri kita;
  personaliti) → daya tahan diri kita, berbeza dengan individu lain; setiap orang berbeza → full-bleed stack:
  macam mana kita mengendalikan emosi / mengendali masalah / cara kita dibesarkan → split: the three cards again
  (01, 02 dimmed; 03 Sosial named, "faktor luaran") → full-bleed stack 03 Sosial (konflik rumah tangga yang
  berpanjangan / konflik keluarga / penderaan) → **kinetic card "masalah kewangan yang sangat teruk," (cut
  81.92–83.88): the first wipe plays under it** → the station split screen, only his window, framed
  (`aw_st`/`aw_st2`), panels below: persekitaran toksik di tempat kerja / tak ada support system yang cukup →
  Ketiga-tiga (Biologikal, Psikologikal, Sosial): boleh menyebabkan pembentukan sesuatu penyakit mental; risiko dia
  lagi meningkat → Perumpamaan: unggun api (genetik / perubahan kimia dekat otak) → Pencetus: masalah kewangan,
  trauma pada masa lalu → **kinetic card "bara api tu supaya menyala." (cut 110.28–112.2): the second wipe plays
  under it and under the end card** → end card "Hasil gabungan beberapa faktor." with the three groups. The 01–03
  numbering is his own ("tiga kumpulan… yang pertama… Yang kedua adalah psikologikal… yang ketiga adalah faktor
  sosial"); inside biologikal he also counts "yang kedua… yang ketiga" for bahan terlarang and masalah kesihatan,
  shown as "Yang kedua / Yang ketiga" under the 01 chip. The end card's three sub-lines are summaries.
- `storyboard.py` was assembled from the Short 05 storyboard's helper code plus new content; it stands alone.
  The end-card portrait is the AWANI one (`avatar_end.jpg` copied from `shorts/s05/comp/`; `prep.sh` writes the
  TV AlHijrah one).
- Face track: `face_dr0.json` (933.56–1033.50 s).
- Face retouch: `shorts/s06/retouch.sh`, 2610 face frames (two-shot, single, station window), landmarks on
  all; ≈2.2 s a frame, 1 h 40 min in six parts (`retouch/all.sh` runs them in turn). The host's question, the frames under the two kinetic cards and
  the end hold are left alone.
- Export: `exports/ASTROAWANI_SHORT_06.mp4`, 115.6 s, 1080×1920 @25. −14.0 LUFS, true peak −2.2 dBFS, music
  17.3 dB under voice, SFX +8 dB (`finish.sh … -17.5 D 5 8 -2.4`). Audio offset vs cut within 0.06 ms at twelve
  points; frame pairs at thirty-three switches (98, 143, 244, 325, 397, 519, 583, 674, 779, 875, 969, 1026, 1093,
  1166, 1237, 1362, 1450, 1547, 1635, 1723, 1838, 1890, 1978, 2048, 2097, 2208, 2271, 2356, 2424, 2508, 2591, 2670,
  2757) land on their cut frame; no wipe frame is visible.
- No thumbnail/description yet (not asked).

### Short 07 — session 8 (26 Dec 2026)

User: "Hasilkan short seterusnya". Built with every standing preference (no question number, word-by-word filler
pass with whole words, SFX +8 dB, face retouch, music 17.5 dB under the voice).

- Source: the host asks at 18:03–18:20; only the core is used ("adakah ketiadaan simptom … sudah mencukupi untuk
  menganggap seseorang itu pulih"). Answer 18:21–20:30. Camera changes (pts; source frames are pts×25): 1073.44
  wide two-shot · **1082.68 host single (27067)**, the whole kept question is on it · **1101.32 wide two-shot
  (27533)**, the answer's first words ("banyak elemen … jumpa dengan patient") · **1106.00 Dr Azren single
  (27650)** to the station wipe at 1232.84 (30821), which is after the answer, so no wipe and no station split
  screen fall inside this short. The station's name super replaces the strap text ≈1107.4–1113.6 (inside the strap
  area, which the layouts keep out of frame). Points: host in his single ≈ (925, 275), Dr in the two-shot ≈
  (478, 380).
- Transcript: large-v3 on 1072–1372 s (`edit/s07/`) → MMS_FA per island → `spec.py`. Cut: 59 ranges, 313 words,
  98.43 s + 3.4 s hold.
- Dropped: the host's lead-in ("jadi"), "kita nak mengetahui", "terhadap mungkin perubahan seseorang itu" and his
  whole second half ("ataupun doktor menilai … mengurus tekanan itu sendiri"); Dr Azren's opener "Okey
  sebenarnya", "lah" ×5 (after *elemen*, *observation*, *sewajarnya*, *motivation dia*, and in "dan lain-lain lagi
  lah"), the self-correction after *patient* ("pe- a pesakit ni, sesuatu pesakit ni"), "ya", "dari" (restart of
  *daripada*), "apa orang panggil" ×2, "and then"/"and" several, "history dia" (he repeats it as *sejarah dia*),
  the hesitation "e" before *tengok*, "sama ada apa yang", "apa semua tu", "kan" ×2, "boleh bagi petanda dekat
  saya" (the repeat before *bagi petanda dekat doktor*; its "boleh" is swallowed in the source), the repeated
  sentence "Kita bagi temu janji seterusnya", the repeat "simptom yang sebelum ni", the first "fokus" of "fokus,
  fokus dan juga", "of course". Kept: "Contohlah", "Itu satulah", "ni/tu", "nampak macam", "sama ada, adakah".
- Wording checks: "sesuatu" had to be hinted whole (a `suatu` hint cut inside the word); pins at *sudah*,
  *doktor akan tanya* (a "ya" before it), *kemurungan*/*rasa* (a "kan" between), *Yang kedua* (an "and" before),
  *Seterusnya* (an "of" after), *linkage tu* ("h" of history after), *semasa* (drawn tail), *nangis-nangis* (the
  final s is weak in the source and "apa" follows at once; the letter decode still reads "nangin").
  `NO_SHRINK` on D8 keeps "tengok pesakit tu depan-depan" in one range: it is soft speech and four micro-ranges
  decoded badly. Captions spell "patient" (he says "pesen"), "pesakit" (his clipped "sakit tu"), "affect",
  "motivation", "performance", "initiate", "linkage", "mental status examination", "by observation".
- Checks: `hear_cut.py` decodes every range to its intended words (weak letter decode on the soft D8 sentence;
  large-v3 reads it "maksudnya doktor akan tengok sakit tu depan-depan"); large-v3 (no prompt) reads the intended
  text end to end on the assembled cut (`verify.log`); `check_sync` worst lag 0.1 ms.
- Picture: hook title "Adakah ketiadaan simptom sudah mencukupi untuk menganggap seseorang itu pulih?" → question
  card with one framed window (host in his single, `aw_qhs` → Dr Azren out of the two-shot, `aw_qd`, as the answer
  starts) → twelve beats alternating full-bleed (stack right of him) and split (panel below), each alternating two
  framings on its jump cuts: full "Banyak elemen" (sit down dengan dia / satu hingga dua jam) + name lower-third →
  split "Sejarah dia": doktor akan tanya everything (masalah personal / bahan terlarang / waktu kecil) → full
  "Kaitkan" (perubahan-perubahan, benda-benda yang dia alami → menyebabkan simptom tersebut berlaku) → split
  "Penilaian": linkage, sejarah dia → mental status examination → tengok pesakit tu depan-depan → perubahan
  bentuk badan, by observation → full "By observation" (nangis-nangis: petanda kemurungan / pandang sekeliling,
  rasa curiga: petanda psikosis) → split "Ubat": ubat yang sewajarnya → appointment yang seterusnya → penilaian
  dari segi simptom yang sebelum ni → full "01 · Simptom" (rasa sedih yang berpanjangan / masih berlaku lagi /
  adakah ianya berkurang) → split "02 · Tidur" (Yang kedua, keupayaan dia untuk tidur; gangguan tidur) → full
  "02 · Tidur" (kerap terjaga malam / initiate tidur / performance tidur) → split "03 · Fokus" (fokus, motivation;
  tugas-tugasan harian) → full "04 · Fungsi" (menguruskan tekanan di tempat kerja / rutin harian di rumah) → split
  "05 · Hubungan" (the five as small cards, the fifth lit; hubungan dia dengan orang lain) → end card "Banyak
  elemen yang doktor tengok." with the five. **Only "satu" ("Itu satulah") and "Yang kedua" are his own counts;
  03–05 are my labels** (he says "Yang seterusnya… Seterusnya…" and gives no ordinal for hubungan). The end
  card's sub-lines are summaries.
- `storyboard.py` was assembled from the Short 06 storyboard's helper code plus new content; it stands alone.
  End-card portrait: the AWANI one (`avatar_end.jpg` copied from `shorts/s05/comp/`).
- Face track: `face_dr0.json` (1106.00–1230.40 s, 622/622 detected).
- Face retouch: `shorts/s07/retouch.sh`, 2359 face frames (two-shot + single), landmarks on all; 72 min in six
  parts. The host's question and the end hold are left alone.
- Export: `exports/ASTROAWANI_SHORT_07.mp4`, 101.9 s, 1080×1920 @25, 2545 frames. −14.0 LUFS, peak −2.1 dBFS,
  music 17.5 dB under voice, SFX +8 dB, 91 cues (`finish.sh … -17.5 D 5 8 -2.4`). Audio offset vs cut within
  0.04 ms at twelve points; frame pairs at twenty-eight switches (28, 102, 190, 287, 370, 482, 663, 736, 829, 910,
  954, 1036, 1155, 1232, 1308, 1386, 1494, 1621, 1700, 1804, 1868, 1930, 2003, 2055, 2203, 2267, 2382, 2459) land
  on their cut frame.
- No thumbnail/description yet (not asked).

### Short 08 — session 9 (26 Dec 2026)

User: "Hasilkan shorts yg seterusnya". Built with every standing preference (no question number, word-by-word filler
pass with whole words, SFX +8 dB, face retouch, music 17.5 dB under the voice).

- Source: after the station wipe (1232.84–1233.76) the host asks at 20:34–21:06, all of it on the wide two-shot
  (1233.76–1268.68). Kept: one line of context and the core, "episod kemurungan dia, keresahan kembali berulang. /
  kenapa perkara sedemikian kembali berulang kepada mereka" (two parts of his question joined, 5.4 s). Answer
  21:07–23:00. Camera (pts; source frames are pts×25): **1268.68 Dr Azren single (31717)**, inside "…panggil
  sebagai relapse", to 1381.60 (34540, two-shot, after the answer). No station wipe or split screen falls inside
  this short. The station's name super replaces the strap text ≈1286–1291 (strap area, out of frame). Points in the
  two-shot: host ≈ (1465, 428), Dr ≈ (436, 362).
- Transcript: large-v3 on 1226–1629 s (`edit/s08/`, runs to the end of the recording) → MMS_FA per island →
  `spec.py`. Cut: 57 ranges, 297 words, 87.12 s + 3.4 s hold.
- Dropped: the host's lead-in, "mungkin", "dan sebagainya", "jadi", the middle of his question and "tetapi"; Dr
  Azren's opener "Okey sebenarnya", "lah" ×6 (after *relapse*, the drawn one after *gila*, *remaja*, *stop ubat*,
  *semula*, and "lah kan" after *ubat*), the restart "antara faktor dia", "of course", "macam tadilah saya kata
  kalau", "apa orang panggil" ×2, "and yang" before *Seterusnya*, "kan" after *berikan*, "yang katakan macam",
  "ataupun", the slip "certain" before *especially*, "tak apa sebenarnya" after *tak payah MC* (slurred into
  "sebenarnya"), the restart "yang ambil bahan" before *penggunaan bahan terlarang*, "sebenarnya" ×2 (after *boleh
  jadi juga* and at the very end), a doubled "yang" after *faktor-faktor*. Kept: "tau" in "faktor dia banyak tau
  yang menyebabkan" (tau + yang are 0.08 s each and run together), "ni/tu", "pun", "je", "dah".
- Wording checks: "sekarang" really runs to 1275.50 and "Tapi" is a soft word at 1275.54–1275.65 (the first islands
  split inside "sekarang"); pins at *Tapi*, *Kadang-kadang* (×2: after "kalau", and after *memahami* with no dip
  between), *Seterusnya* (drops "and yang"), *kadang-kadang,* / *especially* (drops "certain"), *gila.* / *Takut*
  (drops the drawn "lah"), *faktor-faktor* and *dulu.*; `NO_SHRINK` keeps his own pauses after *rumah* and *Tapi*.
  Captions spell "relapse", "support system", "patient" (he says "pesen"), "psikiatri", "especially", "explore",
  "MC", and "Kadang-kadang" where he says "kekadang".
- Checks: `hear_cut.py` decodes every range to its intended words ("Tapi" decodes weakly: it is soft in the source,
  large-v3 reads "Tapi at the certain point of time"); large-v3 (no prompt) reads the intended text end to end on
  the assembled cut (`verify.log`; it hears "terkanan" for *tekanan* and "mengandung ada je ni" for *mengada-ngada
  je ni*, both his own pronunciation in the source); `check_sync` worst lag 0.1 ms.
- **Sensitive lines** ("rasa macam dah tak nak hidup dah / nak mengakhiri riwayat dia / nak cederakan orang lain",
  0:20–0:26): his own words, kept in the voice and in the captions without highlight colours; no graphic repeats
  them and no SFX cue lands on them (the first build listed them as three panel rows; removed). No helpline, per
  the standing preference.
- Picture: hook title "Kenapa perkara sedemikian kembali berulang?" → question card with one framed window (host
  out of the two-shot, `aw_qh` → Dr Azren out of the two-shot, `aw_qd`, for the answer's first words) → ten beats
  alternating full-bleed (stack right of him) and split (panel below), each alternating two framings on its jump
  cuts: full "Gejala berulang" (Relapse / simptom pernah alami, dah tak ada / at a certain point of time, berlaku
  balik) + name lower-third → split "Bila berlaku balik" (ada kes juga yang saya pernah jumpa / berlaku lagi teruk
  daripada sebelum ni / sampai tahap macam tu pun saya pernah jumpa) → full "Kes macam ni" (datang balik / doktor
  yang merawat, profesional kesihatan mental / beberapa soalan) → split "Yang pertama" (faktor dia banyak / tidak
  patuh kepada rawatan ubat / rasa dah okey / persepsi negatif) → full "Persepsi negatif" (takut bergantung / "aku
  ni gila" / perspektif macam tu) → split "Seterusnya" (support system / patuh dengan rawatan / tekanan daripada
  ibu bapa) → full "Ibu bapa" (suruh stop ubat / "kau tak gila pun" / sampai tahap macam tu) → split "Tempat
  kerja" (bos yang tidak memahami / memerlukan MC) → full "Bila bagi MC" ("mengada-ngada je ni" / simptom relapse
  berlaku semula) → split "Ada juga" (the three factors as small cards, the third lit; penggunaan bahan terlarang;
  faktor-faktor yang selalunya saya akan explore dulu) → end card "Faktor dia banyak." with the three. **Only
  "Yang pertama" and "Seterusnya" are his own counts; the end card's 01–03 are my labels** and its sub-lines are
  summaries.
- `storyboard.py` was assembled from the Short 07 storyboard's helper code plus new content; it stands alone.
  End-card portrait: the AWANI one (copied from `shorts/s05/comp/` **after** prep.sh, which copies the TV AlHijrah
  one). prep.sh was still upscaling when the first snapshots ran (38 undrawn video frames): wait for its "exit 0".
- Face track: `face_dr0.json` (1268.68–1379.80 s, 556/556 detected).
- Face retouch: `shorts/s08/retouch.sh`, 2042 face frames (two-shot + single), landmarks on all; 60 min in five
  parts. The host's question and the end hold are left alone.
- Export: `exports/ASTROAWANI_SHORT_08.mp4`, 90.6 s, 1080×1920 @25, 2263 frames. −14.0 LUFS, peak −2.2 dBFS,
  music 17.6 dB under voice, SFX +8 dB, 73 cues (`finish.sh … -17.5 D 5 8 -2.4`). Audio offset vs cut within
  0.05 ms at twelve points; frame pairs at twenty-seven switches (28, 136, 177, 290, 379, 509, 573, 695, 775, 876,
  941, 1012, 1078, 1157, 1234, 1306, 1347, 1457, 1560, 1630, 1706, 1782, 1890, 1977, 2038, 2107, 2178) land on
  their cut frame.
- No thumbnail/description yet (not asked).

### Short 08 — session 10 (27 Dec 2026): user QC

User: "Buang ayat 0.20-0.27. End card ganti dgn tulis faktor2 relapse yang lain. 1. Tidak konsisten dengan rawatan
2. Stressor yang berlebihan dan berpanjang (masalah rumah tangga, masalah kewangan, buli) 3. Tidak tahu mengendali
emosi dengan baik".

- Cut: islands D4–D7 (1284.4–1294.0, "Sampai tahap mungkin dia rasa macam dah tak nak hidup dah … Sampai tahap macam
  tu pun saya pernah jumpa.") removed from `spec.py`; "…lagi teruk daripada sebelum ni." now runs straight into
  "Kalau kes macam ni, saya akan minta dia datang balik". 53 ranges, 266 words, 79.68 s. `TAIL_HOLD` 3.4 → 6.0 s so
  the longer end card can be read. `hear_cut.py` and large-v3 (`verify.log`) read the join cleanly; `check_sync`
  worst lag 0.1 ms.
- Storyboard: the "Bila berlaku balik" panel loses its last line; **end card is now the user's own text**, not
  words from the interview: chip "Relapse", title "Faktor-faktor yang lain.", 01 "Tidak konsisten dengan rawatan",
  02 "Stressor yang berlebihan dan berpanjangan" + "masalah rumah tangga, masalah kewangan, buli", 03 "Tidak tahu
  mengendalikan emosi dengan baik"; credit line reads "Video: AWANI Pagi · Astro AWANI". Two spellings completed by
  me (user wrote "berpanjang", "mengendali"); told the user.
- Retouch: re-run on the new cut from the cache (1856 face frames, 5 min; the first pass's parts are in
  `retouch_v1/`).
- Export (replaces the first): `exports/ASTROAWANI_SHORT_08.mp4`, 85.7 s, 2142 frames. −14.0 LUFS, peak −1.8 dBFS,
  music 17.5 dB under voice, 72 cues. Audio offset vs cut within 0.06 ms at twelve points; frame pairs at
  twenty-five switches (28, 136, 177, 290, 379, 509, 589, 690, 755, 826, 892, 971, 1048, 1120, 1161, 1271, 1374,
  1444, 1520, 1596, 1704, 1791, 1852, 1921, 1992) land on their cut frame.

### Short 08 — thumbnail + description (29 Dec 2026)

User: "Hasilkan thumbnail dan descirption ringkas".

- Thumbnail: `shorts/s08/thumb/thumb.html` (the Short 04 page with a new still and text) → `exports/
  ASTROAWANI_SHORT_08_thumbnail.png/.jpg`, 1080×1920. Still: retouched cut frame 842 (0:33, face towards the camera,
  left hand raised at the chest). Text: "Kenapa gejala kembali berulang?" + box "3 faktor relapse: rawatan ubat ·
  support system · bahan terlarang" (the three he names in the video, not the end card's three).
- Description: `exports/ASTROAWANI_SHORT_08_description.txt`, hook question first, his own wording, closing line
  "Petikan temu bual AWANI Pagi, Astro AWANI.", hashtags #spreadpositivity #kesihatanmental #mentalhealth #psikiatri
  #relapse. Nothing scheduled.

### Short 08 publishing (Metricool) — scheduled 29 Dec 2026 12:23 MYT

User: "Upload shorts 8 di brand dr azren skrg. Fb, youtube, tt, ig, threads".

- Blocked on the same limit as Short 02: the Drive connector refuses uploads over ~7 MB (the MP4 is 77 MB), also with
  a file reference. Not on the user's Drive yet (searched). Asked the user to upload `ASTROAWANI_SHORT_08.mp4`.
- Ready: thumbnail on Drive (klinikdrazren), link sharing on:
  `https://drive.google.com/file/d/1V54NOzR_qM9vZZd2Jqwkwf3_PFBBQa_R/view?usp=drivesdk`. Brand "Dr Azren | Spread
  Positivity" (blogId 7812551) has Facebook, Instagram (fakrulazren), Threads, TikTok (drazrennotes) and YouTube
  connected. Text: the short description in `exports/ASTROAWANI_SHORT_08_description.txt`.
- When the MP4 is there: share it anyone-with-link, then two posts a few minutes ahead, as for TV AlHijrah Short 03
  (FB Reel + YouTube Short + TikTok + Threads in one, Instagram Reel in a second), thumbnail as cover.

- 12:15 MYT: the user uploaded the MP4 to their other Drive (fakrulazren, file id `1-vL-UBXLo2_GVa8VRDD-arzJR1ANQOe2`,
  77,385,745 bytes = the v2 export, already anyone-with-link). Two posts created for 12:23 MYT ("skrg"): FB Reel +
  YouTube Short + TikTok + Threads (id 491399981) and Instagram Reel (id 491400433), thumbnail as cover, text = the
  short description with the five hashtags. YouTube title "Kenapa gejala penyakit mental kembali berulang? | Dr Azren,
  Doktor Psikiatri"; FB/TikTok title without the byline.
- `ASTROAWANI_SHORT_02.mp4` is on the same Drive now (id `1dE99blnGmfYVEOsW9ckeHQ6LOglYwGlR`, anyone-with-link): the
  IG Reel the user asked for on 24 Dec can go out; asked when, so two Reels do not land minutes apart.

- Result (checked 12:34 MYT): Facebook Reel published (`facebook.com/reel/3549064185280690`), TikTok published
  (`tiktok.com/@drazrennotes/video/7724577011758386484`), Instagram Reel published (`instagram.com/reel/DhhNeejtUrF/`).
  Threads failed first time ("Media container not created by unknown cause"): the text was ~540 characters and
  Threads allows 500. The user shortened the text of my retry post in Metricool and it published 12:27
  (`threads.com/@fakrulazren/post/DhhN7vJTbPw`). **For Threads keep the text under 500 characters** (hook + credit
  line + hashtags), as a separate post from the other networks.
- YouTube failed twice (12:23, 12:31): "Quota exceeded … 'Video Uploads per day'" on Metricool's Google project,
  not the channel. The quota resets at midnight Pacific (16:00 MYT), so a third YouTube-only post is scheduled for
  16:20 MYT (id 491419907). If it fails again, the user uploads directly in YouTube.

- 16:30 MYT check: the third YouTube attempt (16:20, id 491419907) published: `youtube.com/shorts/-kaFcdsPRq0`.
  Short 08 is now live on all five networks. Waiting until the quota reset worked; no change to the post was needed.

### Short 02 publishing (Metricool) — scheduled 29 Dec 2026 20:00 MYT

User (15:30 MYT): "Post shorts 2 hari ini di TT, FB, Threads, youtube" (no Instagram this time, no time given).

- 20:00 MYT chosen: Short 08 went out at 12:23 the same day, and YouTube's daily upload quota on Metricool's side
  only resets around 16:00 MYT. Video from the user's Drive (fakrulazren, id `1dE99blnGmfYVEOsW9ckeHQ6LOglYwGlR`,
  81,672,738 bytes = the local export), thumbnail `15kU8hr-K3Fjwa52373QkYi1ubSLKFSGc` as cover.
- Post 491576265: FB Reel + TikTok + YouTube Short, the short description with five hashtags; YouTube title "Pulih
  dari penyakit mental: 3 istilah yang berbeza | Dr Azren, Doktor Psikiatri", FB/TikTok title without the byline.
- Post 491576448: Threads, short text (hook + credit line + hashtags, under 500 characters).
- Check-in scheduled for 20:12 MYT. Instagram not posted for Short 02 (not in this request).

- 20:12 MYT check (Short 02): Facebook Reel published (`facebook.com/reel/4729327987351588`), YouTube Short published
  (`youtube.com/shorts/4ovIpAVOoFE`), Threads published (`threads.com/@fakrulazren/post/DhiCRFosch_`). TikTok shows
  "AWAITING_CONFIRMATION · Published:7724695508212369426", the same interim state Short 08 showed a few minutes before
  its public link appeared; not re-checked after that. Instagram was not part of this request.

## Outstanding

- User QC of Short 01 (second version) and Shorts 02–08. Shorts 01, 03, 05, 06 and 07 have no
  thumbnail/description yet; Short 04's and Short 08's are made but nothing is scheduled.
- Short 02 Instagram Reel: still waiting for the user to put `ASTROAWANI_SHORT_02.mp4` on Drive (see above).
- Next question: the host asks at 23:00–23:34 (1380.3–1414 s, two-shot then his single from 1389.20) "sejauh mana
  pentingnya support system…"; Dr Azren answers from ≈1414.5 s, his single starts at 1417.76 (two-shot again
  1510.92–1524.00 and from 1537.36; host single 1561.72; closing ≈1619). `edit/s08/` (large-v3) covers 1226 s to
  the end of the recording, so that short needs no new transcription.
