// Serie 3D (22/12): diez reels en el estilo de "¿Qué café es?". Un objeto grande al centro, un texto arriba y la máquina en foto real al cierre.
import React from 'react';
import { AbsoluteFill, Img, useCurrentFrame, random, T, cl, tr, mz, SAL, IO, CAM, suave, foto, VERDE, Texto, Bajada, Logo, Maq, Sprite, Vapor } from './base';
import { SANS } from '../kit';
export { AbsoluteFill, Img, useCurrentFrame, random, T, cl, tr, mz, SAL, IO, CAM, suave, foto, VERDE, Texto, Bajada, Logo, Maq, Sprite, Vapor, SANS };
export const nn = (n: number) => String(n).padStart(2, '0');
export const CAFE = '#5a2c14', LECHE = '#f6e9d6';
// cuadro de una secuencia 3D (q-00.webp …)
export const Pieza: React.FC<{ q: string; n: number; w: number; x?: number; y: number; ax?: number; ay?: number; z?: number; o?: number; giro?: number; blur?: number; h?: number }> = ({ q, n, w, x = 540, y, ax = .5, ay = .5, z = 5, o = 1, giro = 0, blur = 0, h = 1 }) => o <= 0 ? null :
  <Img src={foto(`${q}-${nn(Math.max(0, Math.floor(n + 1e-6)))}.webp`)} style={{ position: 'absolute', zIndex: z, width: w, height: w * h, left: x - w * ax, top: y - w * h * ay, opacity: o, transform: giro ? `rotate(${giro}deg)` : undefined, filter: blur > .2 ? `blur(${blur}px)` : undefined }} />;
export const Sombra: React.FC<{ x?: number; y: number; w: number; o?: number; z?: number }> = ({ x = 540, y, w, o = 1, z = 2 }) => <div style={{ position: 'absolute', zIndex: z, left: x - w / 2, top: y - w * .085, width: w, height: w * .17, borderRadius: '50%', opacity: o, background: 'radial-gradient(closest-side, rgba(40,52,18,.36), rgba(40,52,18,0))' }} />;
// vaso apoyado en (x, y); g = cuánto se llenó; chorro = color o nada
export const Vaso: React.FC<{ q: string; g?: number; x?: number; y?: number; w?: number; o?: number; chorro?: string; k?: number; z?: number; sombra?: boolean; alto?: number }> = ({ q, g = 1, x = 540, y = 1590, w = 830, o = 1, chorro, k = 1, z = 5, sombra = true, alto = 800 }) => <div style={{ opacity: o }}>
  {chorro && k > 0 && <div style={{ position: 'absolute', zIndex: z - 1, left: x - 10 * w / 830, width: 20 * w / 830, top: y - 970 * w / 830 + (k > 1 ? (k - 1) * alto * w / 830 : 0), height: Math.min(1, k > 1 ? 2 - k : k) * alto * w / 830, borderRadius: 12, background: `linear-gradient(90deg, ${chorro}, color-mix(in srgb, ${chorro} 55%, #fff) 35%, ${chorro} 60%)` }} />}
  {sombra && <Sombra x={x} y={y - 7} w={w * .77} z={z - 3} />}
  <Pieza q={q} n={cl(g) * 23} w={w} h={1.25} x={x} y={y} ay={.896} z={z} /></div>;
export const Cierre: React.FC<{ de: number; t: string; size?: number; src?: string; w?: number; y?: number; children?: React.ReactNode; link?: string; pie?: boolean }> = ({ de, t, size = 126, src = 'frente.webp', w = 1040, y = 1620, children, link = 'Los precios, en el link de la bio.', pie }) => {
  const f = useCurrentFrame(); if (f < de - 8) return null; const m = suave(f, de, 34), L = t.split('\n').length;
  return <AbsoluteFill style={{ zIndex: 40, background: VERDE, opacity: tr(f, de - 8, de + 8, IO) }}><Maq src={src} w={w * mz(1.06, 1, m)} y={y} sombra z={4} />{children}
    <Logo y={205} de={de + 10} /><Texto t={t} y={272} de={de + 4} size={size} /><Bajada t={link} y={pie ? 1690 : 272 + size * 1.04 * L + 22} de={de + 18} size={54} /></AbsoluteFill>;
};
export const Fondo: React.FC<{ children: React.ReactNode }> = ({ children }) => <AbsoluteFill style={{ background: VERDE, overflow: 'hidden' }}>{children}</AbsoluteFill>;
// línea de tiempo que se acorta (cuenta regresiva)
export const Linea: React.FC<{ y: number; de: number; a: number }> = ({ y, de, a }) => { const f = useCurrentFrame(); if (f >= a) return null; return <div style={{ position: 'absolute', zIndex: 20, left: 390, width: 300, top: y, height: 8, borderRadius: 4, background: 'rgba(91,110,50,.18)', opacity: 1 - tr(f, a - 6, a) }}><div style={{ width: `${(1 - cl((f - de) / (a - de - 4))) * 100}%`, height: 8, borderRadius: 4, background: T.oliva }} /></div>; };
