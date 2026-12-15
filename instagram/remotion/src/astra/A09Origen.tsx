// 09 · ¿De dónde viene tu café? — mapa de puntos, la cámara viaja a cada origen y los arcos llegan a Buenos Aires.
import React from 'react';
import { useCurrentFrame } from 'remotion';
import { Marco, PAL, Titulo, Cierre, Etiqueta, En, lin, io, out, DESTACADO } from './base';

export const DUR_A09 = 690;
const P = PAL.cacao;
// continentes muy simplificados (lon, lat)
const TIERRA: number[][][] = [
  [[-168, 66], [-140, 70], [-95, 72], [-80, 62], [-62, 58], [-55, 50], [-66, 44], [-76, 35], [-81, 25], [-97, 26], [-97, 20], [-87, 15], [-83, 9], [-79, 8], [-92, 15], [-105, 20], [-115, 30], [-124, 40], [-125, 49], [-135, 58], [-150, 60], [-165, 62]],
  [[-50, 60], [-20, 70], [-25, 82], [-60, 82], [-72, 77]],
  [[-80, 10], [-72, 12], [-60, 9], [-50, 2], [-35, -6], [-39, -15], [-48, -26], [-58, -35], [-65, -42], [-68, -55], [-75, -50], [-73, -38], [-71, -18], [-81, -5]],
  [[-10, 36], [-9, 44], [-2, 44], [-5, 48], [2, 51], [8, 54], [10, 58], [5, 62], [15, 69], [28, 71], [40, 67], [45, 55], [40, 45], [28, 41], [22, 36], [15, 38], [8, 44], [3, 42], [-5, 36]],
  [[-6, 50], [2, 52], [-2, 58], [-6, 56]],
  [[-17, 15], [-16, 22], [-10, 30], [-6, 36], [10, 37], [20, 32], [32, 31], [34, 28], [43, 12], [51, 12], [42, -2], [40, -15], [35, -24], [27, -34], [18, -34], [12, -18], [13, -5], [9, 4], [-8, 4], [-15, 10]],
  [[44, -25], [50, -15], [48, -13], [44, -17]],
  [[28, 41], [36, 36], [35, 30], [44, 13], [60, 22], [67, 25], [73, 20], [78, 8], [80, 15], [88, 22], [92, 22], [98, 16], [103, 2], [104, 10], [109, 12], [106, 21], [110, 21], [118, 24], [122, 31], [121, 40], [130, 42], [140, 48], [142, 55], [160, 60], [180, 66], [180, 72], [140, 73], [110, 77], [80, 73], [60, 70], [45, 68], [40, 67], [45, 55], [40, 45]],
  [[130, 31], [141, 36], [142, 44], [138, 38]],
  [[95, 5], [106, -6], [115, -8], [125, -9], [140, -3], [130, 0], [118, 2], [108, 2], [100, 2]],
  [[113, -22], [122, -18], [131, -12], [137, -12], [142, -11], [146, -19], [153, -26], [150, -37], [140, -38], [131, -31], [118, -35], [114, -30]],
];
const MX = 40, MY = 760, MW = 1000, MH = 500;
const proy = (lon: number, lat: number) => [MX + (lon + 180) / 360 * MW, MY + (90 - lat) / 180 * MH];
const dentro = (x: number, y: number, pol: number[][]) => {
  let c = false;
  for (let i = 0, j = pol.length - 1; i < pol.length; j = i++) {
    const [xi, yi] = pol[i], [xj, yj] = pol[j];
    if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c;
  }
  return c;
};
const PUNTOS: number[][] = [];
for (let lat = 84; lat > -58; lat -= 2.6) for (let lon = -178; lon < 180; lon += 2.6)
  if (TIERRA.some(p => dentro(lon, lat, p))) PUNTOS.push([...proy(lon, lat), lon, lat]);

const O0 = 70, DO = 100, VIAJE = O0 + 4 * DO, FIN = VIAJE + 100;
const ORIG = [
  { n: 'Brasil', d: 'el mayor productor del mundo.', ll: [-47, -15] },
  { n: 'Colombia', d: 'arábica suave, de altura.', ll: [-74, 4.5] },
  { n: 'Etiopía', d: 'donde nació el café, dice la leyenda.', ll: [39, 8] },
  { n: 'Vietnam', d: 'el segundo productor del mundo.', ll: [106, 14] },
];
const BA = proy(-58.4, -34.6);
const CENTRO = [540, 1010];

const camara = (f: number) => {
  let z = 1, px = CENTRO[0], py = CENTRO[1];
  const claves: [number, number, number, number][] = [[0, 1, CENTRO[0], CENTRO[1]]];
  ORIG.forEach((o, i) => { const [x, y] = proy(o.ll[0], o.ll[1]); claves.push([O0 + i * DO, 2.1, x, y]); });
  claves.push([VIAJE, 1, CENTRO[0], CENTRO[1]]);
  for (let k = 1; k < claves.length; k++) {
    const t = lin(f, claves[k][0] - 4, claves[k][0] + 22, 0, 1, io);
    z += (claves[k][1] - z) * t; px += (claves[k][2] - px) * t; py += (claves[k][3] - py) * t;
  }
  return { z, px, py };
};

