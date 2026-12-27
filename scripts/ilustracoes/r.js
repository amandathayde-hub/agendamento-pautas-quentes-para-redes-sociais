const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
for (const [f,o,w,h,t] of [['capa.svg','glp_capa.jpg',1000,620,'jpeg'],['diag.svg','glp_diagrama.png',1200,1000,'png']]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});
 await p.goto('file://'+process.cwd()+'/'+f); await p.screenshot({path:o,type:t,quality:t=='jpeg'?92:undefined}); }
await b.close();})();
