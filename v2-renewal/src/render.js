// node render.js  → ../01~05.png, ../story.png  (Pretendard 글꼴이 시스템에 설치돼 있어야 해요)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'post.html')); await p.waitForTimeout(500);
  for (const id of ['p01', 'p02', 'p03', 'p04', 'p05', 'story'])
    await (await p.$('#' + id)).screenshot({ path: path.join(__dirname, '..', id.replace('p', '') + '.png') });
  await b.close();
})();
