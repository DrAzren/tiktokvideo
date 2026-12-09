# TV AlHijrah interview → premium educational shorts

Source: "Assalamualaikum" (TV AlHijrah), topic *Derita Dalam Diam, Menyakiti Diri*. 34:46, 1920×1080 @30,
`raw/interview.mp4` (from the user's Google Drive; YouTube blocked the container). Host Dewita Susila,
guests **Dr Azren** (psychiatry doctor — the shorts are his answers only) and Faiz Qayyuum (excluded).

Deliverables: `exports/TVALHIJRAH_SHORT_NN.mp4`, 1080×1920 @30, one host question + Dr Azren's answer each.

## Segmentation (source timestamps)

| # | Question (host) | Source | Est. final | Status |
|---|---|---|---|---|
| 01 | Apa definisi sebenar perbuatan mencederakan diri? (dilabel "mengada-ngada") | 02:39–04:42 | 1:25 | **approved, scheduled** (Metricool, 6 Dec 2026 17:40 MYT) |
| 02 | Kenapa sanggup tanggung sakit fizikal untuk tutup rasa sedih / tertekan / kosong? (punca, analogi belon, endorfin → ketagihan) | 08:14–11:25 | 1:56 | **approved, scheduled** (Metricool, 7 Dec 2026 19:15 MYT) |
| — | (Dr Azren adds, no host question) "Negative reinforcement" | 13:31–13:56 | ~0:22 | skipped (no host question); possible bonus clip |
| 03 | Apa faktor seseorang mudah cederakan diri? (statistik, trauma, depresi/anxiety, ADHD, autism → "kena tengok dulu mana satu punca"; Program Minda Sihat part left out) | 14:34–16:50 | 1:29 | **approved, scheduled** (Metricool, 8 Dec 2026 19:49 MYT) |
| 04 | Sejauh mana rawatan psikiatri membantu? (halangan ibu bapa, kerahsiaan rekod, penilaian 1–2 jam, CBT, libatkan keluarga/sekolah) | 23:47–26:14 | 1:45 | **built, with user for QC** |
| 05 | Apa tanda-tanda anak perlukan rawatan? (3 tanda) | 26:14–27:21 | ~0:55 | planned |
| 06 | Kata-kata terakhir: apa yang doktor nak tekankan? (safe space, jangan kata "kau gila", dapatkan bantuan profesional) | 30:19–32:13 | ~1:20 | planned |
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

## Short 01 scheduling (Metricool)
- Brand "Dr Azren | Spread Positivity" (blogId 7812551). Two posts, both 6 Dec 2026 17:40 MYT: FB Reel + YouTube Short +
  TikTok + Threads in one, Instagram Reel (fakrulazren) in a second (IG was connected to the brand later).
- The MP4 is over the Drive connector's 10 MB upload limit, so the user uploaded it to Drive and shared the link; only
  the thumbnail was uploaded from here.
- Description replaced at the user's request with three short paragraphs, no hashtags
  (`exports/TVALHIJRAH_SHORT_01_description.txt`).

## Session 2 — Short 02 ("Kenapa sanggup menanggung sakit fizikal?")

**Source shots** (s): station slide 494–500.2 → wide to 504.27 → host 504.27–517.17 → wide 517.17–526.73 →
Dr single 526.73–589.3 → **station slides 589.3–618.8 (the whole balloon analogy)** → Dr single 619.1–654.73 →
wide / host / wide 654.73–669.13 → Dr single 669.13–687.13. No name super; topic bug at x 1265–1710, y 780–935.

**Cut** (`shorts/s02/spec.py`): 19 runs → 30 ranges, 393 words, 134.5 s speech + 2.6 s hold = 137.1 s; sync worst 0.1 ms.
Kept as one video. Dropped: host lead-in and re-asks; the second "Sebenarnya"; "Sebenarnya pengalaman-pengalaman ini
boleh terbentuk daripada contoh"; a stuttered false start before "kecederaan"; the false start "dia trend,"; the
peer-invitation retelling ("Ada juga macam tu … macam best je kan"); "sebenarnya, contoh kita cederakan tangan kita
kan," (method detail); "Memang ada kajian … rasa lega … mood … boost sekejap" (said again right after); the first of a
doubled "bila dia stres lagi,". No word added or reordered; the rendered cut was re-transcribed (large-v3) and matches.
Edges were set by hand from the energy envelope wherever the aligner landed inside a burst (see `{"start"/"end"}` pins).

**Picture** (`shorts/s02/storyboard.py`): hook title alone for 1.8 s (the source opens on a station slide), then the
question card with a framed window (wide → host → Dr Azren on the wide, new `qdr` layout) → medium + lower-third →
"Punca" list 01–04 beside him → **full-screen balloon analogy** (covers the station slides: water = stress, three
pressure tags, strain, burst, "sukar kawal impuls emosi") → "neuroscience" title that drops to head the panel →
split screen with the endorphin / opioid-receptor diagram and "Lega sekejap / tak hilang" cards → full-screen
"hanyalah SEMENTARA sahaja" and the study card (cover the wide/host shots) → split screen with the loop
(stres lagi → buat lagi → kelegaan) → punch-in on "Tapi sebenarnya tidak" → full-screen closing line + end card.
Standing QC preferences applied: no helplines, no "Dijawab oleh" row, bed 17 dB under the voice.

**Lessons**
- `fromTo` in a paused timeline renders its *from* state immediately: a burst/glow that starts at `opacity:1` sits on
  screen from frame 0 until its tween. Give those `immediateRender:false` (splash drops, rings, glows).
- A glide between a full-screen card (`off`, scale 1.0) and a window slides the station bug through the frame and
  stretches the seam scrim. Hand over through `offs` (the split window at opacity 0): cut to it on the source cut, then
  fade. Layout changes on a source cut are cuts; a punch-in (`close`) is a cut on the first frame of its caption page.
- A caption page keeps the position of the span it started in: put layout changes on page boundaries.
- A `transformOrigin` given only inside a tween is not applied at frame 0; put it in CSS (frame 0 is the thumbnail).

**Audio** (`pipeline/finish.sh`): same chain as Short 01. Bed 16.7 dB under the voice, master −14.0 LUFS, true peak
−1.4 dBTP, LRA 1.7 LU; export audio measured 0.0 ms off the cut. Every layout change checked frame by frame against
the source cuts (frames 161, 223, 437, 1671, 2517, 3589, 3791).

**Export**: `exports/TVALHIJRAH_SHORT_02.mp4` — 1080×1920, 30 fps, 137.1 s (2:17), 97 MB.

### Rebuild
```bash
P=videos/tvalhijrah; S=$P/shorts/s02
.venv/bin/python $P/pipeline/align.py $S && .venv/bin/python $P/pipeline/edl.py $S && $P/pipeline/prep.sh $S
.venv/bin/python tools/track_face.py $P/raw/interview.mp4 --start 504.30 --end 506.50 -o $S/face_host.json
.venv/bin/python tools/track_face.py $P/raw/interview.mp4 --start 526.78 --end 589.25 --step 0.1 -o $S/face_dr1.json
.venv/bin/python tools/track_face.py $P/raw/interview.mp4 --start 619.15 --end 654.70 --step 0.1 -o $S/face_dr2.json
.venv/bin/python tools/track_face.py $P/raw/interview.mp4 --start 669.17 --end 687.10 --step 0.1 -o $S/face_dr3.json
.venv/bin/python $S/storyboard.py
(cd $S/comp && npx --yes hyperframes lint && npx --yes hyperframes render . -o ../render.mp4 --quality delivery)
$P/pipeline/finish.sh $S TVALHIJRAH_SHORT_02
```

### Open for QC (user)
- Length: one video (2:17 in v1, 1:56 after the recut). Could be split into "punca" and "endorfin → ketagihan" parts if preferred.
- Still open from Short 01: survey name on screen, "bismillahirrahmanirrahim", Q3 bonus short, Klinik Nisa CTA.

**Credits used: none.**

## QC round 2 — Short 02 recut (user: fact-check + "remove all filler words and pauses")

**Fact-check** (user asked whether the endorphin statement holds): β-endorphin binding opioid receptors is textbook;
"dihasilkan dengan sangat banyak sekali" has no direct support (baseline CSF β-endorphin is *lower* in NSSI, Stanley
2010; salivary study Störkel 2021), and "kesan yang sama" with substances is stronger than the literature ("similar
features"; addictive model still debated). Decision: cut the one sentence "Endorfin ni dia dihasilkan dengan sangat
banyak sekali."; leave "kesan yang sama" as spoken and put the nuance in the description
(`exports/TVALHIJRAH_SHORT_02_description.txt`).

**Recut** (`shorts/s02/spec.py`: `DROP`, pace settings, pins): 137.1 s → 116.0 s, 30 → 65 ranges.
- Dropped word by word: "Sebenarnya" ×2 (sentence openers), "sebenarnya" (mid-sentence, before "dia boleh bagi kesan"),
  "kan" ×3, "lah" ×6 (+ "tu lah" after "Bila dia meletup"), "So" ×2, "And then", "contoh", "ataupun" after
  "Yang ketiga,". Kept: "Tapi sebenarnya tidak" (carries meaning), "mungkin", "maksudnya", and enclitics that belong
  to the phrase ("belon tu", "kelegaan tu", "keluarga ke").
- Every gap over 0.16 s closed. What the first pass missed: the speaker holds the mic close, so sentences start with
  0.2–0.3 s of "emm" / loud breath at −32…−25 dB, and many words end on a drawn vowel ("kenaaa", "yang aaa"). Neither is
  ever "quiet", so the energy-snap never cut them. New edge rules (`STRICT_EDGES`): at most 90 ms of lead-in before a
  word, a tail ends where the level picks up again (but keeps 70 ms of the last vowel), air after a word stops where
  the next sound starts.
- Verified by assembling the cut audio and transcribing it with large-v3 (no prompt): text matches, no padding left.

**Storyboard**: camera-change beats are now mapped from source frames (`src_frame`) instead of hard-coded cut frames,
so a recut does not move them; the "SEMENTARA" card now comes in as a cut on the range boundary.

**Export (recut)**: `exports/TVALHIJRAH_SHORT_02.mp4` — 1080×1920, 30 fps, 3481 frames, 116.1 s (1:56), 85.6 MB;
−14.0 LUFS, LRA 1.6 LU, peak −1.5 dBFS, music 16.7 dB under voice. Checked on the export: audio offset vs `cut.mp4`
0.0 ms at 10 / 60 / 100 s; layout changes land on frames 146, 208, 379, 1440, 2659, 2979, 3171, 3324 (one frame
before each still shows the previous layout); 26-frame spot sheet clean. The v1 export (137.1 s) is overwritten.

**Open**: the tight joins could only be checked by level and by re-transcription, not by ear — the user should
listen for any join that feels clipped. Credits used: none.

## Short 02 scheduling (Metricool)
- Thumbnail: `shorts/s02/thumb/thumb.html` (still = source 587.8 s, looking at camera, mouth closed; the first pick
  from the cut was mid-word) → `exports/TVALHIJRAH_SHORT_02_thumbnail.{png,jpg}`. Title "Cederakan diri boleh jadi
  ketagih?", box "Lega sekejap, tapi masalah tak hilang".
- Two posts, both 7 Dec 2026 19:15 MYT (asked for 19:00; the Drive file only became readable at 19:09): FB Reel +
  YouTube Short + TikTok + Threads in one, Instagram Reel (fakrulazren) in a second. Short description chosen by the
  user ("Cederakan diri boleh jadi ketagih?" + two lines), no hashtags; see `exports/TVALHIJRAH_SHORT_02_description.txt`.
- Same Drive limits as Short 01: the MP4 has to be uploaded by the user, and it must be set to "Anyone with the link"
  by the user too (the connector cannot change sharing on a file it did not create). Ask for both in one message.

## Session 3 — Short 03 ("Apa faktor seseorang mudah cederakan diri?")
Source 14:34–16:50 (host question at 874 s, answer 895–1010 s). Built straight to the Short 02 QC standard: no
helplines, bed at −17.5 LUFS, no "Dijawab oleh" row, every padding word and pause out.

**Cut** (`shorts/s03/spec.py`): 9 runs → 60 ranges, 238 words, 86.8 s of speech + 3.4 s hold = 90.2 s (1:30).
- Host: "doktor boleh kongsikan juga berkaitan dengan faktor-faktor … seseorang mudah bertindak mencederakan diri".
  Dropped "yang turut menjadi penduduk utama" (a slip for "pendorong"); the join sits on the source camera change.
- Dropped sentence: "Tapi fungsi pengalaman untuk orang autism ni dia berbeza sikit … dengan … suicidal tadi tu kan"
  (points back to a part that is not in this short).
- Ends on "kesukaran diri dia untuk mengawal emosi". The Program Minda Sihat part (16:50–17:33) is left out: separate
  topic, and he hedges it ("kalau saya tak silap"). The 22 s "negative reinforcement" aside (13:31) is skipped too
  (no host question) — both offered to the user as optional.
- Padding dropped: "Okey, sebenarnya", "lah" ×3, "sebenarnya", "di mana of course", "like", "kan", "boleh" + a
  hesitation, "dekat satu kawasan itu", false starts ("menggunakan", "tak dapat nak", "autism,", "deria yang"),
  "macam contoh", "ataupun" before "seperti", "macam" before "neurodevelopmental". Kept: the "mungkin" hedges,
  "Itu satulah", "untuk ni", enclitics.
- New `pipeline/verify_cut.py`: assembles the cut audio from the EDL and transcribes it (large-v3, no prompt). Text
  matched the intended cut; no "emm"/fillers left. `check_sync`: worst |lag| 0.1 ms.

**Storyboard** (`shorts/s03/storyboard.py`): question card (host single → studio wide) → Dr Azren full-bleed with
name lower-third and a "Statistik" stack (young adults / remaja / kanak-kanak) → split screen "Faktor 01 TRAUMA"
(keluarga kucar-kacir, ibu ayah bercerai-berai, penderaan → tak tahu tempat nak meluah, tak ada safe space →
kesakitan fizikal) → full-bleed "Faktor 02" stack (kesihatan mental, neuroperkembangan, ADHD) → split "AUTISM" →
close-up "mana satu punca dia?" → full-screen "tak semestinya" statement → split "Boleh jadi disebabkan oleh" (4
cards) → end card with his own sentence "Kita kena tengok dulu mana satu punca dia."
- He wears a lapel mic and talks with both hands in this answer, so the split screens use new layouts `splitb` /
  `splitb2` (face higher, smaller scale: hands stay above the seam, hair keeps ~110 px of headroom) and a host
  window `qh` that keeps the station's topic bug below the frame. Topic bug in the full-bleed layouts: left edge
  never left of canvas x = 1161 (off-frame).
- A caption word that straddles a layout cut goes to the new shot's position (`t_capdr`); full-screen cards finish
  fading before the next caption page starts.

**Export**: `exports/TVALHIJRAH_SHORT_03.mp4` — 1080×1920, 30 fps, 2707 frames, 90.3 s (1:30), 81.4 MB; −14.0 LUFS,
LRA 1.5 LU, peak −1.3 dBFS, music 17.1 dB under voice. Checked on the export: audio offset vs `cut.mp4` 0.0 ms at
10 / 45 / 80 s; layout changes land on frames 85, 200, 543, 1011, 1563, 1985, 2222, 2372 (the frame before each still
shows the previous layout); 27-frame spot sheet clean.

**Open**: joins checked by level and re-transcription only, not by ear. Credits used: none.

## QC round 1 — Short 03 recut (user: "ada beberapa filler word… perkataan yang tak habis sebut, contohnya ADHD hanya disebut ADH")

**Why words were clipped**
- The aligner's word ENDS run early (up to ~0.25 s; an acronym aligned as letters is worst), and `MAX_SNAP` then
  pulled the cut inside the last syllable: "ADHD" lost its final "di", "rutin" → "ruti", the closing "emosi" → "emos"
  (island D5 ended at 1009.90, before the word did).
- The renderer fades every range in and out over 30 ms, so a cut placed exactly on a word edge eats a consonant.
- Wrong wording hypotheses hid real words: a "macam" before ADHD, "sensory yang, yang… deria yang".
- Whisper re-transcription did not show any of this: it repairs clipped words and drops hesitations.

**Fixes** (`shorts/s03/spec.py`, `pipeline/edl.py`)
- ADHD aligned in its spoken form (`ADHD|edihesdi`) and cut as its own run, 945.715–946.43 (start before the "e",
  end in the dip after "di"; the "aa" that follows is dropped). Ends pinned to the envelope dip after the word for
  rutin (973.46), final emosi (1010.14; island extended to 1010.16), autism (959.79), "sensory yang" (964.66),
  914.64, 921.76, 929.155; starts pinned at 922.03, 966.595, 1006.775.
- New `ONSET_GUARD` (0.03 s here): a cut-in never sits closer than that to the word's first sample.
- Padding dropped: "kita kata" (D2), "ke", "macam" ×3 (incl. the one before ADHD), "yang kita kata macam", the
  "yang, deria yang" restart, "autism ni macam contoh" (the first clean "Ataupun autism," is kept), "aa" before
  "mereka" / "cara", the "ka" burst between "mengawal" and "emosi". Kept on purpose: "Jadi" connectives, "mungkin"
  hedges, "Itu satulah", enclitics, "dia punya", "untuk ni" (a cut after "fizikal" would land inside voiced sound).
- 17 runs → 58 ranges, 230 words, 85.50 s + 3.4 s hold.

**New checks**
- `pipeline/hear_cut.py`: assembles the cut audio and greedy-decodes it with the aligner's acoustic model, one line
  per range (letters actually audible vs intended text). Catches clipped syllables and hesitations.
  `pipeline/hear_joins.py`: the same on the source around every cut edge (kept | cut-away).
- Read both, plus the level row across each doubtful join, before `prep.sh`. Spelled-out acronyms decode badly in
  greedy CTC; judge those from the source letters + envelope (and Whisper heard "contohnya ADHD", p 0.999).
- `check_sync`: worst |lag| 0.1 ms.

**Storyboard**: word ids re-pointed (D3 ≥ 22 shifted by one, ADHD = `D3:23`; D4 autism = `D4:1`, rows at `D4:6` /
`D4:25` / `D4:33`); 26 snapshots reviewed, no layout change needed.

**Export**: `exports/TVALHIJRAH_SHORT_03.mp4` — 1080×1920, 30 fps, 2667 frames, 89.0 s, 80.0 MB; −14.0 LUFS, LRA
1.5 LU, peak −1.4 dBFS, music 17.2 dB under voice. Audio offset vs `cut.mp4` 0.0 ms at 10 / 45 / 80 s; layout
changes land on frames 88, 204, 535, 994, 1521, 1939, 2178 (frame before each still shows the previous layout).

**Open**: still checked by decode, level and transcription, not by ear: ask for timestamps of anything left.
Credits used: none.

## Short 03 packaging
- Thumbnail: `shorts/s03/thumb/thumb.html` (still = cut 73.00 s, frame 2190, ×1.5; he looks at the host throughout
  this answer, so there is no to-camera frame) → `exports/TVALHIJRAH_SHORT_03_thumbnail.{png,jpg}`. Title "Cederakan
  diri: bukan trauma semata-mata.", box "ADHD, autism, kesihatan mental pun boleh jadi faktor".
- Title and descriptions (short, in the style the user chose for Short 02, plus a fuller one; no hashtags, no
  helplines): `exports/TVALHIJRAH_SHORT_03_description.txt`. Only statements from the answer.
- Not scheduled yet. Credits used: none.

## Short 03 scheduling (Metricool)
- Two posts, both 8 Dec 2026 19:49 MYT (asked at 19:38 for "the next 10 minutes"): FB Reel + YouTube Short + TikTok +
  Threads in one (id 459182085), Instagram Reel in a second (id 459182344). The user had already uploaded the MP4 and
  the thumbnail to Drive with link sharing on, so both went through first time.
- Text: the short description from `exports/TVALHIJRAH_SHORT_03_description.txt`. YouTube title "Cederakan diri:
  bukan trauma semata-mata | Dr Azren, Doktor Psikiatri"; FB/TikTok title without the byline.

## Session 4 — Short 04 ("Sejauh mana rawatan psikiatri membantu?")
Source 1427.9–1573.9 s (23:47–26:14). Cameras: host single to 1431.73, studio wide (all three) to 1441.63, Dr Azren
single to 1550.33, then the wide again to the end (the last ~15 s of the answer exist only on the wide).

**Cut** (`shorts/s04/spec.py`): 10 islands, 39 runs → 66 ranges, 311 words, 101.9 s + 3.4 s hold. Same thresholds as
the Short 03 recut (`MAX_PAUSE 0.16`, `ONSET_GUARD 0.03`, `STRICT_EDGES`).
- Host question trimmed to "sejauh mana rawatan perubatan, sokongan psikiatri membantu mereka untuk memulihkan
  keadaan emosi mereka, doktor?" (dropped "So, aa", a long "aaa", "ini bantu-", "ah, mungkin"). The join
  psikiatri → membantu is pinned on the "m" (1431.82): 1431.745 left the "tu" of "bantu" in ("…itu membantu").
  Whisper hears her "psikiatri" as "sakitari" in the untouched source as well (p 0.42): her pronunciation, not the cut.
- Dropped from the answer: "Itulah sebab", "macam saya beritahu tadi", "apa panggil" ×2, "kan" ×2, the first of
  two "anak aku tak gila", "sebenarnya" ×5, "simpan, apa", "lah" ×4, "aa … apa tu", a repeated "tanya", "dia kan",
  "Dan lain-lain lagi lah" ×2, "And then" ×2, "like some", a stray "aa" before "Cognitive", the false start "mereka
  dapat", "of course", "punya …", "kepentingan lah, a".
- Dropped as unclear (could not be transcribed with confidence): "Tapi dia adalah structure, structured yang
  terbuat. Itu adalah satulah."
- Kept on purpose: "Jadi", "ni", "tu", "mungkin", "Yang tu antara kepentingan rawatan tu".
- Pins from the 20 ms letter/level rows (`scratchpad/s04/isl.py`, `q4/fine.py`): "Jadi" ends 1466.25 (before the
  "s" of "sebenarnya"), "kesakitan" starts 1488.49 (after the "tu" of "apa tu"), "maksudnya" ends 1516.55 and
  "Cognitive" starts 1516.89 (a stray "aa" between), "rawatan tu" ends 1562.17.
- Checks: `hear_cut.py` per range; `verify_cut.py` (large-v3, no prompt) reads the intended text. Whisper variants
  on untouched source words: "Nak susah" for "nanti susah", "tak berada seorang" for "tak boleh dia sorang",
  "kepada dekat kanak" for "kepada kanak-kanak". `check_sync`: worst |lag| 0.1 ms.

**Picture** (`shorts/s04/storyboard.py`; new kit layouts `wdr` / `wdr2`):
- Question card "Soalan 04 · Sejauh mana rawatan psikiatri membantu?" (no "Dijawab oleh" row): host single →
  `qwide` at the source cut → `qdr` (wide cropped on his chair) while he starts the answer on the wide.
- His single: Halangan stack → split "Anak aku tak gila." → Kena faham (rekod, tanpa kebenaran waris) → split
  "Doktor akan assess · 1–2 jam" checklist → Rawatan stack (Psikoterapi, CBT) → split CBT flow (pemikiran negatif →
  alternative thoughts) → stack "Libatkan orang sekeliling".
- The closing wide: `wdr` = an 800×600 framed window near the top showing source x 728–1198 (host and the second
  guest outside), diagram below (Remaja ↔ ibu bapa / kawan-kawan / organisasi sekolah), then "Penting kepada ibu
  bapa: gejala tidak dirawat → komplikasi lebih berbahaya; kanak-kanak → dewasa". The face is only ~75 px wide in
  the source here, so the window is deliberately small (×1.7) rather than full-bleed.
- End card, his words: "Penting kepada ibu bapa untuk aware." + "Jika gejala-gejala ini tidak dirawat, ia boleh
  bawa kepada dewasa."
- "mereka ni," straddles the cut to his single: both words go to the new shot's caption position (`t_capdr`).
- Station topic bug: left edge never left of canvas x 1078 in the full-bleed layouts (under the bottom scrim);
  outside every framed window. 30 snapshots reviewed; fixed two label overlaps.

**Export**: `exports/TVALHIJRAH_SHORT_04.mp4` — 1080×1920, 30 fps, 3159 frames, 105.3 s, 88.7 MB; −14.0 LUFS, LRA
1.5 LU, peak −1.5 dBFS, music 17.0 dB under voice. Audio offset vs `cut.mp4` 0.0 ms at 10 / 45 / 80 / 98 s; layout
changes land on frames 70, 174, 302, 653, 832, 1033, 1768, 1927, 2336, 2593, 2778, 3058 (frame before each still
shows the previous layout).

**Open**: checked by decode, level and transcription, not by ear: ask for timestamps of anything left. Thumbnail,
description and scheduling not done yet. Credits used: none.
