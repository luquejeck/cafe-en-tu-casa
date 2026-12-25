// node historias.cjs → assets/img/ig/historias/finde/*.jpg (1080×1920, con lugar para el sticker)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:4500,height:1920}});const o=path.join(__dirname,'../../assets/img/ig/historias/finde');fs.mkdirSync(o,{recursive:true});
await p.goto('file://'+path.join(__dirname,'historias.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForLoadState('networkidle');
for(const e of await p.locator('.p').all())await e.screenshot({path:`${o}/${await e.getAttribute('data-n')}.jpg`,quality:93,type:'jpeg'});await b.close()})();
