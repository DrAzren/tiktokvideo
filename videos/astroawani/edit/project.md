# Astro AWANI (AWANI Pagi) interview → premium educational shorts

Source: "AWANI Pagi" (Astro AWANI), Dr Azren as studio guest (super: "DR FAKRUL AZREN AZHAR · Doktor Psikiatri &
Pengarah Klinik Nissa"), host Ikhwan Zafran. 27:09, 1920×1080 @ **25 fps**, `raw/interview.mp4` (user's Google
Drive, link-shared). Same brief and standing preferences as `videos/tvalhijrah/edit/project.md`: one host question
+ his answer per short, no fabricated words, every filler out and every word whole, no helplines, question card
without a "Dijawab oleh" row, music ≈17 dB under the voice, no credits spent without asking.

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

## Outstanding

- User QC of Short 01; thumbnail, description and scheduling not requested yet.
- Further questions of this interview not segmented yet (only the first 12 min transcribed with the medium model).
