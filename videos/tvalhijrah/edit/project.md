# TV AlHijrah interview → premium educational shorts

Source: "Assalamualaikum" (TV AlHijrah), topic *Derita Dalam Diam, Menyakiti Diri*. 34:46, 1920×1080 @30,
`raw/interview.mp4` (from the user's Google Drive; YouTube blocked the container). Host Dewita Susila,
guests **Dr Azren** (psychiatry doctor — the shorts are his answers only) and Faiz Qayyuum (excluded).

Deliverables: `exports/TVALHIJRAH_SHORT_NN.mp4`, 1080×1920 @30, one host question + Dr Azren's answer each.

## Segmentation (source timestamps)

| # | Question (host) | Source | Est. final | Status |
|---|---|---|---|---|
| 01 | Apa definisi sebenar perbuatan mencederakan diri? (dilabel "mengada-ngada") | 02:39–04:42 | 1:25 | **rendered, awaiting QC** |
| 02 | Kenapa sanggup tanggung sakit fizikal untuk tutup rasa sedih / tertekan / kosong? (punca, analogi belon, endorfin → ketagihan) | 08:11–11:33 | ~2:20 (or 2 parts) | planned |
| 03 | (Dr Azren adds, no host question) "Negative reinforcement" | 13:31–13:56 | ~0:22 | planned, optional |
| 04 | Apa faktor pendorong utama? (trauma, depresi/anxiety, ADHD, autisme; Program Minda Sihat) | 14:34–17:30 | ~2:10 | planned |
| 05 | Sejauh mana rawatan psikiatri membantu? (halangan ibu bapa, kerahsiaan rekod, penilaian 1–2 jam, CBT, libatkan keluarga/sekolah) | 23:33–26:11 | ~1:55 | planned |
| 06 | Apa tanda-tanda anak perlukan rawatan? (3 tanda) | 26:14–27:21 | ~0:55 | planned |
| 07 | Kata-kata terakhir: apa yang doktor nak tekankan? (safe space, jangan kata "kau gila", dapatkan bantuan profesional) | 30:19–32:13 | ~1:20 | planned |
| — | Di mana nak jumpa doktor (Klinik Nisa, Nilai) | 32:13–32:42 | 0:20 | not a short; possible CTA |

## Session 1 — pipeline + Short 01

**Transcription** (no credits): faster-whisper medium for the whole episode (`edit/chunks/`), large-v3 for Q1,
then MMS forced alignment per island (`pipeline/align.py`, wording hypotheses in `shorts/s01/spec.py`).

**Cut** (`pipeline/edl.py`, `shorts/s01/spec.py`): 20 ranges, 82.4 s speech + 2.6 s hold. Dropped the host's
lead-in and repetitions, "Okey, bismillahirrahmanirrahim. Okey," at the top of the answer (pace; restorable),
restarts, "aaa" hesitations and the hesitant "sebagai halangan" near the end (word disputed between aligner and
Whisper; meaning unchanged without it). No word was added or reordered. This source needs `SEEK_BIAS = 1/30 s`
(audio edit-list skip) — final audio measured 0.0 ms off the cut.

**Picture** (`pipeline/kit.py`, `shorts/s01/storyboard.py`): one HyperFrames composition. Face-tracked reframing
(`tools/track_face.py`) with the speaker right of centre, captions in the headroom above the head, graphics in the
negative space on the left. Layout sequence: question card (host in a framed window) → medium + name lower-third →
"Tidak semestinya…" list → NSSI term lockup → split screen with the 1-in-10 stat → full-screen clinical definition
with picture-in-picture → emotion callouts → close-up → full-screen closing statement + end card.
The station's name super (source 192.9–200.5 s) is pushed out of frame by a tighter crop and covered from y=1671
down; its topic bug is outside every crop.

**Audio** (`pipeline/finish.sh`): `enhance_speech.py` voice, synthesized SFX (`tools/synth_sfx.py`), synthesized
bed (`ambient_bed.py`, D, 72 bpm) 17 dB under the voice (raised from 20.5 dB at QC), master −14.0 LUFS,
true peak −1.3 dBTP.

**Brand**: navy #0A1730 / ink #071226, cyan #2DD4F0 (clinical terms), warm yellow #FFCB45 (emphasis), white;
Plus Jakarta Sans + Instrument Serif italic accent.

**Credits used: none.** No ElevenLabs, Higgsfield, Canva or HeyGen call; no AI imagery, no synthetic speech.

### Open for QC (user)
- Survey named on screen as "Morbidity Survey 2022 (NHMS)" — he says it quickly; confirm the name.
- Restore "bismillahirrahmanirrahim" at the top of the answer?
- Q2 as one ~2:20 video, or split into punca / endorfin parts?
- Q3 (no host question) as a 22 s bonus short, or skip?

### Rebuild
```bash
P=videos/tvalhijrah; S=$P/shorts/s01
.venv/bin/python $P/pipeline/align.py $S && .venv/bin/python $P/pipeline/edl.py $S
$P/pipeline/prep.sh $S
.venv/bin/python tools/track_face.py $P/raw/interview.mp4 --start 159.1 --end 174.6 -o $S/face_host.json
.venv/bin/python tools/track_face.py $P/raw/interview.mp4 --start 185.0 --end 275.05 --step 0.1 -o $S/face_dr.json
.venv/bin/python $S/storyboard.py
(cd $S/comp && npx --yes hyperframes lint && npx --yes hyperframes render . -o ../render.mp4 --quality delivery)
$P/pipeline/finish.sh $S TVALHIJRAH_SHORT_01
```

## QC round 1 (user)
- Remove the Talian HEAL / Befrienders strip from the end card — done; do not add helplines to later shorts.
- Music a little louder — bed raised 3.5 dB (now 17 dB under the voice); `finish.sh` default is −17.5 LUFS.
- Remove the "Dijawab oleh Dr Azren" row from the opening question card — done; later shorts open with the
  question card only (chip, title, host window, captions).

## Short 01 packaging
- Thumbnail: `shorts/s01/thumb/thumb.html` (still = cut frame 498, looking at camera) → `exports/TVALHIJRAH_SHORT_01_thumbnail.{png,jpg}`.
  Same brand: navy, white title, yellow serif accent, cyan chip. Key content sits in the centre 3:4 for grid crops.
  Local background removal was not available (onnxruntime-node failed to install), so the photo is full-bleed.
- Title, description and hashtags: `exports/TVALHIJRAH_SHORT_01_description.txt` — only statements from the answer, no helplines.
- Short 02 was started (large-v3 transcript of 485–700 s in `edit/q2/`) and then paused by the user for this packaging.
