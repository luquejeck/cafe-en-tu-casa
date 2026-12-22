import React from 'react';
import { AbsoluteFill, Img, useCurrentFrame, T, cl, tr, mz, IO, CAM, SAL, suave, foto, VERDE, Texto, Bajada, Vapor, Vaso, Cierre, Fondo, Linea, CAFE, LECHE, SANS, Pieza, Sombra, Sprite, Maq, random } from './serie';

// 8 · 13 moliendas: el montón pasa de polvo a granulado mientras el número sube
export const DUR_S8 = 390;
export const S8: React.FC = () => {
  const f = useCurrentFrame(), A = 60, B = 156, C = 228, FIN = 306;
  const n = f < A ? 0 : f < B ? 1 + Math.min(12, Math.floor(13 * tr(f, A, B - 6))) : f < C ? mz(13, 1, tr(f, B, B + 22, CAM)) : mz(1, 13, tr(f, C, C + 22, CAM)), im = Math.round(cl(n - 1, 0, 12)), num = Math.round(cl(n, 1, 13)), gr = 1 - tr(f, A - 12, A + 2, IO);
  return <Fondo>{f < FIN + 8 && <div style={{ opacity: 1 - tr(f, FIN - 8, FIN + 4) }}>
    {gr > 0 && <><Sombra y={1470} w={430} o={gr} /><Pieza q="rompe" n={(12 + f * .5) % 24} w={1230} h={1.3333} x={540} y={1130} ay={.18} o={gr} /></>}
    {f > A - 12 && <><Sombra y={1335} w={1060} o={(1 - gr) * .8} /><Pieza q="pila" n={im} w={1500} h={.65} x={540} y={1200} ay={.55} o={1 - gr} /></>}
    <Texto t={'Un grano.\n13 formas de molerlo.'} y={225} a={A - 10} size={108} />
    {f >= A - 4 && f < B + 4 && <div style={{ position: 'absolute', left: 0, right: 0, top: 230, textAlign: 'center', zIndex: 20, fontFamily: SANS, fontWeight: 600, fontSize: 420, lineHeight: 1, letterSpacing: '-.06em', color: T.osc, fontVariantNumeric: 'tabular-nums', opacity: tr(f, A - 4, A + 6) * (1 - tr(f, B - 6, B + 4)) }}>{num}</div>}
    <Texto t="Más fino:" y={260} de={B + 4} a={C - 8} size={150} color={T.oliva} /><Texto t="más intenso." y={430} de={B + 12} a={C - 8} size={150} />
    <Texto t="Más grueso:" y={260} de={C + 4} size={150} color={T.oliva} /><Texto t="más suave." y={430} de={C + 12} size={150} />
    {f >= A - 4 && <div style={{ position: 'absolute', zIndex: 20, left: 140, width: 800, top: 1560, opacity: tr(f, A - 4, A + 8) }}><div style={{ display: 'flex', justifyContent: 'space-between' }}>{Array.from({ length: 13 }, (_, i) => <div key={i} style={{ width: 22 + 26 * cl(1 - Math.abs(i + 1 - n)), height: 48, display: 'flex', alignItems: 'center', justifyContent: 'center' }}><div style={{ width: '100%', aspectRatio: '1', borderRadius: 99, background: Math.abs(i + 1 - n) < .6 ? T.osc : 'rgba(91,110,50,.35)' }} /></div>)}</div>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: 14, fontFamily: SANS, fontWeight: 600, fontSize: 46, letterSpacing: '-.02em', color: T.oliva }}><span>fino</span><span>grueso</span></div></div>}
  </div>}<Cierre de={FIN} t={'Vos elegís\nel punto.'} /></Fondo>;
};

// 10 · La marca N°1. La aclaración con el año queda escrita, legible, todo el video.
export const DUR_S10 = 330;
export const S10: React.FC = () => {
  const f = useCurrentFrame(), B = 150, D = 330, m = tr(f, B - 8, B + 26, CAM), vuelta = tr(f, D - 26, D, CAM), k = m * (1 - vuelta), n = (f / D * 96) % 48;
  return <Fondo>
    {k > 0 && <div style={{ opacity: k }}><Maq w={960} y={1570 + (1 - k) * 60} sombra z={4} /></div>}
    <Sombra y={mz(1400, 620, k)} w={900} o={1 - k} />
    <Pieza q="n1" n={n} w={mz(1980, 1080, k)} h={.76} y={mz(1030, 455, k)} z={8} />
    <div style={{ opacity: 1 - vuelta }}><Texto t={'¿Qué marca\nestá primera?'} y={250} de={-99} a={62} size={150} /><Texto t={"De’Longhi."} y={250} de={72} a={B - 12} size={200} /><Bajada t="En cafeteras espresso*" y={480} de={80} a={B - 12} size={76} peso={600} /></div>
    <Bajada t={"La marca De’Longhi*"} y={225} de={B + 16} a={D - 24} size={76} peso={600} />
    {f > D - 24 && <div style={{ opacity: tr(f, D - 16, D) }}><Texto t={'¿Qué marca\nestá primera?'} y={250} size={150} /></div>}
    <div style={{ position: 'absolute', zIndex: 20, left: 30, right: 30, top: 1622, textAlign: 'center', fontFamily: SANS, fontWeight: 500, fontSize: 40, lineHeight: 1.25, letterSpacing: '-.01em', color: T.osc }}>*Líder de ventas en cafeteras espresso, año 2021,<br />según un instituto de investigación independiente.<br />Dato de De’Longhi.</div>
  </Fondo>;
};
