// La Magnifica S en 3D: gira, un botón, dos cafés. Los cuadros salen de blender/v6_magnifica.py (fotos/producto/m3d, no se versionan).
import React from 'react';
import { AbsoluteFill, Img, useCurrentFrame, foto, Texto, Bajada, Logo } from './base';
import { Fondo } from './serie';
import BASE from './m3d-base.json';   // por cuadro: borde izquierdo, derecho y piso, para la sombra
export const DUR_S11 = 312;
export const S11: React.FC = () => {
  const f = useCurrentFrame(), n = Math.min(259, f), [a, b, y] = BASE[n];
  return <Fondo><AbsoluteFill style={{ transform: 'scale(.98)', transformOrigin: '50% 62%' }}>
    <div style={{ position: 'absolute', zIndex: 2, left: a - 50, width: b - a + 130, top: y - 150, height: 200, borderRadius: '50%', background: 'radial-gradient(closest-side, rgba(40,52,18,.5), rgba(40,52,18,0))' }} /><Img src={foto(`m3d/${String(n).padStart(3, '0')}.webp`)} style={{ width: 1080, height: 1920, position: 'absolute', zIndex: 5 }} /></AbsoluteFill>
    <Texto t={'Dos cafés\na la vez.'} y={250} a={104} size={150} /><Texto t="Un solo botón." y={300} de={116} a={214} size={140} />
    <Logo y={215} de={236} /><Texto t="Magnifica S" y={280} de={230} size={156} /><Bajada t="Los precios, en el link de la bio." y={462} de={244} size={54} /></Fondo>;
};
