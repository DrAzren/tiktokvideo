"""Shorten every pause in vo_raw to KEEP s, then time-stretch by TEMPO (pitch kept)."""
import subprocess, re, sys
SRC, KEEP, TEMPO = "vo_raw.mp3", 0.16, float(sys.argv[1]) if len(sys.argv) > 1 else 1.2
log = subprocess.run(["ffmpeg","-hide_banner","-i",SRC,"-af","silencedetect=n=-35dB:d=0.25","-f","null","-"],
                     capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",SRC]))
keep, t = [], 0.0
for s, e in zip(st, en):
    if e >= dur - 0.05: continue
    mid = (s + e) / 2
    keep.append((t, mid - KEEP / 2)); t = mid + KEEP / 2
keep.append((t, dur))
parts = "".join(f"[0:a]atrim={a:.4f}:{b:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={b-a-0.01:.4f}:d=0.01[p{i}];" for i,(a,b) in enumerate(keep))
fc = parts + "".join(f"[p{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1,rubberband=tempo={TEMPO}:pitchq=quality:formant=preserved[o]"
subprocess.run(["ffmpeg","-y","-hide_banner","-loglevel","error","-i",SRC,"-filter_complex",fc,"-map","[o]","-ar","48000","vo.wav"], check=True)
print(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","vo.wav"]).decode())
