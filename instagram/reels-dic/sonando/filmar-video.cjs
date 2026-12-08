// "Sonando ahora" con video de fondo: clip en loop ida y vuelta + capa del reproductor (sonando-video.html) + sonido.
//   node filmar-video.cjs [clip.mp4] [--real grabacion.m4a] [--subir 330]
// Salida: assets/img/ig/reels-dic/sonando-ahora-video.mp4 y -portada.jpg
const { spawnSync } = require('child_process');
const fs = require('fs'), path = require('path'), os = require('os');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');
const aqui = __dirname, raiz = path.join(aqui, '..', '..', '..');
const args = process.argv.slice(2);
const opt = (n) => { const i = args.indexOf(n); return i >= 0 ? args.splice(i, 2)[1] : null; };
const real = opt('--real'), subir = +(opt('--subir') || 330);
const clip = args[0] || path.join(aqui, 'dedica-chorro.mp4');
const destino = path.join(raiz, 'assets', 'img', 'ig', 'reels-dic', 'sonando-ahora-video.mp4');
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'sonando-v-'));
const run = (cmd, a) => { const r = spawnSync(cmd, a, { stdio: 'inherit' }); if (r.status) throw new Error(cmd + ' falló'); };

// 1. sonido + envolvente
const wav = path.join(tmp, 's.wav'), envj = path.join(tmp, 'e.json');
run('python3', [path.join(aqui, 'sonido.py'), ...(real ? ['--real', real] : []), wav, envj]);
const ENV = JSON.parse(fs.readFileSync(envj));

// 2. fondo: clip a 30 fps, ida y vuelta, 20 s, subido para que la taza quede arriba del reproductor
const fondo = path.join(tmp, 'fondo.mp4');
run('ffmpeg', ['-y', '-v', 'error', '-i', clip, '-filter_complex',
  `[0:v]fps=30,scale=1080:1920,setsar=1,split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1,loop=-1:size=600,trim=duration=20,setpts=N/30/TB,` +
  `pad=1080:${1920 + subir}:0:0:black,crop=1080:1920:0:${subir}[v]`, '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', fondo]);

(async () => {
  // 3. capa del reproductor, cuadro por cuadro, con transparencia
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('ERROR en la página:', e.message));
  await page.goto(pathToFileURL(path.join(aqui, 'sonando-video.html')).href);
  await page.evaluate(() => window.listo);
  await page.evaluate(e => { window.ENV = e; }, ENV);
  const total = await page.evaluate(() => window.TOTAL);
  const capas = path.join(tmp, 'capa'); fs.mkdirSync(capas);
  const problemas = new Map();
  for (let f = 0; f < total; f++) {
    const cajas = await page.evaluate(f => { window.cuadro(f); return window.CAJAS; }, f);
    for (const c of cajas) {
      const p = [];
      if (c.y < 250) p.push('arriba'); if (c.y + c.h > 1570) p.push('abajo');
      if (c.x < 150) p.push('izquierda'); if (c.x + c.w > 930) p.push('derecha');
      if (p.length && !problemas.has(c.nombre)) problemas.set(c.nombre, p.join(',') + ' a los ' + (f / 30).toFixed(1) + ' s');
    }
    await page.screenshot({ path: path.join(capas, String(f).padStart(4, '0') + '.png'), omitBackground: true });
  }
  await browser.close();
  // 4. todo junto
  run('ffmpeg', ['-y', '-v', 'error', '-i', fondo, '-framerate', '30', '-i', path.join(capas, '%04d.png'), '-i', wav,
    '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]', '-map', '[v]', '-map', '2:a',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-profile:v', 'high', '-level', '4.1', '-r', '30',
    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', destino]);
  run('ffmpeg', ['-y', '-v', 'error', '-ss', '9.6', '-i', destino, '-frames:v', '1', '-q:v', '2', destino.replace('.mp4', '-portada.jpg')]);
  problemas.forEach((v, k) => console.log('FUERA DE ZONA', k, v));
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('listo', destino);
})();
