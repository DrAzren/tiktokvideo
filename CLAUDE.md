# TikTok Video Studio

This repo is a conversation-driven editing studio. The user drops a raw video in,
and Claude runs the full pipeline: **transcribe → cut fillers/dead air → grade →
motion graphics → captions → final render**, checking its own output before
showing it.

Everything is built from two vendored skill sets in `.claude/skills/` (see
`.claude/skills/VENDORED.md`; refresh with `scripts/sync-skills.sh`, never hand-edit them):

| Stage | Skill | Why |
|---|---|---|
| Cut, filler removal, grade, EDL render | `video-use` | Word-level transcript → EDL → per-segment render with 30ms fades |
| Motion graphics over the talking head | `talking-head-recut` | Kinetic titles, lower-thirds, callouts, PiP synced to the transcript |
| Captions (TikTok-style) | `embedded-captions` (+ `captions-overlay`) | 35 caption styles, incl. cinematic "behind the subject" |
| Standalone graphics (hook card, stat, logo sting, CTA) | `motion-graphics` | Short design-led HTML/GSAP clips, MP4 or transparent overlay |
| Anything custom / longer | `general-video` | Freeform HyperFrames composition |
| Music, SFX, voice, LUTs | `media-use`, `hyperframes-audio` | Source assets, then mix/duck under speech |
| Framework reference | `hyperframes`, `hyperframes-core`, `-cli`, `-animation`, `-keyframes`, `-creative`, `-registry`, `motion-doctrine`, `cut-the-curve`, `seam-craft` | Load on demand when writing compositions |

`hyperframes` (router) mentions other workflows (product-launch-video, faceless-explainer,
music-to-video, …) that are not vendored here; install one with
`npx hyperframes skills update <name>` only if the user actually needs it.

## Setup (per container)

```bash
scripts/setup.sh          # ffmpeg, .venv with video-use deps, hyperframes CLI check, .env
scripts/setup.sh --captions --reframe   # + forced alignment, built hyperframes checkout, face tracking
```

- Use `.venv/bin/python` for every video-use helper.
- `faster-whisper` with a newer PyAV fails on file paths (`metadata_errors`); `tools/transcribe_fw.py` feeds it
  16 kHz WAV samples instead, so always hand it the extracted `audio.wav`.
- HyperFrames runs via `npx --yes hyperframes …` (needs Node 22+). `embedded-captions` additionally
  needs a **built checkout**: `scripts/setup.sh --captions` clones + builds it at `~/hyperframes`.
  Export before any HyperFrames render/snapshot/caption script:
  ```bash
  export HYPERFRAMES_ROOT=~/hyperframes
  export HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium_headless_shell  # cloud container (older images: chromium_headless_shell-*/chrome-linux/headless_shell)
  export PUPPETEER_EXECUTABLE_PATH=~/bin/headless_shell_nosandbox   # root needs --no-sandbox
  ```
- `ELEVENLABS_API_KEY` in `.env` (repo root) enables Scribe transcription. If it's
  missing, ask the user once for it; if they decline, use the Whisper fallback below.
  Never echo or commit the key.
- Skip the "keep this skill fresh — run `npx hyperframes skills update`" prompts at the top
  of the vendored hyperframes skills; this repo pins them via `scripts/sync-skills.sh`.

## Project layout

One folder per video under `videos/`. Footage and renders are git-ignored; only
`project.md` and `edl.json` are committed.

```
videos/<project>/
├── raw/                 ← user's source file(s), never modified
├── edit/                ← video-use working dir (its Hard Rule 12)
│   ├── transcripts/  takes_packed.md  edl.json  project.md  verify/
│   └── cut.mp4          ← stage-1 output: cut + graded, NO captions/overlays
├── graphics/            ← talking-head-recut / motion-graphics work dir
├── captions/            ← embedded-captions work dir
└── final.mp4
```

The hyperframes skills default their work dir to `videos/<basename>`; override it to
the `graphics/` or `captions/` subfolder above so projects don't collide.

## The pipeline

Follow the vendored SKILL.md for each stage — this section only says how they chain.
Default target is **1080×1920 @ 30fps vertical** unless the source or the user says otherwise.

### 0. Intake
- Move/copy the raw file into `videos/<project>/raw/`. `ffprobe` it (duration, res, fps, orientation, audio tracks).
- If `edit/project.md` exists, summarize the last session in one sentence and ask whether to continue.

