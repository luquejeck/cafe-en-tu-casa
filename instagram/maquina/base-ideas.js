const F='../fotos/',R=F+'producto/',MS='De’Longhi Magnifica S';
const P=(n,c,h)=>document.write(`<div class="p ${c}" data-n="${n}">${h}</div>`);
let NS=0;const set={toString(){NS++;return `<div class="w"></div><img class="hoj" src="${F}cafe/pano.jpg" style="left:${-[300,900,1500,2100][NS%4]}px"><div class="fl"></div>`}};
const G=(t,s,y,c='')=>`<div class="G" style="font-size:${s}px;top:${y}px;${c}">${t}</div>`;
const S=(t,y,c='')=>`<div class="S" style="top:${y}px;${c}">${t}</div>`;
const T=(t,c='')=>`<div class="T" style="${c}">${t}</div>`;
const mm=(c='')=>`<div class="mm" style="${c}">${MS}</div>`;
const o=(f,x,y,w,c='')=>`<img src="${R+f}.webp" style="left:${x}px;top:${y}px;width:${w}px;${c}">`;
const som=(x,y,w,h,a='')=>`<div class="som" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;${a}"></div>`;
// máquina de estudio: cx centro, by piso, w ancho real
let TOP=9e9;const trk=y=>{TOP=Math.min(TOP,y);return ''};
const maq=(cx,by,w,f='lado')=>{trk(by-w*(f=='frente'?1.71:1.42));const k=f=='frente'?1158:1471,l=f=='frente'?521:364,b=f=='frente'?2083:2081,s=w/k;return som(cx-w*.52,by-52,w*1.06,84)+o(f,cx-(l+k/2)*s,by-b*s,2200*s)};
const gr=(i,x,y,w,b=0,r=0)=>o('grano-'+String(i).padStart(2,'0'),x,y,w,`filter:blur(${b}px) brightness(1.12);transform:rotate(${r}deg)`);
const vaso=(f,cx,by,w)=>trk(by-w*1.03)+som(cx-w*.36,by-62,w*.72,44,'opacity:.3')+o(f,cx-w/2,by-w*1.19,w);
// foto con letras por detrás (z: escala, x,y corrimiento)
const foto=(n,f,z,x,y,det,del='',cl='')=>{const st=`left:${x}px;top:${y}px;width:${1080*z}px;height:${1350*z}px`;P(n,cl,`<img src="${F+f}.jpg" style="${st}">${det}<img src="${F}capas/${f}.webp" style="${st}">${del}`)};
const zoom=(n,f,z,x,y,h,cl='bl')=>P(n,cl,`<img src="${F+f}.jpg" style="left:${x}px;top:${y}px;width:${1080*z}px">${h}`);
const bloque=(n,c,f,z,x,y,h)=>P(n,c,`<div style="left:0;top:430px;width:1080px;height:920px;overflow:hidden"><img src="${F+f}.jpg" style="position:absolute;left:${x}px;top:${y}px;width:${1080*z}px"></div><div style="left:0;top:0;width:1080px;height:430px;overflow:hidden"><div style="position:absolute;left:0;top:0;width:1080px;height:1350px" class="q">${set}</div></div>${h}`);
// escenas reales vacías donde se apoya la máquina: rob (crema y roble) sal (salvia y nogal) tra (blanco y travertino) azu (azulejo oliva)
const esc=f=>`<img class="ph" src="${F}escenas/${f}.jpg">`;
const apo=(x,by,w)=>som(x-w*.5,by-34,w,46,'filter:blur(9px);opacity:.75;background:#1c120a')+som(x-w*.56,by-44,w*1.2,88,'opacity:.45;background:#1c120a');
const maqE=(cx,by,w,f)=>apo(cx,by,w*.94)+`<div class="q" style="inset:0;--s:0">${maq(cx,by,w,f).replace('<div class="som" style="','<div class="som" style="display:none;')}</div>`;
const otra=(f,cx,by,w)=>{const h=w*({dedica:1061/520,krups:888/601}[f]);trk(by-h);return apo(cx,by,w*.86)+o(f,cx-w/2,by-h,w)};
const V='color:#25320f',B='color:#fffdf2',N='font-weight:700;';
const sub=(t,y,c='')=>`<div class="L" style="top:${y}px;width:950px;${c}">${t}</div>`;
const mo=(t,c='')=>`<div class="mm" style="${c}">${t}</div>`;
const lista=(xs,y)=>`<div class="L" style="top:${y}px">${xs.map(([b,t])=>`<div><b>${b}</b>${t}</div>`).join('')}</div>`;

