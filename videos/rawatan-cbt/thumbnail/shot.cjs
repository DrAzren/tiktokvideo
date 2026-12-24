// Screenshot _a.html/_b.html at 1080x1920 after fonts load; fail if a web font fell back.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const n of ['b']) {
    await pg.goto('file://' + __dirname + `/_${n}.html`);
    await pg.evaluate(() => document.fonts.ready);
    await pg.waitForTimeout(300);
    const ok = await pg.evaluate(() => document.fonts.check('800 200px Baloo') && document.fonts.check('800 40px Nun'));
    if (!ok) throw new Error('font fallback in ' + n);
    await pg.screenshot({ path: __dirname + `/thumb_${n}.png` });
  }
  await b.close();
})();
