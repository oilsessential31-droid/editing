// podcast vertical edit (jynx format without the game split): white title bar, one speaker pane, word captions,
// typed *action* lines with a keyboard sound, emoji pops, the show watermark, and a frozen end slam on the music peak
import React from 'react';
import {AbsoluteFill, Audio, Freeze, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {loadFont} from '@remotion/fonts';
import plans from './plans.json';

const FPS = 30;
const MONT = 'Mont';
loadFont({family: MONT, url: staticFile('fonts/mont.woff2'), weight: '100 900', style: 'normal'});
loadFont({family: MONT, url: staticFile('fonts/monti.woff2'), weight: '100 900', style: 'italic'});
type Box = [number, number, number]; // source cx, cy, width (1920x1080); height follows the pane aspect
type P = {id: string; src: string; title: string; segs: [number, number, number?, number?][]; words: {text: string; startMs: number}[];
  crops: [number, number, number, number, number][]; // src t0, t1, cx, cy, w
  acts?: {at: number; text: string; dur?: number}[]; blurs?: [number, number, number, number, number, number][]; pops?: {at: number; emo: string}[]; wm: string;
  end: {text: string; emo?: string[]; face: Box; still: string};
  music: {file: string; beat: number; level: number; dropAt: number; dropLevel: number; startAt?: number; muteLevel?: number; steps?: [number, number, number?][]}};
const f = (ms: number) => Math.round((ms / 1000) * FPS);
const cl = (x: number) => Math.max(0, Math.min(1, x));
const ease = (x: number) => 1 - Math.pow(1 - cl(x), 3);
const TB = 210, VH = 1920 - TB;

const timeline = (segs: [number, number, number?, number?][]) => {
  const segOut: number[] = []; let t = 0;
  for (const s of segs) { segOut.push(t); t += s[1] - s[0] + (s[2] ?? 0); }
  const out = (src: number) => { const i = segs.findIndex(([a, b]) => src >= a && src < b); return i < 0 ? -1 : segOut[i] + src - segs[i][0]; };
  return {segOut, total: t, out};
};
const pane = (b: Box, w: number, h: number, zoom = 1) => {
  const k = (w / b[2]) * zoom;
  return {position: 'absolute' as const, width: 1920 * k, height: 1080 * k, left: w / 2 - b[0] * k, top: h / 2 - b[1] * k, filter: 'contrast(1.06) saturate(1.12)'};
};

type Look = {italic: boolean; fill: string; glow: string; stroke?: string};
const sh = (dx: number, dy: number, b: number, c: string) => `drop-shadow(${dx}px ${dy}px ${b}px ${c})`;
const LOOK: Record<string, Look> = {
  yellow: {fill: '#fefc8a', italic: false, glow: [sh(0, 0, 8, '#a8c000'), sh(0, 0, 14, '#625b00'), sh(6, 7, 5, '#2a1800')].join(' ')},
  pink: {fill: '#fd0ae8', italic: true, glow: [sh(0, 0, 5, '#a60083'), sh(0, 0, 10, '#ff00e6'), sh(5, 6, 4, '#1a0010')].join(' ')},
  cyan: {fill: '#12f0fd', italic: true, glow: [sh(0, 0, 3, '#00a997'), sh(0, 0, 10, '#006f6b'), sh(5, 6, 4, '#00000f')].join(' ')},
  white: {fill: '#ffffff', italic: false, glow: [sh(0, 0, 10, 'rgba(255,255,255,0.5)'), sh(4, 6, 4, '#000000')].join(' ')},
  accent: {fill: '#fefb00', italic: false, glow: [sh(0, 0, 10, 'rgba(253,242,8,0.6)'), sh(4, 6, 4, '#000000')].join(' ')},
  gold: {fill: '#fffd72', italic: false, glow: [sh(0, 0, 3.4, '#ff8814'), sh(0, 0, 18, '#ff2d04'), sh(0, 0, 23, '#ac0000'), sh(6, 6, 4, '#3f0807')].join(' ')},
};
const Word = ({t, look, size, op = 1}: {t: string; look: Look; size: number; op?: number}) =>
  <span style={{display: 'inline-block', fontFamily: MONT, fontWeight: 900, fontStyle: look.italic ? 'italic' : 'normal', fontSize: size,
    letterSpacing: '0.04em', lineHeight: 1.18, opacity: op, filter: look.glow, padding: '0 0.1em', color: look.fill,
    WebkitTextStroke: '2px rgba(0,0,0,0.85)', paintOrder: 'stroke fill'}}>{t}</span>;
const phrases = (ws: {text: string; at: number}[]) => {
  const out: {w: {text: string; at: number}[]; at: number; end: number}[] = []; let cur: {text: string; at: number}[] = [];
  ws.forEach((w, k) => {
    const gap = k > 0 ? w.at - ws[k - 1].at : 0; const len = cur.map((x) => x.text).join(' ').length + 1 + w.text.length;
    if (cur.length && (cur.length >= 3 || len > 15 || gap > 650)) { out.push({w: cur, at: cur[0].at, end: w.at}); cur = []; }
    cur.push(w);
  });
  if (cur.length) out.push({w: cur, at: cur[0].at, end: cur[cur.length - 1].at + 700});
  return out;
};
const ROT = ['yellow', 'pink', 'cyan', 'white'];
const Caption = ({ph, i, o, top}: {ph: {w: {text: string; at: number}[]; at: number}; i: number; o: number; top: number}) => {
  const kind = ROT[i % ROT.length]; const k = o - ph.at;
  const pop = k < 90 ? 0.85 + 0.15 * ease(k / 90) : 1;
  return <div style={{position: 'absolute', top, width: 1080, textAlign: 'center', transform: `scale(${pop})`}}>
    {ph.w.map((w, wi) => <Word key={wi} t={w.text} size={76} op={cl((o - w.at) / 80)}
      look={kind === 'white' ? (wi === ph.w.length - 1 && ph.w.length > 1 ? LOOK.accent : LOOK.white) : LOOK[kind]} />)}
  </div>;
};
const Emo = ({t, size}: {t: string; size: number}) => <>{t.split(/(\[[0-9a-f-]+\])/).map((x, i) => x.startsWith('[')
  ? <Img key={i} src={staticFile(`emoji-ios/${x.slice(1, -1)}.png`)} style={{width: size, height: size, verticalAlign: `-${size * 0.18}px`, margin: '0 2px'}} /> : x)}</>;

const Edit = ({p}: {p: P}) => {
  const frame = useCurrentFrame(); const o = (frame / FPS) * 1000;
  const tl = timeline(p.segs);
  const si = Math.max(0, tl.segOut.reduce((a, t, i) => (o >= t ? i : a), 0));
  const [sa, sb] = p.segs[si];
  const padK = o - tl.segOut[si] - (sb - sa);
  const ending = padK >= 0 && si === p.segs.length - 1;
  const src = sa + Math.min(o - tl.segOut[si], sb - sa - 1);
  const c = p.crops.find((q) => src >= q[0] && src < q[1]) ?? p.crops[0];
  const shot = Math.max(c[0], sa);
  const hold = padK >= 0 && !ending; // mid-video freeze (build before the drop)
  const zoom = (1 + 0.05 * cl((src - shot) / 5000)) * (hold ? 1 + 0.12 * ease(padK / 900) : 1);
  const ws = p.segs.flatMap(([a, b, , mu], i) => p.words.filter((w) => !mu && w.text && w.startMs >= a && w.startMs < b)
    .map((w) => ({text: w.text.replace(/[.,!?]+$/g, '').toUpperCase(), at: tl.segOut[i] + w.startMs - a})));
  const ph = phrases(ws);
  const segOf = (t: number) => tl.segOut.filter((s) => t >= s).length - 1;
  const pi = ending ? -1 : ph.findIndex((q, j) => o >= q.at && o < Math.min(Math.max(q.end, q.at + 400), q.at + 1800) && segOf(q.at) === si && !(ph[j + 1] && o >= ph[j + 1].at));
  const acts = (p.acts ?? []).map((a) => ({...a, t: tl.out(a.at), dur: a.dur ?? 1700})).filter((a) => a.t >= 0);
  const act = acts.find((a) => o >= a.t && o < a.t + a.dur);
  const pops = (p.pops ?? []).map((q) => ({...q, t: tl.out(q.at)})).filter((q) => q.t >= 0);
  const ek = ending ? padK : 0;
  const shake = ending ? (Math.sin(frame * 2.3) * 10 + Math.sin(frame * 3.7) * 5) * Math.max(0, 1 - ek / 260) : 0;
  const capTop = TB + VH - 560;
  return <AbsoluteFill style={{background: 'black', overflow: 'hidden'}}>
    <div style={{position: 'absolute', top: TB, width: 1080, height: VH, overflow: 'hidden', transform: `translate(${shake}px, ${shake * 0.6}px)`}}>
      {!ending && p.segs.map(([a, b], i) => <Sequence key={i} from={f(tl.segOut[i])} durationInFrames={f(b - a)}>
        <OffthreadVideo src={staticFile(p.src)} trimBefore={f(a)} volume={p.segs[i][3] ? 0 : 1} style={pane([c[2], c[3], c[4]], 1080, VH, zoom)} />
      </Sequence>)}
      {hold && <Freeze frame={0}><OffthreadVideo src={staticFile(p.src)} trimBefore={f(sb) - 1} muted style={{...pane([c[2], c[3], c[4]], 1080, VH, zoom), filter: 'contrast(1.12) saturate(0.6) brightness(0.85)'}} /></Freeze>}
      {(p.blurs ?? []).filter((q) => src >= q[0] && src < q[1]).map((q, i) => { const b = ending ? p.end.face : [c[2], c[3], c[4]];
        const k = (1080 / b[2]) * (ending ? 1.1 + 0.1 * (1 - cl(ek / 160)) : zoom);
        return <div key={'b' + i} style={{position: 'absolute', left: 540 - b[0] * k + q[2] * k, top: VH / 2 - b[1] * k + q[3] * k, width: q[4] * k, height: q[5] * k, zIndex: 2,
          backdropFilter: 'blur(22px)', WebkitBackdropFilter: 'blur(22px)', borderRadius: 18}} />; })}
      {ending && <>
        <Img src={staticFile(p.end.still)} style={{...pane(p.end.face, 1080, VH, 1.1 + 0.1 * (1 - cl(ek / 160))), filter: 'contrast(1.12) saturate(1.25)'}} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 50%, rgba(0,0,0,0.55) 100%)'}} />
        <AbsoluteFill style={{background: 'white', opacity: 0.85 * (1 - cl(ek / 140))}} />
      </>}
    </div>
    <Img src={staticFile(p.wm)} style={{position: 'absolute', left: 1080 - 330, top: TB + 28, width: 300, opacity: 0.92, filter: 'drop-shadow(0 1px 3px rgba(255,255,255,0.6))'}} />
    {p.music.steps && o >= p.music.dropAt && o < p.music.dropAt + 200 && <AbsoluteFill style={{background: 'white', opacity: 0.75 * (1 - (o - p.music.dropAt) / 200)}} />}
    {pi >= 0 && <Caption ph={ph[pi]} i={pi} o={o} top={capTop} />}
    {act && (() => { const k = o - act.t; const n = Math.min(act.text.length, Math.floor(k / 45) + 1);
      return <div style={{position: 'absolute', top: capTop - 120, width: 1080, textAlign: 'center', opacity: cl((act.t + act.dur - o) / 150)}}>
        <Word t={act.text.slice(0, n)} look={LOOK.gold} size={54} /></div>; })()}
    {pops.map((q, i) => { const d = o - q.t; if (d < 0 || d > 1100) return null;
      const sc = d < 140 ? 1.3 * ease(d / 140) : 1.3 - 0.3 * cl((d - 140) / 160);
      return <Img key={'p' + i} src={staticFile(`emoji-ios/${q.emo}.png`)} style={{position: 'absolute', left: 540 - 95, top: capTop + 150 - d * 0.05, width: 190, height: 190,
        opacity: cl((1100 - d) / 200), transform: `scale(${sc}) rotate(${Math.sin(d / 90) * 10 * Math.exp(-d / 500)}deg)`, filter: 'drop-shadow(0 6px 10px rgba(0,0,0,0.6))'}} />; })}
    {ending && <div style={{position: 'absolute', top: TB + 980, width: 1080, textAlign: 'center',
      transform: `translate(${shake * 0.5}px, 0px) scale(${1.35 - 0.35 * cl(ek / 160)}) scaleY(${1 + 0.35 * (1 - cl(ek / 220))})`,
      filter: `blur(${4 * (1 - cl(ek / 220))}px)`, opacity: cl(ek / 70)}}>
      {p.end.emo && <div style={{marginBottom: 6}}>{p.end.emo.map((e, i) => <Img key={i} src={staticFile(`emoji-ios/${e}.png`)} style={{width: 110, height: 110, margin: '0 6px',
        transform: `scale(${cl((ek - 90 - i * 80) / 140) * (1 + 0.15 * Math.max(0, 1 - (ek - 90 - i * 80) / 300))})`}} />)}</div>}
      <div style={{padding: '0 40px'}}><Word t={p.end.text} look={LOOK.gold} size={58} /></div>
    </div>}
    <div style={{position: 'absolute', top: 0, height: TB, width: 1080, background: 'white', display: 'flex', alignItems: 'flex-end', justifyContent: 'center', paddingBottom: 20, boxSizing: 'border-box'}}>
      <div style={{fontFamily: MONT, fontWeight: 800, fontStyle: 'italic', fontSize: 50, lineHeight: 1.12, color: '#111', textAlign: 'center', padding: '0 50px', textTransform: 'uppercase'}}>
        <Emo t={p.title} size={50} /></div>
    </div>
    <Sequence from={f(p.music.startAt ?? 0)}>
      <Audio src={staticFile(p.music.file)} trimBefore={f(p.music.beat)} volume={(fr) => { const t = (fr / FPS) * 1000 + (p.music.startAt ?? 0); const m = p.music;
        const mi = tl.segOut.filter((x) => t >= x).length - 1; const muted = !!(p.segs[mi] && p.segs[mi][3]) && t < tl.segOut[mi] + p.segs[mi][1] - p.segs[mi][0];
        if (m.steps) { let v = m.steps[0][1];
          m.steps.forEach(([at, lv, ramp], k) => { if (t >= at) v = lv; else if (ramp && k > 0 && t >= m.steps![k - 1][0]) { const [a0, l0] = m.steps![k - 1]; v = l0 + (lv - l0) * (t - a0) / (at - a0); } });
          return v * Math.min(1, fr / 12) * Math.min(1, (tl.total - t) / 300); }
        return (t >= m.dropAt ? m.dropLevel : t >= m.dropAt - 300 ? m.level * 0.4 : muted ? (m.muteLevel ?? 0.5) : m.level * Math.min(1, fr / 12)) * Math.min(1, (tl.total - t) / 300); }} />
    </Sequence>
    {acts.map((a, i) => <Sequence key={'k' + i} from={f(a.t)} durationInFrames={Math.max(1, f(Math.min(a.dur - 300, a.text.length * 45 + 150)))}><Audio src={staticFile('sfx/typing.wav')} volume={0.5} /></Sequence>)}
    {pops.map((q, i) => <Sequence key={'s' + i} from={f(q.t)} durationInFrames={10}><Audio src={staticFile('sfx/pop.wav')} volume={0.45} /></Sequence>)}
  </AbsoluteFill>;
};

export const RTR = (plans as unknown as P[]).map((p) => {
  const total = timeline(p.segs).total;
  return {id: 'RTR-' + p.id, component: () => <Edit p={p} />, durationInFrames: f(total), fps: FPS, width: 1080, height: 1920};
});