### 1. Transcribe (video-use)
- With Scribe: `.venv/bin/python .claude/skills/video-use/helpers/transcribe.py videos/<p>/raw/<file> --edit-dir videos/<p>/edit`
- Whisper fallback (no key; weaker on "um/uh" because Whisper normalizes fillers):
  ```bash
  ffmpeg -i videos/<p>/raw/<file> -vn -ac 1 -ar 16000 videos/<p>/edit/audio.wav
  # any language (detect first); prompts fillers so Whisper keeps them:
  .venv/bin/python tools/transcribe_fw.py videos/<p>/edit/audio.wav --edit-dir videos/<p>/edit --name <file-stem> --language ms --model medium
  # English-only alternative: npx hyperframes transcribe … --model small.en, then tools/whisper_to_scribe.py
  ```
  `hyperframes transcribe` only ships English models + large-v3 — never use `*.en` on non-English speech.
  Tell the user filler detection is reduced, and lean harder on `timeline_view` + silence gaps.
- **Whisper word times drift 0.1–0.9s** (they swallow pauses). Before cutting, forced-align the
  corrected text with torchaudio MMS_FA (multilingual, ~20ms edges) per speech island, testing
  alternative wordings and keeping the best-scoring one — see `videos/ward-psikiatri/edit/align.py`
  + `build_edl.py` for the worked pattern (edges snapped to the energy envelope, tight pairs cut at
  the energy minimum, '*' for unknown sounds). Check every edge with an envelope plot before rendering.
- **Short sound bursts between words are not always breaths.** Ask large-v3 about any ambiguous
  burst *without* an initial prompt (a vocabulary prompt biases it) before cutting it.
- Then `pack_transcripts.py --edit-dir videos/<p>/edit` → read `takes_packed.md`.

### 2. Strategy (stop and confirm)
Malay/Manglish speakers also pad with words, not just sounds: "dia", "dah", "ke apa", "kat sini",
"sebenarnya", "itu", "lah", repeated questions. Voiced "mmm"/drawn vowels also hide in gaps under
0.45s, which a pause-shrink never catches. List both to the user, then drop them word by word and
force-cut them (`DROP`/`HESITATE` in `videos/ward-psikiatri/edit/build_edl.py`) rather than trusting
silence detection. The first pass of this project missed them and the user heard it.
Pre-scan for fillers ("um", "uh", "like", "you know", false starts, repeated phrases,
retakes) and dead air. Propose in 4–8 sentences: what gets cut, target length, hook,
grade, the motion-graphics plan (which cards at which lines), caption style, music/SFX.
**Wait for the user's OK** before cutting (video-use Hard Rule 11). Propose a palette/font
if the user hasn't given a brand.

### 3. Cut + grade (video-use)
- Write `edit/edl.json`: cut every filler/false start/dead gap, snap to word boundaries, pad 30–200ms (tighter for TikTok pace).
- Leave `overlays` empty and omit `subtitles` — graphics and captions happen in HyperFrames.
- Render with **`tools/render_edl.py edit/edl.json -o edit/cut.mp4`**, not video-use's `render.py`:
  render.py's per-segment AAC + `-c copy` concat drifts the audio ~21ms later per cut (measured
  ~0.6s by 2 min). render_edl.py joins A/V in one concat filter, supports per-range `"zoom"`
  punch-ins (alternate 1.0/1.08 around `"zoom_focus"` to disguise jump cuts), writes a dense GOP.
- **Always** run `tools/check_sync.py edit/edl.json edit/cut.mp4` (fails if any range lags >25ms).
- Self-eval with `timeline_view.py` on `cut.mp4` at every cut boundary (max 3 passes), per video-use step 7.

### 4. Motion graphics (talking-head-recut, optionally motion-graphics)
- Input: `edit/cut.mp4`. Work dir: `videos/<p>/graphics/`. Don't re-transcribe: map the aligned
  source words through the EDL (exact output times) and time cards from those — see
  `videos/ward-psikiatri/edit/map_words.py` and `graphics/build_graphics.py` (cards authored against
  a word list re-map themselves when the cut changes).
- **Layout for vertical talking heads:** measure where the face sits first. Text goes in the headroom
  above the head (cards) and in a one-line band just above the hair (captions); the bottom ~20% is
  TikTok UI. Snapshot every card at its fully-built moment and fix overlap/clipping before rendering.
