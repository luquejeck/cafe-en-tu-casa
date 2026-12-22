// node instagram/maquina/linea.cjs [magnifica|krups|dedica] → assets/img/ig/linea/<modelo>-<1..8>.jpg
// Línea aprobada por Lucas (22/12/2026): blanco, verde claro, texto grande y mosaico. NUNCA fondo negro.
// Datos: solo assets/js/productos.js.
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const {I,im,zo,sh,blanco,panel,verde,texto,tarj,n,mosA,mosB,css}=require('./moldes.cjs');
const F='magnifica-s-1.png',G='magnifica-s-2.png',K='krups-roma.png',D='dedica.png';
const M={
magnifica:[
 blanco('Café recién molido.<br>Con un botón.','',im(F,1560,-237,352)),
 verde('24 cm.<br>Y listo.','Es todo el ancho que ocupa.',im(F,850,117,400,sh)),
 texto('<b>Muele el grano en el momento.</b> Con 13 niveles, de más fino a más grueso, para que salga <b>como te gusta a vos.</b>',im(F,1500,-207,590)),
 panel('Sin pantallas.<br>Sin menús.','Elegís la taza y apretás el botón.',zo('magnifica-s-4.webp',1100,191,222,969,920)),
 verde('Dos cafés.<br>A la vez.','',im(G,980,50,325,sh)),
 texto('<b>La espuma la hacés vos.</b> Con el vaporizador manual, para tu <b>capuchino</b> o tu <b>latte.</b>',tarj(450,im(I+'magnifica-s-3.webp',1080,-80,-120)),'s'),
 mosB(zo('magnifica-s-4.webp',1100,101,229,1018,984),'Grano<br>o molido.','Tiene una boca aparte para el café ya molido.',n('250 g','de café en grano',100),n('0','cápsulas')),
 mosA('Magnifica S.',im(F,760,-79,112),n('13','niveles de molienda',190),zo('magnifica-s-4.webp',1100,360,324,800,360),n('1,8 L','de agua, en un depósito que se saca'),im(I+'magnifica-s-2.webp',1080,-255,-600)),
],
krups:[
 blanco('Automática<br>y compacta.','',im(K,1360,-201,324)),
 verde('24,5 cm.<br>Y listo.','Es todo el ancho que ocupa.',im(K,860,71,390,sh)),
 texto('<b>Muele el grano en el momento.</b> Con 3 niveles de molienda, para que salga <b>como te gusta a vos.</b>',im(K,1400,-223,455)),
 panel('Vos elegís<br>cuánto café.','De 20 a 220 ml, con la perilla.',zo('krups-roma.webp',1000,360,235,730,920)),
 verde('Tazas<br>calientes.','Arriba tiene un calientatazas.',im(K,1500,-277,405,sh),1),
 texto('<b>La espuma la hacés vos.</b> Con la boquilla de vapor, para tu <b>capuchino</b> o tu <b>latte.</b>',tarj(450,zo('krups-roma.webp',1000,470,515,822,920)),'s'),
 mosB(zo('krups-roma.webp',1000,360,320,730,984),'Un café<br>corto o<br>uno largo.','Girás la perilla y elegís el tamaño.',n('15 bar','de presión',100),n('0','cápsulas')),
 mosA('Krups Roma.',im(K,740,-103,105),n('3','niveles de molienda',190),zo('krups-roma.webp',1000,455,310,635,360),n('1,7 L','de agua'),zo('krups-roma.webp',1000,315,72,765,480)),
],
dedica:[
 blanco('Unos 40 segundos<br>y está lista.','',im(D,860,135,325),'s'),
 verde('15 cm.<br>Y listo.','Es todo el ancho que ocupa.',im(D,430,330,405,sh)),
 texto('<b>El café lo hacés vos.</b> Cargás el portafiltro, apretás el botón y <b>ves caer el espresso.</b>',tarj(520,zo('dedica.webp',607,112,555,432,920)),'s'),
 panel('Tres botones.','Un café, dos cafés y vapor.',zo('dedica.webp',607,70,50,520,920)),
 verde('1,1 litros<br>de agua.','El depósito se saca para llenarlo.',im(D,780,175,440,sh),1),
 texto('<b>Leche caliente o con espuma.</b> El vaporizador tiene las dos opciones, para tu <b>latte</b> o tu <b>capuchino.</b>',tarj(520,zo('dedica.webp',607,300,395,590,920)),'s'),
 mosB(zo('dedica.webp',607,75,62,515,984),'Café<br>a mano.','Para el que disfruta prepararlo.',n('15 bar','de presión',100),n('3','botones')),
 mosA('Dedica.',im(D,350,125,120),n('40 s','y está lista, aproximadamente',130),zo('dedica.webp',607,130,75,440,360),n('14,9 cm','de ancho',112),zo('dedica.webp',607,112,590,432,480)),
]};
(async()=>{const o=path.join(__dirname,'../../assets/img/ig/linea');fs.mkdirSync(o,{recursive:true});const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});
for(const m of process.argv[2]?[process.argv[2]]:Object.keys(M)){const h=path.join(__dirname,`linea-${m}.html`);fs.writeFileSync(h,'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="estilo.css">'+css+M[m].join('\n'));
await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);const e=await p.$$('.p');for(let i=0;i<e.length;i++)await e[i].screenshot({path:`${o}/${m}-${i+1}.jpg`,type:'jpeg',quality:94})}await b.close()})()
