// streamer split edit: face cam on top, gameplay below, word captions on the seam, typed *action* lines with a
// keyboard sound, and an end slam on a zoomed face freeze where the phonk drop lands
import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {FPS, Music, SfxTrack, sfx, timeline} from '../e3/kit';
import {MONT} from '../e3/bars';
import {Caption, LOOK, Word, phrases} from './deag';
import plans from '../plans/jynx/plans.json';

type Box = [number, number, number]; // source cx, cy, width (1920x1080 px); height follows the pane's aspect
type JX = {id: string; src: string; fz: string; title: string; segs: [number, number, number?][]; words: {text: string; startMs: number}[];
  face: Box; game: [number, number, number, number, number, number?][]; // src t0, t1, cx, cy, width, optional shift (ms) to show other stream footage
  acts?: {at: number; text: string; dur?: number}[]; pops?: {at: number; emo: string}[];
  end: {text: string; emo?: string[]; face: Box; clip?: [number, number]; still?: string}; music: {file: string; beat: number; level: number; dropAt: number; dropLevel: number; startAt?: number}};
const f = (ms: number) => Math.round((ms / 1000) * FPS);
const cl = (x: number) => Math.max(0, Math.min(1, x));
const ease = (x: number) => 1 - Math.pow(1 - cl(x), 3);
const TB = 210, FH = 760, GH = 1920 - TB - FH; // title bar, face pane, game pane

const Emo = ({t, size}: {t: string; size: number}) => <>{t.split(/(\[[0-9a-f-]+\])/).map((x, i) => x.startsWith('[')
  ? <Img key={i} src={staticFile(`emoji-ios/${x.slice(1, -1)}.png`)} style={{width: size, height: size, verticalAlign: `-${size * 0.18}px`, margin: '0 2px'}} /> : x)}</>;

// one source frame shown through a pane: box b (source px) fills the pane width
const pane = (b: Box, w: number, h: number, zoom = 1) => {
  const k = (w / b[2]) * zoom;
  return {position: 'absolute' as const, width: 1920 * k, height: 1080 * k, left: w / 2 - b[0] * k, top: h / 2 - b[1] * k,
    filter: 'contrast(1.08) saturate(1.15)'};
};

