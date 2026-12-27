const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const errs=[];
  for (const w of [1280, 390]) { const p = await b.newPage({ viewport: { width: w, height: 900 } }); p.on('pageerror',e=>errs.push(e.message));
    await p.setContent('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+require('fs').readFileSync(__dirname+'/calendario-2027.html','utf8')+'</body></html>');
    await p.waitForTimeout(600);
    console.log(w, await p.evaluate(()=>[document.documentElement.scrollWidth,document.documentElement.clientWidth,document.querySelectorAll('.it').length]));
    await p.screenshot({ path: __dirname+`/s_${w}_top.png` });
    await p.evaluate(()=>document.querySelectorAll('.mes')[1].scrollIntoView()); await p.waitForTimeout(200);
    await p.screenshot({ path: __dirname+`/s_${w}_mes.png` }); }
  console.log('erros', errs); await b.close(); })();
