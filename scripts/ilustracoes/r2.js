const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
for (const n of ['med','cvm','sigilo','rj','dados']){const p=await b.newPage({viewport:{width:1000,height:560},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/c_'+n+'.svg');await p.screenshot({path:'capa_'+n+'.jpg',type:'jpeg',quality:92});}
await b.close();})();
