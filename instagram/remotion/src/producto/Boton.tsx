// "Un botón hace todo esto": resultado primero, rebobinado, botón, muele, sirve, vos tomás. Cierra en loop.
import React from 'react';
import { AbsoluteFill, Img, useCurrentFrame, random, T, cl, tr, mz, SAL, ENT, IO, EXP, bote, temblor, foto, VERDE, Golpe, Cartel, Bajada, Logo, Maq, Sprite, Explosion, Ola, Vapor, Destello } from './base';
export const DUR_P_BOTON = 330;
const BX = .4114, BY = .336, PRESS = 82;
const Chorros: React.FC<{ w: number; x: number; y: number; de: number }> = ({ w, x, y, de }) => {
  const f = useCurrentFrame(), k = tr(f, de, de + 6, ENT), y0 = y + .613 * w, y1 = y + .734 * w, yy = mz(y0, y1, k); if (f < de) return null;
  return <svg width={940} height={1000} style={{ position: 'absolute', left: 0, top: 0 }}>{[.4247, .4975].map((fx, n) => {
    const cx = x + fx * w, g = (q: number) => 8.5 + 2.2 * Math.sin(f * .9 + q * 5 + n); let a = '', b = '';
    for (let q = 0; q <= 12; q++) { const h = mz(y0, yy, q / 12), d = Math.sin(f * .55 + q * .8 + n * 2) * 1.6 * (q / 12); a += `${q ? 'L' : 'M'}${cx - g(q) + d} ${h} `; b = `L${cx + g(q) + d} ${h} ` + b; }
    return <g key={n}><path d={a + b + 'Z'} fill="#8a4a1c" /><path d={a + b + 'Z'} fill="#d08a42" transform={`translate(${cx * .55} 0) scale(.45 1)`} />
      {k >= 1 && Array.from({ length: 7 }, (_, i) => { const p = ((f + i * 3 + n * 5) % 14) / 14, dx = (random('g' + i + n) - .5) * 130; return <circle key={i} cx={cx + dx * p} cy={y1 - Math.sin(p * Math.PI) * (26 + 44 * random('h' + i + n))} r={6 * (1 - p) + 2} fill="#b06a2e" />; })}
      {k >= 1 && [0, 8].map(o => { const p = ((f + o) % 16) / 16; return <ellipse key={o} cx={cx} cy={y1 + 4} rx={14 + p * 90} ry={5 + p * 20} fill="none" stroke="#f3c987" strokeWidth={4} opacity={(1 - p) * .8} />; })}</g>;
  })}</svg>;
};
export const Boton: React.FC = () => {
  const f = useCurrentFrame();
  // --- final y comienzo comparten la misma toma: el loop no se nota
  const e = f < 34 ? 12 + f : f < 52 ? mz(46, 0, tr(f, 34, 52, ENT)) : f > 317 ? f - 318 : 0;
  const zoom = tr(f, 50, 64, IO), hero = f < 57 || f >= 262;
  const [tx, ty] = [temblor(f, PRESS, 26), temblor(f, 0, 14, 16), temblor(f, 262, 14)].reduce((s, q) => [s[0] + q[0], s[1] + q[1]], [0, 0]);
  const mu = f >= 92 && f < 150, vib = mu ? Math.sin(f * 2.9) * 5 : 0;
  // cámara sobre la foto de frente: botón → tapa
  const c = tr(f, 90, 100, IO), w = mz(mz(1500, 2560, zoom), 1960, c), fx = mz(BX, .5, c), fy = mz(BY, .054, c), cy = mz(1130, 1010, c), whip = Math.sin(Math.PI * tr(f, 50, 64)) * 16 + Math.sin(Math.PI * tr(f, 90, 100)) * 12;
  const ap = f < PRESS ? 0 : 1 - tr(f, PRESS, PRESS + 7), onda = tr(f, PRESS, PRESS + 16, SAL);
  const dedo = tr(f, 64, PRESS - 3, IO), toque = f < PRESS - 3 ? 1.25 : f < PRESS + 2 ? .86 : 1.15;
  const T3 = 150, card = bote(f, T3, 14, 150), W = 940 * 3.05 * (1 + (f - T3) * .0016), OX = 470 - .461 * W, OY = 560 - .70 * W;
  const ola = f < 240 ? tr(f, 200, 217, IO) : 1 - tr(f, 259, 275, IO);
  return <AbsoluteFill style={{ background: VERDE, overflow: 'hidden' }}>
    <AbsoluteFill style={{ transform: `translate(${tx}px,${ty}px)` }}>
      {hero && <>
        <Maq src="lado.webp" w={1150 * (1 + .05 * cl(e / 20) + (f < 60 ? zoom * .9 : 0))} y={1640 + (f < 60 ? zoom * 420 : 0)} sombra ry={f >= 262 ? mz(-16, 0, tr(f, 262, 290, SAL)) : 0} blur={whip > 2 && f < 64 ? `blur(${whip}px)` : undefined} />
        <Explosion e={e} />
        <Vapor x={520} y={1270} de={f < 60 ? -60 : 262} />
      </>}
      {f >= 57 && f < 150 && <>
        {mu && Array.from({ length: 46 }, (_, i) => { const t0 = 92 + i * 1.05, u = f - t0; if (u < 0 || u > 26) return null; const y = -140 + 14 * u + 1.35 * u * u; return y > 1120 ? null : <Sprite key={i} i={i} x={540 + (random('l' + i) - .5) * 640 * (1 - u / 60)} y={y} s={96 + 60 * random('m' + i)} vel={1.3} z={3} />; })}
        <Maq w={w} fx={fx} fy={fy} x={540 + vib} y={cy + vib * .6} blur={whip > 2 ? `blur(${whip * .7}px)` : undefined} />
        {mu && Array.from({ length: 34 }, (_, i) => { const u = (f - 96 - i * 1.4); if (u < 0 || u > 20) return null; const a = -Math.PI * (.12 + .76 * random('pa' + i)), v = 15 + 22 * random('pv' + i); return <div key={i} style={{ position: 'absolute', zIndex: 9, left: 540 + (random('px' + i) - .5) * 620 + Math.cos(a) * v * u, top: 1020 + Math.sin(a) * v * u + 1.5 * u * u, width: 9 + 13 * random('ps' + i), height: 9 + 13 * random('ps' + i), borderRadius: 9, background: i % 2 ? '#5a2f16' : '#7d4a26' }} />; })}
        {f >= 62 && f < 96 && <>
          <div style={{ position: 'absolute', zIndex: 10, left: 540 - 60, top: 1130 - 60, width: 120, height: 120, borderRadius: 30, border: '9px solid #b9da7c', transform: `scale(${1 - ap * .15 + (f < PRESS ? .08 * Math.sin(f * .7) : 0)})`, boxShadow: '0 0 40px #b9da7c' }} />
          {[0, .25].map(o => <div key={o} style={{ position: 'absolute', zIndex: 11, left: 540 - 60, top: 1130 - 60, width: 120, height: 120, borderRadius: mz(30, 60, onda), border: '14px solid #d4f09a', opacity: f < PRESS ? 0 : 1 - cl(onda + o * .4), transform: `scale(${1 + cl(onda - o) * 11})` }} />)}
          <div style={{ position: 'absolute', zIndex: 12, left: mz(1000, 540, dedo) - 75, top: mz(1750, 1130, dedo) - 75, width: 150, height: 150, borderRadius: 75, background: 'rgba(255,255,255,.62)', border: '6px solid #fff', boxShadow: '0 18px 40px rgba(0,0,0,.35)', transform: `scale(${toque})`, opacity: 1 - tr(f, PRESS + 4, PRESS + 10) }} />
        </>}
      </>}
      {f >= T3 && f < 220 && <div style={{ position: 'absolute', left: 70, top: 600, width: 940, height: 1000, borderRadius: 72, overflow: 'hidden', background: '#fff', zIndex: 6, transform: `translateY(${(1 - card) * 900}px) rotate(${(1 - card) * 8}deg)`, boxShadow: '0 50px 90px rgba(40,52,18,.35)' }}>
        <Img src={foto('lado-sin-chorro.webp')} style={{ position: 'absolute', width: W, height: W, left: OX, top: OY }} />
        <Chorros w={W} x={OX} y={OY} de={T3 + 8} /><Vapor x={470} y={560} de={T3 + 14} />
      </div>}
    </AbsoluteFill>
    <Cartel t={'Un botón hace\ntodo esto.'} y={222} a={36} size={128} />
    <Golpe t="Mirá." y={212} de={62} a={PRESS + 3} size={180} />
    <Cartel t="Muele." y={250} de={94} a={146} size={230} vibra={4} />
    <Golpe t="Sirve." y={270} de={T3 + 2} a={204} size={250} />
    <Ola k={ola} c1="#6b3519" c2={T.cafe} borde={T.crema} />
    <Golpe t="Vos," y={620} de={217} a={256} size={300} color="#fff" z={35} />
    <Golpe t="tomás." y={910} de={230} a={256} size={300} color="#F3D9B4" z={35} />
    <Golpe t="Un botón." y={285} de={270} a={321} size={190} />
    <Bajada t="Los precios, en el link de la bio." y={490} de={280} a={321} />
    {f >= 268 && <Logo y={215} de={274} />}
    <Destello en={PRESS} color="#e6f5c3" />
  </AbsoluteFill>;
};
