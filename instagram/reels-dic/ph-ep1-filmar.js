// Filma ph-ep1.html ("Los del PH", ep. 1) cuadro por cuadro: MP4 1080x1920, 30 fps, H.264 + AAC,
// con música y efectos (ph-ep1-sonido.py). Salida: assets/img/ig/reels-dic/ph-ep1.mp4 y la portada
// (el gancho) en ph-ep1-portada.jpg.
//   node instagram/reels-dic/ph-ep1-filmar.js          (agregá --mudo para sacarlo sin sonido)
const { spawn, spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const aqui = __dirname, raiz = path.join(aqui, '..', '..');
const dir = path.join(raiz, 'assets', 'img', 'ig', 'reels-dic');
const destino = path.join(dir, 'ph-ep1.mp4');
const PORTADA = 0.7;   // el gancho completo
fs.mkdirSync(dir, { recursive: true });

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('ERROR en la página:', e.message));
  await page.goto(pathToFileURL(path.join(aqui, 'ph-ep1.html')).href);
  await page.evaluate(() => document.fonts.ready);
  const total = await page.evaluate(() => window.TOTAL);
  console.log(total, 'cuadros =', (total / 30).toFixed(2), 's');
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error',
    '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
    '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=44100',
    '-shortest', '-map', '0:v', '-map', '1:a',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '30',
    '-profile:v', 'high', '-level', '4.1', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '128k', destino],
    { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = 0; f < total; f++) {
    await page.evaluate(f => window.cuadro(f), f);
    const buf = await page.screenshot({ type: 'jpeg', quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await page.evaluate(f => window.cuadro(f), Math.round(PORTADA * 30));
  await page.screenshot({ path: destino.replace('.mp4', '-portada.jpg'), type: 'jpeg', quality: 92 });
  const eventos = await page.evaluate(() => window.EVENTOS);
  await browser.close();
  if (!process.argv.includes('--mudo')) {
    const ev = path.join(require('os').tmpdir(), 'ph-ep1-eventos.json');
    fs.writeFileSync(ev, JSON.stringify(eventos));
    const r = spawnSync('python3', [path.join(aqui, 'ph-ep1-sonido.py'), ev, destino], { stdio: 'inherit' });
    if (r.status) throw new Error('ph-ep1-sonido.py falló');
  }
  console.log('Listo:', path.relative(raiz, destino));
})();
