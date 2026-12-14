import React from 'react';
import { Composition } from 'remotion';
import { LaCuenta, DURACION } from './LaCuenta';
import { Cafeteros, DUR_CAFETEROS } from './Cafeteros';
import { Cajon, DUR_CAJON } from './Cajon';
import { Mananas, DUR_MANANAS } from './Mananas';
const V = { fps: 30, width: 1080, height: 1920 };
export const Root: React.FC = () => (<>
  <Composition id="LaCuenta" component={LaCuenta} durationInFrames={DURACION} {...V} />
  <Composition id="Cafeteros" component={Cafeteros} durationInFrames={DUR_CAFETEROS} {...V} />
  <Composition id="Cajon" component={Cajon} durationInFrames={DUR_CAJON} {...V} />
  <Composition id="Mananas" component={Mananas} durationInFrames={DUR_MANANAS} {...V} />
</>);
