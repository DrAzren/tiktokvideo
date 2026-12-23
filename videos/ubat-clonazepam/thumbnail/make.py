"""Render the 1080x1920 thumbnail B. Everything important sits inside the centred 3:4 crop (y 240..1680).
Usage: python make.py -> thumb_b.png"""
from pathlib import Path
import subprocess

HERE = Path(__file__).parent
CSS = """
@font-face{font-family:Bric;src:url(fonts/bricolage-grotesque-latin-800-normal.woff2);font-weight:800}
@font-face{font-family:Fig;src:url(fonts/figtree-latin-800-normal.woff2);font-weight:800}
*{margin:0;box-sizing:border-box} body{width:1080px;height:1920px;overflow:hidden;font-family:Fig;color:#FFF3E2;position:relative;background:#1E0A14}
.bg{position:absolute;inset:0;background:url(bg_b.jpg) center/cover}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,#2A0D1F 0%,#2A0D1F 24%,rgba(42,13,31,.75) 42%,rgba(42,13,31,0) 56%,rgba(42,13,31,0) 74%,rgba(42,13,31,.92) 92%)}
.badge{position:absolute;left:0;right:0;top:290px;display:flex;justify-content:center}
.pill{display:inline-flex;gap:14px;align-items:center;padding:14px 34px;border-radius:18px;background:#4A1735;
 border:3px solid #FFB02E;font:800 34px Fig;letter-spacing:.06em;text-transform:uppercase}
.pill span{color:#FFB02E} .dot{width:11px;height:11px;border-radius:50%;background:#8FF0CF}
.series{position:absolute;left:0;right:0;top:420px;text-align:center;font:800 44px Fig;letter-spacing:.14em;color:#8FF0CF}
.title{position:absolute;left:0;right:0;top:500px;text-align:center;font:800 152px/1 Bric;color:#FFF3E2;letter-spacing:-.02em;text-shadow:0 14px 50px rgba(0,0,0,.6)}
.q{position:absolute;left:40px;right:40px;top:690px;text-align:center;font:800 100px/1.06 Bric;letter-spacing:-.015em;text-shadow:0 10px 40px rgba(0,0,0,.75)}
.q b{color:#FFB02E}
.chips{position:absolute;left:0;right:0;top:1560px;display:flex;justify-content:center}
.chip{padding:18px 34px;border-radius:18px;background:#FFB02E;color:#2A0D1F;font:800 42px Fig;box-shadow:0 14px 40px rgba(0,0,0,.45)}
"""
B = """<div class="bg"></div><div class="sh"></div>
<div class="badge"><div class="pill">Dr Azren<i class="dot"></i><span>Spread Positivity</span></div></div>
<div class="series">SIRI UBAT PSIKIATRI #4</div>
<div class="title">CLONAZEPAM</div>
<div class="q">TENANGKAN PANIK,<br><b>TAPI HATI-HATI!</b></div>
<div class="chips"><div class="chip">Wajib tahu sebelum makan!</div></div>"""

(HERE / "_b.html").write_text(f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{B}</body></html>")
subprocess.run(["node", str(HERE / "shot.cjs")], check=True, cwd=HERE)
(HERE / "_b.html").unlink()
print("ok")
