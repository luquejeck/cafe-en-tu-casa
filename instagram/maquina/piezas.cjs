// node instagram/maquina/piezas.cjs [magnifica|krups|dedica]  → assets/img/ig/maquina/<modelo>-N.jpg
// Datos: solo assets/js/productos.js. Una característica por pieza.
// Genera también piezas-<modelo>.html (no editar a mano).
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const logo = '<div class="l">Café en tu Casa</div>', IMG = '../../assets/img/';

// pieza con título + bajada; si top está definido, el texto va abajo
const pz = (cls, h, p, resto, top) => `<div class="p ${cls}"><div class="t"${top ? ` style="top:${top}px"` : ''}><h1${top ? ' style="font-size:92px"' : ''}>${h}</h1><p${top ? ' style="margin-top:16px"' : ''}>${p}</p></div>${resto}${logo}</div>`;
// imagen de ancho w en x, y
const m = (f, w, x, y) => `<img src="${f}" style="width:${w}px;left:${x}px;top:${y}px">`;
// primer plano: la zona que va de x0 a x1 (desde y0) de una foto de ancho W, en una tarjeta de 920 × alto
const zoom = (f, W, x0, y0, x1, top, alto) => {
  const k = 920 / (x1 - x0);
  return `<div class="f" style="top:${top}px;height:${alto}px"><img src="${IMG + f}" style="width:${W * k}px;left:${-x0 * k}px;top:${-y0 * k}px"></div>`;
};
const nums = (t, f) => `<div class="p n"><div class="t"><h1>${t}</h1></div><table>${f.map(([a, b]) => `<tr><td>${a}</td><td>${b}</td></tr>`).join('')}</table>${logo}</div>`;
// cotas alrededor de la máquina ya ubicada (x0..x1, y0..y1)
const caja = (x, y, w, h) => `<div class="c" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px"></div>`;
const cotas = (x0, x1, y0, y1, an, al, fo) =>
  caja(x0, y1 + 38, x1 - x0, 4) + caja(x0, y1 + 24, 4, 32) + caja(x1 - 4, y1 + 24, 4, 32) +
  `<div class="m" style="left:${x0}px;width:${x1 - x0}px;text-align:center;top:${y1 + 62}px">${an}</div>` +
  caja(x1 + 48, y0, 4, y1 - y0) + caja(x1 + 34, y0, 32, 4) + caja(x1 + 34, y1 - 4, 32, 4) +
  `<div class="m" style="left:${x1 + 76}px;top:${(y0 + y1) / 2 - 28}px">${al}</div>` +
  `<div class="m" style="left:80px;top:${(y0 + y1) / 2 - 46}px;font-size:38px;line-height:1.2">${fo}<br>de fondo</div>`;

