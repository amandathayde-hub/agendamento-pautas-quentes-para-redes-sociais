const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/s.html');await p.waitForTimeout(900);await p.screenshot({path:'/home/user/sistema/meu-sistema/materiais/dossie/semanas/serie-ocde/artes/out/MODELO_story_cvm252.png'});await b.close();})();
