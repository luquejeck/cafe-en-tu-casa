// node instagram/maquina/producto.cjs → assets/img/ig/producto/*.jpg  (3 carruseles + 4 posteos, Magnifica S)
// Público: 40 a 60. Cada pieza contesta una duda de compra. Datos: assets/js/productos.js
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const { I, im, zo, aba, sh, blanco, panel, verde, texto, css } = require('./moldes.cjs');
const F = 'magnifica-s-1.png', G = 'magnifica-s-2.png';
const caja = (x, y, w, h) => `<div class="c" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px"></div>`;
const cotas = (x0, x1, y0, y1, an, al, fo) =>
  caja(x0, y1 + 34, x1 - x0, 4) + caja(x0, y1 + 20, 4, 32) + caja(x1 - 4, y1 + 20, 4, 32) +
  `<div class="m" style="left:${x0}px;width:${x1 - x0}px;text-align:center;top:${y1 + 56}px">${an}</div>` +
  caja(x1 + 48, y0, 4, y1 - y0) + caja(x1 + 34, y0, 32, 4) + caja(x1 + 34, y1 - 4, 32, 4) +
  `<div class="m" style="left:${x1 + 76}px;top:${(y0 + y1) / 2 - 28}px">${al}</div>` +
  `<div class="m" style="left:80px;top:${(y0 + y1) / 2 - 46}px;font-size:38px;line-height:1.2">${fo}<br>de fondo</div>`;

// vaso con capas [color, alto %] de abajo hacia arriba
const CAFE = '#4a2a17', LECHE = '#c99a6b', ESP = '#f7efe2', CREMA = '#b07a45';
const vaso = (capas, h, w = 560) => `<div style="position:absolute;left:${540 - w / 2}px;top:${1180 - h}px;width:${w}px;height:${h}px;border:10px solid #fff;border-top:0;border-radius:22px 22px 92px 92px;box-shadow:0 34px 50px rgba(58,72,29,.22);overflow:hidden;background:rgba(255,255,255,.55);display:flex;flex-direction:column-reverse">${capas.map(([c, a]) => `<div style="height:${a}%;background:${c};flex:none"></div>`).join('')}</div>`;
const trago = (h, p, capas, al) => `<div class="p pa"><div class="t cen"><h1 style="font-size:124px">${h}</h1><p>${p}</p></div>${vaso(capas, al)}${aba}</div>`;
const paso = (num, h, p, img) => `<div class="p s"><div class="t" style="top:78px;display:flex;gap:40px;align-items:flex-start"><div style="font-weight:600;font-size:200px;line-height:.86;letter-spacing:-.06em;color:#5b6e32">${num}</div><div><h1 style="font-size:76px">${h}</h1><p style="margin-top:14px;font-size:40px">${p}</p></div></div><div class="f" style="top:340px;height:880px;border-radius:56px">${img}</div>${aba}</div>`;
const cierre = (h, p) => `<div class="p o"><div class="t cen" style="top:84px"><div class="l" style="position:static;margin-bottom:22px">Café en tu Casa</div><h1 style="font-size:104px">${h}</h1><p style="font-size:44px">${p}</p></div>${im(F, 1280, -97, 400)}</div>`;
const puntos = () => {
  let o = '';
  for (let i = 0; i < 13; i++) {
    const r = 8 + i * 3.9, a = (-205 + i * (230 / 12)) * Math.PI / 180;
    o += `<circle cx="${540 + 385 * Math.cos(a)}" cy="${905 + 385 * Math.sin(a)}" r="${r}" fill="#5b6e32"/>`;
  }
  return `<svg style="position:absolute;left:0;top:0" width="1080" height="1350">${o}</svg><div style="position:absolute;left:0;right:0;top:735px;text-align:center;font-weight:600;font-size:340px;line-height:1;letter-spacing:-.06em;color:#3a481d">13</div>`;
};

