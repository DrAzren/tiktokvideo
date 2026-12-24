# Siri Rawatan Psikiatri #5: CBT (Cognitive Behavioural Therapy)

## 2026-12-23
- Script approved by the user. Facts: NHS CBT page (uses, 5-15 sessions, home practice); Cuijpers 2023, World Psychiatry (409 trials, 52,702 patients, response 42% vs 19%).
- VO: ElevenLabs v4, voice "Dr Azren", 1 take, 1,093 credits, natural speed.
- People: 4 Veo 3.1 Lite clips, 1080p, 4 s, 606 credits each (v1 man at night, v2 woman with phone, v3 therapy session, v4 man writing). v2 is used from 0.6 s to 3.3 s only (odd plate at the end). Discounted Veo slots are now used up: about 1,212 credits a clip.
- Objects: code only, broll/src3d/ (needs tools/broll3d/common.py beside the scripts): o1 spheres, o2 phone, o3 dominoes, o4 magnifier, o5 door, o6 puzzle, o7 therapy room.
- New look: CBT workbook, grid paper, cobalt/lemon/pink/ink, Baloo 2 + Nunito + Caveat, page-turn/tear/scribble/pop transitions, ink pill captions.
- Audio: sfx.py cues (paper, tear, pen), ambient bed key G 88 bpm seed 61.
- Credits: 3,517 ElevenLabs (voice 1,093 + 4 x 606), 0 Higgsfield.
- Mix: mix_music.py --bed-lufs -26 (the default -20 left this bed only 12 dB under the voice), then alimiter 0.82.
- QA: 133.73 s, 1080x1920 30fps, -14.1 LUFS, peak -1.7 dBFS, LRA 2.5, music -18 dB under voice, 0 black frames, voice offset 2 ms. Final sent to the user.
- Thumbnail B (thumbnail/make.py, still from src3d/o4.py frame 100) + description.md (5 hashtags, #spreadpositivity first).
- Metricool post 484158432: 2026-12-24 21:10 MYT, FB Reel + TikTok + YouTube Short (EDUCATION), AI label OFF, made-for-kids OFF.
