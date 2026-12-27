// Screenshot jobs [html,png,w,h]; reports overflow of .conteudo/.c
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch();
  for (const [html, png, w, h] of jobs) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + html, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const ov = await p.evaluate(() => { const e = document.querySelector('.conteudo,.c,.corpo'); return e ? e.scrollHeight - e.clientHeight : 0; });
    if (ov > 2) console.log('OVERFLOW', ov, png);
    await p.screenshot({ path: png });
    await p.close();
  }
  await b.close();
})();
