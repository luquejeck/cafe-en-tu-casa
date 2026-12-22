// node instagram/maquina/ficha.cjs [tanda2]  → assets/img/ig/maquina/magnifica-1..6.jpg
const {chromium}=require('playwright'),path=require('path');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.join(__dirname,(process.argv[2]||'ficha')+'.html'));await p.evaluate(()=>document.fonts.ready);const e=await p.$$('.p');
for(let i=0;i<e.length;i++)await e[i].screenshot({path:path.join(__dirname,`../../assets/img/ig/maquina/${process.argv[2]||'magnifica'}-${i+1}.jpg`),type:'jpeg',quality:94});await b.close()})()
