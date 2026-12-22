// "Un botón hace todo esto": resultado primero, los granos vuelven, botón, muele, sirve, vos tomás. Cierra en loop.
import React from 'react';
import { AbsoluteFill, Img, useCurrentFrame, random, T, cl, tr, mz, SAL, ENT, IO, CAM, LENTO, suave, foto, VERDE, Texto, Bajada, Logo, Maq, Sprite, Explosion, Vapor } from './base';
export const DUR_P_BOTON = 360;
const BX = .4114, BY = .336, PRESS = 92, T3 = 162, VOS = 232, HERO = 284;
const Chorros: React.FC<{ w: number; x: number; y: number; de: number }> = ({ w, x, y, de }) => {
  const f = useCurrentFrame(); if (f < de) return null; const k = tr(f, de, de + 9, ENT), y0 = y + .613 * w, y1 = y + .734 * w, yy = mz(y0, y1, k);
  return <svg width={1080} height={1920} style={{ position: 'absolute', left: 0, top: 0 }}><defs><linearGradient id="ch" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stopColor="#7a3f16" /><stop offset=".4" stopColor="#d9954c" /><stop offset="1" stopColor="#8a4a1c" /></linearGradient></defs>{[.4247, .4975].map((fx, n) => {
    const cx = x + fx * w, g = (q: number) => .0030 * w + .0005 * w * Math.sin(f * .35 + q * 4 + n); let a = '', b = '';
    for (let q = 0; q <= 14; q++) { const h = mz(y0, yy, q / 14); a += `${q ? 'L' : 'M'}${cx - g(q)} ${h} `; b = `L${cx + g(q)} ${h} ` + b; }
    return <g key={n}><path d={a + b + 'Z'} fill="url(#ch)" />{k >= 1 && [0, 14].map(o => { const p = ((f + o) % 28) / 28; return <ellipse key={o} cx={cx} cy={y1 + 3} rx={10 + p * 70} ry={4 + p * 15} fill="none" stroke="#f3c987" strokeWidth={2.5} opacity={(1 - p) * .55} />; })}</g>;
  })}</svg>;
};
export const Boton: React.FC = () => {
  const f = useCurrentFrame();
  // el final empalma con el cuadro 0: misma toma, granos saliendo
  const e = f < 30 ? 16 + f * .8 : f < 56 ? mz(40, 0, tr(f, 30, 56, IO)) : f > DUR_P_BOTON - 18 ? (f - DUR_P_BOTON + 18) * 16 / 18 : 0;
  const zoom = tr(f, 46, 76, CAM), pasa = tr(f, 52, 64), c = tr(f, 98, 122, CAM);
  const w = mz(mz(1150, 2560, zoom), 1880, c), fx = mz(mz(.5, BX, zoom), .5, c), fy = mz(mz(.947, BY, zoom), .054, c), cy = mz(mz(1640, 1130, zoom), 1010, c);
  const pulso = f < PRESS ? .8 + .2 * Math.sin((f - 76) * .3) : 1 - tr(f, PRESS + 6, PRESS + 18), on = tr(f, PRESS, PRESS + 26, SAL), hund = f < PRESS ? 0 : Math.sin(Math.PI * cl((f - PRESS) / 10));
  const card = suave(f, T3 - 8, 24), entra = tr(f, 206, VOS + 2, CAM), W = 940 * 3.05 * (1 + (f - T3) * .0008), fin = suave(f, HERO, 34);
  // la tarjeta se agranda hasta que el café llena la pantalla
  const cx = mz(70, 0, entra), cy2 = mz(600, 0, entra), cw = mz(940, 1080, entra), ch = mz(1000, 1920, entra), WW = W * mz(1, 3.4, entra), OX = cw / 2 - mz(.461, .392, entra) * WW, OY = ch * mz(.56, .5, entra) - mz(.70, .742, entra) * WW;
  return <AbsoluteFill style={{ background: VERDE, overflow: 'hidden' }}>
    {f < 66 && <AbsoluteFill style={{ opacity: 1 - pasa }}><Maq src="lado.webp" w={mz(1150, 2300, zoom)} fx={mz(.5, .40, zoom)} fy={mz(.947, .33, zoom)} y={mz(1640, 1130, zoom)} sombra={zoom < .05} blur={zoom > .02 ? `blur(${zoom * 10}px)` : undefined} /><Vapor x={490} y={1290} de={-80} /></AbsoluteFill>}
    <Explosion e={e} n={46} />
    {f >= 52 && f < T3 + 12 && <AbsoluteFill style={{ opacity: pasa * (1 - tr(f, T3 - 10, T3 + 6)) }}>
      {f >= 112 && Array.from({ length: 26 }, (_, i) => { const u = f - 108 - i * 1.7; if (u < 0) return null; const y = 420 + 7 * u + .85 * u * u; return y > 1110 ? null : <Sprite key={i} i={i} x={540 + (random('l' + i) - .5) * 520} y={y} s={92 + 44 * random('m' + i)} vel={.4} z={3} o={cl(u / 9)} />; })}
      <Maq w={w} fx={fx} fy={fy} y={cy} />
      {f >= 74 && f < 122 && <>
        <div style={{ position: 'absolute', zIndex: 10, left: 540 - 58, top: 1130 - 58, width: 116, height: 116, borderRadius: 28, background: `rgba(205,236,150,${.3 + .5 * hund})`, boxShadow: `0 0 ${30 + 40 * hund}px ${6 + 10 * hund}px rgba(205,236,150,${.75 * pulso})`, opacity: tr(f, 74, 84) * (1 - tr(f, 98, 106)), transform: `scale(${1 - .06 * hund})` }} />
        {f >= PRESS && <div style={{ position: 'absolute', zIndex: 11, left: 540 - 58, top: 1130 - 58, width: 116, height: 116, borderRadius: mz(28, 58, on), border: '3px solid #dff3b4', opacity: (1 - on) * (1 - c) * .9, transform: `scale(${1 + on * 7})` }} />}
      </>}
    </AbsoluteFill>}
    {f >= T3 - 8 && f < HERO && <div style={{ position: 'absolute', left: cx, top: cy2, width: cw, height: ch, borderRadius: mz(64, 0, entra), overflow: 'hidden', background: T.cafe, zIndex: 24, opacity: card, transform: `translateY(${(1 - card) * 90}px)`, boxShadow: `0 50px 90px rgba(40,52,18,${.28 * (1 - entra)})` }}>
      <div style={{ position: 'absolute', inset: 0, filter: entra > .3 ? `blur(${(entra - .3) * 22}px)` : undefined }}><Img src={foto('lado-sin-chorro.webp')} style={{ position: 'absolute', width: WW, height: WW, left: OX, top: OY }} /><Chorros w={WW} x={OX} y={OY} de={T3 + 8} /></div>
      {entra < .1 && <Vapor x={470} y={560} de={T3 + 14} />}
      <AbsoluteFill style={{ background: 'linear-gradient(#6b3a1c, #3d1c0d)', opacity: tr(entra, .55, 1) }} />
    </div>}
    <Texto t={'Un botón hace\ntodo esto.'} y={235} a={40} size={136} velo="#ECF0DE" />
    <Texto t="Mirá." y={222} de={70} a={98} size={160} />
    <Texto t="Muele." y={270} de={112} a={150} size={220} velo="#ECF0DE" />
    <Texto t="Sirve." y={270} de={T3} a={208} size={220} />
    <Texto t={'Vos,'} y={690} de={VOS} a={HERO - 6} size={250} color="#fff" z={35} />
    <Texto t={'tomás.'} y={950} de={VOS + 13} a={HERO - 6} size={250} color="#F3D9B4" z={35} />
    {f >= HERO - 6 && <AbsoluteFill style={{ zIndex: 26, background: VERDE, opacity: tr(f, HERO - 6, HERO + 8, IO) }}>
      <Maq src="lado.webp" w={1150 * mz(1.07, 1, fin)} y={1640} sombra /><Vapor x={490} y={1290} de={HERO} /><Explosion e={e} n={46} />
      <Logo y={215} de={HERO + 12} /><Texto t="Un botón." y={285} de={HERO + 8} a={DUR_P_BOTON - 12} size={180} /><Bajada t="Los precios, en el link de la bio." y={490} de={HERO + 20} a={DUR_P_BOTON - 12} />
    </AbsoluteFill>}
  </AbsoluteFill>;
};
