#!/usr/bin/env python3
"""Subtle per-frame face retouch for a talking head: restore detail (GFPGAN v1.4), even the skin, lift the
skin tone a little, define the jawline with a soft under-jaw shadow, and paste the face back into a
pre-upscaled frame. Everything is blended with the original, so identity and expression stay his own.

    retouch_face.py cut.mp4 -o comp/cut_up.mp4 --scale 1.5 \
        --shot 96:1767:640,20,1340,720 --shot 1767:1937:190,75,790,675 --cuts 96,223,... [--frames a:b]

--shot  a:b:x0,y0,x1,y1  frames [a,b) hold the face inside this source-pixel box (one face per shot; frames
                         outside every shot are only upscaled).
--cuts  frame numbers where the picture jumps (landmark smoothing never crosses them).
--frames a:b             render only this chunk (background jobs here die after ~40 min; concat the chunks).
--still n[,n...]         write before/after PNGs for these frames instead of a video.
--cache DIR --src-map F  keep every retouched face (aligned crop, mask, transform) under its SOURCE frame number
                         (F: JSON list, cut frame -> source frame or null). After a re-cut only frames that were
                         never in a cut before go through the networks; the rest is pasted from the cache.

Needs torch plus, on PYTHONPATH, the `gfpgan` and `facexlib` wheels and a torchvision (pure-python parts are
enough: its compiled ops are not used). Weights dir (--weights): GFPGANv1.4.pth, detection_Resnet50_Final.pth,
parsing_parsenet.pth. All Apache-2.0 / MIT; runs on CPU at roughly 2 s a frame (4 cores).
"""
import argparse
import importlib.util
import json
import subprocess
import sys
import types
import warnings
from pathlib import Path

import cv2
import numpy as np

warnings.filterwarnings("ignore")
# a torchvision built for another torch cannot register its compiled ops; nothing here calls them
sys.modules.setdefault("torchvision._meta_registrations", types.ModuleType("torchvision._meta_registrations"))
import torch  # noqa: E402

TEMPLATE = np.array([[192.98138, 239.94708], [318.90277, 240.1936], [256.63416, 314.01935],
                     [201.26117, 371.41043], [313.08905, 371.15118]], np.float32)   # FFHQ 512 five-point template
SKIN, NOSE, GLASS, L_EAR, R_EAR, MOUTH, U_LIP, L_LIP, NECK, CLOTH, HAIR = 1, 10, 6, 7, 8, 11, 12, 13, 14, 16, 17


def load_gfpgan(weights: Path):
    """The clean GFPGAN arch only needs two trivial things from basicsr: stub them instead of installing it."""
    reg = types.ModuleType("basicsr.utils.registry")

    class _Reg:
        def register(self, *a, **k):
            return (lambda c: c) if not a else a[0]
    reg.ARCH_REGISTRY = _Reg()
    au = types.ModuleType("basicsr.archs.arch_util")

    def default_init_weights(module_list, scale=1, bias_fill=0, **kw):
        pass                                             # weights come from the checkpoint
    au.default_init_weights = default_init_weights
    for name, mod in (("basicsr", types.ModuleType("basicsr")), ("basicsr.utils", types.ModuleType("basicsr.utils")),
                      ("basicsr.utils.registry", reg), ("basicsr.archs", types.ModuleType("basicsr.archs")),
                      ("basicsr.archs.arch_util", au)):
        sys.modules.setdefault(name, mod)
    arch_dir = Path(importlib.util.find_spec("facexlib").origin).parents[1] / "gfpgan" / "archs"
    pkg = types.ModuleType("gfpgan_archs")
    pkg.__path__ = [str(arch_dir)]
    sys.modules["gfpgan_archs"] = pkg
    for name in ("stylegan2_clean_arch", "gfpganv1_clean_arch"):
        spec = importlib.util.spec_from_file_location(f"gfpgan_archs.{name}", arch_dir / f"{name}.py")
        mod = importlib.util.module_from_spec(spec)
        sys.modules[f"gfpgan_archs.{name}"] = mod
        spec.loader.exec_module(mod)
    net = sys.modules["gfpgan_archs.gfpganv1_clean_arch"].GFPGANv1Clean(
        out_size=512, num_style_feat=512, channel_multiplier=2, decoder_load_path=None, fix_decoder=False,
        num_mlp=8, input_is_latent=True, different_w=True, narrow=1, sft_half=True)
    ck = torch.load(weights / "GFPGANv1.4.pth", map_location="cpu")
    net.load_state_dict(ck.get("params_ema", ck.get("params")), strict=True)
    return net.eval()


