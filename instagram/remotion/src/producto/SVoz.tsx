// Los cinco con voz en off. Los textos acompañan a la voz, pero se entienden sin sonido.
import React from 'react';
import { useCurrentFrame, T, cl, tr, mz, IO, CAM, suave, Texto, Bajada, Vapor, Vaso, Cierre, Fondo, CAFE, SANS, Pieza, Sombra, Maq } from './serie';
import { V4, V5, V6, V7, V9 } from './voces';
export const DUR_S4 = V4[5], DUR_S5 = V5[4], DUR_S6 = V6[5], DUR_S7 = V7[6], DUR_S9 = V9[6];
const Capa: React.FC<{ de: number; a: number; children: React.ReactNode }> = ({ de, a, children }) => { const f = useCurrentFrame(); return f < de - 8 || f > a + 8 ? null : <div style={{ opacity: (de < 6 ? 1 : tr(f, de - 6, de + 8, IO)) * (1 - tr(f, a - 6, a + 8, IO)) }}>{children}</div>; };

// 4 · Del grano a la taza
export const S4: React.FC = () => {
  const f = useCurrentFrame(), [, B, C, D, E] = V4, R = C + 34;
  const n = f < R ? (12 + f * .42 + 240) % 24 : Math.min(63, 24 + (f - R) * .62), n2 = f < R && f > R - 40 ? mz(n, 23.4, 0) : n, ac = mz(1, 1.04, tr(f, 0, R, IO)), ye = mz(0, -170, tr(f, R + 22, R + 80, CAM));
  return <Fondo>
    <Capa de={0} a={D - 4}><Sombra y={1560} w={420} o={1 - tr(f, R + 6, R + 20)} /><Pieza q="rompe" n={Math.floor(n2)} w={1180 * ac} h={1.3333} y={1190 + ye} ay={mz(.30, .42, tr(f, R - 20, R + 30, CAM))} /></Capa>
    <Capa de={D} a={E + 4}><Vaso q="espresso" g={cl(.12 + (f - D) / 46)} chorro={CAFE} k={f < D + 40 ? 1 : 1 + tr(f, D + 40, D + 48)} w={mz(830, 900, tr(f, D, E))} />{f > D + 26 && <Vapor x={540} y={900} de={D + 26} z={6} />}</Capa>
    <Texto t={'Esto es un grano\nde café.'} y={225} a={B - 8} size={128} /><Texto t={'Entero, guarda\ntodo el aroma.'} y={225} de={B} a={C - 8} size={136} /><Texto t={'Se muele recién\ncuando lo pedís.'} y={225} de={C} a={D - 8} size={128} />
    <Texto t="Y es esto." y={270} de={D} a={E - 8} size={190} />
    <Cierre de={E} t={'Del grano\na tu taza.'} size={150} w={1000} />
  </Fondo>;
};

// 5 · Cápsula o grano
export const S5: React.FC = () => {
  const f = useCurrentFrame(), [, B, C, D] = V5, M = B + 73;
  const p = tr(f, B - 10, B + 14, CAM), q = tr(f, C - 12, C + 14, CAM), cae = Math.max(0, f - (C - 26)), nc = (f * .4) % 36, ng = (12 + f * .4) % 24;
  return <Fondo><Capa de={0} a={D + 4}>
    <Sombra x={mz(290, 540, p)} y={1440} w={mz(360, 560, p)} o={1 - cl(cae / 10)} /><Pieza q="capsulag" n={Math.floor(nc)} w={mz(560, 860, p)} x={mz(290, 540, p)} y={1120 + 2.6 * cae * cae} giro={cae * 2.2} z={7} />
    <Sombra x={mz(mz(790, 1400, p), 540, q)} y={1440} w={mz(360, 560, q)} /><Pieza q="rompe" n={Math.floor(ng)} w={mz(780, 1300, q)} h={1.3333} ay={.18} x={mz(mz(800, 1500, p), 540, q)} y={1120} />
    <Texto t={'¿Cápsula\no grano?'} y={240} a={B - 8} size={190} />
    <Texto t={'Molido hace\ntiempo.'} y={240} de={B} a={M - 6} size={160} /><Texto t={'Y después\nse tira.'} y={240} de={M} a={C - 10} size={170} />
    <Texto t={'Molido\nen el momento.'} y={240} de={C} a={C + 54} size={142} /><Texto t={'Y elegís\ntu café.'} y={240} de={C + 60} a={D - 8} size={180} />
  </Capa><Cierre de={D} t={'Igual de fácil.\nCafé en grano.'} /></Fondo>;
};

