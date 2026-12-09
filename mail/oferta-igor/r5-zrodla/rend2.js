const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async()=>{ const b=await chromium.launch();
 for(const [id,sk] of [['m_kalendarz',2.5],['s_bezpieczenstwo',2],['karta_start',2.5]]){
  const p=await b.newPage({deviceScaleFactor:sk,viewport:{width:600,height:1400}});
  await p.goto('file://'+process.cwd()+'/nowe2.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300);
  const e=await p.$('#'+id+' > *'); await e.screenshot({path:id+'.jpg',type:'jpeg',quality:88}); await p.close();
 } await b.close(); })();
