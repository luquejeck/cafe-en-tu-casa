// node letras.cjs → assets/img/ig/letras/letras-1..9.jpg y la grilla
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:3300,height:4150}});const o=path.join(__dirname,'../../assets/img/ig/letras');fs.mkdirSync(o,{recursive:true});
await p.goto('file://'+path.join(__dirname,'letras.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForLoadState('networkidle');
for(let i=1;i<=9;i++)await p.locator('#l'+i).screenshot({path:`${o}/letras-${i}.jpg`,quality:93,type:'jpeg'});
await p.screenshot({path:`${o}/grilla.jpg`,quality:88,type:'jpeg',clip:{x:0,y:0,width:3280,height:4090}});await b.close()})();
