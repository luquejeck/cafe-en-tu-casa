// Reel "Tu mañana SIN café vs CON café" · 24 s · 120 BPM.
// 0-60 portada · 60-300 SIN (gris, música apagada) · 300-360 rebobinado VHS · 360 drop: CON (color) · 600 "¿A o B?".
import React from 'react';
import { AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig, spring, Img, staticFile } from 'remotion';
import { C, SERIF, SANS, MONO, lin, out, Papel, Grano, Vineta, Luz, Escribe, Trazo, Sello, Chip, Chispas, Arcos, Escena, FotoFondo } from './kit';
import { Sticker, Emoji, Golpe, AMano, Rotulo, Logo, Progreso, pulso, VHS, TIEMPO } from './kit2';

export const DUR_MANANAS = 720;

const Reloj: React.FC<{ hora: string; desde?: number; rojo?: boolean; y?: number }> = ({ hora, desde = 0, rojo = false, y = 300 }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const sp = spring({ frame: f - desde, fps, config: { damping: 10 } });
  const parpadea = rojo && Math.floor(f / 6) % 2 === 0;
  return <div style={{ position: 'absolute', left: 540, top: y, zIndex: 10, transform: `translateX(-50%) scale(${sp}) rotate(${rojo ? Math.sin(f * 1.3) * 2 : 0}deg)`,
    fontFamily: MONO, fontWeight: 500, fontSize: 120, letterSpacing: '.04em', color: rojo ? (parpadea ? '#FF5A43' : '#C2412D') : C.verde,
    background: rojo ? '#1E1B17' : '#FBF4E4', padding: '6px 34px', borderRadius: 24, boxShadow: rojo ? '0 0 40px rgba(255,80,60,.35)' : '0 14px 30px rgba(40,25,10,.2)' }}>{hora}</div>;
};

type Paso = { hora: string; titulo: string; nota: string; src?: string; emoji?: string; w?: number; sello?: string; extra?: 'posponer' | 'vapor' };
const SIN: Paso[] = [
  { hora: '06:45', titulo: 'Suena la alarma', nota: '"5 minutitos más…"', emoji: '⏰', extra: 'posponer' },
  { hora: '07:05', titulo: 'Un café a las apuradas', nota: 'tibio y en vaso de papel', src: 'recortes/cuenta-tibio.png', w: 420 },
  { hora: '07:30', titulo: 'Salís corriendo', nota: 'tarde (otra vez)', src: 'recortes/relato-apurado-flow.png', w: 560, sello: 'TARDE' },
];
const CON: Paso[] = [
  { hora: '06:45', titulo: 'Te despierta el aroma', nota: 'y te levantás de una', src: 'recortes/sofa-dedica.png', w: 620, extra: 'vapor' },
  { hora: '07:05', titulo: 'Un espresso de verdad', nota: 'un botón y listo', src: 'recortes/espresso-magnifica.png', w: 800 },
  { hora: '07:30', titulo: 'Salís con tiempo', nota: 'y de buen humor', src: 'recortes/manana-sin-apuro-55.png', w: 760, sello: 'A TIEMPO' },
];

const PasoEscena: React.FC<{ p: Paso; con: boolean; dur: number }> = ({ p, con, dur }) => {
  const f = useCurrentFrame();
  const posp = p.extra === 'posponer' ? Math.min(4, Math.floor(lin(f, 14, 60, 1, 5))) : 0;
  return <Escena dur={dur} entra={con ? 'zoom' : 'barrido'} sale="zoom">
    <Reloj hora={p.hora} rojo={!con} y={290} />
    <Escribe texto={p.titulo} desde={4} size={p.titulo.length > 20 ? 104 : 118} top={470} paso={.9} color={con ? C.verde : C.tinta} />
    <AMano texto={p.nota} x={540} y={620} desde={14} size={62} color={con ? C.rojo : '#555'} rot={-2} />
    {p.src && <Sticker src={p.src} w={p.w!} y={1480} desde={6} gris={!con} rot={con ? -2 : 4} />}
    {p.emoji && <Emoji e={p.emoji} size={380} x={540} y={1060} desde={4} style={{ transform: `translate(-50%,-50%) rotate(${Math.sin(f * 2.4) * 12}deg)` }} />}
    {posp > 0 && <Chip x={540} y={1360} desde={14} rot={-3} fondo={C.rojo} size={50}>posponer ×{posp} 😩</Chip>}
    {p.extra === 'vapor' && <Chispas n={8} semilla="vp" color={C.dorado} zona={[180, 800, 900, 1400]} />}
    {p.sello && <Sello texto={p.sello} x={con ? 790 : 770} y={1240} desde={30} rot={con ? -10 : 12} color={con ? C.verde : C.rojo} size={56} />}
    {con && <Chispas n={6} semilla={p.hora} color={C.dorado} />}
  </Escena>;
};