const L=(t,y,c='')=>`<div class="T" style="top:${y}px;${c}">${t}</div>`,CR='color:#fffaf0',LI='color:#dff0ae';
// foto alta (9:16) recortada al 4:5: w ancho, x,y corrimiento
const alta=(n,f,w,x,y,h,c='')=>P(n,c,`<img src="${F+f}.jpg" style="left:${x}px;top:${y}px;width:${w}px">${h}`);
// ---- ideas 50: cabecera que ajusta sola el tamaño de letra ----
const ESC=['rob','sal','tra','azu'],COL={pis:V,lec:V,oli:LI,rob:V,sal:V,tra:V,azu:B};
const cab=(ls,o={},c=V)=>ls.length?`<div class="cab ${o.al||''}" style="${o.ab!=null?'bottom:'+o.ab:'top:'+(o.y??64)}px;${c}">${o.m?`<div class="m">${o.m===1?MS:o.m}</div>`:''}<div class="t" data-lim="${o.lim||0}" data-max="${o.max||250}">${ls.map(l=>`<span>${l}</span>`).join('<br>')}</div>${o.s?`<div class="s" style="${o.ss||''}${c==LI?';color:#fffdf2':''}">${o.s}</div>`:''}</div>`:'';
const veil=(k,g)=>{const c=k=='o'?'28,36,16':'243,235,220';return `<div style="left:0;right:0;${g=='b'?'bottom':'top'}:0;height:${k=='o'?640:520}px;background:linear-gradient(${g=='b'?0:180}deg,rgba(${c},.86),rgba(${c},.55) 50%,rgba(${c},0))"></div>`};
const p=(n,bg,ls,o={})=>{if(typeof bg=='number'||bg[0]=='<'){o={c:V,...o};const h=typeof bg=='number'?mesa(bg):bg;const lim=o.lim||(TOP<9e9?TOP+(o.s?-14:o.ov??34):0);TOP=9e9;return P(n,'',h+(o.d||'')+cab(ls,{...o,lim},o.c)+(o.x||'')+(o.pie?S(o.pie,o.py||1262,N+(o.pc||o.c)):''))}const f=typeof bg=='object',c=o.c||(f?(bg.k=='o'?B:V):COL[bg]),e=ESC.includes(bg);
 const lim=o.lim||(TOP<9e9?TOP+(o.s?-14:o.ov??34):0);TOP=9e9;const base=f?(bg.y>0?`<img src="${F+bg.f}.jpg" style="left:${bg.x||0}px;bottom:${1350-bg.y-1}px;width:${bg.w||1080}px;transform:scaleY(-1)">`:'')+`<img src="${F+bg.f}.jpg" style="left:${bg.x||0}px;top:${bg.y||0}px;width:${bg.w||1080}px;${bg.fl||''}">${bg.k?veil(bg.k,o.ab!=null?'b':'t'):''}`:e?esc(bg):set;
 P(n,f||e?'':bg,base+(o.d||'')+cab(ls,{...o,lim},c)+(o.x||'')+(o.pie?S(o.pie,o.py||1262,N+(o.pc||(f&&bg.k=='o'&&o.ab==null?'color:#fffdf2;text-shadow:0 0 30px #1c2410':bg=='oli'?'color:#fffdf2':bg=='rob'||bg=='azu'?'color:#161d0a;font-size:52px':V))):''))};
