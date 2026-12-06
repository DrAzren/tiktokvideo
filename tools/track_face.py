"""Track the largest face through a time range of a video -> JSON of smoothed face boxes.

Used to reframe 16:9 interview footage to 9:16: the crop follows the speaker's head
instead of sitting on the centre of the frame.

Usage:
    python tools/track_face.py <video> --start 185 --end 275 -o face.json [--step 0.2]
Output: {"w","h","samples":[{"t","cx","cy","fw","fh"}...]}  (pixels in the source frame;
t in source seconds). Missing detections are interpolated.
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

import mediapipe as mp
import numpy as np

MODEL = Path(__file__).parent / "models" / "blaze_face_short_range.tflite"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("video", type=Path)
    ap.add_argument("--start", type=float, required=True)
    ap.add_argument("--end", type=float, required=True)
    ap.add_argument("--step", type=float, default=0.2)
    ap.add_argument("-o", "--out", type=Path, required=True)
    a = ap.parse_args()

    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                            "stream=width,height", "-of", "csv=p=0", str(a.video)],
                           capture_output=True, text=True, check=True).stdout.strip().split(",")
    W, H = int(probe[0]), int(probe[1])
    sw, sh = 960, int(960 * H / W) // 2 * 2
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-ss", str(a.start), "-to", str(a.end), "-i", str(a.video),
           "-vf", f"fps={1 / a.step},scale={sw}:{sh}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    frames = np.frombuffer(raw, np.uint8).reshape(-1, sh, sw, 3)

    opts = mp.tasks.vision.FaceDetectorOptions(
        base_options=mp.tasks.BaseOptions(model_asset_path=str(MODEL)), min_detection_confidence=0.4)
    rows = []
    with mp.tasks.vision.FaceDetector.create_from_options(opts) as det:
        for i, f in enumerate(frames):
            res = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(f)))
            best = max(res.detections, key=lambda d: d.bounding_box.width * d.bounding_box.height, default=None)
            if best is None:
                rows.append(None)
                continue
            b = best.bounding_box
            k = W / sw
            rows.append(((b.origin_x + b.width / 2) * k, (b.origin_y + b.height / 2) * k, b.width * k, b.height * k))

    t = a.start + np.arange(len(rows)) * a.step
    ok = np.array([r is not None for r in rows])
    if not ok.any():
        raise SystemExit("no face found in range")
    arr = np.array([r if r is not None else (np.nan,) * 4 for r in rows], float)
    for c in range(4):                       # fill gaps, then median + moving-average smooth
        arr[:, c] = np.interp(t, t[ok], arr[ok, c])
        pad = np.pad(arr[:, c], 2, mode="edge")
        arr[:, c] = np.array([np.median(pad[i:i + 5]) for i in range(len(arr))])
        k = 9
        pad = np.pad(arr[:, c], k // 2, mode="edge")
        arr[:, c] = np.convolve(pad, np.ones(k) / k, "valid")
    out = {"w": W, "h": H, "detected": int(ok.sum()), "frames": len(rows),
           "samples": [{"t": round(float(tt), 3), "cx": round(float(r[0]), 1), "cy": round(float(r[1]), 1),
                        "fw": round(float(r[2]), 1), "fh": round(float(r[3]), 1)} for tt, r in zip(t, arr)]}
    a.out.write_text(json.dumps(out))
    print(f"{ok.sum()}/{len(rows)} detected  cx {arr[:,0].min():.0f}-{arr[:,0].max():.0f}  "
          f"cy {arr[:,1].min():.0f}-{arr[:,1].max():.0f}  face {np.median(arr[:,2]):.0f}x{np.median(arr[:,3]):.0f}")


if __name__ == "__main__":
    main()
