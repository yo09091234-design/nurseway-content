// node shoot.js <html> <outdir> <fps> <seconds> [onlyTimes...]
const path=require('path');let chromium;
try{({chromium}=require('playwright'))}catch{({chromium}=require('/opt/node22/lib/node_modules/playwright'))}
(async()=>{const [html,out,fps,sec,...only]=process.argv.slice(2);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve(html));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const times=only.length?only.map(Number):[...Array(Math.round(fps*sec)).keys()].map(i=>i/fps);
let n=0;for(const t of times){await p.evaluate(t=>setT(t),t);
await p.evaluate(()=>Promise.all([...document.images].map(i=>i.complete?0:new Promise(r=>{i.onload=i.onerror=r}))));
await p.screenshot({path:path.join(out,(only.length?'t'+t:String(n).padStart(4,'0'))+'.jpg'),type:'jpeg',quality:92});n++}
await b.close()})();
