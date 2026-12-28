// node enero-estetica.cjs → assets/img/ig/enero-estetica/*.jpg (4 páginas en paralelo)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const b=await chromium.launch(),o=path.join(__dirname,'../../assets/img/ig/enero-estetica');fs.mkdirSync(o,{recursive:true});
await Promise.all([0,1,2,3].map(async k=>{const p=await b.newPage({viewport:{width:4420,height:9800}});await p.goto('file://'+path.join(__dirname,'enero-estetica.html'));await p.evaluate(()=>document.fonts.ready);
const e=await p.locator('.p').all();for(let i=k;i<e.length;i+=4)await e[i].screenshot({path:`${o}/${await e[i].getAttribute('data-n')}.jpg`,quality:93,type:'jpeg'})}));await b.close()})();
