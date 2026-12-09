const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs');
(async()=>{ const b=await chromium.launch(); const p=await b.newPage({deviceScaleFactor:1,viewport:{width:200,height:200}});
 fs.writeFileSync('obiekty/ik.html','<body style="margin:0;background:transparent"><img id="i" src="www.svg" style="width:88px;height:88px;display:block;border-radius:20px">');
 await p.goto('file://'+process.cwd()+'/obiekty/ik.html'); await p.waitForTimeout(300); await (await p.$('#i')).screenshot({path:'obiekty/czat-www.png',omitBackground:true}); await b.close(); })();