- For standalone pieces (intro hook card, stat count-up, CTA end card), build each with `motion-graphics` in its own folder under `graphics/`. When there are several, spawn them as parallel sub-agents (video-use Hard Rule 10).
- **Full-screen inserts (B-roll / motion-graphic cutaways)** go in the same composition as a top layer
  (picture only; the voice keeps running, and captions still land on top in stage 5). Anchor them to phrases
  in `cut_words.json` and keep them out of any matted behind-the-subject caption window. See
  `videos/ward-psikiatri/graphics/inserts.py`. Animate an inner wrapper, never the `.clip` element
  itself (lint `gsap_animates_clip_element`: the framework owns clip visibility). Drop card pages
  that an insert repeats.
- **AI B-roll without a video-model key:** Canva `generate-image` (9:16) returns only a thumbnail. For full
  resolution, `create-design` → `read-design open_transaction` → `edit-design` `add_page` 1080×1920 +
  `insert_fill` per image → commit → `export-design` png 1080×1920. Animate stills with a cubic Ken Burns,
  tag them "Ilustrasi AI"/"AI illustration", and tell the user to switch on TikTok's AI-generated label.
- Output: `graphics/output.mp4`.

### 4b. 16:9 YouTube version from vertical footage (worked example: `videos/ward-psikiatri/yt/`)
- Matte the speaker on every frame, then build one 1920×1080 composition. The speaker
  (transparent WebM) moves L/R/C between layouts, with graphics panels opposite and backgrounds per
  chapter. Hero words go between the background and the speaker, so they read as behind the head for
  free. Feather the outer ~110 px of the source frame (CSS mask) so its edge doesn't slice the shoulders.
- `remove-background` runs ~0.5 s/frame on CPU, and background tasks are killed after ~40 min. Matte in
  chunks of ≤3000 frames. A killed run's `.tmp-*.webm` still decodes up to its last frame and keeps
  alpha through `-c copy` remuxing.
- **Higgsfield** (MCP): `generate_video_batch` with `seedance_2_5`, 16:9, 720p, 5 s, `generate_audio:false`,
  ~35 credits a clip. Preflight with `get_cost`. More than 5 parallel jobs comes back "out of credits"
  even with credits left: submit in batches of 5. Don't route around a blocked download through the
  Higgsfield sandbox; that is a policy bypass.
- Voice polish: `tools/enhance_speech.py` (ffmpeg only). There is no neural de-reverb here, so for an
  echoey room ask the user to run Adobe Podcast on the audio and hand it back.
- **Face retouch** (clearer skin, blemishes, fairer tone, jaw line, sharper face): `tools/retouch_face.py`, local
  and free (GFPGAN v1.4 + facexlib, ~2 s a frame on 4 cores, so run it in chunks of ≤500 frames). It needs
  torchvision/gfpgan/facexlib in a side folder (`uv pip install --target <dir> --no-deps …`, then `PYTHONPATH`)
  and weights in `~/.cache/retouch`. Give it `--cache` + `--src-map` so a recut reuses finished faces. Worked
  example: `videos/astroawani/shorts/s01/retouch.sh`. Keep the blend partial (≈0.8) or the face looks generated.

### 4c. 9:16 shorts from a 16:9 multi-camera interview (worked example: `videos/tvalhijrah/`)
- One short per host question. `pipeline/align.py` + `edl.py` read a per-short `spec.py` (islands with wording
  hypotheses, `KEEP` runs of word ids) → `edl.json` + `cut_words.json`; `pipeline/prep.sh` renders the cut, checks
  sync and builds the comp assets; `pipeline/kit.py` + a per-short `storyboard.py` write one HyperFrames
  composition (reframing, captions, graphics, SFX cue list); `pipeline/finish.sh` mixes and exports.
- The same scripts serve other interviews: they take the project from the short's path and read
  `videos/<project>/pipeline.json` (`pipeline/conf.py`: `fps`, `seek_bias_frames`, `src_id`, `source`). Worked 25 fps
  example with a marked-up-transcript `spec.py` and per-source layouts: `videos/astroawani/`.
- **Reframing is not a centre crop.** Track the face per shot (`tools/track_face.py`, `scripts/setup.sh --reframe`),
  then animate a camera wrapper so the face lands on a layout point: speaker to the side he is *not* looking at,
  captions in the headroom, graphics in the freed space; split screen and picture-in-picture for infographics.
  Pre-upscale the cut ×1.5 (lanczos) so 1.5–1.8× punch-ins stay crisp. Re-anchor the camera on every jump cut and
  switch layout on the cut frame, never one frame off: compare `cut.mp4` and the render frame by frame at each cut.
