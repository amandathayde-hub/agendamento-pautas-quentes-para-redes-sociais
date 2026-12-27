const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [h,o] of jobs){await p.goto('file://'+h);await p.waitForTimeout(900);await p.screenshot({path:o});}await b.close();})();
