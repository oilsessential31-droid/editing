import React from 'react';
import {Composition} from 'remotion';
import {RTR} from './rtr';
export const Root = () => <>{RTR.map((c) => <Composition key={c.id} {...c} />)}</>;
