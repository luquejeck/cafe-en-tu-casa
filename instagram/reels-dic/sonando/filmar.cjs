// Filma "Sonando ahora": sonido (sintético o real) -> envolvente -> cuadros de sonando.html -> MP4 1080x1920 30 fps.
//   node filmar.cjs                       maqueta con el sonido sintetizado
//   node filmar.cjs --real grabacion.m4a  con la grabación real de la máquina
// Salida: assets/img/ig/reels-dic/sonando-ahora.mp4 y -portada.jpg
const { spawn, spawnSync } = require('child_process');
const fs = require('fs'), path = require('path'), os = require('os');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');
const aqui = __dirname, raiz = path.join(aqui, '..', '..', '..');
const dir = path.join(raiz, 'assets', 'img', 'ig', 'reels-dic');
const args = process.argv.slice(2);
const ir = args.indexOf('--real'), real = ir >= 0 ? args[ir + 1] : null;
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'sonando-'));
const wav = path.join(tmp, 's.wav'), envj = path.join(tmp, 'e.json');
let r = spawnSync('python3', [path.join(aqui, 'sonido.py'), ...(real ? ['--real', real] : []), wav, envj], { stdio: 'inherit' });
if (r.status) throw new Error('sonido.py falló');
const ENV = JSON.parse(fs.readFileSync(envj));

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('ERROR en la página:', e.message));
  await page.goto(pathToFileURL(path.join(aqui, 'sonando.html')).href);
  await page.evaluate(() => window.listo);
  await page.evaluate(e => { window.ENV = e; }, ENV);
  const total = await page.evaluate(() => window.TOTAL);
  const mudo = path.join(tmp, 'v.mp4'), destino = path.join(dir, 'sonando-ahora.mp4');
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.1', '-r', '30', mudo],
    { stdio: ['pipe', 'inherit', 'inherit'] });
  const problemas = new Map();
  for (let f = 0; f < total; f++) {
    const cajas = await page.evaluate(f => { window.cuadro(f); return window.CAJAS; }, f);
    for (const c of cajas) {
      const p = [];
      if (c.y < 250) p.push('arriba'); if (c.y + c.h > 1570) p.push('abajo');
      if (c.x < 150) p.push('izquierda'); if (c.x + c.w > 930) p.push('derecha');
      if (p.length && !problemas.has(c.nombre)) problemas.set(c.nombre, p.join(',') + ' a los ' + (f / 30).toFixed(1) + ' s');
    }
    const buf = await page.screenshot({ type: 'jpeg', quality: 93 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  await page.evaluate(f => window.cuadro(f), Math.round(9.6 * 30));
  await page.screenshot({ path: destino.replace('.mp4', '-portada.jpg'), type: 'jpeg', quality: 92 });
  await browser.close();
  r = spawnSync('ffmpeg', ['-y', '-v', 'error', '-i', mudo, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', destino], { stdio: 'inherit' });
  if (r.status) throw new Error('ffmpeg falló');
  problemas.forEach((v, k) => console.log('FUERA DE ZONA', k, v));
  console.log('listo', destino);
})();