export const A09Origen: React.FC = () => {
  const f = useCurrentFrame();
  const { z, px, py } = camara(f);
  const sale = lin(f, FIN - 10, FIN + 4, 0, 1, io);
  return (
    <Marco pal={P} etiqueta="ORIGEN DEL GRANO" cortes={[0, ...ORIG.map((_, i) => O0 + i * DO), VIAJE, FIN]} dur={DUR_A09} grano={.07} puntos={[FIN]} gigantes={[[0, 'ORIGEN'], ...ORIG.map((o, i) => [O0 + i * DO, o.n.toUpperCase()] as [number, string]), [VIAJE, 'BUENOS AIRES'], [FIN, 'ORIGEN']]}>
      <div style={{ position: 'absolute', inset: 0, opacity: 1 - sale * .85, filter: `blur(${sale * 8}px)`, WebkitMaskImage: 'linear-gradient(180deg, transparent 0, transparent 600px, #000 760px, #000 1560px, transparent 1700px)' }}>
        <svg width={1080} height={1920} style={{ position: 'absolute', inset: 0 }}>
          <g transform={`translate(${CENTRO[0] - z * px}, ${CENTRO[1] + 60 + (z - 1) * 100 - z * py}) scale(${z})`}>
            {PUNTOS.map(([x, y], k) => {
              const ola = lin(f, (x - MX) / MW * 30, (x - MX) / MW * 30 + 14);
              const cerca = ORIG.some((o, i) => { const [ox, oy] = proy(o.ll[0], o.ll[1]); return f >= O0 + i * DO && Math.hypot(x - ox, y - oy) < 26; });
              return <circle key={k} cx={x} cy={y} r={2.7} fill={cerca ? P.acento : P.tinta} opacity={ola * (cerca ? .95 : .32)} />;
            })}
            {ORIG.map((o, i) => {
              const [x, y] = proy(o.ll[0], o.ll[1]), s = O0 + i * DO;
              if (f < s) return null;
              const pul = ((f - s) % 30) / 30;
              // arco hacia Buenos Aires en el viaje final
              const t = lin(f, VIAJE + i * 6, VIAJE + 40 + i * 6, 0, 1, io);
              const mx = (x + BA[0]) / 2, my = Math.min(y, BA[1]) - 120 - i * 20;
              const largo = 900;
              return <g key={i}>
                <circle cx={x} cy={y} r={6} fill={P.acento} />
                <circle cx={x} cy={y} r={6 + pul * 18} fill="none" stroke={P.acento} strokeWidth={1.5} opacity={1 - pul} />
                {t > 0 && <path d={`M${x} ${y} Q${mx} ${my} ${BA[0]} ${BA[1]}`} fill="none" stroke={P.acento} strokeWidth={2.2} strokeLinecap="round"
                  strokeDasharray={`${largo * t} ${largo}`} />}
              </g>;
            })}
            {f >= VIAJE + 30 && <><circle cx={BA[0]} cy={BA[1]} r={7 * lin(f, VIAJE + 30, VIAJE + 40, 0, 1, out)} fill={P.tinta} />
              <text x={BA[0] + 14} y={BA[1] + 5} fill={P.tinta} fontFamily="Inter" fontWeight={700} fontSize={13} opacity={lin(f, VIAJE + 40, VIAJE + 50)}>BUENOS AIRES</text></>}
          </g>
        </svg>
      </div>
      <En a={0} b={O0 + 2}><Titulo a="¿De dónde viene" b="tu café?" desde={-14} hasta={O0 - 8} top={300} size={100} /></En>
      {ORIG.map((o, i) => {
        const s = O0 + i * DO;
        return <En key={i} a={s} b={s + DO}>
          <Etiqueta texto={`ORIGEN 0${i + 1} · ${o.ll[1] > 0 ? o.ll[1] + '° N' : -o.ll[1] + '° S'}`} desde={s + 4} hasta={s + DO - 10} top={250} color={P.acento} />
          <Titulo a={o.n} b={o.d} desde={s + 6} hasta={s + DO - 10} top={300} size={78} />
        </En>;
      })}
      <En a={VIAJE} b={FIN}><Titulo a="Y viaja miles de kilómetros" b="hasta tu taza." desde={VIAJE + 4} hasta={FIN - 10} top={300} size={74} /></En>
      <Cierre desde={FIN} a="Ahora ya sabés" b="de dónde viene." cta="Mandáselo al que dice que todo café es igual" top={600} ctaTop={1020} />
    </Marco>);
};
