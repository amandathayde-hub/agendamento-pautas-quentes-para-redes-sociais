const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/04_multa.html');await p.waitForTimeout(1200);await p.screenshot({path:'/home/user/sistema/meu-sistema/materiais/dossie/semanas/serie-ocde/artes/out/STORY_multa_reduzida_0801.png'});await b.close();})();
