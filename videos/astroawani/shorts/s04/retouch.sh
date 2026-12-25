#!/usr/bin/env bash
# Face retouch of this short's cut (tools/retouch_face.py), in chunks, into comp/cut_up.mp4.
#   retouch.sh part <a> <b>     render cut frames [a,b) -> retouch/part_<a>.mp4   (≈2 s a new frame on 4 cores)
#   retouch.sh join             concat the parts over comp/cut_up.mp4 (the plain upscale is kept as cut_up_plain.mp4)
# Retouched faces are cached per SOURCE frame in videos/astroawani/edit/retouch_cache, so after a re-cut
# (run prep.sh first) only frames that are new to the cut are computed.
# Needs PYTHONPATH with gfpgan + facexlib + torchvision (RETOUCH_SITE) and the weights in ~/.cache/retouch.
set -euo pipefail
S=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$S/../../../.." && pwd); PY=$ROOT/.venv/bin/python; mkdir -p "$S/retouch"
if [ "$1" = part ]; then
  # shots (cut frames; source frames are pts*25): Dr Azren out of the wide two-shot (the answer's first words, then
  # 576.80-582.84 s and 633.88-649.92 s), his single (from source frames 12719, 14571, 16248), and the station's own
  # split screen, where he sits in a window at source x 110-602, y 206-856 (source frames 12985-14397). The host's
  # shots and the wipe frames (14398-14419) are left alone.
  read -r CUTS A0 A1 A2 A3 A4 A5 A6 A7 A8 F_END < <($PY - "$S" <<'PYE'
import json, sys
S = sys.argv[1]
R = json.load(open(S + "/edl.json"))["ranges"]
outs = [round(r["out"] * 25) for r in R]
n_end = outs[-1] + round((R[-1]["end"] - R[-1]["start"]) * 25)
smap = []
for r, o, o2 in zip(R, outs, outs[1:] + [n_end]):
    smap += [round(r["start"] * 25) + k for k in range(o2 - o)]
json.dump(smap, open(S + "/retouch/srcmap.json", "w"))
first = lambda f0: smap.index(next(f for f in smap if f >= f0))
print(",".join(map(str, outs)), *[first(f) for f in (12690, 12719, 12963, 12985, 14398, 14420, 14571, 15847, 16248)], n_end)
PYE
)
  PYTHONPATH=${RETOUCH_SITE:?} $PY "$ROOT/tools/retouch_face.py" "$S/cut.mp4" -o "$S/retouch/part_$(printf %04d "$2").mp4" \
    --scale 1.5 --shot "$A0:$A1:180,80,780,680" --shot "$A1:$A2:640,20,1340,720" --shot "$A3:$A4:110,206,602,760" \
    --shot "$A5:$A6:180,80,780,680" --shot "$A6:$A7:640,20,1340,720" --shot "$A7:$A8:180,80,780,680" --shot "$A8:$F_END:640,20,1340,720" \
    --cuts "$CUTS" --cache "$S/../../edit/retouch_cache" --src-map "$S/retouch/srcmap.json" --frames "$2:$3"
else
  ls "$S"/retouch/part_*.mp4 | sed "s/.*/file '&'/" > "$S/retouch/list.txt"
  [ -f "$S/comp/cut_up_plain.mp4" ] || cp "$S/comp/cut_up.mp4" "$S/comp/cut_up_plain.mp4"
  ffmpeg -nostdin -v error -y -f concat -safe 0 -i "$S/retouch/list.txt" -c copy "$S/comp/cut_up.mp4"
  ffprobe -v error -select_streams v -show_entries stream=nb_frames,width,height,r_frame_rate -of csv=p=0 "$S/comp/cut_up.mp4"
fi
