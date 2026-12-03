"""TikTok cover (1080x1920) for the SPM-leak video. Everything important sits inside the centre 3:4
(y 240-1680), which is what the profile grid shows.

Usage: make_thumb.py [speaker_time_s]   -> thumb/cover.png, thumb/cover.jpg
"""

import subprocess
import sys
from pathlib import Path

T = Path(__file__).parent
V = T.parent
INK, PAPER, RED, YEL = "#0B0B0F", "#F4EDE0", "#E5262B", "#FFD60A"


def still(src: Path, t: float, out: Path) -> None:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(src), "-frames:v", "1", str(out)], check=True)


def main() -> None:
    t = float(sys.argv[1]) if len(sys.argv) > 1 else 139.2
    still(V / "edit" / "cut.mp4", t, T / "speaker.png")
    still(V / "graphics" / "public" / "broll" / "01_hall.mp4", 2.0, T / "hall.png")
    fonts = "../graphics/public/fonts"
    (T / "cover.html").write_text(f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:"Anton";src:url("{fonts}/Anton-400.woff2") format("woff2");}}
@font-face{{font-family:"PJS";src:url("{fonts}/PlusJakartaSans-800.woff2") format("woff2");font-weight:800;}}
*{{box-sizing:border-box}} html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:{INK}}}
.spk{{position:absolute;left:0;top:365px;width:1080px;height:1920px;object-fit:cover;filter:contrast(1.06) saturate(1.08)}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(0,0,0,.55) 86%,rgba(0,0,0,.8) 100%)}}
.edge{{position:absolute;left:0;top:0;width:1080px;height:900px;background:{RED};clip-path:polygon(0 0,100% 0,100% 776px,0 876px)}}
.top{{position:absolute;left:0;top:0;width:1080px;height:900px;background:{INK};clip-path:polygon(0 0,100% 0,100% 760px,0 860px);overflow:hidden}}
.top img{{position:absolute;left:0;top:-420px;width:1080px;opacity:.42;filter:saturate(.7)}}
.top i{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,11,15,.75) 0%,rgba(11,11,15,.15) 55%,rgba(11,11,15,.6) 100%)}}
.k{{position:absolute;left:64px;top:252px;font:800 40px/1 "PJS";letter-spacing:.2em;color:{YEL}}}
.h1{{position:absolute;left:58px;top:298px;font:400 196px/1 "Anton";color:#fff;white-space:nowrap;text-shadow:0 8px 0 rgba(0,0,0,.5)}}
.h2{{position:absolute;left:52px;top:500px;font:400 222px/1 "Anton";color:{PAPER};background:{RED};padding:2px 30px 0;transform:rotate(-4deg);
  transform-origin:0 50%;box-shadow:0 24px 50px rgba(0,0,0,.55)}}
.q{{position:absolute;left:-20px;width:1120px;top:762px;text-align:center;transform:rotate(-5.3deg)}}
.q span{{display:block;font:400 72px/1 "Anton";color:{INK};background:{YEL};padding:16px 0 6px;white-space:nowrap;box-shadow:0 14px 34px rgba(0,0,0,.5)}}
.q b{{color:{RED};font-weight:400}}
</style></head><body>
<img class="spk" src="speaker.png"><div class="shade"></div>
<div class="edge"></div><div class="top"><img src="hall.png"><i></i></div>
<div class="k">SPM · KERTAS DIULANG</div>
<div class="h1">SOALAN SPM</div>
<div class="h2">BOCOR.</div>
<div class="q"><span>APA JADI PADA <b>MENTAL</b> PELAJAR?</span></div>
</body></html>""")
    js = """
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + process.argv[1] + '/cover.html');
  await p.evaluate(() => document.fonts.ready);
  const ok = await p.evaluate(() => document.fonts.check('100px Anton') && document.fonts.check('800 40px PJS'));
  if (!ok) throw new Error('web fonts did not load');
  await p.screenshot({ path: process.argv[1] + '/cover.png' });
  await b.close();
})();
"""
    subprocess.run(["node", "-e", js, str(T)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(T / "cover.png"), "-q:v", "2", str(T / "cover.jpg")], check=True)
    print("cover ->", T / "cover.png", T / "cover.jpg")


if __name__ == "__main__":
    main()
