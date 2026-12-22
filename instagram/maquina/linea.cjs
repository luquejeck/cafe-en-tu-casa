// node instagram/maquina/linea.cjs [magnifica|krups|dedica] → assets/img/ig/linea/<modelo>-<1..8>.jpg
// Línea aprobada por Lucas (22/12/2026): blanco, verde claro, texto grande y mosaico. NUNCA fondo negro.
// Datos: solo assets/js/productos.js.
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const I='../../assets/img/';
const im=(f,w,x,y,st='')=>`<img src="${f}" style="width:${w}px;left:${x}px;top:${y}px;${st}">`;
// zona de la foto (ancho original W) que arranca en x0,y0 y termina en x1, llevada a un cuadro de ancho t
const zo=(f,W,x0,y0,x1,t)=>{const k=t/(x1-x0);return im(I+f,W*k,-x0*k,-y0*k)};
const arr='<div class="l" style="position:static;margin-bottom:22px">Café en tu Casa</div>', aba='<div class="l cl">Café en tu Casa</div>';
const sh='filter:drop-shadow(0 34px 30px rgba(58,72,29,.28))', P=t=>t?`<p>${t}</p>`:'';
const blanco=(h,p,i,c='')=>`<div class="p ${c}"><div class="t cen" style="top:84px">${arr}<h1>${h}</h1>${P(p)}</div>${i}</div>`;
const panel=(h,p,z)=>`<div class="p s"><div class="t cen" style="top:84px"><h1>${h}</h1>${P(p)}</div><div class="f" style="top:${h.includes('<br>')?450:330}px;height:${h.includes('<br>')?770:890}px;border-radius:56px">${z}</div>${aba}</div>`;
const verde=(h,p,i,corta)=>`<div class="p pa"><div class="t cen"${corta?' style="top:84px"':''}>${corta?arr:''}<h1 style="font-size:124px">${h}</h1>${P(p)}</div>${i}${corta?'':aba}</div>`;
const texto=(t,i,c='')=>`<div class="p ${c}"><div class="l" style="top:84px;bottom:auto">Café en tu Casa</div><div class="big" style="top:150px;font-size:72px">${t}</div>${i}</div>`;
const tarj=(top,z)=>`<div class="f" style="top:${top}px;height:${1270-top}px;border-radius:56px">${z}</div>`;
const k=(x,y,w,h,c,in_)=>`<div class="k ${c}" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px">${in_}</div>`;
const n=(a,b,s=120)=>`<div style="padding:40px"><h2 style="font-size:${s}px;margin-left:-4px">${a}</h2><span style="margin-top:18px">${b}</span></div>`;
const pie='<div class="l" style="left:60px;bottom:42px">Café en tu Casa</div>';
const mosA=(nom,i,n1,z1,n2,z2)=>`<div class="p s">${k(48,48,600,824,'kb',`<h2 style="font-size:62px;padding:44px 44px 0">${nom}</h2>${i}`)}${k(672,48,360,400,'ko',n1)}${k(672,472,360,400,'kb',z1)}${k(48,896,480,330,'kc',n2)}${k(552,896,480,330,'kb',z2)}${pie}</div>`;
const mosB=(z,h,s,n1,n2)=>`<div class="p s">${k(48,48,984,560,'kb',z)}${k(48,632,580,594,'ko',`<h2 style="font-size:92px;padding:44px">${h}</h2><span style="position:absolute;bottom:44px;left:44px;right:44px">${s}</span>`)}${k(652,632,380,285,'kb',n1)}${k(652,941,380,285,'kc',n2)}${pie}</div>`;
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
const css=`<style>.cen{text-align:center}.cl{left:0!important;right:0;text-align:center;bottom:44px!important}.pa{background:linear-gradient(#eef2e2,#cfdcae)}.pa h1{color:#3a481d}.pa p{color:#5b6e32}
.big{position:absolute;left:80px;right:80px;font-weight:600;letter-spacing:-.035em;line-height:1.12;color:#86868b}.big b{font-weight:600;color:#1d1d1f}
.k{position:absolute;border-radius:40px;overflow:hidden}.k h2{font-weight:600;letter-spacing:-.045em;line-height:1}.k span{display:block;font-size:34px;letter-spacing:-.015em;line-height:1.25}
.kb{background:#fff}.kb span{color:#6e6e73}.ko{background:#5b6e32;color:#fff}.kc{background:#dde7c4;color:#3a481d}</style>`;
(async()=>{const o=path.join(__dirname,'../../assets/img/ig/linea');fs.mkdirSync(o,{recursive:true});const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});
for(const m of process.argv[2]?[process.argv[2]]:Object.keys(M)){const h=path.join(__dirname,`linea-${m}.html`);fs.writeFileSync(h,'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="estilo.css">'+css+M[m].join('\n'));
await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);const e=await p.$$('.p');for(let i=0;i<e.length;i++)await e[i].screenshot({path:`${o}/${m}-${i+1}.jpg`,type:'jpeg',quality:94})}await b.close()})()
