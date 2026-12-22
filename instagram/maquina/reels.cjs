// node instagram/maquina/reels.cjs <boton|recorrido|cinco> <carpeta de cuadros> [cada N cuadros, para revisar]
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const DUR = { boton: 11, recorrido: 13.6, cinco: 12.8 }, FPS = 30;
(async () => {
  const [v, dir, cada = '1'] = process.argv.slice(2), n = Math.round(DUR[v] * FPS);
  fs.mkdirSync(dir, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'reels.html') + '?v=' + v);
  // precarga de fotos: así ningún cuadro sale vacío
  await p.evaluate(async () => {
    await document.fonts.load('600 40px I'); await document.fonts.load('400 40px I');
    window.guardadas = await Promise.all(['magnifica-s-1.png', '../../assets/img/magnifica-s-2.webp', '../../assets/img/magnifica-s-4.webp'].map(async s => { const i = new Image(); i.src = s; await i.decode(); return i; }));
  });
  for (let f = 0, k = 0; f < n; f += +cada, k++) {
    await p.evaluate(async t => { seek(t); await Promise.all([...document.images].map(i => i.decode())); }, f / FPS);
    await p.screenshot({ path: path.join(dir, String(k).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 95 });
  }
  await b.close();
})();