const Portada: React.FC = () => {
  const f = useCurrentFrame();
  return <Escena dur={64}>
    <AbsoluteFill style={{ clipPath: 'polygon(0 0, 100% 0, 100% 46%, 0 54%)', background: '#5F5B55' }}>
      <FotoFondo src="relato-apurado-flow.jpg" opacidad={.55} dur={60} y={30} />
    </AbsoluteFill>
    <AbsoluteFill style={{ clipPath: 'polygon(0 54%, 100% 46%, 100% 100%, 0 100%)', background: '#F1DDB6' }}>
      <FotoFondo src="manana-sin-apuro-55.jpg" opacidad={.6} color dur={60} y={45} />
    </AbsoluteFill>
    <Golpe texto="Tu mañana" desde={0} top={320} size={96} color="#F4EEDF" paso={2} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 470, textAlign: 'center', zIndex: 10, fontFamily: SANS, fontWeight: 900, fontSize: 150, color: '#F4EEDF',
      transform: `scale(${lin(f, 4, 10, 1.6, 1, out)}) rotate(-4deg)`, opacity: lin(f, 4, 6), textShadow: '0 8px 30px rgba(0,0,0,.4)' }}>SIN café</div>
    <div style={{ position: 'absolute', left: 540, top: 950, zIndex: 11, width: 170, height: 170, borderRadius: 85, background: C.rojo, color: '#fff', fontFamily: SERIF, fontStyle: 'italic',
      fontWeight: 900, fontSize: 90, lineHeight: '160px', textAlign: 'center', transform: `translate(-50%,-50%) rotate(${f * 4}deg) scale(${lin(f, 10, 16, 0, 1, out)})` }}>vs</div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1180, textAlign: 'center', zIndex: 10, fontFamily: SANS, fontWeight: 900, fontSize: 150, color: C.verde,
      transform: `scale(${lin(f, 14, 20, 1.6, 1, out)}) rotate(-4deg)`, opacity: lin(f, 14, 16), textShadow: '0 8px 30px rgba(255,255,255,.5)' }}>CON café</div>
  </Escena>;
};

const Rebobinar: React.FC = () => {
  const f = useCurrentFrame();
  const fotos = ['recortes/relato-apurado-flow.png', 'recortes/cuenta-tibio.png'];
  return <AbsoluteFill>
    <AbsoluteFill style={{ background: '#2A2724' }} />
    {fotos.map((src, i) => <Img key={i} src={staticFile(src)} style={{ position: 'absolute', left: 540 - 300, top: 600, width: 600, zIndex: 2, filter: 'grayscale(1) contrast(1.3)',
      opacity: .55, transform: `translateX(${((f * 70 + i * 500) % 1600) - 800}px) scaleX(-1)` }} />)}
    <div style={{ position: 'absolute', left: 0, right: 0, top: 360, textAlign: 'center', zIndex: 10, fontFamily: MONO, fontSize: 70, color: '#F4EEDF', letterSpacing: '.1em',
      opacity: Math.floor(f / 8) % 2 ? 1 : .7 }}>⏪ REBOBINEMOS</div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1250, textAlign: 'center', zIndex: 10, fontFamily: MONO, fontSize: 110, color: '#F4EEDF' }}>
      {['07:30', '07:20', '07:05', '06:55', '06:45'][Math.min(4, Math.floor(f / 12))]}</div>
    <div style={{ position: 'absolute', left: 0, right: 0, top: 820, textAlign: 'center', zIndex: 10, fontFamily: SERIF, fontStyle: 'italic', fontWeight: 900, fontSize: 130, color: '#F2D27A',
      opacity: lin(f, 30, 36), transform: `scale(${lin(f, 30, 40, 1.4, 1, out)})` }}>ahora, con café</div>
    <VHS fuerza={1} />
  </AbsoluteFill>;
};

