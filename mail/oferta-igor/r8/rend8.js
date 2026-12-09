const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async()=>{ const b=await chromium.launch(); const dir=process.argv[2];
 const p=await b.newPage({deviceScaleFactor:4,viewport:{width:600,height:500}});
 await p.goto('file://'+dir+'/karta8.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(400);
 await (await p.$('#s8_karta')).screenshot({path:dir+'/obiekty8/s8_karta.jpg',type:'jpeg',quality:92}); await b.close(); })();
