#!/usr/bin/env bash
# Picture prep for one short, after `align.py` + `edl.py` have written edl.json:
#   cut.mp4 (exact-sync EDL render) -> sync check -> comp/ assets (x1.5 upscaled master, fonts, gsap).
# The source's audio carries a one-frame edit-list skip, hence --seek-bias-ms (see pipeline/edl.py).
#
#   pipeline/prep.sh shorts/s02
set -euo pipefail
S=$(cd "$1" && pwd)
ROOT=$(cd "$(dirname "$0")/../../.." && pwd); PY=$ROOT/.venv/bin/python; B=$ROOT/videos/tvalhijrah/brand
# frame rate and seek bias of this short's project (pipeline/conf.py)
read -r FPS BIAS_MS < <($PY -c "import sys; sys.path.insert(0, '$(dirname "$0")'); import conf; c = conf.load(conf.project_of('$S')); print(c['fps'], round(c['seek_bias'] * 1000, 2))")

$PY "$ROOT/tools/render_edl.py" "$S/edl.json" -o "$S/cut.mp4"
$PY "$ROOT/tools/check_sync.py" "$S/edl.json" "$S/cut.mp4" --seek-bias-ms "$BIAS_MS"

mkdir -p "$S/comp/vendor"
# 1080p source reframed at 1.5-1.8x: a lanczos pre-upscale with light sharpening holds up visibly
# better than letting the browser scale the native frames
ffmpeg -nostdin -v error -y -i "$S/cut.mp4" -an -vf "scale=2880:1620:flags=lanczos,unsharp=5:5:0.5:5:5:0.0" \
  -c:v libx264 -crf 14 -preset fast -g "$FPS" -pix_fmt yuv420p "$S/comp/cut_up.mp4"
cp "$B"/fonts/*.woff2 "$S/comp/"
cp "$B/vendor/gsap.min.js" "$S/comp/vendor/"
cp "$B/avatar.jpg" "$S/comp/avatar.jpg"; cp "$B/avatar.jpg" "$S/comp/avatar_end.jpg"
echo "next: tools/track_face.py per shot -> storyboard.py -> hyperframes lint/snapshot/render -> pipeline/finish.sh"
