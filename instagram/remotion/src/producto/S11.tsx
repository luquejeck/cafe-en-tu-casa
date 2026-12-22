// La Magnifica S en 3D: gira, un botón, dos cafés. Los cuadros salen de blender/v6_magnifica.py (fotos/producto/m3d, no se versionan).
import React from 'react';
import { AbsoluteFill, Img, useCurrentFrame, foto, Texto, Bajada, Logo } from './base';
import { Fondo } from './serie';
export const DUR_S11 = 312;
export const S11: React.FC = () => {
  const f = useCurrentFrame(), n = Math.min(259, f);
  return <Fondo><AbsoluteFill><Img src={foto(`m3d/${String(n).padStart(3, '0')}.webp`)} style={{ width: 1080, height: 1920, position: 'absolute', zIndex: 5 }} /></AbsoluteFill>
    <Texto t={'Dos cafés\na la vez.'} y={250} a={104} size={150} /><Texto t="Un solo botón." y={300} de={116} a={214} size={140} />
    <Logo y={215} de={236} /><Texto t="Magnifica S" y={280} de={230} size={156} /><Bajada t="Los precios, en el link de la bio." y={462} de={244} size={54} /></Fondo>;
};
