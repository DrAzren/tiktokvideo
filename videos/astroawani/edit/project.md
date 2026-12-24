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

## Outstanding

- User QC of Short 01 (second version), Short 02 and Short 03. Shorts 01 and 03 have no thumbnail/description yet.
- Short 02 Instagram Reel: still waiting for the user to put `ASTROAWANI_SHORT_02.mp4` on Drive (see above).
- Questions after 07:51 not segmented yet (the next one starts at 07:52, "Bercakap mengenai pemulihan …")
- (old note) Questions after 05:26 not segmented yet (only the first 12 min transcribed with the medium model).