const M = {
  preguntas: [
    blanco('Lo que todos preguntan<br>antes de comprarla.', '', im(F, 1560, -237, 352)).replace('<h1>', '<h1 style="font-size:84px">'),
    panel('¿Es difícil<br>de usar?', 'No. Elegís la taza y apretás el botón.', zo('magnifica-s-4.webp', 1100, 191, 222, 969, 920)),
    `<div class="p"><div class="t cen"><h1>¿Entra en<br>mi mesada?</h1><p>Medila antes. El fondo es lo que se olvida.</p></div>${im(F, 760, 162, 390)}${cotas(344, 734, 434, 1107, '24 cm', '36 cm', '44 cm')}${aba}</div>`,
    panel('¿Hace leche<br>con espuma?', 'Sí. La hacés vos, con el vaporizador.', im(I + 'magnifica-s-3.webp', 1080, -80, -145)),
    texto('<b>¿Y si me regalan café molido?</b> También sirve. Tiene <b>una boca aparte</b> para el café ya molido.', im(F, 1500, -207, 520)),
    cierre('¿Te quedó otra?', 'Escribinos y te ayudamos a elegir.'),
  ],
  pasos: [
    verde('Del grano<br>a la taza.', 'Así trabaja la Magnifica S.', im(G, 880, 100, 412, sh)),
    paso(1, 'Cargás el grano.', 'Entran 250 g.', zo('magnifica-s-1.webp', 1100, 300, 40, 800, 920)),
    paso(2, 'Apretás el botón.', 'Una taza o dos.', zo('magnifica-s-4.webp', 1100, 240, 235, 900, 920)),
    paso(3, 'Muele y sirve.', 'El café cae recién molido.', zo('magnifica-s-2.webp', 1100, 235, 505, 765, 920)),
    paso(4, 'Espumás la leche.', 'Solo si querés.', im(I + 'magnifica-s-3.webp', 1180, -120, -110)),
    cierre('Y ya está.', 'Los precios, en el link de la bio.'),
  ],
  cafes: [
    verde('Cinco cafés.<br>Una máquina.', '', im(F, 900, 92, 345, sh)),
    trago('Espresso.', 'Corto e intenso.', [[CAFE, 80], [CREMA, 8]], 330),
    trago('Café largo.', 'Más agua, más suave.', [['#5d3820', 84], [CREMA, 5]], 660),
    trago('Cortado.', 'Café con un poco de leche.', [[CAFE, 56], [LECHE, 28], [ESP, 5]], 480),
    trago('Capuchino.', 'Café, leche y mucha espuma.', [[CAFE, 30], [LECHE, 30], [ESP, 30]], 660),
    trago('Latte.', 'Mucha leche y poca espuma.', [[CAFE, 22], [LECHE, 60], [ESP, 9]], 780),
    cierre('¿Cuál es el tuyo?', 'Mandáselo a quien siempre pide el mismo.'),
  ],
  posteo: [
    verde('Cero<br>cápsulas.', 'Café en grano y listo.', im(G, 880, 100, 412, sh)),
    `<div class="p pa"><div class="t cen"><h1>Del más fino<br>al más grueso.</h1><p>13 niveles de molienda.</p></div>${puntos()}${aba}</div>`,
    texto('<b>Hace años que hacés café para todos.</b><br>Esta máquina<br>es <b>para vos.</b>', im(F, 1560, -237, 500)),
    blanco('1,8 litros<br>de agua.', 'El depósito se saca para llenarlo.', im(G, 1360, -155, 410), 's'),
  ],
};

(async () => {
  const o = path.join(__dirname, '../../assets/img/ig/producto');
  fs.mkdirSync(o, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const m of process.argv[2] ? [process.argv[2]] : Object.keys(M)) {
    const h = path.join(__dirname, `producto-${m}.html`);
    fs.writeFileSync(h, '<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="estilo.css">' + css + '<style>.o p{color:#e6ecd8}</style>' + M[m].join('\n'));
    await p.goto('file://' + h);
    await p.evaluate(() => document.fonts.ready);
    const e = await p.$$('.p');
    for (let i = 0; i < e.length; i++) await e[i].screenshot({ path: `${o}/${m}-${i + 1}.jpg`, type: 'jpeg', quality: 94 });
  }
  await b.close();
})();
