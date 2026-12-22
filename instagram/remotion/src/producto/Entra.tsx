// "¿Entra en 24 cm?": la máquina baja justo en el hueco y después, cinco números. El final vuelve a la toma 0.
import React from 'react';
import { AbsoluteFill, Img, useCurrentFrame, random, T, cl, tr, mz, SAL, IO, CAM, suave, foto, VERDE, Texto, Bajada, Logo, Maq, Sprite, Agua, Vapor } from './base';
import { SANS } from '../kit';
export const DUR_P_ENTRA = 420;
const I0 = 104, P = 44, FIN = I0 + 5 * P, PISO = 1560, W0 = 1140, ARRIBA = 960;
// dos bloques lisos y una cota: k = 1 en su lugar
const Hueco: React.FC<{ k: number; cota: number }> = ({ k, cota }) => <>
  {[-1, 1].map(s => <div key={s} style={{ position: 'absolute', left: s < 0 ? -60 : 846, top: 1000, width: 294, height: PISO - 1000, borderRadius: 36, zIndex: 6, opacity: k, transform: `translateX(${s * (1 - k) * 180}px)`, background: `linear-gradient(${s < 0 ? 100 : 260}deg, #ffffff, #e9eddc)`, boxShadow: '0 40px 70px rgba(58,72,29,.20)' }} />)}
  <div style={{ position: 'absolute', zIndex: 8, left: 540 - 296 * cota, width: 592 * cota, top: PISO + 44, height: 4, background: T.oliva, opacity: cl(cota * 3) }}>{[0, 1].map(i => <div key={i} style={{ position: 'absolute', [i ? 'right' : 'left']: 0, top: -14, width: 4, height: 32, background: T.oliva }} />)}</div>
  <div style={{ position: 'absolute', zIndex: 8, left: 0, right: 0, top: PISO + 66, textAlign: 'center', fontFamily: SANS, fontWeight: 600, fontSize: 60, letterSpacing: '-.03em', color: T.oliva, opacity: cl(cota * 2 - 1) }}>24 cm</div></>;
