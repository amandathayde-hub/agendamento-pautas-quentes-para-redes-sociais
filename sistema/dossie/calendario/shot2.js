const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 1000 } });
  await p.setContent('<!doctype html><html><head><meta charset="utf-8"></head><body>'+require('fs').readFileSync(__dirname+'/calendario-2027.html','utf8')+'</body></html>');
  await p.waitForTimeout(500); await p.evaluate(()=>document.querySelectorAll('.mes')[0].scrollIntoView()); await p.waitForTimeout(200);
  await p.screenshot({ path: __dirname+'/s_dez.png' }); await b.close(); })();
