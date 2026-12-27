const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k of ['01_3012','02_0201','03_0401']){await p.goto('file://'+process.cwd()+'/'+k+'.html');await p.waitForTimeout(900);await p.screenshot({path:'/home/user/sistema/meu-sistema/materiais/dossie/semanas/serie-ocde/artes/out/story_cvm252/story_cvm252_'+k+'.png'});}
await b.close();})();