- **Station graphics burned into the source** (topic bug, name super): time them from the source, choose crops that
  leave them outside the frame, and cover only what is left, only while it is up. A blanket bottom scrim hides the
  speaker's hands.
- **`ffmpeg -ss` vs a from-start decode can differ by one frame** when the audio stream has an edit-list skip
  (`check_sync` then shows a constant +33 ms on every range). Measure it once, set `SEEK_BIAS` in the EDL builder
  and pass `--seek-bias-ms` to `check_sync.py`.
- A chip or label over footage needs a solid backing (`.chip.solid`); translucent fills vanish on a bright set.
- **Filler pass** (`pipeline/edl.py`): `spec.DROP` cuts padding words one by one; `MAX_PAUSE`/`MAX_SNAP_IN`/
  `STRICT_EDGES` close the pauses. A close handheld mic makes "emm"/breaths before a sentence and drawn final vowels
  as loud as speech (−32…−25 dB), so they never register as silence: trim by distance from the aligned word edge,
  not by a quiet threshold. Verify by transcribing the assembled cut (large-v3, no prompt) before rendering picture.
- SFX: `tools/synth_sfx.py` turns the storyboard's `sfx.json` into a quiet synthesized track (no samples needed).
  `mix_music.py --tp -1.5` leaves room for AAC overshoot so the export stays under −1 dBTP.

### 5. Captions (embedded-captions)
- Input: `graphics/output.mp4` (or `edit/cut.mp4` if no graphics). Work dir: `videos/<p>/captions/`.
- `hyperframes init --video` runs English whisper `small` and writes its own transcript.json —
  replace it with the verified word-level transcript (`{language_code, words:[{text,start,end}]}`).
- Matting is CPU-bound (~0.5–2 fps here, i.e. 1h+ for a 2.5-min clip). Only captions drawn
  BEHIND the subject need it. Matte just those windows (`remove-background` on a trimmed clip),
  fill the rest of `frames_fg/` with transparent PNGs, and run `safe-zones.cjs` on a temp
  project holding only the real frames. Worked example: `videos/ward-psikiatri/captions/`.
- The stock `render-and-composite.sh` screen-blends front captions over black, which strips
  dark strokes/shadows (white text washes out on light walls). Its bg render (`index.html`)
  already draws every caption with normal blending, so composite yourself: bg render →
  matte overlay → a transparent WebM of `index_fg.html` (background/cover made transparent,
  `--format webm`) enabled only where a front caption crosses the subject. See
  `videos/ward-psikiatri/assemble.sh`. Still run the gates: `inject-fonts`, `check-timing
  --strict`, `check-occlusion --strict`, and `preview-frames.cjs` before rendering.
- Chromium in the cloud container runs as root: point `PUPPETEER_EXECUTABLE_PATH` at a wrapper
  that adds `--no-sandbox` (`~/bin/headless_shell_nosandbox`, created by `setup.sh --captions`).
- Never pass `-shortest` when the streams are already equal length — with encoder buffering
  it silently drops the last frames.
- For TikTok, keep captions inside the safe zone: clear of the bottom ~20% (caption/UI bar) and the right ~15% (action buttons). Captions go on top of everything else (video-use Hard Rule 1).
- If the user prefers simple burned subtitles instead, use video-use's `render.py --build-subtitles` in stage 3 and skip this stage.

### 6. Audio + final
- Music: `media-use` BGM needs a signed-in HeyGen account. Without one, synthesize an original,
  licence-free bed with `tools/ambient_bed.py`, then `tools/mix_music.py <video> <bed.wav> -o <out>`
  (EQ out of the voice band, sidechain-duck, two-pass loudnorm, reports measured music-vs-voice dB).
  Also tell the user they can add a licensed track in the TikTok app instead.
- Loudness target −14 LUFS, true peak ≤ −1 dBTP; measure with `ffmpeg -i final.mp4 -af ebur128=peak=true -f null -` and report numbers (you can't listen).
- Copy the result to `videos/<p>/final.mp4`, ffprobe it, sample first/last 2s and a few midpoints with `timeline_view`, then show the user.
- Append a session entry to `edit/project.md` (strategy, decisions, outstanding).

## Rules of thumb
- Ask → confirm → execute → self-eval → show. Never skip the confirmation before cutting.
- Never re-transcribe a source that hasn't changed (cached in `edit/transcripts/`).
- Never modify files in `raw/`.
- Assert web fonts loaded in HyperFrames compositions; never ship fallback Arial.
- Cubic easing, never linear. One new element on screen at a time.