def reader(path, vf, w, h, a=None, b=None):
    sel = f"trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS," if a is not None else ""
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-an", "-vf",
           f"{sel}{vf}scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=bgr24", "-f", "rawvideo", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = w * h * 3
    while True:
        buf = p.stdout.read(n)
        if len(buf) < n:
            break
        yield np.frombuffer(buf, np.uint8).reshape(h, w, 3)
    p.wait()


def smooth(pts: np.ndarray, ok: np.ndarray, cuts: set, first: int, sigma: float = 1.3) -> np.ndarray:
    """Gaussian-smooth 5-point landmarks in time, never across a cut; frames without a detection borrow the
    nearest one of their segment."""
    out = pts.copy()
    n = len(pts)
    bounds = [0] + sorted(c - first for c in cuts if 0 < c - first < n) + [n]
    for s, e in zip(bounds, bounds[1:]):
        idx = [i for i in range(s, e) if ok[i]]
        if not idx:
            continue
        for i in range(s, e):                            # fill holes
            if not ok[i]:
                out[i] = pts[min(idx, key=lambda j: abs(j - i))]
        seg = out[s:e].copy()
        r = int(3 * sigma)
        for i in range(e - s):
            lo, hi = max(0, i - r), min(e - s, i + r + 1)
            wts = np.exp(-0.5 * ((np.arange(lo, hi) - i) / sigma) ** 2)
            out[s + i] = (seg[lo:hi] * wts[:, None, None]).sum(0) / wts.sum()
    return out


