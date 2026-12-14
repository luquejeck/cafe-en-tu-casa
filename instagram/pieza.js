/* Cómo se dibuja cada tipo de placa. Lo usan pieza.html (imágenes) y
   reel.html (videos). Necesita productos.js y contenido.js cargados antes. */

/* si la foto todavía no existe (Flow pendiente), la placa se arma sin ella */
const img = src => `<img src="../${src}" alt="" onerror="this.closest('.foto') ? this.closest('.foto').remove() : this.remove()">`;
const ep  = t => t ? `<p class="ep">${t}</p>` : '';
const sub = t => t ? `<p class="sub">${t}</p>` : '';
const par = t => t ? `<p class="p">${t}</p>` : '';
const pil = t => t ? `<p class="pildora">${t}</p>` : '';
const chica = t => t ? `<p class="chica">${t}</p>` : '';

const CUERPO = {
  portada: s => `${ep(s.ep)}<h1>${s.h}</h1>${sub(s.sub)}${s.img ? `<div class="foto">${img(s.img)}</div>` : ''}${pil(s.pildora)}`,
  foto:    s => `${ep(s.ep)}<h2>${s.h}</h2>${sub(s.sub)}<div class="foto ${s.llena ? 'llena' : ''}">${img(s.img)}</div>${pil(s.pildora)}${chica(s.chica)}`,
  texto:   s => `${s.icono ? `<div class="icono-solo">${icono(s.icono)}</div>` : ''}${ep(s.ep)}<h2>${s.h}</h2>${par(s.p)}${pil(s.pildora)}${s.img ? `<div class="foto mini">${img(s.img)}</div>` : ''}${typeof grafico === 'function' ? grafico(s) : ''}${chica(s.chica)}`,
  dato:    s => `${ep(s.ep)}<p class="num">${s.num}${s.unidad ? `<small>${s.unidad}</small>` : ''}</p>${sub(s.sub)}${par(s.p)}`,
  lista:   s => `${ep(s.ep)}<h2>${s.h}</h2><ul class="lista">${s.items.map((it, i) =>
             `<li><i>${s.numerada ? i + 1 : '✓'}</i><div><b>${it[0]}</b>${it[1] ? `<span>${it[1]}</span>` : ''}</div></li>`).join('')}</ul>${chica(s.chica)}${typeof grafico === 'function' ? grafico(s) : ''}`,
  trio:    s => `${ep(s.ep)}<h2>${s.h}</h2><div class="cols">${(s.productos || PRODUCTOS).map(p =>
             `<div class="col"><div class="mini">${img(p.imgs[0])}</div><p class="ep">${p.etiqueta}</p><h3>${p.modelo}</h3><p>${s.linea(p)}</p>${s.pie ? `<p class="g">${s.pie(p)}</p>` : ''}</div>`).join('')}</div>`,
  dos:     s => `${ep(s.ep)}<h2>${s.h}</h2><div class="cols dos">${s.cols.map(c =>
             `<div class="col ${c.destacada ? 'destacada' : ''}">${ep(c.ep)}<h3>${c.h}</h3>${c.items.map(t => `<p>${t}</p>`).join('')}</div>`).join('')}</div>`,
  barras:  s => { const max = Math.max(...s.items.map(i => i[2]));
             return `${ep(s.ep)}<h2>${s.h}</h2><div class="barras">${s.items.map(i =>
             `<div class="barra ${i[3] ? 'suave' : ''}"><div>${i[0]}<span>${i[1]}</span></div><u style="width:${Math.max(3, i[2] / max * 100)}%"></u></div>`).join('')}</div>${par(s.p)}`; },
  opciones:s => `${ep(s.ep)}<h2>${s.h}</h2><div class="opciones">${s.ops.map(o => `<div>${o}</div>`).join('')}</div>${par(s.p)}`,
  cta:     s => `${ep(s.ep)}<h1>${s.h}</h1>${sub(s.sub)}<p class="boton">${s.boton}</p>${chica(s.chica)}`,
  // foto de ambiente a sangre: el texto arriba, sobre la parte limpia de la foto
  escena:  s => `${ep(s.ep)}<h1 class="${s.grande ? 'grande' : ''}">${s.h}</h1>${s.precio ? `<p class="precio"><b>${s.precio}</b> ${s.nota}</p>` : ''}${
             s.cuotas ? `<p class="cuotas">${s.cuotas}</p>` : ''}${pil(s.pildora)}`,

  /* ---- Estilo "pop" (diciembre): juegos y ganchos ---- */
  gancho:  s => `${ep(s.ep)}<h1>${s.h}</h1>${sub(s.sub)}${s.img ? `<div class="foto ${s.llena ? 'llena' : ''}">${img(s.img)}</div>` : ''}${s.sticker ? `<p class="sticker">${s.sticker}</p>` : ''}`,
  quiz:    s => `${ep(s.ep)}<h2>${s.h}</h2><div class="quiz">${s.ops.map((o, i) =>
             `<div class="${s.ok === i ? 'ok' : ''}"><i>${'ABCD'[i]}</i>${o}</div>`).join('')}</div>${par(s.p)}`,
  revela:  s => `${ep(s.ep)}${s.tachado ? `<p class="tachado">${s.tachado}</p>` : ''}<p class="revela">${s.num}</p>${sub(s.sub)}${par(s.p)}${typeof grafico === 'function' ? grafico(s) : ''}`,
  error:   s => `${s.icono ? `<div class="cabeza">${icono(s.icono)}<p class="gigante">${s.n}<small>/${s.de}</small></p></div>` : `<p class="gigante">${s.n}<small>/${s.de}</small></p>`}<h2>${s.h}</h2>${par(s.p)}${s.evitar ? `<div class="evitar"><b>${s.titEvitar || 'Cómo evitarlo'}</b>${s.evitar}</div>` : ''}${s.img ? `<div class="foto mini">${img(s.img)}</div>` : ''}${typeof grafico === 'function' ? grafico(s) : ''}${chica(s.chica)}`,
  // "Lo que digo / Lo que significa": dos tarjetas con las flechas del traductor en el medio
  traduce: s => `${ep(s.ep)}<div class="traduce"><div class="dice"><b>Lo que digo</b>${s.dice}</div>` +
             `<div class="cambio"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 4v16l-3-3M17 20V4l3 3"/></svg></div>` +
             `<div class="significa"><b>Lo que significa</b>${s.significa}</div></div>`,
  mito:    s => `${s.icono ? `<div class="icono-solo">${icono(s.icono)}</div>` : ''}<p class="veredicto ${s.ok ? 'verdadero' : 'falso'}">${s.ok ? 'Verdadero' : 'Falso'}</p><p class="mito">“${s.mito}”</p><h2>${s.h}</h2>${par(s.p)}${s.img ? `<div class="foto mini">${img(s.img)}</div>` : ''}${typeof grafico === 'function' ? grafico(s) : ''}`,
  receta:  s => `${ep(s.ep)}<h2>${s.h}</h2><div class="taza">${s.capas.map(c => `<div class="capa ${c[0]}" style="flex:${c[1]}">${c[2] || ''}</div>`).join('')}</div><p class="receta-pie">${s.p}</p>`,
  chat:    s => `${ep(s.ep)}${s.h ? `<h2>${s.h}</h2>` : ''}<div class="chat">${s.grupo ? `<p class="grupo">${s.grupo}</p>` : ''}${s.msjs.map(m =>
             `<p class="${m[0] === 'yo' ? 'yo' : ''}">${m[0] === 'yo' ? '' : `<b>${m[0]}</b>`}${m[1]}</p>`).join('')}</div>`,
  ticket:  s => `${ep(s.ep)}<h2>${s.h}</h2><div class="ticket"><p class="t">${s.titulo}</p>${s.lineas.map(l =>
             `<p class="l"><span>${l[0]}</span><span>${l[1]}</span></p>`).join('')}<p class="l tot"><span>${s.total[0]}</span><span>${s.total[1]}</span></p></div>${chica(s.chica)}`
};

