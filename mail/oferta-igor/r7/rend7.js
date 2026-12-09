const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async()=>{ const b=await chromium.launch(); const dir=process.argv[2];
 for(const [id,sk] of [['s7_czat',3],['s7_kalendarz',3],['s7_sms',3],['s7_zespol',3],['s7_bezpieczenstwo',3],['s7_karta',3]]){
  const p=await b.newPage({deviceScaleFactor:sk,viewport:{width:600,height:1400}});
  await p.goto('file://'+dir+'/sceny7.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(400);
  const e=await p.$('#'+id+' > *'); await e.screenshot({path:dir+'/obiekty7/'+id+'.jpg',type:'jpeg',quality:90}); await p.close();
 } await b.close(); })();
