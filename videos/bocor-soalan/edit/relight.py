"""Lift the shadow on the forehead (overhead light blocked by the hair) without touching hair or wall.

Per frame: find the face (Haar, on a small copy, smoothed over time), build a skin mask, estimate the
low-frequency skin illumination, and raise the upper face toward the cheek level. The gain map is
computed at 1/4 res and smoothed in time, so there is no flicker or edge halo.

Usage: relight.py <in> <out.mp4>            full render (audio copied)
       relight.py <in> --preview t1,t2,...  before/after sheet -> verify/relight_preview.jpg
"""

import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

E = Path(__file__).parent
S = 4                 # analysis downscale
ALPHA = 1.0           # how far the shadow is pulled to the target (1 = fully flat)
GMAX = 2.8            # max luminance gain
EMA_BOX, EMA_GAIN = 0.12, 0.35
SAT = 0.10            # extra saturation where lifted (shadowed skin reads grey)

cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")


class Relighter:
    def __init__(self) -> None:
        self.box = None
        self.gain = None

    def face(self, small_gray: np.ndarray):
        f = cascade.detectMultiScale(small_gray, 1.15, 5, minSize=(60, 60))
        if len(f):
            x, y, w, h = max(f, key=lambda b: b[2] * b[3]).astype(float)
            b = np.array([x, y, w, h])
            self.box = b if self.box is None else self.box + EMA_BOX * (b - self.box)
        return self.box

    def __call__(self, frame: np.ndarray) -> np.ndarray:
        H, W = frame.shape[:2]
        small = cv2.resize(frame, (W // S, H // S), interpolation=cv2.INTER_AREA)
        box = self.face(cv2.cvtColor(small, cv2.COLOR_BGR2GRAY))
        if box is None:
            return frame
        x, y, w, h = box
        ycc = cv2.cvtColor(small, cv2.COLOR_BGR2YCrCb).astype(np.float32)
        Y, Cr, Cb = ycc[..., 0], ycc[..., 1], ycc[..., 2]
        # skin: warm chroma, not hair-dark; soft edges
        skin = (np.clip((Cr - 134) / 8, 0, 1) * np.clip((127 - Cb) / 8, 0, 1) * np.clip((Y - 22) / 18, 0, 1))
        hh, ww = Y.shape
        yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
        cx, cy = x + w / 2, y + h / 2
        # face ellipse (a little taller than the Haar box so it reaches the hairline)
        ell = 1 - np.clip((((xx - cx) / (0.62 * w)) ** 2 + ((yy - (cy - 0.06 * h)) / (0.78 * h)) ** 2 - 0.75) / 0.25, 0, 1)
        m = cv2.GaussianBlur(skin * ell, (0, 0), 2.0)
        # target = bright cheek level (lit skin below the eyes)
        cheek = (yy > cy) & (yy < cy + 0.35 * h) & (m > 0.6)
        if cheek.sum() < 50:
            return frame
        target = np.percentile(Y[cheek], 60)
        # low-frequency illumination over skin only (normalised blur ignores hair/wall)
        sig = 0.11 * w
        illum = cv2.GaussianBlur(Y * m, (0, 0), sig) / (cv2.GaussianBlur(m, (0, 0), sig) + 1e-3)
        g = np.clip((target / np.maximum(illum, 1.0)) ** ALPHA, 1.0, GMAX)
        # only above the eye line fades in fully; cheeks and jaw are left alone
        upper = np.clip((cy + 0.08 * h - yy) / (0.22 * h), 0, 1)
        g = 1 + (g - 1) * m * upper
        g = cv2.GaussianBlur(g, (0, 0), 3.0)
        self.gain = g if self.gain is None else self.gain + EMA_GAIN * (g - self.gain)
        G = cv2.resize(self.gain, (W, H), interpolation=cv2.INTER_CUBIC)[..., None]
        f = frame.astype(np.float32)
        out = f * G
        # roll off highlights so lifted skin never clips, and add a touch of saturation where lifted
        lum = out.mean(2, keepdims=True)
        out = lum + (out - lum) * (1 + SAT * np.clip(G - 1, 0, 1))
        over = np.clip((out - 215) / 40, 0, 1)
        out = out * (1 - over) + (215 + 40 * (1 - np.exp(-(out - 215) / 40))) * over
        return np.clip(out, 0, 255).astype(np.uint8)


def frames(path: str, start: float | None = None, n: int | None = None):
    W, H = 1080, 1920
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(start)] if start is not None else []) + ["-i", path]
    cmd += (["-frames:v", str(n)] if n else []) + ["-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    while True:
        buf = p.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        yield np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    p.wait()


def main() -> None:
    src = sys.argv[1]
    if sys.argv[2] == "--preview":
        tiles = []
        for t in sys.argv[3].split(","):
            r = Relighter()
            fr = list(frames(src, float(t), 20))   # warm up the smoothing
            for f in fr:
                o = r(f)
            pair = np.hstack([fr[-1][380:1250, 140:940], o[380:1250, 140:940]])
            tiles.append(cv2.resize(pair, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA))
        cv2.imwrite(str(E / "verify/relight_preview.jpg"), np.vstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return
    out = sys.argv[2]
    enc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-",
         "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-g", "15",
         "-pix_fmt", "yuv420p", "-c:a", "copy", out], stdin=subprocess.PIPE)
    r = Relighter()
    for i, f in enumerate(frames(src)):
        enc.stdin.write(r(f).tobytes())
        if i % 600 == 0:
            print(i, flush=True)
    enc.stdin.close()
    enc.wait()


if __name__ == "__main__":
    main()
