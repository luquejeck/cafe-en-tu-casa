// Más piezas para reels "llamativos": stickers con borde blanco, pulso al ritmo (120 BPM = 15 cuadros por tiempo),
// números gigantes, barras de rasgos, confeti, nieve, VHS y emojis grandes.
import React from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig, spring, random } from 'remotion';
import { C, SANS, SERIF, MANO, MONO, lin, out } from './kit';

export const TIEMPO = 15; // cuadros por tiempo a 120 BPM

// golpe de cámara en cada bombo (solo dentro de [desde, hasta))
export const pulso = (f: number, desde = 0, hasta = 1e9, fuerza = .022) =>
  f < desde || f >= hasta ? 1 : 1 + fuerza * Math.exp(-((f - desde) % TIEMPO) / 2.5);

const bordeBlanco = (px: number) => `drop-shadow(${px}px 0 0 #fff) drop-shadow(-${px}px 0 0 #fff) drop-shadow(0 ${px}px 0 #fff) drop-shadow(0 -${px}px 0 #fff)`;

// recorte estilo sticker: borde blanco, sombra, entra con rebote y gira un poco con el ritmo
export const Sticker: React.FC<{ src: string; w: number; x?: number; y: number; desde?: number; rot?: number; gris?: boolean; ancla?: 'abajo' | 'centro';
  baila?: boolean; z?: number; borde?: number; desdeX?: number; desdeY?: number }> =
  ({ src, w, x = 540, y, desde = 0, rot = 0, gris = false, ancla = 'abajo', baila = true, z = 3, borde = 7, desdeX = 0, desdeY = 120 }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const t = f - desde; if (t < 0) return null;
  const sp = spring({ frame: t, fps, config: { damping: 10, stiffness: 140, mass: .7 } });
  const b = baila ? Math.sin((f / TIEMPO) * Math.PI) * 1.6 : 0;
  return <div style={{ position: 'absolute', left: x - w / 2, top: y, width: w, zIndex: z, transformOrigin: ancla === 'abajo' ? '50% 100%' : '50% 50%',
    transform: `translate(${(1 - sp) * desdeX}px, ${(ancla === 'abajo' ? '-100%' : '-50%')}) translateY(${(1 - sp) * desdeY}px) rotate(${rot + b + (1 - sp) * 14}deg) scale(${.3 + .7 * sp})`,
    opacity: Math.min(1, t / 3) }}>
    <Img src={staticFile(src)} style={{ width: '100%', display: 'block',
      filter: `${gris ? 'grayscale(1) contrast(1.15) ' : 'saturate(1.08) contrast(1.04) '}${bordeBlanco(borde)} drop-shadow(0 22px 26px rgba(40,25,10,.35))` }} />
  </div>;
};

// emoji enorme como sticker
export const Emoji: React.FC<{ e: string; size: number; x: number; y: number; desde?: number; rot?: number; z?: number; style?: React.CSSProperties }> =
  ({ e, size, x, y, desde = 0, rot = 0, z = 4, style }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const t = f - desde; if (t < 0) return null;
  const sp = spring({ frame: t, fps, config: { damping: 9, stiffness: 160 } });
  return <div style={{ position: 'absolute', left: x, top: y, zIndex: z, fontSize: size, lineHeight: 1, fontFamily: 'Noto Color Emoji',
    transform: `translate(-50%,-50%) rotate(${rot + (1 - sp) * -30 + Math.sin(f / 9) * 3}deg) scale(${sp})`, filter: `${bordeBlanco(8)} drop-shadow(0 20px 24px rgba(40,25,10,.3))`, ...style }}>{e}</div>;
};

// número gigante con contorno (detrás)
export const NumeroGigante: React.FC<{ n: string; color: string; desde?: number; x?: number; y?: number; size?: number }> =
  ({ n, color, desde = 0, x = 600, y = 560, size = 620 }) => {
  const f = useCurrentFrame(); const t = f - desde;
  return <div style={{ position: 'absolute', left: x, top: y, zIndex: 1, fontFamily: SERIF, fontStyle: 'italic', fontWeight: 900, fontSize: size, lineHeight: 1,
    color: 'transparent', WebkitTextStroke: `4px ${color}`, opacity: .55 * lin(t, 0, 6),
    transform: `translate(-50%,-50%) translateX(${lin(t, 0, 90, 80, -40)}px) rotate(-6deg)` }}>{n}</div>;
};

