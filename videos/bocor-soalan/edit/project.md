# Kesan kesihatan mental — kes kebocoran soalan SPM — edit notes

Source: `raw/raw.mov` (Google Photos share, 2:59, 1080×1920 @ 30, HEVC, single take, Malay/Manglish).
Deliverable: `final.mp4`, 1080×1920 @ 30 for TikTok, ~2:30.

## Session 1 — 2026-12-03

**Ask:** strong hook, heavy motion graphics, AI B-roll with Higgsfield MAGI-2 1080p (save credits), motion-graphic
transitions, suspense music; quote credits before generating. Then: fix the shadow on the forehead, enhance
the voice, remove every filler / pause / repeated sentence, captions that move (left / right / bottom) with
animated type, and camera motion on the speaker (zoom in/out, pan).

**Done so far (no credits spent)**
- Transcript: faster-whisper `medium` (ms) → corrected text → MMS_FA forced alignment in 8 islands (`align.py`,
  scores 0.50–0.92). English words are spelled phonetically for the aligner (of kos, stei ap, stadi, velyu…).
- Cut list (`build_edl.py` → `edl.json`, not rendered yet): 63 ranges, 2:59 → 2:28. Dropped: 3× "of course",
  "dan" before "yang kedua", doubled "hari", the repeat "jangan hadap ini alone", every pause > 0.26 s,
  drawn-out word tails capped at 0.22 s.
- Lighting: `relight.py` — Haar face track + skin mask, low-frequency skin illumination pulled up to the cheek
  level above the eye line (forehead luma ~96 → ~126; hair unchanged). Output `edit/relit.mp4` is the EDL source.
- Audio measured: −16.6 LUFS, peak +0.2 dBFS (source is clipped in places).

**Quoted (Higgsfield, balance 8,356):** MAGI-2 9:16 1080p no-audio = 2.5 credits/s (5 s = 12.5, 4 s = 10);
ElevenLabs Music v2.5 150 s instrumental = 21.8. Recommended 10 × 5 s + music ≈ 147; budget option 8 × 4 s
+ synthesized bed = 80.

**Outstanding:** user OK on the credit spend and plan → render cut, voice chain, graphics, captions, music.
