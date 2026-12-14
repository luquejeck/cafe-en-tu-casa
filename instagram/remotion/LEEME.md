# Reels con Remotion

Reel "La cuenta del bar" (pedido de Lucas, 14/12): estilo motion de su grabación de referencia.

```bash
cd instagram/remotion && npm install
npx remotion render src/index.ts LaCuenta /tmp/mudo.mp4 --crf=18 --concurrency=3
python3 sonido.py /tmp/mudo.mp4 ../../assets/img/ig/reels-dic/la-cuenta-remotion.mp4
```

- Fotos, recortes sin fondo, texturas y fuentes salen de `instagram/fotos` (publicDir).
- Se renderiza con chrome-headless-shell (remotion.config.ts): con el Chromium completo salían cuadros en mosaico.
- Las fuentes son locales (`fotos/fuentes`), porque ese navegador no sale a internet.
- `sonido.py` mezcla la música funk sintetizada con los efectos (whoosh, sellos, ka-ching, avión). Si cambian los tiempos en `src/LaCuenta.tsx`, actualizá `EFECTOS`.
