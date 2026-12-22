// "¿Entra en 24 cm?": la máquina cae justo en el hueco y después, cinco números. El final vuelve a la toma 0.
import React from 'react';
import { AbsoluteFill, Img, useCurrentFrame, random, T, cl, tr, mz, SAL, ENT, IO, EXP, bote, temblor, foto, VERDE, Golpe, Cartel, Bajada, Logo, Maq, Sprite, Explosion, Ola, Vapor } from './base';
import { SANS } from '../kit';
export const DUR_P_ENTRA = 384;
const I0 = 84, P = 42, FIN = I0 + 5 * P, PISO = 1560, CAE = 24, W0 = 1140;
const Hueco: React.FC<{ k: number }> = ({ k }) => { // k = 1 en su lugar, 0 afuera
  const d = (1 - k) * 420, lado = (x: number, s: number) => <div style={{ position: 'absolute', left: x + s * d, top: 960, width: 240, height: PISO - 960, zIndex: 6, background: `linear-gradient(${s < 0 ? 90 : 270}deg, #6b7f3f, #55682d)`, borderTop: '26px solid #f7f4ec', boxSizing: 'border-box' }}>
    {[0, 1].map(i => <div key={i} style={{ position: 'absolute', left: 22, right: 22, top: 26 + i * 268, height: 244, borderRadius: 14, border: '4px solid rgba(255,255,255,.22)' }}><div style={{ position: 'absolute', left: '50%', marginLeft: -34, top: 26, width: 68, height: 12, borderRadius: 6, background: '#e9e4d6' }} /></div>)}</div>;
  return <>{lado(0, -1)}{lado(840, 1)}</>;
};
const Cinta: React.FC<{ k: number }> = ({ k }) => k <= 0 ? null : <div style={{ position: 'absolute', left: 240, top: PISO + 14, width: 600 * k, height: 104, overflow: 'hidden', zIndex: 8, background: '#FFD84D', borderRadius: 8, boxShadow: '0 10px 20px rgba(40,52,18,.25)' }}>
  {Array.from({ length: 25 }, (_, i) => <div key={i} style={{ position: 'absolute', left: i * 25 - 2, top: 0, width: 4, height: i % 6 ? 22 : 40, background: T.tinta }} />)}
  <div style={{ position: 'absolute', left: 0, width: 600, bottom: 4, textAlign: 'center', fontFamily: SANS, fontWeight: 700, fontSize: 54, letterSpacing: '-.03em', color: T.tinta }}>24 cm</div></div>;
