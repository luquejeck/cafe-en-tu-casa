// node ideas.cjs → assets/img/ig/ideas/ideas-1..6.jpg y la grilla
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:3300,height:2750}});const o=path.join(__dirname,'../../assets/img/ig/ideas');fs.mkdirSync(o,{recursive:true});
await p.goto('file://'+path.join(__dirname,'ideas.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForLoadState('networkidle');
for(let i=1;i<=6;i++)await p.locator('#i'+i).screenshot({path:`${o}/ideas-${i}.jpg`,quality:93,type:'jpeg'});
await p.screenshot({path:`${o}/grilla.jpg`,quality:88,type:'jpeg',clip:{x:0,y:0,width:3288,height:2724}});await b.close()})();
