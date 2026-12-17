const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const base = fs.readFileSync(path.join(__dirname, 'h.html'), 'utf8');
const H = [
 ['1-quien-sirve', 'NAVIDAD EN FAMILIA', 'En Nochebuena,', '¿quién sirve el café?', 'mesa-navidad-noche.jpg', '50% 45%', '↓ STICKER DE PREGUNTA ACÁ ↓'],
 ['2-el-tio', 'NOCHEBUENA, 2 AM', 'Siempre hay uno que pide', '“¿un cafecito?”', 'tio-fiestas.jpg', '50% 30%', '↓ ENCUESTA ACÁ ↓'],
 ['3-manana-25', '25 DE DICIEMBRE, 9 AM', 'Lo primero que hacés', 'el 25 a la mañana.', 'manana-25-arbolito.jpg', '35% 50%', '↓ QUIZ ACÁ ↓'],
];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const out = path.join(__dirname, '../../../assets/img/ig/navidad-historias'); fs.mkdirSync(out, { recursive: true });
  for (const [n, et, a, bb, f, pp, ss] of H) {
    const html = base.replace('ET', et).replace('AA', a).replace('BB', bb).replace('FF', f).replace('PP', pp).replace('SS', ss);
    fs.writeFileSync(path.join(__dirname, '_t.html'), html);
    await p.goto('file://' + path.join(__dirname, '_t.html')); await p.waitForTimeout(400);
    await p.screenshot({ path: path.join(out, `historia-navidad-${n}.jpg`), type: 'jpeg', quality: 92 });
  }
  fs.unlinkSync(path.join(__dirname, '_t.html')); await b.close();
})();
