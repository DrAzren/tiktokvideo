"""Render the 1080x1920 thumbnail B. Everything important sits inside the centred 3:4 crop (y 240..1680).
bg_b.jpg is a still of broll/m2.mp4 at 1.5 s. Usage: python make.py -> thumb_b.png"""
from pathlib import Path
import subprocess

HERE = Path(__file__).parent
CSS = """
@font-face{font-family:Unb;src:url(fonts/unbounded-latin-900-normal.woff2);font-weight:900}
@font-face{font-family:Sor;src:url(fonts/sora-latin-800-normal.woff2);font-weight:800}
*{margin:0;box-sizing:border-box} body{width:1080px;height:1920px;overflow:hidden;font-family:Sor;color:#FFF8EE;position:relative;background:#0E2148}
.ph{position:absolute;left:0;top:600px;width:1080px;height:1920px;background:url(bg_b.jpg) center/cover}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,#0E2148 0,#0E2148 600px,rgba(14,33,72,.72) 760px,rgba(14,33,72,0) 960px,rgba(14,33,72,0) 1440px,rgba(14,33,72,.85) 1920px)}
.badge{position:absolute;left:0;right:0;top:275px;display:flex;justify-content:center}
.pill{display:inline-flex;gap:14px;align-items:center;padding:14px 34px;border-radius:60px;background:#FFF8EE;color:#0E2148;font:800 34px Sor}
.pill span{color:#E0490C} .dot{width:12px;height:12px;border-radius:50%;background:#FFC53D}
.series{position:absolute;left:0;right:0;top:378px;text-align:center;font:800 42px Sor;letter-spacing:.12em;color:#FFC53D}
.title{position:absolute;left:0;right:0;top:450px;display:flex;justify-content:center}
.title b{font:900 112px/1 Unb;padding:30px 56px 34px;border-radius:110px;background:linear-gradient(180deg,#FF8A3D,#F4581A);box-shadow:inset 0 -10px 0 rgba(120,30,0,.25),0 20px 46px rgba(0,0,0,.4);white-space:nowrap}
.q{position:absolute;left:0;right:0;top:668px;text-align:center;font:900 76px/1.16 Unb;white-space:nowrap;text-shadow:0 6px 30px rgba(6,16,40,.8)}
.q i{font-style:normal;color:#FFC53D;font-size:84px}
.chips{position:absolute;left:0;right:0;top:1530px;display:flex;justify-content:center}
.chip{padding:22px 46px 24px;border-radius:70px;background:#FFF8EE;color:#0E2148;font:800 46px Sor;box-shadow:0 14px 40px rgba(0,0,0,.45)}
"""
B = """<div class="ph"></div><div class="sh"></div>
<div class="badge"><div class="pill">Dr Azren<i class="dot"></i><span>Spread Positivity</span></div></div>
<div class="series">SIRI UBAT PSIKIATRI #7</div>
<div class="title"><b>SERTRALINE</b></div>
<div class="q">BILA UBAT INI<br><i>MULA BERKESAN?</i></div>
<div class="chips"><div class="chip">Jangan putus asa terlalu awal</div></div>"""

(HERE / "_b.html").write_text(f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{B}</body></html>")
subprocess.run(["node", str(HERE / "shot.cjs")], check=True, cwd=HERE)
(HERE / "_b.html").unlink()
print("ok")
