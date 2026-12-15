// 01 · Lo que nadie te dice antes de comprar una cafetera de grano — mazo de tarjetas.
import React from 'react';
import { useCurrentFrame } from 'remotion';
import { Marco, PAL, Titulo, Linea, Bloque, Foto, Cierre, Etiqueta, En, lin, io, out, inn, SERIF, usePal, DESTACADO } from './base';

export const DUR_A01 = 690;
const T0 = 75, DT = 105;
const ITEMS = [
  { a: 'El grano', b: 'importa más que la máquina.', sub: 'Un buen grano fresco cambia todo el resultado.', foto: 'granos-oscuros.jpg', foco: '50% 55%' },
  { a: 'Medí la mesada', b: 'antes que nada.', sub: 'Alto, ancho y lugar para abrir el depósito.', foto: 'no-entraba-magnifica.jpg', foco: '55% 50%' },
  { a: 'El primer mes', b: 'vas a probar todo.', sub: 'Espresso, lungo, con leche… es parte de la gracia.', foto: 'magnifica-latte-cenital.jpg', foco: '50% 60%' },
  { a: 'Las visitas', b: 'van a pedir otro.', sub: 'Prepará más tazas de las que pensás.', foto: 'pedido-bar-tazas.jpg', foco: '50% 60%' },
  { a: 'Vas a mirar distinto', b: 'el café de la oficina.', sub: 'Y no hay vuelta atrás.', foto: 'hora-11-compu.jpg', foco: '50% 40%' },
];
const CX = 170, CY = 610, CW = 740, CH = 760;

const Tarjeta: React.FC<{ i: number }> = ({ i }) => {
  const f = useCurrentFrame(); const p = usePal();
  const s = T0 + i * DT, it = ITEMS[i];
  if (f < s - 30 || f > s + DT + 4) return null;
  const espera = i === 0 ? lin(f, s - 4, s + 8, 0, 1, out) : lin(f, s - 30, s - 12, 0, 1, out);            // asoma detrás
  const viene = lin(f, s - 4, s + 14, 0, 1, io);               // pasa adelante
  const vaSe = lin(f, s + DT - 16, s + DT + 2, 0, 1, inn);     // sale volando
  const sc = .86 + .14 * viene, dy = (1 - viene) * -70, rot = (1 - viene) * 4 - vaSe * 14;
  const dx = -vaSe * 1100;
  return <div style={{ position: 'absolute', left: CX + dx, top: CY + dy, width: CW, height: CH, zIndex: viene > .5 ? 6 : 4,
    transform: `scale(${sc}) rotate(${rot}deg)`, opacity: espera * (1 - vaSe * .4), filter: `blur(${(1 - viene) * 3 + vaSe * 10}px) brightness(${.85 + .15 * viene})` }}>
    <Foto src={it.foto} x={0} y={0} w={CW} h={CH} desde={s - 30} entra="nada" foco={it.foco} zoom={[1.14, 1.02]} radio={34} />
    <div style={{ position: 'absolute', left: 30, bottom: 26, zIndex: 9, display: 'flex', alignItems: 'center', gap: 16, opacity: lin(f, s + 6, s + 16) }}>
      <div style={{ width: 92, height: 92, borderRadius: '50%', background: '#101012', color: '#F5F5F7', ...DESTACADO, fontSize: 46, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>{i + 1}</div>
      <div style={{ width: 18, height: 18, borderRadius: '50%', background: '#A3C26A' }} /></div>
  </div>;
};

export const A01Verdades: React.FC = () => {
  const f = useCurrentFrame();
  const cortes = [0, ...ITEMS.map((_, i) => T0 + i * DT), T0 + ITEMS.length * DT];
  const fin = T0 + ITEMS.length * DT;
  return (
    <Marco pal={PAL.arena} etiqueta="ANTES DE COMPRAR" cortes={cortes} dur={DUR_A01} gigantes={[[0, 'ANTES DE COMPRAR'], [T0, 'GRANO'], [T0 + DT, 'MESADA'], [T0 + 2 * DT, 'PROBAR'], [T0 + 3 * DT, 'VISITAS'], [T0 + 4 * DT, 'OFICINA'], [fin, 'GUARDALO']]}>
      {/* gancho: abanico de tarjetas */}
      <En a={0} b={T0 + 6}>
        <Titulo a="Lo que nadie te dice" b="antes de comprar una cafetera de grano." desde={-14} hasta={T0 - 6} top={250} size={76} />
        {ITEMS.map((it, i) => {
          const a = 8 + i * 5, t = lin(f, a, a + 16, 0, 1, out), ida = lin(f, T0 - 14, T0 + 4, 0, 1, inn);
          const ang = (i - 2) * 8, dx = (i - 2) * 175 * t, dy = Math.abs(i - 2) * 45 * t;
          return <div key={i} style={{ position: 'absolute', left: 540 - 150, top: 800, width: 300, height: 400, zIndex: 5 - Math.abs(i - 2),
            transform: `translate(${dx}px, ${(1 - t) * -500 + dy + ida * 200}px) rotate(${ang * t}deg) scale(${1 + ida * .3})`, opacity: t * (1 - ida) }}>
            <Foto src={it.foto} x={0} y={0} w={300} h={400} entra="nada" foco={it.foco} radio={22} zoom={[1, 1]} />
          </div>;
        })}
      </En>
      {ITEMS.map((it, i) => {
        const s = T0 + i * DT;
        return <React.Fragment key={i}>
          <Tarjeta i={i} />
          <En a={s} b={s + DT}>
            <Etiqueta texto={`VERDAD 0${i + 1} · DE 05`} desde={s + 2} hasta={s + DT - 14} top={236} />
            <Titulo a={it.a} b={it.b} desde={s + 4} hasta={s + DT - 12} top={300} size={70} />
            <Bloque top={1400}><Linea texto={it.sub} desde={s + 14} hasta={s + DT - 12} size={42} peso={500} color={PAL.arena.gris} paso={2} /></Bloque>
          </En>
        </React.Fragment>;
      })}
      <Cierre desde={fin} a="¿Cuál no sabías?" b="Contanos con un número." cta="Guardalo para cuando compres" ctaTop={1500} />
      <En a={fin} b={DUR_A01}>
        {ITEMS.map((it, i) => {
          const t = lin(f, fin + 10 + i * 4, fin + 26 + i * 4, 0, 1, out);
          return <div key={i} style={{ position: 'absolute', left: 540 - 130 + (i - 2) * 150, top: 880 + Math.abs(i - 2) * 40, width: 260, height: 340,
            transform: `rotate(${(i - 2) * 6}deg) translateY(${(1 - t) * 160}px)`, opacity: t }}>
            <Foto src={it.foto} x={0} y={0} w={260} h={340} entra="nada" foco={it.foco} radio={20} zoom={[1, 1]} />
            <div style={{ position: 'absolute', left: 14, top: 8, ...DESTACADO, fontSize: 70, color: '#fff',
              textShadow: '0 4px 16px rgba(0,0,0,.4)', zIndex: 8 }}>{i + 1}</div>
          </div>;
        })}
      </En>
    </Marco>);
};
