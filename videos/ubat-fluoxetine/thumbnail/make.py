"""Render two 1080x1920 thumbnails (A/B). Everything important sits inside the centred 3:4 crop
(y 240..1680) so the IG grid crop keeps it. Usage: python make.py -> thumb_a.png, thumb_b.png, preview.png"""
from pathlib import Path
import subprocess

HERE = Path(__file__).parent
CSS = """
@font-face{font-family:Anton;src:url(fonts/anton-latin-400-normal.woff2)}
@font-face{font-family:J;src:url(fonts/plus-jakarta-sans-latin-800-normal.woff2);font-weight:800}
@font-face{font-family:J;src:url(fonts/plus-jakarta-sans-latin-700-normal.woff2);font-weight:700}
*{margin:0;box-sizing:border-box} body{width:1080px;height:1920px;overflow:hidden;font-family:J;color:#fff;position:relative}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.sh{position:absolute;inset:0}
.badge{position:absolute;left:0;right:0;top:290px;display:flex;justify-content:center}
.pill{display:inline-flex;gap:14px;align-items:center;padding:14px 34px;border-radius:99px;background:rgba(4,22,23,.6);
 border:3px solid rgba(255,210,63,.7);font:800 34px J;letter-spacing:.06em;text-transform:uppercase}
.pill span{color:#FFD23F} .dot{width:11px;height:11px;border-radius:50%;background:#5EEAD4}
.series{position:absolute;left:0;right:0;top:420px;text-align:center;font:800 44px J;letter-spacing:.16em;color:#5EEAD4;text-shadow:0 4px 18px rgba(0,0,0,.7)}
.q{position:absolute;left:50px;right:50px;text-align:center;font:400 118px/1.02 Anton;text-shadow:0 10px 40px rgba(0,0,0,.75)}
.q b{color:#FFD23F;font-weight:400}
.title{position:absolute;left:0;right:0;text-align:center;font:400 300px/1 Anton;color:#B79CFF;letter-spacing:.02em;
 text-shadow:0 14px 60px rgba(0,0,0,.7)}
.chips{position:absolute;left:0;right:0;display:flex;justify-content:center;gap:18px;flex-wrap:wrap;padding:0 60px}
.chip{padding:16px 30px;border-radius:22px;background:rgba(8,40,41,.8);border:3px solid #5EEAD4;font:800 40px J}
.chip.y{background:#FFD23F;color:#25306E;border-color:#FFD23F}
"""
A = """<div class="bg" style="background-image:url(bg_a.jpg)"></div>
<div class="sh" style="background:linear-gradient(180deg,rgba(3,18,19,.85) 0%,rgba(3,18,19,.35) 40%,rgba(3,18,19,.25) 58%,rgba(3,18,19,.9) 82%)"></div>
<div class="badge"><div class="pill">Dr Azren<i class="dot"></i><span>Spread Positivity</span></div></div>
<div class="series">SIRI UBAT PSIKIATRI #2</div>
<div class="q" style="top:520px;font-size:150px">PIL BAHAGIA?</div>
<div class="title" style="top:1330px;font-size:196px">FLUOXETINE</div>
<div class="chips" style="top:1570px"><div class="chip">Dos</div><div class="chip">Kajian</div><div class="chip y">Kesan sampingan</div></div>"""
B = """<div class="bg" style="background-image:url(bg_b.jpg)"></div>
<div class="sh" style="background:linear-gradient(180deg,rgba(6,31,32,.9) 0%,rgba(6,31,32,.55) 38%,rgba(6,31,32,.15) 60%,rgba(6,31,32,.85) 85%)"></div>
<div class="badge"><div class="pill">Dr Azren<i class="dot"></i><span>Spread Positivity</span></div></div>
<div class="series">SIRI UBAT PSIKIATRI #2</div>
<div class="title" style="top:500px;font-size:196px">FLUOXETINE</div>
<div class="q" style="top:740px;font-size:96px">BUKAN SEKADAR<br><b>“PIL BAHAGIA”</b></div>
<div class="chips" style="top:1560px"><div class="chip y">Wajib tahu sebelum makan!</div></div>"""

for name, body in (("a", A), ("b", B)):
    (HERE / f"_{name}.html").write_text(f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>")
subprocess.run(["node", str(HERE / "shot.cjs")], check=True, cwd=HERE)
for name in "ab":
    (HERE / f"_{name}.html").unlink()
print("ok")
