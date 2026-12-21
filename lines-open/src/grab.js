// node grab.js <threeway.html> <aline.html> : 홍보 이미지용 실습 화면 캡처 (2배)
const { chromium } = require('playwright');
(async()=>{ const [tw, al] = process.argv.slice(2); const b=await chromium.launch();
 async function shot(file, w, setup, sel, out){ const p=await b.newPage({viewport:{width:w,height:1000}, deviceScaleFactor:2});
   await p.goto('file://'+file); await p.waitForTimeout(300); if(await p.isVisible('#introOk')) await p.click('#introOk');
   await p.evaluate(s=>{ eval(s); render(); }, setup); await p.waitForTimeout(800);
   await (await p.$(sel)).screenshot({path:out}); await p.close(); }
 await shot(tw, 900, "restart('basic','exam'); S.fb=null;", '#svg', 'tw-flow.png');
 await shot(tw, 900, "restart('ivs','exam'); ['swab','drug','open1'].forEach(i=>S.done.add(i)); S.used.add('swab'); S.used.add('drug'); setOff('left',true); S.side='drug'; S.drug=0.35; S.dSide=true; S.dF=0.65; S.pushing=true; S.fb=null;", '#svg', 'tw-ivs.png');
 const D="S=fresh('exam'); ['bag','level','zopen','zero','zclose','swab','wasteOn','waste','abgaOn'].forEach(i=>S.done.add(i)); S.bagP=300; S.Ty=288; S.cap.tx=false; S.zeroed=true; S.syr='abga'; S.off.tx='left'; setOff('left'); S.pull=.7; S.lineBlood=true; S.portBlood=true; S.fb=null;";
 await shot(al, 900, D, '#cockSvg', 'al-cock.png');
 await shot(al, 900, "S=fresh('exam'); ['bag','level','zopen','zero','zclose'].forEach(i=>S.done.add(i)); S.bagP=300; S.Ty=288; S.zeroed=true; S.fb=null;", '#mscr', 'al-mon.png');
 await shot(al, 1100, "S=fresh('exam'); ['bag','level','zopen','zero','zclose'].forEach(i=>S.done.add(i)); S.bagP=300; S.Ty=288; S.zeroed=true; S.fb=null;", '#svgScene', 'al-scene.png');
 await b.close(); })();
