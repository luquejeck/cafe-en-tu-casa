// Versión 2 (dirección de arte "editorial cálida", marca/direccion-de-arte-reels.md).
// Filma ruben-ep1-v2.html cuadro por cuadro (Playwright) y lo pasa a MP4 1080x1920, 30 fps, H.264 + AAC.
// Ambiente de mañana + lo-fi bajo + efectos con ruben-ep1-v2-sonido.py. Controla la zona segura en cada cuadro (window.CAJAS).
//
//   node instagram/reels-dic/ruben-ep1-v2-filmar.cjs                 video + portada + control
//   node instagram/reels-dic/ruben-ep1-v2-filmar.cjs --voz voz.mp3   (opcional) suma una voz desde el segundo 0
//
// Salida: assets/img/ig/reels-dic/ruben-ep1-v2.mp4 y ruben-ep1-v2-portada.jpg
const { spawn, spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const aqui = __dirname, raiz = path.join(aqui, '..', '..');
const dir = path.join(raiz, 'assets', 'img', 'ig', 'reels-dic');
fs.mkdirSync(dir, { recursive: true });
const destino = path.join(dir, 'ruben-ep1-v2.mp4');
const PORTADA = 5.0;   // la pila contra el techo y "$1.460.000 por año"
const iv = process.argv.indexOf('--voz'), voz = iv > 0 ? process.argv[iv + 1] : null;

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
  await page.goto(pathToFileURL(path.join(aqui, 'ruben-ep1-v2.html')).href);
  await page.evaluate(() => window.listo);
  const total = await page.evaluate(() => window.TOTAL);
  console.log(total, 'cuadros =', (total / 30).toFixed(2), 's');

  const ff = spawn('ffmpeg', [
    '-y', '-loglevel', 'error',
    '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
    '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=44100',
    '-shortest', '-map', '0:v', '-map', '1:a',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p',
    '-profile:v', 'high', '-level', '4.1', '-r', '30', '-movflags', '+faststart',
    '-c:a', 'aac', '-b:a', '128k', destino,
  ], { stdio: ['pipe', 'inherit', 'inherit'] });

  const problemas = new Map();
  for (let f = 0; f < total; f++) {
    const cajas = await page.evaluate(f => { window.cuadro(f); return window.CAJAS; }, f);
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

  const ev = path.join(aqui, 'ruben-ep1-v2-eventos.json');
  fs.writeFileSync(ev, JSON.stringify(eventos));
  const r = spawnSync('python3', [path.join(aqui, 'ruben-ep1-v2-sonido.py'), ev, destino, ...(voz ? [voz, '0'] : [])], { stdio: 'inherit' });
  if (r.status) throw new Error('ruben-ep1-v2-sonido.py falló');

  console.log(problemas.size ? 'FUERA DE ZONA SEGURA:\n  ' + [...problemas].map(([k, v]) => `${k} (desde ${v})`).join('\n  ') : 'Zona segura: OK en los ' + total + ' cuadros');
  console.log('Listo:', path.relative(raiz, destino));
})();