def retouch_aligned(src: np.ndarray, net, parse, a, lab=None):
    """src: aligned 512 BGR uint8 crop. Returns (retouched BGR float 0..255, paste mask 0..1, label map).
    Pass the previous frame's label map to skip the (slow) parsing net: the crop is stabilised on the landmarks,
    so the regions barely move from one frame to the next."""
    t = torch.from_numpy(src[:, :, ::-1].copy()).permute(2, 0, 1).float().div(255).sub(0.5).div(0.5)[None]
    with torch.no_grad():
        out = net(t, return_rgb=False, weight=0.5, randomize_noise=False)[0]   # fixed noise: no per-frame shimmer
        rest = out.clamp(-1, 1).add(1).div(2)            # RGB 0..1
        if lab is None:
            with torch.autocast("cpu", dtype=torch.bfloat16):
                lab = parse(rest.sub(0.5).div(0.5))[0].float().argmax(1)[0].numpy()
    rest = (rest[0].permute(1, 2, 0).numpy()[:, :, ::-1] * 255).astype(np.float32)
    srcf = src.astype(np.float32)

    def m(*labels, blur=9):
        k = np.isin(lab, labels).astype(np.float32)
        return cv2.GaussianBlur(k, (0, 0), blur) if blur else k

    skin = m(SKIN, NOSE, blur=5) * (1 - m(GLASS, blur=3))
    # 1. detail: more of the restored face on skin (blemishes go), less on eyes/mouth/hair (expression stays his)
    wgt = a.detail * 0.78 + (a.skin - a.detail * 0.78) * skin
    wgt *= 1 - (1 - a.eyes) * m(4, 5, GLASS, blur=6)     # eyes and lenses: a blink must stay a blink
    img = srcf + (rest - srcf) * wgt[:, :, None]
    # 2. skin: light edge-preserving smoothing on top
    if a.smooth > 0:
        sm = cv2.bilateralFilter(np.clip(img, 0, 255).astype(np.uint8), 9, 26, 6).astype(np.float32)
        img += (sm - img) * (a.smooth * skin)[:, :, None]
    # 3. fairer: lift skin lightness, pull a little redness out (face, ears, neck alike so nothing mismatches)
    tone = np.clip(skin + m(L_EAR, R_EAR, NECK, blur=7), 0, 1)
    L = cv2.cvtColor(np.clip(img, 0, 255).astype(np.uint8), cv2.COLOR_BGR2LAB).astype(np.float32)
    lift = a.fair * 255 * (1 - (L[:, :, 0] / 255 - 0.55) ** 2 * 2.2).clip(0.2, 1)     # mid-tones most, highlights least
    L[:, :, 0] += lift * tone
    L[:, :, 1] += (128 - L[:, :, 1]) * 0.10 * a.fair / 0.05 * tone * 0.3
    # 4. jawline: a soft shadow on the neck right under the jaw edge
    if a.jaw > 0:
        face = np.isin(lab, (SKIN, NOSE, MOUTH, U_LIP, L_LIP)).astype(np.uint8)
        neck = (lab == NECK).astype(np.uint8)
        dist = cv2.distanceTransform(1 - face, cv2.DIST_L2, 5)
        ys = np.arange(512, dtype=np.float32)[:, None]
        below = np.clip((ys - 330) / 40, 0, 1)                        # only under mouth level
        sh = cv2.GaussianBlur(neck.astype(np.float32) * np.exp(-dist / 26.0) * below, (0, 0), 4)
        L[:, :, 0] *= 1 - a.jaw * sh
    img = cv2.cvtColor(np.clip(L, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32)
    # paste mask: face, ears, neck and the hair inside the crop, feathered, never touching the crop border
    keep = (~np.isin(lab, (0, CLOTH, 18))).astype(np.float32)
    keep = cv2.GaussianBlur(cv2.erode(keep, np.ones((9, 9), np.uint8)), (0, 0), 9)
    win = np.zeros((512, 512), np.float32)
    win[40:-40, 40:-40] = 1
    return img, keep * cv2.GaussianBlur(win, (0, 0), 16), lab


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--scale", type=float, default=1.5)
    ap.add_argument("--shot", action="append", default=[], help="a:b:x0,y0,x1,y1")
    ap.add_argument("--cuts", default="")
    ap.add_argument("--frames", default=None, help="a:b")
    ap.add_argument("--still", default=None)
    ap.add_argument("--weights", default=str(Path.home() / ".cache" / "retouch"))
    ap.add_argument("--detail", type=float, default=0.8, help="0..1 share of the restored face off the skin (×0.78)")
    ap.add_argument("--skin", type=float, default=0.82, help="0..1 share of the restored face on skin")
    ap.add_argument("--eyes", type=float, default=0.6, help="0..1 multiplier of the restored share on eyes/glasses")
    ap.add_argument("--smooth", type=float, default=0.18)
    ap.add_argument("--fair", type=float, default=0.045, help="skin lightness lift (fraction of full range)")
    ap.add_argument("--jaw", type=float, default=0.16, help="strength of the under-jaw shadow")
    ap.add_argument("--det-scale", type=float, default=0.5, help="detect on the shot box scaled by this")
    ap.add_argument("--parse-every", type=int, default=3, help="re-run the face-parsing net every N frames")
    ap.add_argument("--cache", default=None)
    ap.add_argument("--src-map", default=None)
    ap.add_argument("--fps", default=None)
    ap.add_argument("--crf", default="14")
    a = ap.parse_args()

    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                         "stream=width,height,r_frame_rate,nb_frames", "-of", "csv=p=0", a.video],
                        capture_output=True, text=True).stdout.strip().split(",")
    W, H, fps, total = int(pr[0]), int(pr[1]), a.fps or pr[2], int(pr[3])
    UW, UH = int(round(W * a.scale / 2)) * 2, int(round(H * a.scale / 2)) * 2
    shots = []
    for s in a.shot:
        f0, f1, box = s.split(":")
        shots.append((int(f0), int(f1), tuple(int(v) for v in box.split(","))))
    cuts = {int(c) for c in a.cuts.split(",") if c} | {s[0] for s in shots} | {s[1] for s in shots}
    A, B = (int(v) for v in a.frames.split(":")) if a.frames else (0, total)
    stills = sorted(int(v) for v in a.still.split(",")) if a.still else None
    if stills:
        A, B = max(0, stills[0] - 4), min(total, stills[-1] + 5)

    def shot_of(n):
        for f0, f1, box in shots:
            if f0 <= n < f1:
                return box
        return None

    import torchvision

    def nms(boxes, scores, iou_threshold):                         # torchvision's compiled nms is not loadable here
        order, keep = scores.argsort(descending=True), []
        while order.numel():
            i = order[0]
            keep.append(int(i))
            if order.numel() == 1:
                break
            rest = order[1:]
            lt, rb = torch.maximum(boxes[i, :2], boxes[rest, :2]), torch.minimum(boxes[i, 2:], boxes[rest, 2:])
            inter = (rb - lt).clamp(min=0).prod(1)
            area = lambda b: (b[..., 2] - b[..., 0]) * (b[..., 3] - b[..., 1])
            order = rest[inter / (area(boxes[i]) + area(boxes[rest]) - inter) <= iou_threshold]
        return torch.tensor(keep, dtype=torch.long)
    torchvision.ops.nms = nms
    from facexlib.detection import init_detection_model
    from facexlib.parsing import init_parsing_model
    torch.set_grad_enabled(False)
    det = init_detection_model("retinaface_resnet50", half=False, device="cpu", model_rootpath=a.weights)
    parse = init_parsing_model("parsenet", device="cpu", model_rootpath=a.weights)
    net = load_gfpgan(Path(a.weights))

    cache = Path(a.cache) if a.cache else None
    srcmap = json.load(open(a.src_map)) if a.src_map else None
    if cache:
        cache.mkdir(parents=True, exist_ok=True)

    def key(n):                                          # cache entry of cut frame n (None: not cacheable)
        if cache is None or srcmap is None or n >= len(srcmap) or srcmap[n] is None:
            return None
        return cache / f"{srcmap[n]:07d}"

    def thumb(fr, M):                                    # fingerprint of the aligned face, to recognise a source frame
        c = cv2.warpAffine(fr, M, (512, 512), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)
        return cv2.resize(cv2.cvtColor(c, cv2.COLOR_BGR2GRAY), (48, 48), interpolation=cv2.INTER_AREA).astype(np.float32)

    hit = {}                                             # cut frame -> cache entry that really is this picture

    def cached(n, fr=None):
        """A cut can land one source frame off the EDL arithmetic (seek rounding), so the entry is chosen by
        picture: among the frame's own entry and its neighbours, the one whose stored fingerprint is closest."""
        if n in hit or fr is None:
            return hit.get(n)
        hit[n], k0 = None, key(n)
        if k0 is not None:
            best = None
            for d in (0, -1, 1):
                k = k0.with_name(f"{int(k0.name) + d:07d}")
                if k.with_suffix(".npz").exists():
                    z = np.load(k.with_suffix(".npz"))
                    e = float(np.abs(thumb(fr, z["M"]) - z["thumb"]).mean())
                    if best is None or e < best[0]:
                        best = (e, k)
            if best is not None and best[0] < 2.0 and (best[1] == k0 or k0.with_suffix(".npz").exists()):
                hit[n] = best[1]
        return hit[n]

    # pass 1: landmarks
    pts, ok = np.zeros((B - A, 5, 2), np.float32), np.zeros(B - A, bool)
    for i, fr in enumerate(reader(a.video, "", W, H, A, B)):
        box = shot_of(A + i)
        if box is None:
            continue
        if cached(A + i, fr):
            pts[i], ok[i] = np.load(hit[A + i].with_suffix(".npz"))["pts"], True
            continue
        x0, y0, x1, y1 = box
        d = det.detect_faces(cv2.resize(fr[y0:y1, x0:x1], None, fx=a.det_scale, fy=a.det_scale,
                                        interpolation=cv2.INTER_AREA), 0.6)
        if len(d):
            best = d[np.argmax((d[:, 2] - d[:, 0]) * (d[:, 3] - d[:, 1]))]
            pts[i] = best[5:15].reshape(5, 2) / a.det_scale + (x0, y0)
            ok[i] = True
    miss = [A + i for i in range(B - A) if shot_of(A + i) is not None and not ok[i]]
    print(f"landmarks: {int(ok.sum())} frames, {len(miss)} without a detection {miss[:12]}", flush=True)
    raw = pts.copy()
    pts = smooth(pts, ok, cuts, A)
    have = ok.copy()
    for i in range(B - A):                               # a hole filled from a neighbour counts as usable
        have[i] = shot_of(A + i) is not None and pts[i].any()

    # pass 2: retouch + paste into the upscaled frame
    enc = None
    if not stills:
        enc = subprocess.Popen(
            ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{UW}x{UH}",
             "-r", fps, "-i", "-", "-vf", "scale=in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p",
             "-c:v", "libx264", "-crf", a.crf, "-preset", "fast", "-g", str(round(eval(fps))), "-colorspace", "bt709",
             "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", a.out], stdin=subprocess.PIPE)
    up_vf = f"scale={UW}:{UH}:flags=lanczos,unsharp=5:5:0.5:5:5:0.0,"
    ups = reader(a.video, up_vf, UW, UH, A, B)
    lab, since = None, 0
    for i, (fr, up) in enumerate(zip(reader(a.video, "", W, H, A, B), ups)):
        n = A + i
        if stills and n not in stills:
            continue
        up = up.copy()
        if have[i]:
            if cached(n):
                k = hit[n]
                M = np.load(k.with_suffix(".npz"))["M"]
                img = cv2.imread(str(k) + ".png").astype(np.float32)
                mask = cv2.imread(str(k) + "_m.png", cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255
                lab, since = None, 0
            else:
                M = cv2.estimateAffinePartial2D(pts[i], TEMPLATE, method=cv2.LMEDS)[0]
                crop = cv2.warpAffine(fr, M, (512, 512), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
                if n in cuts or since >= a.parse_every:
                    lab, since = None, 0
                img, mask, lab = retouch_aligned(crop, net, parse, a, lab)
                since += 1
                if key(n) is not None and not stills:
                    k = key(n)
                    cv2.imwrite(str(k) + ".png", np.clip(img, 0, 255).astype(np.uint8))
                    cv2.imwrite(str(k) + "_m.png", (mask * 255).astype(np.uint8))
                    np.savez(k.with_suffix(".npz"), M=M, pts=raw[i], thumb=thumb(fr, M))
            Mi = cv2.invertAffineTransform(M) * a.scale                     # aligned -> upscaled frame
            corners = (Mi @ np.array([[0, 0, 1], [512, 0, 1], [512, 512, 1], [0, 512, 1]], np.float32).T).T
            bx0, by0 = np.floor(corners.min(0)).astype(int).clip(0)
            bx1 = int(min(UW, np.ceil(corners[:, 0].max())))
            by1 = int(min(UH, np.ceil(corners[:, 1].max())))
            Mi[:, 2] -= (bx0, by0)
            size = (bx1 - bx0, by1 - by0)
            wi = cv2.warpAffine(img, Mi, size, flags=cv2.INTER_AREA if a.scale < 1.7 else cv2.INTER_CUBIC)
            wm = cv2.warpAffine(mask, Mi, size, flags=cv2.INTER_LINEAR)[:, :, None]
            roi = up[by0:by1, bx0:bx1].astype(np.float32)
            up[by0:by1, bx0:bx1] = np.clip(roi + (wi - roi) * wm, 0, 255).astype(np.uint8)
        if stills:
            base = next(f for j, f in enumerate(reader(a.video, up_vf, UW, UH, n, n + 1)))
            cv2.imwrite(f"{a.out}_{n}_before.png", base)
            cv2.imwrite(f"{a.out}_{n}_after.png", up)
            print("still", n, flush=True)
        else:
            enc.stdin.write(up.tobytes())
            if i % 50 == 0:
                print(f"frame {n} ({i}/{B - A})", flush=True)
    if enc:
        enc.stdin.close()
        enc.wait()
        print("wrote", a.out, flush=True)


if __name__ == "__main__":
    main()