// bloque de color que barre la pantalla en diagonal
export const Barrido: React.FC<{ color: string; desde?: number; dur?: number; lado?: 1 | -1; alto?: number; top?: number; opacidad?: number }> =
  ({ color, desde = 0, dur = 8, lado = 1, alto = 760, top = 980, opacidad = 1 }) => {
  const f = useCurrentFrame(); const p = lin(f - desde, 0, dur, 0, 1, out);
  return <div style={{ position: 'absolute', left: -300, width: 1680, top, height: alto, background: color, zIndex: 0, opacity: opacidad,
    transform: `translateX(${(1 - p) * 1700 * lado}px) rotate(-8deg)`, boxShadow: '0 -10px 40px rgba(0,0,0,.08)' }} />;
};

// tarjeta con barras de rasgos
export const Rasgos: React.FC<{ items: [string, number][]; x: number; y: number; desde: number; color?: string; rot?: number }> =
  ({ items, x, y, desde, color = C.verde, rot = -3 }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const t = f - desde; if (t < 0) return null;
  const sp = spring({ frame: t, fps, config: { damping: 12 } });
  return <div style={{ position: 'absolute', left: x, top: y, zIndex: 8, transform: `rotate(${rot}deg) scale(${sp})`, transformOrigin: '0 0',
    background: '#FBF7EE', borderRadius: 22, padding: '18px 24px', boxShadow: '0 14px 30px rgba(40,25,10,.25)', fontFamily: SANS, fontWeight: 700, fontSize: 38, color: C.tinta }}>
    {items.map(([nom, v], i) => <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 14, margin: '6px 0' }}>
      <span style={{ width: 250 }}>{nom}</span>
      {[0, 1, 2, 3, 4].map(k => { const on = k < v && t > 6 + i * 5 + k * 2;
        return <span key={k} style={{ width: 38, height: 38, borderRadius: 9, background: on ? color : 'rgba(0,0,0,.1)', transform: `scale(${on ? 1 : .85})` }} />; })}
    </div>)}
  </div>;
};

// confeti
export const Confeti: React.FC<{ desde: number; n?: number; cx?: number; cy?: number }> = ({ desde, n = 70, cx = 540, cy = 900 }) => {
  const f = useCurrentFrame(); const t = f - desde; if (t < 0) return null;
  const cols = [C.verde, C.rojo, C.dorado, '#3E6E9E', '#F2EBDD', '#D96C8A'];
  return <>{Array.from({ length: n }).map((_, i) => {
    const a = random('ca' + i) * Math.PI * 2, v = 14 + random('cv' + i) * 26;
    const x = cx + Math.cos(a) * v * t * .9, y = cy + Math.sin(a) * v * t * .7 + .55 * t * t;
    const r = random('cr' + i) * 360 + t * 15 * (random('cs' + i) - .5);
    return <div key={i} style={{ position: 'absolute', left: x, top: y, width: 18, height: 30, background: cols[i % cols.length], zIndex: 9, borderRadius: 3,
      opacity: lin(t, 40, 60, 1, 0), transform: `rotate(${r}deg) scaleX(${Math.cos(t / 3 + i)})` }} />;
  })}</>;
};

// nieve suave
export const Nieve: React.FC<{ n?: number; opacidad?: number }> = ({ n = 40, opacidad = .8 }) => {
  const f = useCurrentFrame();
  return <>{Array.from({ length: n }).map((_, i) => {
    const x = random('nx' + i) * 1080 + Math.sin(f / 30 + i) * 20, s = 6 + random('ns' + i) * 12;
    const y = ((random('ny' + i) * 2100 + f * (1.5 + random('nv' + i) * 2.5)) % 2100) - 100;
    return <div key={i} style={{ position: 'absolute', left: x, top: y, width: s, height: s, borderRadius: '50%', background: '#fff', opacity: opacidad * .8, zIndex: 12,
      boxShadow: '0 0 6px rgba(255,255,255,.8)' }} />;
  })}</>;
};

// VHS: líneas, corrimiento de color y franja de ruido
export const VHS: React.FC<{ fuerza?: number }> = ({ fuerza = 1 }) => {
  const f = useCurrentFrame();
  const y = (f * 47) % 1920;
  return <AbsoluteFill style={{ zIndex: 40, pointerEvents: 'none' }}>
    <AbsoluteFill style={{ background: 'repeating-linear-gradient(0deg, rgba(0,0,0,.18) 0 2px, transparent 2px 5px)', opacity: fuerza }} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: y, height: 90, background: 'rgba(255,255,255,.35)', filter: 'blur(6px)', opacity: fuerza }} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: (y + 700) % 1920, height: 30, background: 'rgba(255,255,255,.25)', opacity: fuerza }} />
  </AbsoluteFill>;
};

