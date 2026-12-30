// node shot.js <w> <h> <html> <png> ... : HTML 파일을 그대로 PNG로
const path = require('path');
let chromium; try { ({ chromium } = require('playwright')); } catch { ({ chromium } = require('/opt/node22/lib/node_modules/playwright')); }
(async () => {
  const [w, h, ...pairs] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: +h } });
  for (let i = 0; i < pairs.length; i += 2) {
    await p.goto('file://' + path.resolve(pairs[i]));
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(150);
    await p.screenshot({ path: pairs[i + 1] });
  }
  await b.close();
})();