/** Una placa entera: el lienzo con la marca, el cuerpo y los puntitos del carrusel. */
function placaHTML(pieza, n) {
  const s = pieza.placas[n];
  const vertical = pieza.tipo === 'historia' || pieza.tipo === 'reel';
  const puntos = pieza.tipo === 'carrusel'
    ? `<div class="pie">${pieza.placas.map((_, i) => `<b class="${i === n ? 'on' : ''}"></b>`).join('')}${n === 0 ? '<span>Deslizá →</span>' : ''}</div>`
    : '';
  if (pieza.estilo === 'pop') {
    const total = pieza.placas.length;
    const barra = `<div class="progreso-fondo"></div><div class="progreso" style="width:${(n + 1) / total * 100}%"></div>`;
    if (s.t === 'traduce') {
      const fin = n === 0 ? `<p class="desliza">${s.sigue} →</p>` : '';
      const pie = n === 0 ? '' : `<div class="pie"><div class="puntos">${pieza.placas.map((_, i) => `<b class="${i === n ? 'on' : ''}"></b>`).join('')}</div>${
        s.sigue ? `<span class="sigue">${s.sigue} →</span>` : ''}</div>`;
      return `<div class="lienzo pop tapa trad ${s.lado || 'abajo'}">
    <img class="fondo" src="../${s.img}" alt="" style="object-position:${s.pos || '50% 50%'}"><div class="velo-arriba"></div><div class="velo"></div>${barra}
    <div class="marca"><i></i> Café en tu Casa</div><p class="contador">${n + 1}/${total}</p>
    <main>${CUERPO.traduce(s)}${fin}</main>${pie}</div>`;
    }
    if (s.t === 'tapa') {
      return `<div class="lienzo pop tapa">
    <img class="fondo" src="../${s.img}" alt="" onerror="this.closest('.lienzo').classList.add('sinfoto')"><div class="velo-arriba"></div><div class="velo"></div>${barra}
    <div class="marca"><i></i> Café en tu Casa</div><p class="contador">${n + 1}/${total}</p>
    <main>${ep(s.ep)}<h1>${s.h}</h1>${sub(s.sub)}${s.ops ? `<div class="quiz">${s.ops.map((o, i) => `<div><i>${'ABCD'[i]}</i>${o}</div>`).join('')}</div>` : ''}<p class="desliza">${s.desliza || 'Deslizá'} →</p></main></div>`;
    }
    const pie = `<div class="pie"><div class="puntos">${pieza.placas.map((_, i) => `<b class="${i === n ? 'on' : ''}"></b>`).join('')}</div>${
      s.sigue ? `<span class="sigue">${s.sigue} →</span>` : ''}</div>`;
    return `<div class="lienzo pop ${s.tono || ''}">
    <div class="marca"><i></i> Café en tu Casa</div>${barra}<p class="contador">${n + 1}/${total}</p><main>${CUERPO[s.t](s)}</main>${pie}</div>`;
  }
  const fondo = s.t === 'escena'
    ? `<img class="fondo" src="../${s.img}" alt="">` : '';
  return `<div class="lienzo ${vertical ? 'vertical' : ''} ${s.tono || ''} ${s.t === 'escena' ? 'escena' : ''} ${s.estilo || ''}">${fondo}
    <div class="marca"><i></i> Café en tu Casa</div><main${s.bajar ? ` style="padding-top:${s.bajar}px"` : ''}>${CUERPO[s.t](s)}</main>${puntos}</div>`;
}
