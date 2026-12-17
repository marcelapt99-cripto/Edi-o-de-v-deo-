// Renderiza HTMLs em PNG: node render.js '[{"html":..,"png":..,"w":..,"h":..}]'
const { chromium } = require('playwright');
(async () => {
  const jobs = JSON.parse(process.argv[2]);
  const b = await chromium.launch();
  for (const j of jobs) {
    const pg = await b.newPage({ viewport: { width: j.w, height: j.h }, deviceScaleFactor: 1 });
    await pg.goto('file://' + j.html);
    await pg.evaluate(() => document.fonts.ready);
    await pg.waitForTimeout(300);
    await pg.screenshot({ path: j.png });
    console.log(j.png);
    await pg.close();
  }
  await b.close();
})();
