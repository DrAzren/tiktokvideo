#!/usr/bin/env bash
# Audio + export for one short: polished voice + SFX cues + a quiet synthesized bed, mastered to
# -14 LUFS / -1 dBTP over the rendered picture (video stream is copied, not re-encoded).
#
#   pipeline/finish.sh shorts/s01 TVALHIJRAH_SHORT_01 [bed_lufs=-17.5] [key=D] [seed=5] [sfx_db=0] [tp=-1.5]
# tp: limiter ceiling before AAC. One encoder overshoot can still land above -1 dBTP (astroawani s02 read -0.1 at
# one spot with -1.5): the script prints the measured true peak, lower tp and re-run if it is above -1.
set -euo pipefail
S=$(cd "$1" && pwd); NAME=$2; BED=${3:--17.5}; KEY=${4:-D}; SEED=${5:-5}; SFX_DB=${6:-0}; TP=${7:--1.5}
ROOT=$(cd "$(dirname "$0")/../../.." && pwd); PY=$ROOT/.venv/bin/python; T=$ROOT/tools
OUT=$(cd "$S/../.." && pwd)/exports; mkdir -p "$OUT"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$S/render.mp4")

[ -f "$S/voice.wav" ] || $PY "$T/enhance_speech.py" "$S/cut.mp4" -o "$S/voice.wav"
$PY "$T/synth_sfx.py" "$S/sfx.json" -o "$S/sfx.wav" --duration "$DUR" --gain-db "$SFX_DB"
[ -f "$S/bed.wav" ] || $PY "$T/ambient_bed.py" -o "$S/bed.wav" --duration "$DUR" --key "$KEY" --bpm 72 --seed "$SEED"

ffmpeg -nostdin -v error -y -i "$S/render.mp4" -i "$S/voice.wav" -i "$S/sfx.wav" -filter_complex \
  "[1:a]aformat=channel_layouts=stereo[v];[v][2:a]amix=inputs=2:duration=first:normalize=0[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a pcm_s24le "$S/pre.mkv"
$PY "$T/mix_music.py" "$S/pre.mkv" "$S/bed.wav" -o "$OUT/$NAME.mp4" --bed-lufs "$BED" --fade-out 2.2 --tp "$TP"
rm -f "$S/pre.mkv"

ffmpeg -nostdin -hide_banner -i "$OUT/$NAME.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|LRA|Peak):" | tail -n 3
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,sample_rate,channels:format=duration,size -of default=nw=1 "$OUT/$NAME.mp4"
