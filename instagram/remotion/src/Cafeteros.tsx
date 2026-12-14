// Reel "¿Qué tipo de cafetero sos?" · 23 s · 120 BPM (cortes cada 90 cuadros = 6 tiempos).
// Objetivo: comentarios ("comentá tu número") y envíos ("etiquetá a tu #2").
import React from 'react';
import { AbsoluteFill, Sequence, useCurrentFrame } from 'remotion';
import { C, SERIF, SANS, MANO, lin, Papel, Grano, Vineta, Luz, Escribe, Trazo, Sello, Chip, Chispas, Arcos, Escena } from './kit';
import { Sticker, NumeroGigante, Barrido, Rasgos, Golpe, AMano, Rotulo, Logo, Progreso, pulso, Confeti, TIEMPO } from './kit2';

export const DUR_CAFETEROS = 660;

type Tipo = { nombre: string; src: string; w: number; color: string; rasgo: string; barras: [string, number][]; sello: string; selloColor?: string; brilla?: boolean };
const TIPOS: Tipo[] = [
  { nombre: 'El de la esquina', src: 'recortes/cuenta-ticket.png', w: 760, color: '#E7B9A6', rasgo: 'el mozo ya sabe tu pedido', barras: [['cafeína', 4], ['gasto 💸', 5]], sello: 'CLÁSICO' },
  { nombre: 'El apurado', src: 'recortes/relato-apurado-flow.png', w: 520, color: '#B7CBE0', rasgo: 'lo toma caminando (y tibio)', barras: [['cafeína', 5], ['paciencia', 1]], sello: 'SIN TIEMPO', selloColor: '#3E6E9E' },
  { nombre: 'El de cápsulas', src: 'recortes/capsula-vs-grano.png', w: 820, color: '#F0D79A', rasgo: 'junta cápsulas como figuritas', barras: [['cafeína', 3], ['basurita', 5]], sello: 'COLECCIONISTA', selloColor: '#B7791F' },
  { nombre: 'El de sobremesa', src: 'recortes/pareja-domingo-60.png', w: 800, color: '#D7C6E3', rasgo: 'un café le dura dos horas', barras: [['charla', 5], ['apuro', 0]], sello: 'SIN APURO', selloColor: '#6B4E86' },
  { nombre: 'El de grano', src: 'recortes/manana-sin-apuro-55.png', w: 760, color: '#C9DDA6', rasgo: 'lo muele en el momento ☕', barras: [['aroma', 5], ['gasto en bar', 0]], sello: 'NIVEL EXPERTO', selloColor: C.verde, brilla: true },
];
const T0 = 60, DT = 90;

const Portada: React.FC = () => {
  const f = useCurrentFrame();
  const thumbs = TIPOS.map((t, i) => ({ ...t, x: [250, 830, 190, 890, 540][i], y: [1000, 980, 1330, 1320, 1480][i], r: [-10, 8, 6, -9, 3][i] }));
  return (
    <Escena dur={T0 + 4} entra="zoom">
      <AbsoluteFill style={{ background: C.verde }} />
      <AbsoluteFill style={{ background: 'radial-gradient(circle at 50% 40%, rgba(255,255,255,.18), rgba(0,0,0,.25) 80%)' }} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: 330, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 92, color: '#F4EEDF', letterSpacing: '-.02em',
        transform: `scale(${lin(f, 0, 6, 1.3, 1)})`, zIndex: 5 }}>¿QUÉ TIPO DE</div>
      <Escribe texto="cafetero" desde={0} size={250} top={420} color="#F2D27A" paso={.9} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: 690, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 120, color: '#F4EEDF', zIndex: 5,
        opacity: lin(f, 8, 12), transform: `scale(${lin(f, 8, 14, 1.6, 1)}) rotate(-3deg)` }}>SOS?</div>
      {thumbs.map((t, i) => <React.Fragment key={i}>
        <Sticker src={t.src} w={260} x={t.x} y={t.y} desde={14 + i * 4} rot={t.r} ancla="centro" borde={6} />
        <div style={{ position: 'absolute', left: t.x - 120, top: t.y - 150, zIndex: 6, width: 72, height: 72, borderRadius: 36, background: '#F2D27A', color: C.tinta,
          fontFamily: SERIF, fontStyle: 'italic', fontWeight: 900, fontSize: 52, textAlign: 'center', lineHeight: '70px', opacity: lin(f, 18 + i * 4, 22 + i * 4) }}>{i + 1}</div>
      </React.Fragment>)}
      <Chip x={540} y={870} desde={34} rot={-3} fondo="#F4EEDF" color={C.tinta} size={40}>comentá tu número 👇</Chip>
    </Escena>
  );
};