const Jynx = ({p}: {p: JX}) => {
  const frame = useCurrentFrame();
  const o = (frame / FPS) * 1000;
  const tl = timeline(p.segs as never);
  const si = Math.max(0, tl.segOut.reduce((a, t, i) => (o >= t ? i : a), 0));
  const [sa, sb] = p.segs[si];
  const padK = o - tl.segOut[si] - (sb - sa);
  const last = si === p.segs.length - 1;
  const ending = padK >= 0 && last;
  const src = tl.srcAt(o);
  const g = p.game.find((q) => src >= q[0] && src < q[1]) ?? p.game[0];
  const shot = Math.max(g[0], sa);
  const gz = 1 + 0.06 * cl((src - shot) / 5000);
  // per seg, so a line used in both the hook and the flashback gets captions in both
  const ws = p.segs.flatMap(([a, b], i) => p.words.filter((w) => w.text && w.startMs >= a && w.startMs < b)
    .map((w) => ({text: w.text.replace(/[.,!?]+$/g, '').toUpperCase(), at: tl.segOut[i] + w.startMs - a})));
  const ph = phrases(ws);
  const pi = padK >= 0 ? -1 : ph.findIndex((q, j) => o >= q.at && o < Math.min(Math.max(q.end, q.at + 400), q.at + 1800) && tl.segOut.filter((t) => q.at >= t).length - 1 === si && !(ph[j + 1] && o >= ph[j + 1].at));
  const acts = (p.acts ?? []).map((a) => ({...a, t: tl.out(a.at), dur: a.dur ?? 1700}));
  const act = acts.find((a) => o >= a.t && o < a.t + a.dur);
  const ek = ending ? padK : 0;
  const shake = ending ? (Math.sin(frame * 2.3) * 10 + Math.sin(frame * 3.7) * 5) * (p.end.still ? Math.max(0, 1 - ek / 260) : Math.max(0.3, 1 - ek / 600)) : 0;
  const pops = (p.pops ?? []).map((q) => ({...q, t: tl.out(q.at)}));
  const typing = acts.map((a) => sfx('keyboard-typing', a.t, 0.55, Math.min(a.dur - 300, a.text.length * 45 + 150)));
  return <AbsoluteFill style={{background: 'black', overflow: 'hidden'}}>
    {!ending && <>
      <div style={{position: 'absolute', top: TB, width: 1080, height: FH, overflow: 'hidden'}}>
        {p.segs.map(([a, b], i) => <Sequence key={i} from={f(tl.segOut[i])} durationInFrames={f(b - a)}>
          <OffthreadVideo muted src={staticFile(p.src)} trimBefore={f(a)} style={pane(p.face, 1080, FH)} />
        </Sequence>)}
        {padK >= 0 && <Img src={staticFile(`${p.fz}/${sb}.jpg`)} style={pane(p.face, 1080, FH)} />}
      </div>
      <div style={{position: 'absolute', top: TB + FH, width: 1080, height: GH, overflow: 'hidden'}}>
        {p.segs.map(([a, b], i) => { const sh = (p.game.find((q) => a >= q[0] && a < q[1]) ?? [])[5] ?? 0;
          return <Sequence key={i} from={f(tl.segOut[i])} durationInFrames={f(b - a)}>
            <OffthreadVideo muted src={staticFile(p.src)} trimBefore={f(a + sh)} style={pane([g[2], g[3], g[4]], 1080, GH, gz)} />
          </Sequence>; })}
        {padK >= 0 && <Img src={staticFile(`${p.fz}/${sb}.jpg`)} style={pane([g[2], g[3], g[4]], 1080, GH)} />}
      </div>
      <div style={{position: 'absolute', top: TB + FH - 3, width: 1080, height: 6, background: 'black'}} />
    </>}
    {ending && <div style={{position: 'absolute', top: TB, width: 1080, height: 1920 - TB, overflow: 'hidden',
      transform: `translate(${shake}px, ${shake * 0.6}px)`}}>
      {p.end.still ? <Img src={staticFile(p.end.still)} style={{...pane(p.end.face, 1080, 1920 - TB, 1.12 + 0.1 * (1 - cl(ek / 160))), filter: 'contrast(1.12) saturate(1.25)'}} />
        : p.end.clip
        ? <Sequence from={f(tl.segOut[si] + sb - sa)}><OffthreadVideo muted src={staticFile(p.src)} trimBefore={f(p.end.clip[0])} playbackRate={p.end.clip[1]}
            style={{...pane(p.end.face, 1080, 1920 - TB, 1.05 + 0.08 * (1 - cl(ek / 250)) + 0.2 * ease(ek / 2800)), filter: 'contrast(1.12) saturate(1.25)'}} /></Sequence>
        : <Img src={staticFile(`${p.fz}/${sb}.jpg`)} style={{...pane(p.end.face, 1080, 1920 - TB, 1.0 + 0.12 * ease(ek / 2200)), filter: 'contrast(1.1) saturate(1.2) blur(0.6px)'}} />}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 50%, rgba(0,0,0,0.55) 100%)'}} />
      <AbsoluteFill style={{background: 'white', opacity: 0.85 * (1 - cl(ek / 140))}} />
    </div>}
    {pi >= 0 && <Caption ph={ph[pi]} i={pi} o={o} top={TB + FH - 46} />}
    {act && (() => {
      const k = o - act.t;
      const n = Math.min(act.text.length, Math.floor(k / 45) + 1);
      return <div style={{position: 'absolute', top: TB + FH + 44, width: 1080, textAlign: 'center', opacity: cl((act.t + act.dur - o) / 150)}}>
        <Word t={act.text.slice(0, n)} look={LOOK.gold} size={52} />
      </div>;
    })()}
    {pops.map((q, i) => { const d = o - q.t; if (d < 0 || d > 1100) return null;
      const sc = d < 140 ? 1.3 * ease(d / 140) : 1.3 - 0.3 * cl((d - 140) / 160);
      return <Img key={'p' + i} src={staticFile(`emoji-ios/${q.emo}.png`)} style={{position: 'absolute', left: 540 - 95, top: TB + FH + 260 - d * 0.05, width: 190, height: 190,
        opacity: cl((1100 - d) / 200), transform: `scale(${sc}) rotate(${Math.sin(d / 90) * 10 * Math.exp(-d / 500)}deg)`, filter: 'drop-shadow(0 6px 10px rgba(0,0,0,0.6))'}} />; })}
    {ending && <div style={{position: 'absolute', top: TB + 860, width: 1080, textAlign: 'center',
      transform: `translate(${shake * 0.5}px, ${p.end.still ? 0 : Math.sin(ek / 380) * 6}px) scale(${(1.35 - 0.35 * cl(ek / 160))}) scaleY(${1 + 0.35 * (1 - cl(ek / 220))})`,
      filter: `blur(${4 * (1 - cl(ek / 220))}px)`, opacity: cl(ek / 70)}}>
      {p.end.emo && <div style={{marginBottom: 6}}>{p.end.emo.map((e, i) => <Img key={i} src={staticFile(`emoji-ios/${e}.png`)} style={{width: 110, height: 110, margin: '0 6px',
        transform: `scale(${cl((ek - 90 - i * 80) / 140) * (1 + 0.15 * Math.max(0, 1 - (ek - 90 - i * 80) / 300))})`}} />)}</div>}
      <Word t={p.end.text} look={LOOK.gold} size={64} />
    </div>}
    <div style={{position: 'absolute', top: 0, height: TB, width: 1080, background: 'white', display: 'flex', alignItems: 'flex-end', justifyContent: 'center', paddingBottom: 20, boxSizing: 'border-box'}}>
      <div style={{fontFamily: MONT, fontWeight: 800, fontStyle: 'italic', fontSize: 50, lineHeight: 1.12, color: '#111', textAlign: 'center', padding: '0 50px', textTransform: 'uppercase'}}>
        <Emo t={p.title} size={54} />
      </div>
    </div>
    {p.segs.map(([a, b], i) => <Sequence key={'a' + i} from={f(tl.segOut[i])} durationInFrames={f(b - a)}>
      <Audio src={staticFile(p.src)} trimBefore={f(a)} />
    </Sequence>)}
    <Sequence from={f(p.music.startAt ?? 0)}>
      <Music file={p.music.file} songFrom={p.music.beat} level={(u) => { const t = u + (p.music.startAt ?? 0);
        return (t >= p.music.dropAt ? p.music.dropLevel : t >= p.music.dropAt - 380 ? 0 : p.music.level * Math.min(1, (p.music.dropAt - 380 - t) / 60, u / 400)) * Math.min(1, (tl.total - t) / 250); }} />
    </Sequence>
    <SfxTrack list={[...typing, ...pops.map((q) => sfx('jorho-pop', q.t, 0.55)), ...tl.segOut.slice(1).map((t) => sfx('jorho-swish', t, 0.35))]} />
  </AbsoluteFill>;
};
export const JYNX = (plans as unknown as JX[]).map((p) => {
  const tl = timeline(p.segs as never);
  return [`JX-${p.id}`, () => <Jynx p={p} />, tl.total] as const;
});
