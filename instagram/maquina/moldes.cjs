// Moldes de la línea aprobada (blanco, verde claro, texto grande, mosaico). Los usan linea.cjs y producto.cjs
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
const css=`<style>.cen{text-align:center}.cl{left:0!important;right:0;text-align:center;bottom:44px!important}.pa{background:linear-gradient(#eef2e2,#cfdcae)}.pa h1{color:#3a481d}.pa p{color:#5b6e32}
.big{position:absolute;left:80px;right:80px;font-weight:600;letter-spacing:-.035em;line-height:1.12;color:#86868b}.big b{font-weight:600;color:#1d1d1f}
.k{position:absolute;border-radius:40px;overflow:hidden}.k h2{font-weight:600;letter-spacing:-.045em;line-height:1}.k span{display:block;font-size:34px;letter-spacing:-.015em;line-height:1.25}
.kb{background:#fff}.kb span{color:#6e6e73}.ko{background:#5b6e32;color:#fff}.kc{background:#dde7c4;color:#3a481d}</style>`;
module.exports={I,im,zo,arr,aba,sh,P,blanco,panel,verde,texto,tarj,k,n,pie,mosA,mosB,css};
