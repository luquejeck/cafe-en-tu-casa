import React from 'react';
import { useCurrentFrame, T, tr, mz, IO, cl, suave, Texto, Bajada, Vaso, Cierre, Fondo, CAFE, LECHE, SANS } from './serie';

// 12 · Tu 2026 en cafés: dos por día, unos 730. Saludo de fin de año (sale el 31/12).
export const DUR_S12 = 405;
const Q = ['espresso', 'latte', 'cortado', 'largo', 'capuchino'];
export const S12: React.FC = () => {
  const f = useCurrentFrame(), B = 66, C = 126, L = 216, D = 246, E = 312;
  const k = tr(f, C, L, IO), n = Math.round(mz(2, 730, k)), p = f < L ? Math.max(0, Math.floor((f - C) / 5)) : 0;
  return <Fondo>
    {f < B + 8 && <div style={{ opacity: 1 - tr(f, B - 6, B + 6, IO) }}><Vaso q="latte" g={.25 + .75 * cl(f / 48)} w={810} y={1530} chorro={f < 30 ? LECHE : CAFE} k={1 + tr(f, 40, 48)} /></div>}
    <Texto t={'¿Cuántos cafés\ntomaste en 2026?'} y={225} a={B - 8} size={118} />
    {f >= B - 6 && f < C + 6 && <div style={{ opacity: tr(f, B - 6, B + 6, IO) * (1 - tr(f, C - 6, C + 4, IO)) }}><Vaso q="espresso" g={.2 + .8 * tr(f, B, B + 34)} x={300} w={560} y={1430} chorro={CAFE} k={1 + tr(f, B + 32, B + 40)} /><Vaso q="cortado" g={.2 + .8 * tr(f, B, B + 40)} x={780} w={560} y={1430} chorro={LECHE} k={1 + tr(f, B + 38, B + 46)} /></div>}
    <Texto t="Con dos por día…" y={260} de={B} a={C - 8} size={124} />
    {f >= C - 6 && f < D + 8 && <div style={{ opacity: tr(f, C - 6, C + 4, IO) * (1 - tr(f, D - 6, D + 6, IO)) }}>
      <div style={{ position: 'absolute', left: 0, right: 0, top: 200, textAlign: 'center', zIndex: 20, fontFamily: SANS, fontWeight: 600, fontSize: 390, lineHeight: 1, letterSpacing: '-.06em', color: T.osc, fontVariantNumeric: 'tabular-nums' }}>{n}</div>
      <Vaso q={Q[p % 5]} w={740} y={1560} /></div>}
    <Bajada t="cafés, más o menos." y={610} de={L - 6} a={D - 8} size={78} peso={600} />
    {f >= D - 6 && f < E + 8 && <div style={{ opacity: tr(f, D - 6, D + 8, IO) }}>{[308, 772].map((x, i) => <Vaso key={x} q={i ? 'capuchino' : 'cortado'} x={mz(x + (i ? 130 : -130), x, suave(f, D, 40))} w={600} y={1460} z={5 + i} />)}</div>}
    <Texto t={'Los mejores,\nacompañados.'} y={225} de={D} a={E - 8} size={140} />
    <Cierre de={E} t="¡Feliz 2027!" size={160} link="Mandáselo a tu compañía de café." />
  </Fondo>;
};