const M = {
  magnifica: [
    pz('', 'Café recién molido.<br>Con un botón.', 'De’Longhi Magnifica S.', m('magnifica-s-1.png', 900, 90, 385)),
    pz('s', 'Sin pantallas.<br>Sin menús.', 'Elegís la taza y apretás el botón.', zoom('magnifica-s-4.webp', 1100, 198, 215, 960, 430, 770)),
    pz('', 'Leche con espuma.', 'La hacés vos, con el vaporizador manual.', m(IMG + 'magnifica-s-3.webp', 1210, -65, -100), 1022),
    pz('', 'Dos cafés a la vez.', 'Muele el grano en el momento.', m('magnifica-s-2.png', 1500, -215, -455), 1022),
    `<div class="p"><div class="t"><h1>24 cm de ancho.</h1><p>Medí tu mesada antes de elegir.</p></div>${m('magnifica-s-1.png', 880, 100, 300)}${cotas(311, 765, 349, 1130, '24 cm', '36 cm', '44 cm')}${logo}</div>`,
    nums('La Magnifica S,<br>en números.', [['13', 'niveles de molienda'], ['15 bar', 'de presión'], ['1,8 L', 'de agua'], ['250 g', 'de café en grano'], ['1450 W', 'de potencia'], ['2 formas', 'grano entero o ya molido']]),
    pz('o', '¿Grano o molido?<br>Los dos.', 'Tiene una boca aparte para el café ya molido.', m('magnifica-s-1.png', 870, 105, 412)),
    pz('s', 'Cero cápsulas.', 'Ponés café en grano y listo.', m('magnifica-s-2.png', 980, 60, 285)),
    `<div class="p o"><div class="t"><div class="g">13</div><h1 style="font-size:80px">niveles de molienda.</h1><p>Más fino o más grueso, a tu gusto.</p></div>${m('magnifica-s-1.png', 1330, -125, 640)}<div class="l lb">Café en tu Casa</div></div>`,
    `<div class="p s"><div class="t"><h1>¿Qué podés<br>hacer?</h1></div><ul><li>Espresso<li>Café largo<li>Cortado<li>Capuchino<li>Latte</ul>${m('latte.png', 470, 560, 520)}${logo}</div>`,
    pz('s', 'El surtidor se regula.', 'Sube y baja según tu taza.', zoom('magnifica-s-2.webp', 1100, 230, 440, 770, 80, 860), 985),
    pz('s', '1,8 litros de agua.', 'El depósito se saca para llenarlo.', m('magnifica-s-2.png', 980, 60, 285)),
  ],
  krups: [
    pz('', 'Automática<br>y compacta.', 'Krups Roma.', m('krups-roma.png', 900, 85, 365)),
    pz('o', 'De 20 a 220 ml.', 'Girás la perilla y elegís cuánto café querés.', zoom('krups-roma.webp', 1000, 360, 225, 730, 330, 880)),
    pz('s', 'Muele en<br>el momento.', 'Con 3 niveles de molienda, para grano entero.', zoom('krups-roma.webp', 1000, 300, 75, 785, 440, 760)),
    pz('', 'Espumás la leche.', 'Con la boquilla de vapor del costado.', zoom('krups-roma.webp', 1000, 470, 515, 822, 80, 860), 985),
    `<div class="p"><div class="t"><h1>24,5 cm de ancho.</h1><p>Medí tu mesada antes de elegir.</p></div>${m('krups-roma.png', 860, 60, 280)}${cotas(262, 776, 353, 1113, '24,5 cm', '33 cm', '36,5 cm')}${logo}</div>`,
    nums('La Krups Roma,<br>en números.', [['3', 'niveles de molienda'], ['15 bar', 'de presión'], ['1,7 L', 'de agua'], ['220 ml', 'es la taza más grande'], ['1450 W', 'de potencia'], ['Arriba', 'calienta las tazas']]),
  ],
  dedica: [
    pz('o', 'Solo 15 cm<br>de ancho.', 'De’Longhi Dedica.', m('dedica.png', 455, 330, 372)),
    pz('s', 'Tres botones.', 'Un café, dos cafés y vapor.', zoom('dedica.webp', 607, 70, 50, 520, 330, 880)),
    pz('s', 'El café lo hacés vos.', 'Cargás el portafiltro y ves caer el espresso.', zoom('dedica.webp', 607, 112, 550, 432, 80, 850), 985),
    pz('o', 'Caliente o con<br>espuma.', 'La leche, como más te guste.', zoom('dedica.webp', 607, 300, 395, 590, 430, 770)),
    `<div class="p"><div class="t"><h1>Entra casi en<br>cualquier lado.</h1><p>Es de las más finas.</p></div>${m('dedica.png', 425, 310, 365)}${cotas(338, 712, 407, 1145, '14,9 cm', '30,4 cm', '33 cm')}${logo}</div>`,
    nums('La Dedica,<br>en números.', [['40 s', 'y está lista, aproximadamente'], ['15 bar', 'de presión'], ['1,1 L', 'de agua'], ['3 botones', 'un café, dos cafés y vapor'], ['14,9 cm', 'de ancho'], ['2 formas', 'café molido o cápsulas E.S.E.']]),
  ],
};

(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const k of process.argv[2] ? [process.argv[2]] : Object.keys(M)) {
    const html = path.join(__dirname, `piezas-${k}.html`);
    fs.writeFileSync(html, '<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="estilo.css">' + M[k].join('\n'));
    await p.goto('file://' + html);
    await p.evaluate(() => document.fonts.ready);
    const e = await p.$$('.p');
    for (let i = 0; i < e.length; i++) await e[i].screenshot({ path: path.join(__dirname, `../../assets/img/ig/maquina/${k}-${i + 1}.jpg`), type: 'jpeg', quality: 94 });
  }
  await b.close();
})();
