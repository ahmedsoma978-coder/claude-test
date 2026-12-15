const { chromium } = require('playwright'); const fs=require('fs'), path=require('path');
(async()=>{ const b=await chromium.launch(); const dir=path.resolve('html');
 for (const f of fs.readdirSync(dir)) { const h=f.includes('9x16')?1920:1350;
  const p=await b.newPage({viewport:{width:1080,height:h},deviceScaleFactor:1});
  await p.goto('file://'+path.join(dir,f),{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready);
  await p.screenshot({path:'creatives/'+f.replace('.html','.png')}); await p.close(); }
 await b.close(); console.log('done'); })();
