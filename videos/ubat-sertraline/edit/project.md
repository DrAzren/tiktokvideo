# Siri Ubat Psikiatri #7: Sertraline (Zoloft)

## 2026-12-27
- Script approved after the user asked for Malaysian brands (Zoloft, Serlift, Setrof). Brands found by web search (Setrof/Hovid in the NPRA leaflet index, Serlift/Ranbaxy Malaysia, Zoloft on a Malaysian pharmacy site); MIMS Malaysia not readable, current availability not verified.
- Facts: FDA Zoloft label (50 mg; 25 mg for panic/PTSD/social anxiety; max 200 mg; under-25 warning; bleeding risk), PANDA (Lewis 2019, Lancet Psychiatry, 655 patients, week 6: anxiety lower, depression not clearly different).
- VO: ElevenLabs v4, voice "Dr Azren", 1 take, 1,033 credits, natural speed, 128.2 s.
- B-roll: people clips reused from CBT (t_v1-4) and Clonazepam (z_v1, z_v2, z_v5, z_c7), plus the unused neuron sample. New Blender clips (broll/src3d): t1 tablets, t2 hourglass, t3 calendar week 4-6, t4 dose dial, t5 trembling cup; 648x1152, 12 samples, ~10 s a frame.
- Blender lesson: stacked pages need more spacing than the text extrusion (first calendar render showed 5 and 6 overlapping). Check frame 1 as well as a middle still before rendering a clip.
- t4.mp4 was post-processed: "mg" removed (delogo), picture moved up 66 px so captions clear the numbers.
- Look: daybreak ("give it time"): dawn/day/night skies, navy/orange/gold/cream, Unbounded + Sora, tablet-shaped labels; transitions sun/cloud/blinds/iris. GSAP is bundled locally (CDN load failed under CPU load).
- Audio: sfx.py 146 cues; bed key A 84 bpm seed 97, mix_music.py --bed-lufs -16, then alimiter 0.82.
- QA: 129.07 s, 1080x1920 30fps, -14.0 LUFS, peak -3.3 dBFS, 0 black frames, music -17.8 dB under voice, voice in sync, all 138 captions checked at their last frame. Final sent to the user.
- Credits: 1,033 ElevenLabs (voice), 0 Veo, 0 Higgsfield.
- Outstanding: thumbnail B, description and Metricool only when the user asks.