const mq=(w=560,cx=540,by=1262)=>maq(cx,by,w),mE=(w=560,cx=540,by=1205)=>maqE(cx,by,w);
const vE=(f,cx,by,w)=>trk(by-w*1.03)+som(cx-w*.33,by-62,w*.66,34,'opacity:.55;filter:blur(12px);background:#1c120a')+o(f,cx-w/2,by-w*1.19,w);
const li=(xs,y,c='')=>`<div class="li" style="top:${y}px;${c}">${xs.map(([b,t])=>`<div><b>${b}</b>${t||''}</div>`).join('')}</div>`;
const pila=(i,cx,by,w)=>{const W=w*1.6;trk(by-W*.26);return som(cx-w*.41,by-w*.075,w*.82,w*.1,'opacity:.5;filter:blur(13px)')+o('pila-'+String(i).padStart(2,'0'),cx-W/2,by-W*.47,W)};
const rot=(t,cx,y,c=V,s=50)=>`<div style="left:${cx-260}px;top:${y}px;width:520px;text-align:center;font-weight:700;font-size:${s}px;letter-spacing:-.04em;${c}">${t}</div>`;
addEventListener('load',()=>document.fonts.ready.then(()=>{document.querySelectorAll('.t').forEach(t=>{t.style.fontSize='100px';const w=Math.max(...[...t.querySelectorAll('span')].map(x=>x.offsetWidth)),cb=t.parentElement,L=+t.dataset.lim;let z=Math.min(+t.dataset.max,970/w*100);t.style.fontSize=z+'px';
 while(L&&z>70&&cb.offsetTop+cb.offsetHeight>L){z-=3;t.style.fontSize=z+'px'}if(z<110)console.log('CHICO',t.closest('.p').dataset.n,z|0)});document.body.dataset.ok=1}));
// ---- v2 (30/12): fotos reales, máquina gigante, letras detrás, mesada que sigue al deslizar ----
const ft=(f,z=1,cx=.5,cy=.5,ty=675,k,fl)=>{const c=(v,m)=>Math.min(0,Math.max(m,v));return{f:'cafe/'+f,w:1080*z,x:c(540-cx*1080*z,1080-1080*z),y:c(ty-cy*1350*z,1350-1350*z),k,fl}};
const mit=(i,f,cx,cy,z,ty=880,fl='none')=>{const y=Math.min(0,Math.max(1350-1350*z,ty-cy*1350*z));const e=i&&fl=='none'?60:0;return `<div style="left:${i*540-e}px;top:0;width:${540+e}px;height:1350px;overflow:hidden;${e?'-webkit-mask:linear-gradient(90deg,#0000,#000 '+e+'px)':''}"><img src="${F}cafe/${f}.jpg" style="position:absolute;left:${270+e-cx*1080*z}px;top:${y}px;width:${1080*z}px;filter:${fl}"></div>`};
const img3=(f,cx,by,w)=>{const h=w*({a:754/741,b:1120/781,c:1287/1047}[f]);trk(by-h);return (f=='c'?'':apo(cx,by,w*.8))+o('maq3d-'+f,cx-w/2,by-h,w)};
// mesada panorámica: k = número de placa; espejada cada 3 para que no se corte
const mesa=k=>[0,1].map(j=>{const b=Math.floor(k/3)+j;return `<img src="${F}cafe/pano.jpg" style="left:${b*3240-k*1080}px;top:0;width:3240px;transform:scaleX(${b%2?-1:1})">`}).join('');
const gig=(cx,by,w,f)=>maq(cx,by,w,f);
const lis=(xs,x,y,w,c=V)=>`<div class="li2" style="left:${x}px;top:${y}px;width:${w}px;${c}">${xs.map(([b,t])=>`<div><b>${b}</b>${t||''}</div>`).join('')}</div>`;
