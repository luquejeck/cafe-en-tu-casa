// node puente.cjs → assets/img/ig/ideas/*-foto.jpg
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:3300,height:2750}});const o=path.join(__dirname,'../../assets/img/ig/ideas');fs.mkdirSync(o,{recursive:true});
await p.goto('file://'+path.join(__dirname,'puente.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForLoadState('networkidle');
for(const e of await p.locator('.p').all())await e.screenshot({path:`${o}/${await e.getAttribute('data-n')}.jpg`,quality:93,type:'jpeg'});await b.close()})();