// texto grande en mayúsculas sans que entra palabra por palabra con golpe
export const Golpe: React.FC<{ texto: string; desde: number; top: number; size?: number; color?: string; paso?: number; fondo?: string; rot?: number; peso?: number }> =
  ({ texto, desde, top, size = 92, color = C.tinta, paso = 3, fondo, rot = 0, peso = 800 }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  return <div style={{ position: 'absolute', left: 130, right: 130, top, textAlign: 'center', zIndex: 10, transform: `rotate(${rot}deg)` }}>
    {texto.split(' ').map((w, i) => { const t = f - desde - i * paso; const sp = t < 0 ? 0 : spring({ frame: t, fps, config: { damping: 9, stiffness: 220 } });
      return <span key={i} style={{ display: 'inline-block', margin: '0 .14em', fontFamily: SANS, fontWeight: peso, fontSize: size, lineHeight: 1.08, color, letterSpacing: '-.02em',
        background: fondo, padding: fondo ? '2px 16px' : 0, borderRadius: 10, opacity: t < 0 ? 0 : 1, transform: `scale(${t < 0 ? 0 : .4 + .6 * sp}) rotate(${(1 - sp) * -8}deg)` }}>{w}</span>; })}
  </div>;
};

// texto a mano con flecha opcional
export const AMano: React.FC<{ texto: string; x: number; y: number; desde: number; size?: number; color?: string; rot?: number; align?: 'left' | 'center' | 'right' }> =
  ({ texto, x, y, desde, size = 62, color = C.tinta, rot = -3, align = 'center' }) => {
  const f = useCurrentFrame(); const n = Math.floor(lin(f - desde, 0, texto.length * .9, 0, texto.length));
  if (f < desde) return null;
  const tx = align === 'center' ? '-50%' : align === 'right' ? '-100%' : '0';
  return <div style={{ position: 'absolute', left: x, top: y, zIndex: 9, transform: `translateX(${tx}) rotate(${rot}deg)`, fontFamily: MANO, fontWeight: 700, fontSize: size,
    color, whiteSpace: 'nowrap', lineHeight: 1 }}>{texto.slice(0, n)}<span style={{ opacity: 0 }}>{texto.slice(n)}</span></div>;
};

// etiqueta chica tipo "TIPO 1 DE 5"
export const Rotulo: React.FC<{ texto: string; x?: number; y: number; desde: number; color?: string; fondo?: string }> =
  ({ texto, x = 540, y, desde, color = '#F4EEDF', fondo = C.tinta }) => {
  const f = useCurrentFrame(); const p = lin(f - desde, 0, 6, 0, 1, out);
  return <div style={{ position: 'absolute', left: x, top: y, zIndex: 10, transform: `translateX(-50%) scaleX(${p})`, background: fondo, color, fontFamily: MONO, fontWeight: 500,
    fontSize: 28, letterSpacing: '.14em', padding: '8px 18px', borderRadius: 6, whiteSpace: 'nowrap' }}>{texto}</div>;
};

export const Logo: React.FC<{ y?: number; desde: number; color?: string }> = ({ y = 1490, desde, color = C.tinta }) => {
  const f = useCurrentFrame();
  return <div style={{ position: 'absolute', left: 0, right: 0, top: y, textAlign: 'center', zIndex: 20, fontFamily: SANS, fontWeight: 800, fontSize: 42, color, opacity: lin(f - desde, 0, 8) }}>
    <span style={{ display: 'inline-block', width: 22, height: 22, borderRadius: 11, background: C.verde, marginRight: 12, verticalAlign: 2, border: '3px solid #F4EEDF' }} />Café en tu Casa</div>;
};

// barra de progreso arriba (ayuda a mirar hasta el final)
export const Progreso: React.FC<{ total: number; color?: string }> = ({ total, color = C.tinta }) => {
  const f = useCurrentFrame();
  return <div style={{ position: 'absolute', left: 150, right: 150, top: 258, height: 8, borderRadius: 4, background: 'rgba(0,0,0,.12)', zIndex: 30 }}>
    <div style={{ width: `${(f / total) * 100}%`, height: '100%', borderRadius: 4, background: color }} /></div>;
};
