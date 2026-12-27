const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:560},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/i16.svg');await p.screenshot({path:'resp_capa.jpg',type:'jpeg',quality:92});await b.close();})();
