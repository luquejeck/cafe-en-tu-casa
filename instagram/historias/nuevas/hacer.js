const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const lista = JSON.parse(fs.readFileSync(path.join(__dirname, '_lista.json')));
const out = path.join(__dirname, '../../../assets/img/ig/historias-nuevas'); fs.mkdirSync(out, { recursive: true });
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [h, o] of lista) { await p.goto('file://' + path.join(__dirname, h)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(out, o), type: 'jpeg', quality: 92 }); fs.unlinkSync(path.join(__dirname, h)); }
  fs.unlinkSync(path.join(__dirname, '_lista.json')); await b.close(); })();
