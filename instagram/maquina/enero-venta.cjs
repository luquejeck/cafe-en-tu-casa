// node enero-venta.cjs → assets/img/ig/enero-venta/*.jpg
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:4420,height:5600}});const o=path.join(__dirname,'../../assets/img/ig/enero-venta');fs.mkdirSync(o,{recursive:true});
await p.goto('file://'+path.join(__dirname,'enero-venta.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForLoadState('networkidle');
for(const e of await p.locator('.p').all())await e.screenshot({path:`${o}/${await e.getAttribute('data-n')}.jpg`,quality:93,type:'jpeg'});await b.close()})();
