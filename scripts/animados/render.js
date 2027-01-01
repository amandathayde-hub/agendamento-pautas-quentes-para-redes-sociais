const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,html,out,dur]=process.argv;const fps=30;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+html);await p.evaluate(()=>document.fonts.ready);
fs.mkdirSync(out,{recursive:true});const N=Math.round(dur*fps);
for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/fps);await p.screenshot({path:`${out}/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:90});}
await b.close();})();
