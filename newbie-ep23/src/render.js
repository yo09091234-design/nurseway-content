// node render.js <srcDir> <outDir> <name...> : _<name>.html 의 .card 를 <name>.png 로, _profile.html 을 profile.png 로
const path = require('path');
let chromium;
try { ({ chromium } = require('playwright')); } catch { ({ chromium } = require('/opt/node22/lib/node_modules/playwright')); }
(async () => {
  const [src, out, ...names] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const n of names) {
    await p.goto('file://' + path.join(src, `_${n}.html`)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    const gap = await p.evaluate(() => { const c = document.querySelector('.card'); const ft = c.querySelector('.foot').getBoundingClientRect().top; let m = 0;
      for (const k of c.children) { if (k.matches('.foot,.hd,.certwrap')) continue; m = Math.max(m, k.getBoundingClientRect().bottom); } return Math.round(ft - m); });
    await p.locator('.card').screenshot({ path: path.join(out, `${n}.png`) }); console.log(n, '여백', gap);
  }
  await p.setViewportSize({ width: 1080, height: 1080 });
  await p.goto('file://' + path.join(src, '_profile.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: path.join(out, 'profile.png') });
  await b.close();
})();
