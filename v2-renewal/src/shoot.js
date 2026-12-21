// 홍보용 깨끗한 화면 캡처 (시안 안내·'2.0 시안' 표시 숨김). 사용: node shoot.js <출력폴더>  (localhost:3100 에 저장소 next start)
const { chromium } = require('playwright');
const OUT = process.argv[2] || '.';
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3 });
  const B = 'http://localhost:3100', hide = () => p.addStyleTag({ content: '.note,.nw2-tag,.say+.sub{display:none!important}' });
  const S = async (n, full) => { await hide(); await p.waitForTimeout(400); await p.screenshot({ path: `${OUT}/${n}.png`, fullPage: !!full }); };
  await p.goto(B + '/v2/start?demo'); await p.waitForTimeout(800); await p.click('.pick >> nth=0'); await S('pick');
  await p.click('.btn.p'); await p.click('.opt >> nth=0'); await p.click('.btn.p'); await p.click('.opt >> nth=0'); await p.click('.btn.p'); await p.click('.opt >> nth=0'); await S('dept');
  await p.goto(B + '/v2/start?demo'); await p.waitForTimeout(500); await p.click('text=예시 답으로 결과 바로 보기'); await S('result', 1);
  await p.goto(B + '/v2/learn?demo'); await p.waitForTimeout(500); await S('learn');
  await p.click('.lec >> nth=1'); await p.click('text=시안: 모두 본 것으로 하기'); await p.click('.btn.p'); await p.click('.opt >> nth=1'); await S('check');
  await b.close();
})();
