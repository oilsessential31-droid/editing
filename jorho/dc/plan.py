# Double Coverage x David Benavidez: one clip, loud sfx
import json, sys, subprocess, numpy as np
D = sys.argv[1]; out_path = sys.argv[2]
Y = '#F9FC35'
RAW = json.load(open(D + '/db.json'))
W = [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in RAW]
END = {int(x['s'] * 1000): int(x['e'] * 1000) for x in RAW}
FIX = {'ganati': 'Gennady', 'galovkin': 'Golovkin', 'galovkin,': 'Golovkin,', 'firearm': '', 'dave': 'David', 'ventivides': 'Benavidez', 'usik': 'Usyk', 'gaming': '', 'alley': '', 'fuck': 'F**K'}
for w in W:
    k = w['text'].lower()
    if k in FIX: w['text'] = FIX[k]
L = json.load(open(D + '/shots.json'))
CAM = {0: (1020, 1.0, 340), 3: (940, 1.0, 360), 1: (920, 1.0, 300), 2: (900, 1.0, 340), 4: (820, 1.0, 300), 5: (940, 1.0, 300),
       7: (940, 1.0, 280), 9: (840, 1.0, 300), 10: (780, 1.0, 230), 12: (960, 1.0, 220), 8: (960, 1.0, 540)}
BAD = {6, 11, 13}
def fw(word, a, b):
    for x in W:
        if a <= x['startMs'] < b and x['text'].lower().strip('.,!?$').startswith(word): return x['startMs']
    raise SystemExit('no word ' + word)
def snap(segs):
    ws = sorted(x['startMs'] for x in W); o = []
    for a, b in segs:
        ins = [t for t in ws if a - 60 <= t < b]
        if ins:
            a = min(a, ins[0] - 90); last = ins[-1]; nx = [t for t in ws if t > last]
            b = max(b, last + min(650, (nx[0] - last if nx else 900) - 60))
        o.append([a, b])
    return o
def cut_near(t, win=700):
    a = max(0, t - win); n = 2 * win
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a / 1000), '-i', D + '/dl/db.mp4', '-t', str(n / 1000), '-vf', 'fps=25,scale=64:36', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, 36, 64).astype(np.float32)
    d = np.abs(np.diff(F, axis=0)).mean(axis=(1, 2)); i = int(d.argmax())
    return a + (i + 1) * 40 if d[i] > 18 else t
P = [dict(id='dc-ggg', top="The fact that it wasn't even the *punches* that he was afraid of", emo='1f62d', size=50,
  segs=[[1361720, 1364600], [1318300, 1335900], [1356700, 1365200], [1394620, 1419100]],
  keys=['power', 'kill', 'power', 'scared'], strobe=[1, 2, 3],
  hi=['death', 'kill', 'Golovkin', 'Gennady', '15', 'power', '16', 'ounce', 'gloves', 'insane', 'scared', 'dad', 'die', 'knocked', 'perfect', 'sparring', 'level'],
  fx=[('meme-orch', None, 1, 0.4), ('vine-boom', 1334650, 1, 0.45), ('meme-impact', 1364600, 2, 0.4),
      ('anime-wow', 'insane', 2, 0.45), ('heartbeat-loud', 'tighten', 3, 0.25), ('record-scratch', 'secret', 3, 0.4), ('meme-bonk', 'ass', 3, 0.45),
      ('spongebob-boowomp', 1418900, 3, 0.35)],
  music=('dc-eclipser.mp3', 30000, 0.15))]
P.append(dict(id='dc-heavy', top='Bro really said *"I guess I gotta go up"*', emo='1f62d',
  segs=[[866580, 875700], [842240, 866400], [875700, 886700]],
  keys=['tyson', 'tyson', 'usyk'], strobe=[1, 2],
  hi=['heavyweight', 'Fury', 'Tyson', 'Usyk', 'Joshua', 'Anthony', 'three', 'rounds', 'respect', 'funny', 'huh', 'up', 'future', 'decision', 'work'],
  fx=[('rev-whoosh', None, 1, 0.4), ('meme-shutter', 845900, 1, 0.4), ('meme-impact', 852300, 1, 0.45), ('huh-cat', 872450, 0, 0.4),
      ('vine-boom', 875150, 0, 0.45), ('mg-boom', 886900, 2, 0.4)] + [('jorho-swish', t, 0, 0.45) for t in (869950, 870850, 843250, 850300, 860250, 879400)],
  cuts=[('dc_fury.png', 869950, 870850), ('dc_usyk.png', 870850, 872600), ('dc_fury.png', 843250, 848200), ('dc_aj.png', 850300, 852400),
        ('dc_fury.png', 860250, 866200), ('dc_usyk.png', 879400, 881700)],
  music=('dc-midnight.mp3', 30000, 0.14)))
POST = {'meme-dundun', 'vine-boom', 'meme-impact', 'anime-wow', 'meme-bonk', 'spongebob-boowomp', 'record-scratch'}
out = []
for p in P:
    sg = snap(p['segs'])
    green = [fw(k, a, b) for k, (a, b) in zip(p['keys'], sg)]
    fx = []
    for f, k, si, v in p['fx']:
        a, b = sg[si]; t = a + 80 if k is None else k if isinstance(k, int) else (END[fw(k, a, b)] + 60 if f in POST else fw(k, a, b))
        fx.append([f, t, v])
    cams = []; bad = []
    for si, (a, b) in enumerate(sg):
        last = None
        for t in range(a, b, 500):
            k = L[min(len(L) - 1, t // 500)]
            if k in BAD: bad.append(t); continue
            if k != last: q = CAM[k]; cams.append([si, max(0, t - a - 250) if t > a else 0, q[0], q[1], q[2]]); last = k
    for c in cams:
        if c[1] > 0:
            a, b = sg[c[0]]; c[1] = max(0, min(b - a - 40, cut_near(a + c[1]) - a))
    d = {(c[0], c[1]): c for c in cams}; cams = sorted(d.values(), key=lambda c: (c[0], c[1]))
    f, beat, lvl = p['music']
    out.append({'id': p['id'], 'src': 'dc/db.mp4', 'segs': sg, 'top': p['top'], 'emo': p['emo'], 'words': W, 'green': green, 'red': [],
                'strobeSegs': p['strobe'], 'fix': {}, 'colors': {h: Y for h in p['hi']}, 'music': {'file': f, 'beat': beat, 'level': lvl},
                'cuts': [{'file': f, 'at': x, 'to': y, 'x': 650, 'h': 430, 'b': 140} for f, x, y in p.get('cuts', [])], 'wm': 'dc/wmfull.png', 'wmFull': True, 'light': True, 'topSize': p.get('size', 58), 'cams': cams, 'fx': fx, 'caps': 'a7', 'wordY': 1400, 'loud': True})
    print(p['id'], round(sum(b - a for a, b in sg) / 1000, 1), 's AD@', bad[:5], 'fx', fx)
json.dump(out, open(out_path, 'w'))