const Pregunta: React.FC<{ o: number }> = ({ o }) => o <= 0 ? null : <div style={{ position: 'absolute', left: 60, right: 60, top: 228, height: 176, zIndex: 25, background: '#fff', borderRadius: 44, boxShadow: '0 24px 60px rgba(40,52,18,.3)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: SANS, fontWeight: 700, fontSize: 112, letterSpacing: '-.045em', color: T.osc, transform: `scale(${o}) rotate(${(1 - o) * -6 - 1.5}deg)`, whiteSpace: 'nowrap' }}>¿Entra en 24 cm?</div>;

const Escena: React.FC<{ i: number; fondo: string; children: React.ReactNode }> = ({ i, fondo, children }) => {
  const f = useCurrentFrame(), a = I0 + i * P; if (f < a - 5 || f >= a + P + 1) return null; const k = tr(f, a - 5, a + 2, EXP);
  return <AbsoluteFill style={{ background: fondo, zIndex: 30 + i, overflow: 'hidden', transform: i % 2 ? `translateX(${(1 - k) * 1080}px)` : `translateY(${(1 - k) * 1920}px)` }}>{children}</AbsoluteFill>;
};
const Num: React.FC<{ i: number; t: string; que: string; color?: string; sub?: string; size?: number }> = ({ i, t, que, color = T.osc, sub = T.oliva, size = 400 }) => {
  const f = useCurrentFrame(), a = I0 + i * P, k = bote(f, a - 2, 12, 210);
  return <><div style={{ position: 'absolute', left: 0, right: 0, top: 290, textAlign: 'center', zIndex: 20, fontFamily: SANS, fontWeight: 700, fontSize: size, lineHeight: .95, letterSpacing: '-.06em', color, whiteSpace: 'nowrap', fontVariantNumeric: 'tabular-nums', transform: `scale(${mz(1.25, 1, k)})` }}>{t}</div>
    <div style={{ position: 'absolute', left: 40, right: 40, top: 290 + size * 1.04, textAlign: 'center', zIndex: 20, fontFamily: SANS, fontWeight: 600, fontSize: 84, letterSpacing: '-.035em', lineHeight: 1.05, color: sub, opacity: tr(f, a + 3, a + 8) }}>{que}</div></>;
};
const Barra: React.FC = () => { const f = useCurrentFrame(); if (f < I0 || f >= FIN) return null; const n = Math.floor((f - I0) / P);
  return <div style={{ position: 'absolute', zIndex: 60, top: 222, left: 240, right: 240, display: 'flex', gap: 12 }}>{[0, 1, 2, 3, 4].map(i => <div key={i} style={{ flex: 1, height: 12, borderRadius: 6, background: n === 4 ? 'rgba(255,255,255,.3)' : 'rgba(91,110,50,.22)', overflow: 'hidden' }}><div style={{ height: 12, borderRadius: 6, background: n === 4 ? '#fff' : T.oliva, width: `${cl((f - I0 - i * P) / P) * 100}%` }} /></div>)}</div>; };

export const Entra: React.FC = () => {
  const f = useCurrentFrame(), q = (i: number) => f - I0 - i * P;
  // caída con aplaste al tocar
  const vuelve = tr(f, DUR_P_ENTRA - 14, DUR_P_ENTRA, IO), caida = tr(f, 12, CAE, ENT), sq = f >= CAE && f < 60 ? Math.exp(-(f - CAE) / 4) * Math.cos((f - CAE) * .9) : 0;
  const [tx, ty] = temblor(f, CAE, 30, 14), [ux, uy] = temblor(f, FIN + 8, 26, 12), y0 = 1010 + Math.sin(f * .35) * 14 * (1 - caida), g0 = Math.sin(f * .3 + 1.2) * 4;
  const cerca = tr(f, 64, 82, ENT), final = f >= FIN - 1, fc = tr(f, FIN - 1, FIN + 8, ENT), fs = f >= FIN + 8 ? Math.exp(-(f - FIN - 8) / 4) * Math.cos((f - FIN - 8) * .9) : 0;
  const cap = bote(f, I0 + 4 * P + 14, 12, 220);
  const FICHAS = [['250 g', 'de grano', 60, 900], ['13', 'moliendas', 770, 780], ['1,8 L', 'de agua', 40, 1240], ['2', 'cafés a la vez', 760, 1130], ['0', 'cápsulas', 780, 1440]] as const;
  return <AbsoluteFill style={{ background: VERDE, overflow: 'hidden' }}>
    {!final && f < I0 + 4 && <AbsoluteFill style={{ transform: `translate(${tx}px,${ty}px) scale(${1 + cerca * 1.2})`, transformOrigin: '50% 62%' }}>
      <div style={{ position: 'absolute', left: 0, right: 0, top: PISO, bottom: -100, background: 'linear-gradient(#f7f4ec, #e6dfce)', zIndex: 2 }} />
      <Hueco k={1 - tr(f, 56, 70, ENT)} /><Cinta k={1} />
      <Maq w={W0} y={mz(y0, PISO, caida)} giro={g0 * (1 - caida)} sx={1 + sq * .05} sy={1 - sq * .08} z={5} sombra={caida >= 1} />
      {f >= CAE && f < CAE + 16 && Array.from({ length: 22 }, (_, i) => { const u = f - CAE, s = i % 2 ? 1 : -1, d = 20 + u * (10 + 26 * random('d' + i)); return <div key={i} style={{ position: 'absolute', zIndex: 9, left: 540 + s * (270 + d * .7) - 30, top: PISO - 30 - u * 5 * random('e' + i), width: 60 + u * 4, height: 46 + u * 3, borderRadius: '50%', background: '#fff', opacity: .55 * (1 - u / 16) }} />; })}
    </AbsoluteFill>}
    <Pregunta o={f < 40 ? 1 - tr(f, CAE - 1, CAE + 4, ENT) : vuelve > .3 ? (vuelve - .3) / .7 : 0} />
    <Golpe t="Sí." y={225} de={CAE + 1} a={50} size={290} />
    <Cartel t={'Y mirá todo\nlo que trae.'} y={222} de={51} a={79} size={118} />

    <Escena i={0} fondo="#ffffff"><Num i={0} t={`${Math.round(250 * tr(f, I0, I0 + 18, SAL))} g`} que="de café en grano" size={360} /><div style={{ position: 'absolute', zIndex: 15, left: 0, right: 0, top: 0, height: 800, background: 'linear-gradient(rgba(255,255,255,0) 0, #fff 24%, #fff 88%, rgba(255,255,255,0))' }} />
      {Array.from({ length: 120 }, (_, i) => { const fila = Math.floor(i / 9), u = q(0) + 6 - fila * 1.5 - 3 * random('t' + i), yf = 1890 - fila * 74 + 40 * random('fy' + i), y = Math.min(yf, -100 + 40 * u + 5.5 * u * u); return u < 0 ? null : <Sprite key={i} i={i} x={(i % 9) * 132 + (fila % 2 ? 66 : 0) - 10 + 40 * (random('fx' + i) - .5)} y={y} s={165 + 30 * random('fs' + i)} vel={y >= yf ? 0 : 1.2} z={5 + (fila % 3)} />; })}
    </Escena>
    <Escena i={1} fondo={VERDE}><Num i={1} t={`${Math.max(1, Math.round(13 * tr(f, I0 + P, I0 + P + 22)))}`} que={'niveles de molienda'} size={440} />
      {Array.from({ length: 13 }, (_, i) => { const a = Math.PI * (1.06 + .88 * i / 12), k = bote(f, I0 + P + 1.6 * i, 10, 240); return <Sprite key={i} i={i} x={540 + Math.cos(a) * 430} y={1660 + Math.sin(a) * 560} s={(64 + i * 14) * k} vel={.35} rot={0} z={6} />; })}
      <div style={{ position: 'absolute', left: 70, right: 70, top: 1655, display: 'flex', justifyContent: 'space-between', fontFamily: SANS, fontWeight: 600, fontSize: 50, letterSpacing: '-.02em', color: T.oliva }}><span>más fino</span><span>más grueso</span></div>
    </Escena>
    <Escena i={2} fondo="#ffffff"><Num i={2} t={`${(1.8 * tr(f, I0 + 2 * P, I0 + 2 * P + 20, SAL)).toFixed(1).replace('.', ',')} L`} que="de agua" size={420} />
      <Ola k={.46 * tr(f, I0 + 2 * P - 3, I0 + 2 * P + 24, SAL)} c1="#8fd0e6" c2="#3f9cc0" borde="#cdeef8" z={6} alto={60} />
    </Escena>
    <Escena i={3} fondo={VERDE}><Num i={3} t="2" que="cafés a la vez" size={440} />
      <div style={{ position: 'absolute', left: 70, top: 880, width: 940, height: 760, borderRadius: 72, overflow: 'hidden', background: '#fff', boxShadow: '0 50px 90px rgba(40,52,18,.35)', transform: `scale(${mz(.8, 1, bote(f, I0 + 3 * P, 13))})` }}>
        {(() => { const w = 940 * mz(3.3, 2.9, tr(f, I0 + 3 * P, I0 + 4 * P, SAL)); return <Img src={foto('lado.webp')} style={{ position: 'absolute', width: w, height: w, left: 470 - .461 * w, top: 420 - .70 * w }} />; })()}<Vapor x={470} y={420} de={I0 + 3 * P - 40} /></div>
    </Escena>
    <Escena i={4} fondo={T.oliva}>
      {q(4) < 14 ? Array.from({ length: 26 }, (_, i) => <Sprite key={i} q="capsula" i={i} x={90 + (i % 6) * 180 + 60 * (random('cx' + i) - .5)} y={-900 + 78 * (q(4) + 6) + 190 * (i % 9)} s={210} vel={1} z={6} />)
        : <Explosion e={q(4) - 13} q="capsula" n={40} y={900} fuerza={1.5} esc={1.7} semilla="c" />}
      {q(4) >= 14 && <><div style={{ position: 'absolute', left: 0, right: 0, top: 430, zIndex: 25, textAlign: 'center', fontFamily: SANS, fontWeight: 700, fontSize: 760, lineHeight: 1, letterSpacing: '-.06em', color: '#fff', transform: `scale(${mz(2.4, 1, cap)})` }}>0</div>
        <div style={{ position: 'absolute', left: 0, right: 0, top: 1230, zIndex: 25, textAlign: 'center', fontFamily: SANS, fontWeight: 700, fontSize: 150, letterSpacing: '-.045em', color: '#E4EDCB', opacity: tr(f, I0 + 4 * P + 17, I0 + 4 * P + 21) }}>cápsulas.</div></>}
    </Escena>
    <Barra />

    {final && <AbsoluteFill style={{ zIndex: 50, background: VERDE, clipPath: `circle(${tr(f, FIN - 1, FIN + 9, SAL) * 1250}px at 50% 55%)` }}><AbsoluteFill style={{ transform: `translate(${ux}px,${uy}px)` }}>
      <div style={{ position: 'absolute', left: 0, right: 0, top: PISO, bottom: -100, background: 'linear-gradient(#f7f4ec, #e6dfce)', opacity: vuelve, zIndex: 2 }} />
      <Hueco k={vuelve} /><Cinta k={vuelve} />
      <Maq w={mz(1160, W0, vuelve)} y={vuelve ? mz(PISO + 20, 1010, vuelve) : mz(600, PISO + 20, fc)} giro={vuelve * Math.sin(1.2) * 4} sx={1 + fs * .05} sy={1 - fs * .08} sombra={fc >= 1 && !vuelve} />
      {FICHAS.map(([n, d, x, y], i) => { const k = bote(f, FIN + 16 + i * 5, 11) * (1 - tr(f, DUR_P_ENTRA - 18, DUR_P_ENTRA - 10, ENT)); return k <= 0 ? null : <div key={i} style={{ position: 'absolute', zIndex: 12, left: x, top: y + Math.sin(f * .12 + i) * 7, width: 262, padding: '20px 0 22px', textAlign: 'center', background: '#fff', borderRadius: 34, boxShadow: '0 22px 44px rgba(40,52,18,.28)', transform: `scale(${k}) rotate(${i % 2 ? 3 : -3}deg)`, fontFamily: SANS, letterSpacing: '-.04em' }}><div style={{ fontWeight: 700, fontSize: 82, lineHeight: 1, color: T.osc }}>{n}</div><div style={{ fontWeight: 500, fontSize: 36, letterSpacing: '-.02em', color: T.oliva, marginTop: 6 }}>{d}</div></div>; })}
      <Golpe t="Todo en 24 cm." y={280} de={FIN + 10} a={DUR_P_ENTRA - 16} size={146} />
      <Bajada t="Los precios, en el link de la bio." y={445} de={FIN + 26} a={DUR_P_ENTRA - 16} size={54} />
      {vuelve < .1 && <Logo y={212} de={FIN + 12} />}
    </AbsoluteFill></AbsoluteFill>}
  </AbsoluteFill>;
};
