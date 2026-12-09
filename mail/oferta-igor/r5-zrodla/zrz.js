const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async()=>{ const b=await chromium.launch();
 for(const w of [390,600]){ const p=await b.newPage({deviceScaleFactor:1,viewport:{width:w,height:900}});
  await p.goto('file://'+process.cwd()+'/mail_igor_r5.html'); await p.waitForTimeout(600);
  await p.screenshot({path:'zr_'+w+'.png',fullPage:true}); await p.close(); }
 await b.close(); })();
