"""Render the 1080x1920 thumbnail B. Everything important sits inside the centred 3:4 crop (y 240..1680).
bg_b.jpg is a still of broll/e_b1.mp4 at 1.9 s. Usage: python make.py -> thumb_b.png"""
from pathlib import Path
import subprocess

HERE = Path(__file__).parent
CSS = """
@font-face{font-family:Bow;src:url(fonts/bowlby-one-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:Out;src:url(fonts/outfit-latin-900-normal.woff2);font-weight:900}
*{margin:0;box-sizing:border-box} body{width:1080px;height:1920px;overflow:hidden;font-family:Out;color:#FFF6E3;position:relative;background:#12392F url(gr.png)}
.badge{position:absolute;left:0;right:0;top:275px;display:flex;justify-content:center}
.pill{display:inline-flex;gap:14px;align-items:center;padding:14px 34px;border-radius:16px;background:#12392F;border:4px solid #FFD76A;font:900 34px Out;letter-spacing:.06em;text-transform:uppercase}
.pill span{color:#FFD76A} .dot{width:12px;height:12px;border-radius:50%;background:#F4502E}
.series{position:absolute;left:0;right:0;top:385px;text-align:center;font:900 44px Out;letter-spacing:.14em;color:#FFD76A}
.title{position:absolute;left:0;right:0;top:455px;display:flex;justify-content:center}
.title b{font:400 126px/1 Bow;padding:24px 44px 28px;border-radius:26px;background:#F4502E;box-shadow:inset 0 0 0 8px #F4502E,inset 0 0 0 14px rgba(255,246,227,.88),0 20px 46px rgba(0,0,0,.45);white-space:nowrap}
.q{position:absolute;left:0;right:0;top:668px;text-align:center;font:400 88px/1.12 Bow;white-space:nowrap}
.q i{font-style:normal;color:#FFD76A;font-size:104px}
.plate{position:absolute;left:180px;top:920px;width:720px;height:720px;border-radius:50%;background:#fff;box-shadow:0 40px 90px rgba(0,0,0,.5),inset 0 0 0 9px #E9DFC7}
.plate div{position:absolute;inset:62px;border-radius:50%;background:url(bg_b.jpg) 50% 34%/cover;box-shadow:0 0 0 6px #E9DFC7}
.chips{position:absolute;left:0;right:0;top:1545px;display:flex;justify-content:center}
.chip{padding:20px 40px;border-radius:20px;background:#FFD76A;color:#12392F;font:900 46px Out;box-shadow:0 14px 40px rgba(0,0,0,.45)}
"""
B = """<div class="badge"><div class="pill">Dr Azren<i class="dot"></i><span>Spread Positivity</span></div></div>
<div class="series">SIRI UBAT PSIKIATRI #6</div>
<div class="title"><b>LURASIDONE</b></div>
<div class="q">KENAPA PERLU<br><i>MAKAN DULU?</i></div>
<div class="plate"><div></div></div>
<div class="chips"><div class="chip">Wajib tahu sebelum ambil!</div></div>"""

(HERE / "_b.html").write_text(f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{B}</body></html>")
subprocess.run(["node", str(HERE / "shot.cjs")], check=True, cwd=HERE)
(HERE / "_b.html").unlink()
print("ok")
