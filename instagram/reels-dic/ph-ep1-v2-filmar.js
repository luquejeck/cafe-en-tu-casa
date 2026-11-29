// Filma ph-ep1-v2.html ("Los del PH", ep. 1, versión 2 "editorial cálida") cuadro por cuadro: MP4 1080x1920,
// 30 fps, H.264 + AAC, con ambiente, efectos y lo-fi (ph-ep1-v2-sonido.py, mezcla a -14 LUFS).
// Controla la zona segura de APRENDIZAJES.md en TODOS los cuadros (window.CAJAS) y avisa si algo se sale.
// Salida: assets/img/ig/reels-dic/ph-ep1-v2.mp4 y la portada (el gancho) en ph-ep1-v2-portada.jpg.
//   node instagram/reels-dic/ph-ep1-v2-filmar.js                  video + portada + control
//   node instagram/reels-dic/ph-ep1-v2-filmar.js --mudo           sin sonido
//   node instagram/reels-dic/ph-ep1-v2-filmar.js --cuadros 0.5,3,9 carpeta   solo esos cuadros en JPG (prueba)
const { spawn, spawnSync } = require('child_process');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const aqui = __dirname, raiz = path.join(aqui, '..', '..');
const dir = path.join(raiz, 'assets', 'img', 'ig', 'reels-dic');
const destino = path.join(dir, 'ph-ep1-v2.mp4');
const PORTADA = 0.7;   // el gancho completo sobre Graciela y la máquina
fs.mkdirSync(dir, { recursive: true });

// Zona segura (reportes/APRENDIZAJES.md)
function fueraDeZona(c) {
  const p = [];
  if (c.y < 250) p.push(`arriba (y=${c.y.toFixed(0)})`);
  if (c.y + c.h > 1570) p.push(`abajo (y=${(c.y + c.h).toFixed(0)})`);
  if (c.x < 150) p.push(`izquierda (x=${c.x.toFixed(0)})`);
  if (c.x + c.w > 930) p.push(`derecha (x=${(c.x + c.w).toFixed(0)})`);
  if (c.x + c.w > 940 && c.y + c.h > 1000) p.push('columna de botones');
  return p;
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('ERROR en la página:', e.message));
  await page.goto(pathToFileURL(path.join(aqui, 'ph-ep1-v2.html')).href);
  await page.evaluate(() => window.listo);
  const total = await page.evaluate(() => window.TOTAL);

  const ic = process.argv.indexOf('--cuadros');
  if (ic > 0) {
    const tiempos = process.argv[ic + 1].split(',').map(Number), sal = process.argv[ic + 2] || os.tmpdir();
    fs.mkdirSync(sal, { recursive: true });
    for (const t of tiempos) {
      const cajas = await page.evaluate(f => { window.cuadro(f); return window.CAJAS(); }, Math.round(t * 30));
      await page.screenshot({ path: path.join(sal, `ph-v2-${t.toFixed(2)}.jpg`), type: 'jpeg', quality: 90 });
      cajas.forEach(c => { const p = fueraDeZona(c); if (p.length) console.log(`  ${t} s ${c.nombre}: ${p.join(', ')}`); });
    }
    await browser.close(); return;
  }

  console.log(total, 'cuadros =', (total / 30).toFixed(2), 's');
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error',
    '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
    '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=44100',
    '-shortest', '-map', '0:v', '-map', '1:a',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '21', '-tune', 'grain', '-pix_fmt', 'yuv420p', '-r', '30',
    '-profile:v', 'high', '-level', '4.1', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '128k', destino],
    { stdio: ['pipe', 'inherit', 'inherit'] });
  const problemas = new Map();
  let medidas = 0;
  for (let f = 0; f < total; f++) {
    const cajas = await page.evaluate(f => { window.cuadro(f); return window.CAJAS(); }, f);
    medidas += cajas.length;
    cajas.forEach(c => { const p = fueraDeZona(c); if (p.length) { const k = c.nombre + ': ' + p.join(', '); if (!problemas.has(k)) problemas.set(k, (f / 30).toFixed(2) + ' s'); } });
    const buf = await page.screenshot({ type: 'jpeg', quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await page.evaluate(f => window.cuadro(f), Math.round(PORTADA * 30));
  await page.screenshot({ path: destino.replace('.mp4', '-portada.jpg'), type: 'jpeg', quality: 92 });
  const eventos = await page.evaluate(() => window.EVENTOS);
  await browser.close();
  if (problemas.size) { console.log('ZONA SEGURA: problemas'); problemas.forEach((t, k) => console.log(`  ${k} (desde ${t})`)); }
  else console.log(`Zona segura: OK en los ${total} cuadros (${medidas} cajas de texto medidas).`);
  if (!process.argv.includes('--mudo')) {
    const ev = path.join(os.tmpdir(), 'ph-ep1-v2-eventos.json');
    fs.writeFileSync(ev, JSON.stringify(eventos));
    const r = spawnSync('python3', [path.join(aqui, 'ph-ep1-v2-sonido.py'), ev, destino], { stdio: 'inherit' });
    if (r.status) throw new Error('ph-ep1-v2-sonido.py falló');
  }
  console.log('Listo:', path.relative(raiz, destino));
})();
