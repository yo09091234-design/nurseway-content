// node render.js <srcDir> <outDir> <name...> : _<name>.html 의 .card 를 <name>.png 로 (새 민트 스타일용)
// 각 장의 .body 아래 빈 공간(px)과 넘침 여부를 출력해요.
const path = require('path');
let chromium;
try { ({ chromium } = require('playwright')); } catch { ({ chromium } = require('/opt/node22/lib/node_modules/playwright')); }
(async () => {
  const [src, out, ...names] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const n of names) {
    await p.goto('file://' + path.join(src, `_${n}.html`));
    await p.evaluate(() => document.fonts.ready);
    await p.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))));
    await p.waitForTimeout(200);
    const info = await p.evaluate(() => {
      const body = document.querySelector('.body'), lim = document.querySelector('.limit');
      const bb = body.getBoundingClientRect().bottom, lt = lim ? lim.getBoundingClientRect().top : 1200;
      let over = [];
      document.querySelectorAll('.panel *').forEach(e => { if (e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflow !== 'visible') over.push(e.className); });
      return { gap: Math.round(lt - bb), over };
    });
    await p.locator('.card').screenshot({ path: path.join(out, `${n}.png`) });
    console.log(n, '아래 여백', info.gap, info.over.length ? '넘침 ' + info.over.join(',') : '');
  }
  await b.close();
})();
