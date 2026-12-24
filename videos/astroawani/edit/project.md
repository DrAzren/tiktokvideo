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
| 01 | Apakah sebenarnya yang dimaksudkan dengan penyakit mental? (banyak jenis → persepsi gila/ganas/tidak waras → kelompok: psikosis, gangguan mood, anxiety → dimensi lain → ada yang perlu pemantauan jangka panjang, ada yang tak perlukan ubat) | 01:30–03:12 | 1:21 | **built, with user for QC** |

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

## Outstanding

- User QC of Short 01 (second version); thumbnail, description and scheduling not requested yet.
- Further questions of this interview not segmented yet (only the first 12 min transcribed with the medium model).
