"""Per-project settings for the shorts pipeline.

A short lives at videos/<project>/shorts/<short>; the project folder holds raw/, edit/ and an optional
pipeline.json overriding the defaults below (the TV AlHijrah values):

    fps               frame rate of the source (the cut and the composition keep it)
    seek_bias_frames  frames by which an ffmpeg seek lands later than a from-start decode of the audio
                      (an edit-list skip in the audio stream; measure with tools/check_sync.py, see edl.py)
    src_id            source key written into edl.json
    source            source file, relative to the project folder
"""
import json
from pathlib import Path

DEFAULTS = {"fps": 30, "seek_bias_frames": 1, "src_id": "tvah", "source": "raw/interview.mp4"}


def project_of(short) -> Path:
    return Path(short).resolve().parents[1]


def load(project) -> dict:
    cfg = dict(DEFAULTS)
    p = Path(project) / "pipeline.json"
    if p.exists():
        cfg.update(json.loads(p.read_text()))
    cfg["seek_bias"] = cfg["seek_bias_frames"] / cfg["fps"]
    return cfg
