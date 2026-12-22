// node instagram/maquina/estilos.cjs → assets/img/ig/estilos/estilo-<1..5><a|b>.jpg (5 estilos, 2 piezas cada uno)
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
(async()=>{const o=path.join(__dirname,'../../assets/img/ig/estilos');fs.mkdirSync(o,{recursive:true});
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.join(__dirname,'estilos.html'));await p.evaluate(()=>document.fonts.ready);
const e=await p.$$('.p');for(let i=0;i<e.length;i++)await e[i].screenshot({path:`${o}/estilo-${(i>>1)+1}${'ab'[i%2]}.jpg`,type:'jpeg',quality:94});await b.close()})()