const Final: React.FC = () => {
  const f = useCurrentFrame();
  return <Escena dur={130} sale="nada">
    <AbsoluteFill style={{ clipPath: 'polygon(0 0, 50% 0, 50% 100%, 0 100%)', background: '#6A655E' }} />
    <AbsoluteFill style={{ clipPath: 'polygon(50% 0, 100% 0, 100% 100%, 50% 100%)', background: '#F1DDB6' }} />
    <Sticker src="recortes/relato-apurado-flow.png" w={360} x={290} y={1400} desde={4} gris rot={3} />
    <Sticker src="recortes/manana-sin-apuro-55.png" w={460} x={800} y={1400} desde={8} rot={-3} />
    <div style={{ position: 'absolute', left: 270, top: 660, zIndex: 10, transform: 'translateX(-50%)', fontFamily: SERIF, fontStyle: 'italic', fontWeight: 900, fontSize: 170, color: '#F4EEDF', opacity: lin(f, 4, 8) }}>A</div>
    <div style={{ position: 'absolute', left: 810, top: 660, zIndex: 10, transform: 'translateX(-50%)', fontFamily: SERIF, fontStyle: 'italic', fontWeight: 900, fontSize: 170, color: C.verde, opacity: lin(f, 8, 12) }}>B</div>
    <Golpe texto="¿Cuál es tu mañana?" desde={0} top={320} size={80} color={C.tinta} fondo="#F4EEDF" paso={3} />
    <Chip x={540} y={600} desde={20} rot={-3} fondo={C.verde} size={46}>comentá A o B 👇</Chip>
    <Chip x={540} y={1455} desde={34} rot={2} fondo={C.rojo} size={38}>mandáselo a quien vive en la A 😅</Chip>
    <Logo desde={50} y={1515} />
  </Escena>;
};

export const Mananas: React.FC = () => {
  const f = useCurrentFrame();
  const sin = f >= 60 && f < 300;
  const s = pulso(f, 360, 600, .022) * (sin ? 1 + Math.sin(f * 1.9) * .004 : 1);
  return (
    <AbsoluteFill style={{ background: C.papel, overflow: 'hidden' }}>
      <AbsoluteFill style={{ transform: `scale(${s}) translate(${sin ? Math.sin(f * 2.3) * 3 : 0}px, ${sin ? Math.cos(f * 2.9) * 3 : 0}px)`,
        filter: sin ? 'grayscale(.85) contrast(1.05) brightness(.93)' : 'none' }}>
        <Papel />
        <Arcos cy={1050} />
        {f >= 360 && f < 600 && <AbsoluteFill style={{ background: 'radial-gradient(circle at 50% 60%, rgba(246,220,170,.75), rgba(246,220,170,0) 70%)' }} />}
        <Sequence from={-6} durationInFrames={70}><Portada /></Sequence>
        {SIN.map((p, i) => { const a = [60, 135, 210][i], b = [135, 210, 300][i];
          return <Sequence key={'s' + i} from={a - 3} durationInFrames={b - a + 6}><PasoEscena p={p} con={false} dur={b - a + 6} /></Sequence>; })}
        <Sequence from={300} durationInFrames={60}><Rebobinar /></Sequence>
        {CON.map((p, i) => { const a = [360, 435, 510][i], b = [435, 510, 600][i];
          return <Sequence key={'c' + i} from={a - 3} durationInFrames={b - a + 6}><PasoEscena p={p} con dur={b - a + 6} /></Sequence>; })}
        <Sequence from={600 - 3}><Final /></Sequence>
      </AbsoluteFill>
      <AbsoluteFill style={{ background: '#FFF8EA', opacity: f >= 360 && f < 366 ? (366 - f) / 6 * .8 : 0, zIndex: 50 }} />
      <Progreso total={DUR_MANANAS} color={sin ? '#555' : C.verde} />
      <Luz fuerza={f >= 360 ? .7 : .2} />
      <Vineta />
      <Grano opacidad={sin ? .2 : .1} />
    </AbsoluteFill>
  );
};
