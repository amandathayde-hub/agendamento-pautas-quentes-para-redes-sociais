const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:560},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/c_prova2.svg');await p.screenshot({path:'/home/user/sistema/meu-sistema/materiais/dossie/semanas/serie-ocde/prints/capa_prova_antecipada.jpg',type:'jpeg',quality:92});await b.close();})();
