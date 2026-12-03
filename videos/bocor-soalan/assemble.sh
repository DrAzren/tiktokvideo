#!/usr/bin/env bash
# Final assembly: graphics/output.mp4 (picture only) + enhanced voice + synthesized SFX + music bed -> final.mp4
#   edit/voice.wav        tools/enhance_speech.py edit/cut.mp4 -o edit/voice.wav
#   graphics/sfx.wav      graphics/sfx.py (events come from graphics/build.py -> sfx_events.json)
#   audio/music.mp3       Higgsfield elevenlabs_music_v2_5, 150 s instrumental suspense bed
set -euo pipefail
cd "$(dirname "$0")"
ROOT=../..
PY=$ROOT/.venv/bin/python
SFX_DB=${SFX_DB:--8}          # effects level against the -14 LUFS voice
BED_LUFS=${BED_LUFS:--18}     # music level before ducking

DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 graphics/output.mp4)
$PY graphics/sfx.py "$DUR" -o graphics/sfx.wav
ffmpeg -v error -y -i edit/voice.wav -i graphics/sfx.wav -filter_complex \
  "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[1:a]volume=${SFX_DB}dB[s];[v][s]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89:level=false[o]" \
  -map "[o]" -c:a pcm_s24le audio/voice_sfx.wav
# lossless voice+sfx next to the rendered picture; mix_music ducks the bed under it and masters to -14 LUFS / -1 dBTP
ffmpeg -v error -y -i graphics/output.mp4 -i audio/voice_sfx.wav -map 0:v -map 1:a -c:v copy -c:a pcm_s24le graphics/premix.mov
$PY $ROOT/tools/mix_music.py graphics/premix.mov audio/music.mp3 -o final.mp4 --bed-lufs "$BED_LUFS" --fade-out 2.0 --tp -1.6
rm -f graphics/premix.mov
ffmpeg -nostdin -hide_banner -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|LRA|Peak):"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -of compact final.mp4
