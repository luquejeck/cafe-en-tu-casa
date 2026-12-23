// node ideas.cjs → assets/img/ig/ideas/{mitos,elegir,ideas}-N.jpg y la grilla
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:3300,height:2750}});const o=path.join(__dirname,'../../assets/img/ig/ideas');fs.mkdirSync(o,{recursive:true});
await p.goto('file://'+path.join(__dirname,'ideas.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForLoadState('networkidle');
for(const e of await p.locator('.p').all())await e.screenshot({path:`${o}/${await e.getAttribute('data-n')}.jpg`,quality:93,type:'jpeg'});await b.close()})();
