# Code-only B-roll (Blender / Cycles)

For objects only: no people, body parts, animals or plants (those are generated with Veo 3.1 Lite).

```bash
python3 -m venv ~/bvenv && ~/bvenv/bin/pip install bpy          # needs Python 3.13
SPP=12 ~/bvenv/bin/python tools/broll3d/pills.py still 45 40    # one test still: frame, scale %
SPP=12 ~/bvenv/bin/python tools/broll3d/pills.py range 8 97 1 60  # frames: from, to, step, scale %
```

- Output goes next to the script, in a folder named after the scene. Copy the scripts to a scratch dir before rendering.
- About 11-13 s per frame at 60% (648x1152) on 4 CPUs. Slow scenes: step 2, then ffmpeg `minterpolate=fps=30`.
  Fast motion (falling pills): step 1. Upscale to 1080x1920 with lanczos.
- `common.py` has the helpers: materials, lathe, tube, box, lights, camera moves with depth of field.
