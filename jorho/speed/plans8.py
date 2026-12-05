import json, sys
D = sys.argv[1]
Y, C, G = '#F9FC35', '#21F5E6', '#58EE28'
W = [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in json.load(open(D + '/sp.json'))]
L = json.load(open(D + '/shots.json'))  # camera-angle cluster per 0.5 s
# crop centre per angle (source 1920x1080): speaker's face x, zoom, face y
CAM = {0: (810, 1.0, 330), 2: (1150, 1.0, 330), 3: (860, 1.0, 330), 4: (1060, 1.0, 330), 5: (1450, 1.0, 480), 6: (860, 1.0, 330),
       7: (730, 1.0, 330), 8: (860, 1.0, 330), 9: (960, 1.0, 330), 10: (810, 1.0, 330), 12: (860, 1.0, 330), 13: (860, 1.0, 330)}
BAD = {1, 11}  # sponsor/ad angles
fix = {'Darren': 'Darren', 'balloon': 'Balun'}
def fw(word, a, b):
    for x in W:
        if a <= x['startMs'] < b and x['text'].lower().strip('.,!?$').startswith(word): return x['startMs']
    raise SystemExit('no word ' + word)
P = [
 dict(id='sp-cost', top="What fame really costs IShowSpeed", emo='1f62d',
  segs=[[1108340, 1112640], [1076900, 1082400], [1083060, 1095920], [1151200, 1170140], [1171720, 1177740]],
  green=[fw('anywhere', 1110200, 1110300), fw('gum', 1087200, 1087400), fw('mirror', 1169500, 1169600), fw('lonely', 1174900, 1175100)], red=[], strobe=[1, 3],
  fx=[], colors={'anywhere': Y, 'earth': Y, 'cost': Y, 'regular': Y, 'gum': Y, 'mall': Y, 'restaurant': Y, 'lonely': Y, 'millions': Y, 'hotel': Y, 'mirror': Y, 'whoa': Y, 'human': Y}),
 dict(id='sp-cars', top="IShowSpeed has only bought two cars in his whole career", emo='1f4b0',
  segs=[[2337520, 2340980], [2300800, 2307300], [2314500, 2318980], [2332980, 2358260], [2364960, 2368340]],
  green=[fw('two', 2339600, 2339700), fw('six', 2306500, 2306700), fw('pc', 2316200, 2316300), fw('invest', 2352300, 2352500), fw('world', 2368000, 2368200)], red=[], strobe=[1, 3],
  fx=[], colors={'two': Y, 'cars': Y, 'six': Y, 'figures': Y, '15': Y, 'PC': Y, 'investing': Y, 'invest': Y, 'tours': Y, 'content': Y, 'career': Y, 'world': Y}),
]
def snap(segs):
    ws = sorted(x['startMs'] for x in W); o = []
    for a, b in segs:
        ins = [t for t in ws if a - 60 <= t < b]
        if ins:
            a = min(a, ins[0] - 90); last = ins[-1]; nx = [t for t in ws if t > last]
            b = max(b, last + min(650, (nx[0] - last if nx else 900) - 60))
        o.append([a, b])
    return o
Mu = [('interstellar-piano.mp3', 60000), ('midnight-club.mp3', 60000), ('experience-einaudi.mp3', 60000), ('Investigations.mp3', 40000)]
out = []
for i, p in enumerate(P):
    sg = snap(p['segs'])
    for t in p['green'] + p['red']:
        assert any(a <= t < b for a, b in sg), (p['id'], t)
    cams = []; bad = []
    for si, (a, b) in enumerate(sg):
        last = None
        for t in range(a, b, 500):
            k = L[min(len(L) - 1, t // 500)]
            if k in BAD: bad.append(t); continue
            if k != last: q = CAM[k]; cams.append([si, max(0, t - a - 250) if t > a else 0, q[0], q[1], q[2]]); last = k
    out.append({'id': p['id'], 'src': 'b41/sp.mp4', 'segs': sg, 'top': p['top'], 'emo': p['emo'], 'words': W, 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': fix, 'colors': p['colors'], 'music': {'file': Mu[i][0], 'beat': Mu[i][1], 'level': 0.12},
                'wm': 'b41/aspire.png', 'cams': cams, 'fx': p['fx'], 'cuts': []})
    print(p['id'], round(sum(b - a for a, b in sg) / 1000, 1), 's', 'AD@', bad[:5])
import subprocess, numpy as np
def cut_near(t, win=700):
    a = max(0, t - win); n = 2 * win
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a / 1000), '-i', D + '/dl/speed.mp4', '-t', str(n / 1000), '-vf', 'fps=25,scale=64:36', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, 36, 64).astype(np.float32)
    d = np.abs(np.diff(F, axis=0)).mean(axis=(1, 2))
    i = int(d.argmax())
    return a + (i + 1) * 40 if d[i] > 18 else t
for o in out:
    for c in o['cams']:
        if c[1] > 0:
            a, b = o['segs'][c[0]]; src = a + c[1]
            c[1] = max(0, min(b - a - 40, cut_near(src) - a))
    d = {}
    for c in o['cams']: d[(c[0], c[1])] = c
    o['cams'] = sorted(d.values(), key=lambda c: (c[0], c[1]))
    print('snapped', o['id'], [(c[0], c[1]) for c in o['cams']][:8])
json.dump(out, open(sys.argv[2], 'w'))