const Escena: React.FC<{ i: number; fondo: string; children: React.ReactNode }> = ({ i, fondo, children }) => {
  const f = useCurrentFrame(), a = I0 + i * P; if (f < a - 6 || f >= a + P + 6) return null; const k = tr(f, a - 6, a + 6, IO);
  return <AbsoluteFill style={{ background: fondo, zIndex: 30 + i, overflow: 'hidden', opacity: k }}>{children}</AbsoluteFill>;
};
const Num: React.FC<{ i: number; t: string; que: string; color?: string; sub?: string; size?: number }> = ({ i, t, que, color = T.osc, sub = T.oliva, size = 400 }) => {
  const f = useCurrentFrame(), k = suave(f, I0 + i * P - 3, 22);
  return <><div style={{ position: 'absolute', left: 0, right: 0, top: 270, textAlign: 'center', zIndex: 20, fontFamily: SANS, fontWeight: 600, fontSize: size, lineHeight: .95, letterSpacing: '-.06em', color, whiteSpace: 'nowrap', fontVariantNumeric: 'tabular-nums', opacity: k, transform: `scale(${mz(.93, 1, k)})`, filter: k < 1 ? `blur(${(1 - k) * 18}px)` : undefined }}>{t}</div>
    <Bajada t={que} y={270 + size * 1.04} de={I0 + i * P + 5} size={80} peso={600} color={sub} /></>;
};
export const Entra: React.FC = () => {
  const f = useCurrentFrame(), D = DUR_P_ENTRA, q = (i: number) => f - I0 - i * P;
  const baja = tr(f, 14, 48, CAM), saca = tr(f, 74, 96, CAM), final = f >= FIN - 6, vuelve = tr(f, D - 34, D, CAM), sube = suave(f, FIN, 34), caps = tr(q(4), 14, 26, IO);
  const FICHAS = [['250 g', 'de grano', 60, 890], ['13', 'moliendas', 770, 780], ['1,8 L', 'de agua', 40, 1230], ['2', 'cafés a la vez', 770, 1110], ['0', 'cápsulas', 770, 1440]] as const;
  const Pregunta = ({ o }: { o: number }) => o <= 0 ? null : <div style={{ position: 'absolute', left: 0, right: 0, top: 1160, zIndex: 3, textAlign: 'center', fontFamily: SANS, fontWeight: 600, fontSize: 126, lineHeight: 1.05, letterSpacing: '-.045em', color: T.osc, opacity: o, filter: o < 1 ? `blur(${(1 - o) * 12}px)` : undefined }}>¿Entra en<br />24 cm?</div>;
  return <AbsoluteFill style={{ background: VERDE, overflow: 'hidden' }}>
    {!final && f < I0 + 8 && <>
      <Hueco k={1 - saca} cota={1 - saca} /><Pregunta o={1 - tr(f, 14, 25)} />
      <Maq w={W0 * mz(1, 1.05, saca)} y={mz(ARRIBA, PISO, baja)} z={5} sombra={baja > .97} />
      <Texto t="Sí." y={250} de={44} a={68} size={240} /><Texto t={'Y mirá todo\nlo que trae.'} y={225} de={76} a={99} size={124} />
    </>}
    <Escena i={0} fondo="#ffffff"><Num i={0} t={`${Math.round(250 * tr(f, I0, I0 + 24, SAL))} g`} que="de café en grano" size={350} /><div style={{ position: 'absolute', zIndex: 15, left: 0, right: 0, top: 0, height: 840, background: 'linear-gradient(#fff 84%, rgba(255,255,255,0))' }} />
      {Array.from({ length: 117 }, (_, i) => { const fila = Math.floor(i / 9), u = q(0) + 12 - fila * 1.5 - 4 * random('t' + i), yf = 1890 - fila * 72 + 40 * random('fy' + i), y = Math.min(yf, 560 + 16 * u + 2.2 * u * u); return u < 0 ? null : <Sprite key={i} i={i} x={(i % 9) * 132 + (fila % 2 ? 66 : 0) - 10 + 40 * (random('fx' + i) - .5)} y={y} s={165 + 30 * random('fs' + i)} vel={y >= yf ? 0 : .5} z={5 + (fila % 3)} />; })}
    </Escena>
    <Escena i={1} fondo={VERDE}><Num i={1} t={`${Math.max(1, Math.round(13 * tr(f, I0 + P, I0 + P + 26)))}`} que="niveles de molienda" size={420} />
      {Array.from({ length: 13 }, (_, i) => { const a = Math.PI * (1.05 + .90 * i / 12), k = suave(f, I0 + P + 2 * i, 14); return <Sprite key={i} i={i} x={540 + Math.cos(a) * 420} y={1660 + Math.sin(a) * 560} s={(58 + i * 11) * mz(.7, 1, k)} o={k} vel={0} />; })}
      <div style={{ position: 'absolute', left: 70, right: 70, top: 1680, display: 'flex', justifyContent: 'space-between', fontFamily: SANS, fontWeight: 500, fontSize: 48, letterSpacing: '-.02em', color: T.oliva }}><span>más fino</span><span>más grueso</span></div>
    </Escena>
    <Escena i={2} fondo="#ffffff"><Num i={2} t={`${(1.8 * tr(f, I0 + 2 * P, I0 + 2 * P + 26, SAL)).toFixed(1).replace('.', ',')} L`} que="de agua" size={400} /><Agua k={.47 * tr(f, I0 + 2 * P - 4, I0 + 2 * P + 36, SAL)} c1="#A9DCEB" c2="#5FB0CE" /></Escena>
    <Escena i={3} fondo={VERDE}><Num i={3} t="2" que="cafés a la vez" size={420} />
      {(() => { const w = 940 * mz(3.15, 2.95, tr(q(3), -6, P + 6)), k = suave(f, I0 + 3 * P - 2, 26); return <div style={{ position: 'absolute', left: 70, top: 880, width: 940, height: 760, borderRadius: 64, overflow: 'hidden', background: '#fff', boxShadow: '0 50px 90px rgba(40,52,18,.28)', opacity: k, transform: `translateY(${(1 - k) * 70}px)` }}><Img src={foto('lado.webp')} style={{ position: 'absolute', width: w, height: w, left: 470 - .461 * w, top: 420 - .70 * w }} /><Vapor x={470} y={420} de={I0 + 3 * P - 40} /></div>; })()}
    </Escena>
    <Escena i={4} fondo={T.oliva}>
      {caps < 1 && <AbsoluteFill style={{ opacity: 1 - caps, filter: caps ? `blur(${caps * 24}px)` : undefined, transform: `scale(${1 + caps * .12})` }}>{Array.from({ length: 24 }, (_, i) => <Sprite key={i} q="capsula" i={i} x={110 + (i % 4) * 286 + 70 * (random('cx' + i) - .5) + (Math.floor(i / 4) % 2 ? 40 : -40)} y={170 + 320 * Math.floor(i / 4) + 60 * random('cy' + i) + q(4) * 4} s={250} vel={.3} />)}</AbsoluteFill>}
      <Texto t="0" y={400} de={I0 + 4 * P + 18} size={700} color="#fff" z={25} /><Texto t="cápsulas." y={1180} de={I0 + 4 * P + 23} size={150} color="#E4EDCB" z={25} />
    </Escena>
    {final && <AbsoluteFill style={{ zIndex: 50, background: VERDE, opacity: tr(f, FIN - 6, FIN + 8, IO) }}>
      <Hueco k={vuelve} cota={vuelve} /><Pregunta o={tr(vuelve, .75, 1)} />
      <Maq w={mz(1160, W0, vuelve) * mz(1.06, 1, sube)} y={mz(PISO + 20, ARRIBA, vuelve)} sombra={!vuelve} />
      {FICHAS.map(([n, d, x, y], i) => { const k = suave(f, FIN + 18 + i * 5, 20) * (1 - tr(f, D - 42, D - 32)); return k <= 0 ? null : <div key={i} style={{ position: 'absolute', zIndex: 12, left: x, top: y + (1 - k) * 30, width: 258, padding: '20px 0 22px', textAlign: 'center', background: 'rgba(255,255,255,.96)', borderRadius: 34, boxShadow: '0 22px 44px rgba(40,52,18,.20)', opacity: k, fontFamily: SANS, letterSpacing: '-.04em' }}><div style={{ fontWeight: 600, fontSize: 80, lineHeight: 1, color: T.osc }}>{n}</div><div style={{ fontWeight: 500, fontSize: 35, letterSpacing: '-.02em', color: T.oliva, marginTop: 6 }}>{d}</div></div>; })}
      <AbsoluteFill style={{ opacity: 1 - tr(f, D - 42, D - 32), zIndex: 20 }}><Logo y={212} de={FIN + 10} /><Texto t="Todo en 24 cm." y={280} de={FIN + 6} size={142} /><Bajada t="Los precios, en el link de la bio." y={445} de={FIN + 20} size={54} /></AbsoluteFill>
    </AbsoluteFill>}
  </AbsoluteFill>;
};
