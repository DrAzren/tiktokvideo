"""Render the 1080x1920 thumbnail B. Everything important sits inside the centred 3:4 crop (y 240..1680).
bg_b.jpg is a still of broll/src3d/o4.py. Usage: python make.py -> thumb_b.png"""
from pathlib import Path
import random, subprocess

HERE = Path(__file__).parent
random.seed(5)
edge = [(x, 985 + random.randint(-16, 16)) for x in range(0, 1081, 30)]
def poly(dy): return "polygon(0 0,1080px 0," + ",".join(f"{x}px {y+dy}px" for x, y in reversed(edge)) + ")"
CSS = """
@font-face{font-family:Baloo;src:url(fonts/baloo-2-800.woff2);font-weight:800}
@font-face{font-family:Nun;src:url(fonts/nunito-800.woff2);font-weight:800}
*{margin:0;box-sizing:border-box} body{width:1080px;height:1920px;overflow:hidden;font-family:Nun;color:#fff;position:relative;background:#C08E9E}
.bg{position:absolute;left:0;top:520px;width:1080px;height:1920px;background:url(bg_b.jpg) center/cover;filter:saturate(1.35) brightness(1.12)}
.torn{position:absolute;inset:0;background:#FFF9EC;clip-path:EDGE1}
.top{position:absolute;inset:0;background:linear-gradient(rgba(255,255,255,.09) 2px,transparent 2px) 0 0/54px 54px,linear-gradient(90deg,rgba(255,255,255,.09) 2px,transparent 2px) 0 0/54px 54px,#2F5BFF;clip-path:EDGE0}
.badge{position:absolute;left:0;right:0;top:285px;display:flex;justify-content:center}
.pill{display:inline-flex;gap:14px;align-items:center;padding:14px 34px;border-radius:40px;background:#fff;font:800 34px Nun;letter-spacing:.06em;text-transform:uppercase;color:#1B1B3A}
.pill span{color:#2F5BFF} .dot{width:11px;height:11px;border-radius:50%;background:#FF4F83}
.series{position:absolute;left:0;right:0;top:400px;text-align:center;font:800 42px Nun;letter-spacing:.12em;color:#FFD93B}
.tiles{position:absolute;left:0;right:0;top:475px;display:flex;justify-content:center;gap:22px}
.tiles b{width:226px;height:226px;border-radius:34px;display:grid;place-items:center;font:800 200px/1 Baloo;padding-top:22px;box-shadow:0 12px 0 rgba(27,27,58,.35)}
.q{position:absolute;left:30px;right:30px;top:735px;text-align:center;font:800 100px/1.02 Baloo;letter-spacing:-.01em}
.q i{font-style:normal;color:#FFD93B}
.chips{position:absolute;left:0;right:0;top:1560px;display:flex;justify-content:center}
.chip{padding:18px 36px;border-radius:16px;background:#1B1B3A;color:#FFD93B;font:800 42px Nun;box-shadow:0 14px 40px rgba(0,0,0,.3)}
""".replace("EDGE1", poly(16)).replace("EDGE0", poly(0))
B = """<div class="bg"></div><div class="torn"></div><div class="top"></div>
<div class="badge"><div class="pill">Dr Azren<i class="dot"></i><span>Spread Positivity</span></div></div>
<div class="series">SIRI RAWATAN PSIKIATRI #5</div>
<div class="tiles"><b style="background:#fff;color:#2F5BFF">C</b><b style="background:#FF4F83">B</b><b style="background:#FFD93B;color:#1B1B3A">T</b></div>
<div class="q">BOLEH KE RAWAT<br><i>TANPA UBAT?</i></div>
<div class="chips"><div class="chip">Wajib tahu sebelum mula terapi!</div></div>"""

(HERE / "_b.html").write_text(f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{B}</body></html>")
subprocess.run(["node", str(HERE / "shot.cjs")], check=True, cwd=HERE)
(HERE / "_b.html").unlink()
print("ok")
