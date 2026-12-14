// Filma un guion de fotos-reel.html cuadro por cuadro (Playwright) y lo pasa a MP4 1080x1920, 30 fps, H.264,
// con la música lo-fi de instagram/musica.py (sin derechos). Controla la zona segura en cada cuadro.
//
//   node instagram/reels-dic/fotos-reel-filmar.cjs <guion> [<guion> ...]     (o "todos")
//   node instagram/reels-dic/fotos-reel-filmar.cjs <guion> --voz voz.mp3     (opcional) suma una voz en off
//
// Salida: assets/img/ig/reels-dic/<guion>.mp4 y <guion>-portada.jpg
const { spawn, spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');
const GUIONES = require('./fotos-reel-guiones.js');

const aqui = __dirname, raiz = path.join(aqui, '..', '..');
const dir = path.join(raiz, 'assets', 'img', 'ig', 'reels-dic');
fs.mkdirSync(dir, { recursive: true });
const args = process.argv.slice(2);
const iv = args.indexOf('--voz'), voz = iv >= 0 ? args.splice(iv, 2)[1] : null;
const ids = args[0] === 'todos' ? Object.keys(GUIONES) : args;

function fueraDeZona(c) {
  const p = [];
  if (c.y < 250) p.push(`arriba (y=${c.y.toFixed(0)})`);
  if (c.y + c.h > 1570) p.push(`abajo (y=${(c.y + c.h).toFixed(0)})`);
  if (c.x < 150) p.push(`izquierda (x=${c.x.toFixed(0)})`);
  if (c.x + c.w > 930) p.push(`derecha (x=${(c.x + c.w).toFixed(0)})`);
  return p;
}

(async () => {
  const browser = await chromium.launch();
  for (const id of ids) {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
    page.on('pageerror', e => console.error('ERROR en la página:', e.message));
    await page.goto(pathToFileURL(path.join(aqui, GUIONES[id].pagina || 'fotos-reel.html')).href + '?id=' + id);
    await page.evaluate(() => window.listo);
    const total = await page.evaluate(() => window.TOTAL);
    const destino = path.join(dir, id + '.mp4');
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'slow', '-crf', '21', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.1',
      '-r', '30', '-movflags', '+faststart', destino], { stdio: ['pipe', 'inherit', 'inherit'] });
    const problemas = new Map();
    for (let f = 0; f < total; f++) {
      const cajas = await page.evaluate(f => { window.cuadro(f); return window.CAJAS; }, f);
      cajas.forEach(c => { const p = fueraDeZona(c); if (p.length) { const k = c.nombre + ': ' + p.join(', '); if (!problemas.has(k)) problemas.set(k, (f / 30).toFixed(2) + ' s'); } });
      const buf = await page.screenshot({ type: 'jpeg', quality: 93 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end();
    await new Promise(r => ff.on('close', r));
    await page.evaluate(f => window.cuadro(f), Math.round(GUIONES[id].portada * 30));
    await page.screenshot({ path: destino.replace('.mp4', '-portada.jpg'), type: 'jpeg', quality: 92 });
    await page.close();
    // música (y voz, si hay)
    const G = GUIONES[id];
    let r = spawnSync('python3', [path.join(raiz, 'instagram', 'musica.py'), '--video', destino, G.musica,
      ...(G.golpes ? ['--golpes', G.golpes.join(',')] : [])], { stdio: 'inherit' });
    if (r.status) throw new Error('musica.py falló');
    if (voz) {
      const tmp = destino.replace('.mp4', '-v.mp4');
      r = spawnSync('ffmpeg', ['-y', '-v', 'error', '-i', destino, '-i', voz, '-filter_complex',
        '[0:a]volume=' + (GUIONES[id].musicaVol || 0.35) + '[m];[1:a]adelay=300|300[v];[m][v]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-2[a]',
        '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', tmp], { stdio: 'inherit' });
      if (r.status) throw new Error('mezcla de voz falló');
      fs.renameSync(tmp, destino);
    }
    console.log(id, (total / 30).toFixed(1), 's ·', problemas.size ? 'FUERA DE ZONA:\n  ' + [...problemas].map(([k, v]) => `${k} (desde ${v})`).join('\n  ') : 'zona segura OK');
  }
  await browser.close();
})();