const TipoEscena: React.FC<{ t: Tipo; i: number }> = ({ t, i }) => {
  const f = useCurrentFrame();
  return (
    <Escena dur={DT + 6} entra={i % 2 ? 'barrido' : 'zoom'} sale="zoom">
      <Barrido color={t.color} desde={0} lado={i % 2 ? -1 : 1} top={900} alto={900} />
      <Arcos cy={1120} />
      <NumeroGigante n={`0${i + 1}`} color={t.selloColor || C.rojo} x={720} y={1000} />
      <Rotulo texto={`TIPO ${i + 1} DE 5`} y={300} desde={2} />
      <Escribe texto={t.nombre} desde={3} size={t.nombre.length > 14 ? 118 : 134} top={370} paso={1} color={C.verde} />
      <Trazo d="M 200 540 C 420 570, 680 520, 880 548" desde={14} dur={8} color={t.selloColor || C.rojo} ancho={9} />
      {t.brilla && <Chispas n={10} semilla="br" color={C.dorado} zona={[160, 650, 920, 1450]} />}
      <Sticker src={t.src} w={t.w * 1.12} y={1490} desde={4} rot={i % 2 ? 3 : -3} />
      <AMano texto={t.rasgo} x={540} y={600} desde={18} size={64} color={C.tinta} rot={-2} />
      <Rasgos items={t.barras} x={160} y={1250} desde={28} color={t.selloColor || C.verde} />
      <Sello texto={t.sello} x={770} y={760} desde={36} rot={10} color={t.selloColor || C.rojo} size={48} />
      {t.brilla && <Confeti desde={36} n={50} cx={540} cy={900} />}
    </Escena>
  );
};

const Final: React.FC = () => {
  const f = useCurrentFrame();
  const pos = [[320, 880], [760, 880], [320, 1120], [760, 1120], [540, 1350]];
  return (
    <Escena dur={DUR_CAFETEROS - 510 + 10} sale="nada">
      <Arcos cy={1050} />
      <Golpe texto="¿Cuál sos vos?" desde={0} top={330} size={104} paso={4} />
      {TIPOS.map((t, i) => <React.Fragment key={i}>
        <Sticker src={t.src} w={i === 4 ? 270 : 250} x={pos[i][0]} y={pos[i][1]} desde={8 + i * 5} rot={[-8, 7, 5, -6, 0][i]} ancla="centro" borde={6} z={i === 4 ? 5 : 3} />
        <div style={{ position: 'absolute', left: pos[i][0] - 160, top: pos[i][1] - 130, zIndex: 7, width: 80, height: 80, borderRadius: 40, background: t.selloColor || C.rojo, color: '#fff',
          fontFamily: SERIF, fontStyle: 'italic', fontWeight: 900, fontSize: 56, textAlign: 'center', lineHeight: '78px', opacity: lin(f, 12 + i * 5, 15 + i * 5),
          transform: `scale(${1 + .12 * Math.exp(-((f + i * 3) % TIEMPO) / 3)})` }}>{i + 1}</div>
      </React.Fragment>)}
      <Chip x={540} y={560} desde={34} rot={-3} fondo={C.verde} size={46}>comentá tu número 👇</Chip>
      <Chip x={540} y={660} desde={44} rot={3} fondo={C.rojo} size={40}>y etiquetá a tu #2 😅</Chip>
      <Logo desde={50} y={1500} />
    </Escena>
  );
};

export const Cafeteros: React.FC = () => {
  const f = useCurrentFrame();
  const s = pulso(f, T0, 510, .018);
  return (
    <AbsoluteFill style={{ background: C.papel, overflow: 'hidden' }}>
      <AbsoluteFill style={{ transform: `scale(${s}) rotate(${Math.sin(f / 37) * .3}deg)` }}>
        <Papel />
        <Sequence from={-6} durationInFrames={T0 + 10}><Portada /></Sequence>
        {TIPOS.map((t, i) => <Sequence key={i} from={T0 + i * DT - 3} durationInFrames={DT + 6}><TipoEscena t={t} i={i} /></Sequence>)}
        <Sequence from={510 - 3}><Final /></Sequence>
      </AbsoluteFill>
      <Progreso total={DUR_CAFETEROS} color={C.verde} />
      <Luz fuerza={.5} />
      <Vineta />
      <Grano />
    </AbsoluteFill>
  );
};