// 6 · Los 60 granos de Beethoven
export const S6: React.FC = () => {
  const f = useCurrentFrame(), [, B, C, D, E] = V6, bis = f >= D, img = bis ? 7 + (f - D) * .42 : Math.min(71, 7 + f * .45), t = (img + 1) / 24, cuenta = Math.min(60, Math.max(0, Math.floor((30 * t * t - 5) / 2.1)));
  return <Fondo><Capa de={0} a={E + 4}>
    <Sombra y={1583} w={690} />{f < D + 8 && <Pieza q="frasco" n={Math.min(71, 7 + f * .45)} w={mz(860, 960, tr(f, 0, E))} h={1.25} y={1590} ay={.896} o={1 - tr(f, D - 4, D + 6)} />}{f >= D - 6 && <Pieza q="frasco" n={Math.max(3, 7 + (f - D) * .42)} w={mz(860, 960, tr(f, 0, E))} h={1.25} y={1590} ay={.896} o={tr(f, D - 6, D + 4)} />}
    <Texto t={'¿Cuántos granos\nlleva un café?'} y={222} a={B - 8} size={130} /><Texto t={'Dicen que Beethoven\nusaba 60.'} y={222} de={B} a={C - 8} size={98} />
    <Texto t={'Ni uno más.\nNi uno menos.'} y={222} de={C} a={D - 8} size={146} /><Texto t={'Los contaba\nuno por uno.'} y={222} de={D} a={E - 8} size={150} />
    <div style={{ position: 'absolute', zIndex: 21, left: 0, right: 0, top: 1615, textAlign: 'center', fontFamily: SANS, fontWeight: 600, fontSize: 96, letterSpacing: '-.04em', color: T.osc, fontVariantNumeric: 'tabular-nums' }}>{cuenta} <span style={{ color: T.oliva }}>granos</span></div>
  </Capa><Cierre de={E} t={'Vos apretás\nun botón.'} size={146} w={1000} /></Fondo>;
};

// 7 · La espuma la hacés vos
export const S7: React.FC = () => {
  const f = useCurrentFrame(), [, B, C, D, E, G] = V7, g = f < B ? 1 : cl((f - C - 14) / (E - C - 20)), v = tr(f, C - 6, C + 16, CAM) * (1 - tr(f, E - 16, E - 2, CAM));
  return <Fondo>
    <Capa de={0} a={B}><Sombra y={1583} w={640} /><Pieza q="leche" n={23} w={mz(830, 870, tr(f, 0, B))} h={1.25} y={1590} ay={.896} /></Capa>
    <Capa de={B} a={E}><Sombra y={1583} w={640} />
      {v > 0 && <div style={{ position: 'absolute', zIndex: 4, left: 0, width: 1080, top: 520, height: 1000, overflow: 'hidden', WebkitMaskImage: 'linear-gradient(transparent, #000 150px)' }}><div style={{ position: 'absolute', left: 590, top: mz(-1420, -580, v), width: 40, height: 1330, borderRadius: 20, transform: 'rotate(7deg)', transformOrigin: '50% 100%', background: 'linear-gradient(90deg, #8f9396, #f4f6f7 30%, #c3c7ca 55%, #808487)' }} /></div>}
      <Pieza q="leche" n={g * 23} w={mz(830, 900, tr(f, B, E))} h={1.25} y={1590} ay={.896} z={5} />{f > C + 8 && <Vapor x={540} y={mz(1200, 1000, g)} de={C + 8} z={6} esc={1.25} />}</Capa>
    <Capa de={E} a={G + 4}><Vaso q="capuchino" g={cl(.1 + (f - E) / 50)} chorro={f < E + 26 ? CAFE : '#f6e9d6'} k={f < E + 42 ? 1 : 1 + tr(f, E + 42, E + 50)} w={840} /></Capa>
    <Texto t={'¿Cómo se hace\nla espuma?'} y={222} a={B - 8} size={138} /><Texto t={'Leche fría.'} y={250} de={B} a={C - 8} size={180} /><Texto t={'Vapor.'} y={250} de={C} a={D - 8} size={210} /><Texto t={'Y crece.'} y={250} de={D} a={E - 8} size={200} />
    <Texto t={'El café,\nla máquina.'} y={222} de={E} a={G - 8} size={160} />
    <Cierre de={G} t={'La espuma,\nvos.'} size={160} w={1000} />
  </Fondo>;
};

// 9 · Lo que no tiene
export const S9: React.FC = () => {
  const f = useCurrentFrame(), [, B, C, D, E, G] = V9;
  const O = [['pantalla', 'Sin pantalla.', B, C, 1.111, 900], ['capsulag', 'Sin cápsulas.', C, D, 1, 860], ['pison', ['Sin curso', 'de barista.'].join('\n'), D, E, 1.111, 900]] as const, z = tr(f, E - 4, E + 40, CAM);
  return <Fondo>
    <Capa de={0} a={B}><Maq w={mz(1040, 1090, tr(f, 0, B))} y={1610} sombra /></Capa>
    {O.map(([q, t, a, b, h, w], i) => { const u = f - a; if (u < -8 || u > b - a + 10) return null; const s = tr(u, b - a - 16, b - a + 4, CAM), k = suave(u, -6, 24); return <div key={i}><Sombra y={1520} w={560 * (1 - s * .5)} o={k * (1 - s)} />
      <Pieza q={q} n={Math.floor((f * .42) % 36)} w={w * mz(.92, 1, k)} h={h} y={1080 + (1 - k) * 60} o={k * (1 - s)} blur={s * 22 + (1 - k) * 10} x={540 + s * 130} /><Texto t={t} y={i === 2 ? 222 : 260} de={a} a={b - 8} size={i === 2 ? 160 : 156} /></div>; })}
    <Capa de={E} a={G + 4}><Maq w={mz(1500, 2300, z)} fx={mz(.5, .46, z)} fy={mz(.5, .34, z)} y={1180} /><Texto t="Botones." y={215} de={E} a={G - 8} size={200} velo="#ECF0DE" /></Capa>
    <Texto t={'Lo mejor es lo\nque no tiene.'} y={240} a={B - 8} size={138} />
    <Cierre de={G} t={'Apretás uno.\nSale tu café.'} src="lado.webp" w={1080} y={1630} />
  </Fondo>;
};
