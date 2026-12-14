import React from 'react';
import { Composition } from 'remotion';
import { LaCuenta, DURACION } from './LaCuenta';
export const Root: React.FC = () => (
  <Composition id="LaCuenta" component={LaCuenta} durationInFrames={DURACION} fps={30} width={1080} height={1920} />
);
