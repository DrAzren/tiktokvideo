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

**User approved "OK 147"** (10 MAGI-2 clips + music).

## Session 1 (continued) — build

**Spent (Higgsfield):** 10 × MAGI-2 9:16 1080p 5 s no-audio = 125 + ElevenLabs Music v2.5 150 s = 21.8 → **≈147 credits**,
as quoted. No regenerations (all 10 clips usable first time; the teacher clip took 30+ min to come back).

**Pipeline**
- `relight.py` → `edit/relit.mp4` → `tools/render_edl.py` → `edit/cut.mp4` (63 ranges, 2:29.7). `check_sync`: worst lag 0.1 ms.
- Voice: `tools/enhance_speech.py` → `edit/voice.wav` (−14.0 LUFS; cross-correlation vs the cut: ≤ 0.8 ms).
- Graphics + captions in ONE composition: `graphics/build.py` → `graphics/public/index.html` → `graphics/output.mp4`.
  - Shot list (42 shots) keyed to phrases in `cut_words.json`: hook B-roll + title (SOALAN SPM / BOCOR. / KENA ULANG),
    speaker layouts `L`/`R` (head slides aside, ink panel with big kinetic captions), `B`/`B2`/`P`/`P2` (wide / push-in,
    captions at the bottom, headroom graphics), 10 B-roll inserts with kinetic labels and an "Ilustrasi AI" tag,
    4 MG scenes (Kronologi, self-talk bubbles, Beban cikgu, Keputusan ≠ nilai diri), 4 stingers (01 Pelajar, 02 Ibu bapa,
    03 Cikgu, Apa kita boleh buat), sweep wipes, red flash + caution tape on "bocor", punch-ins on internal jump cuts.
  - Captions: `graphics/captions.py` (display script mapped 1:1 on the cut words, ~200 pages). Side = Anton caps +
    Instrument Serif italic emphasis in yellow; bottom = Anton white with ink stroke, emphasis yellow.
  - Palette INK #0B0B0F / PAPER #F4EDE0 / RED #E5262B / YELLOW #FFD60A; Anton, Plus Jakarta Sans, Instrument Serif.
- Audio: `graphics/sfx.py` synthesizes whoosh / hit / boom / tick / pop from the events `build.py` emits;
  `assemble.sh` = voice + SFX (−8 dB) + music bed (−18 LUFS, sidechain-ducked) → two-pass loudnorm.

**On-screen facts are exactly as spoken and NOT independently verified:** 1 Dis (KPM sahkan siasatan), 2 Dis (Lembaga
Peperiksaan umum subjek terjejas), 6 subjek: Matematik, Sejarah, Biologi, Perniagaan, Sains, Fizik.

**Final:** `final.mp4` — 1080×1920 @ 30, 2:29.7 (4490 frames), H.264 + AAC 192k, 147 MB. Measured: **−14.0 LUFS,
true peak −1.4 dBTP**, LRA 1.6; music sits 17.8 dB under the voice. Voice in the final vs the cut: +4.3 to +4.9 ms (tolerance 25 ms).
62 cut points checked for clicks (none). Frames sampled from the final at 60 moments (contact sheets in `edit/verify/`).
Second render pass fixed: BURNOUT / VALID stamps held longer (the two following lines became push-ins instead of
left-panel shots), thesis "MENTAL" highlight visible before stinger 01, end card holds to the last frame.

**Outstanding / ideas:** user to switch on TikTok's "AI-generated" label (B-roll is AI); user review of pacing, caption
wording and music level (cannot be judged by ear here); a licensed TikTok sound can replace the bed if preferred.

## Session 2 — cover + caption
- `thumb/make_thumb.py` → `thumb/cover.png` / `cover.jpg` (1080×1920; title, question strip and face all inside the
  centre 3:4 that the profile grid shows). Speaker still from the cut at 139.2 s, hall B-roll as panel texture.
- TikTok description drafted in chat (short, 7 hashtags).

## Session 3 — scheduled in Metricool
- Brand "Dr Azren | Spread Positivity" (blogId 7812551): one post to TikTok + Facebook (video POST, 149.7 s is over
  the 90 s Reel limit) + Threads, **Thu 3 Dec 2026 18:00 Asia/Kuala_Lumpur** (best-time slot; the user gave no time).
  Post id 452058781. Caption = the user's own text; TikTok title = its first sentence (Metricool requires one);
  `isAigc: true` on TikTok.
- Media route: the Drive connector refuses uploads over 10 MB, so `final.mp4` and `thumb/cover.jpg` went to the
  user's Higgsfield storage (`media_upload` → presigned PUT with `If-None-Match: *` → `media_confirm`); Metricool
  copied both to its own storage when the post was created.
- Custom cover: applied by Metricool on Facebook and on TikTok Business accounts only (ignored on personal);
  Threads has no custom video cover.
