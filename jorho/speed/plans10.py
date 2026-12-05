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
def mk(id, top, emo, segs, keys, strobe, hi):
    return dict(id=id, top=top, emo=emo, segs=segs, green=[fw(k, a, b) for k, (a, b) in zip(keys, segs)], red=[], strobe=strobe, fx=[], colors={h: Y for h in hi})
P = [
 mk('sp-explorer', "IShowSpeed's formula: \"I'm an explorer\"", '1f4af',
   [[1280880, 1283620], [1253520, 1267560], [1268020, 1303640]], ['explorer', 'formula', 'curiosity'], [1, 2],
   ['explorer', 'curiosity', 'formula', 'foundation', 'Harvard', 'course', 'travel', 'sports', 'anime', 'games', 'energy', 'better']),
 mk('sp-tv', "IShowSpeed on why people don't watch traditional TV", '1f440',
   [[1327260, 1331700], [1303800, 1334060], [1657200, 1671540]], ['traditional', 'million', 'traditional'], [1, 2],
   ['traditional', 'television', 'TV', 'million', 'Indonesia', 'audience', 'connected', 'society', 'genuine', 'raw', 'offer']),
 mk('sp-core', "IShowSpeed: focus on your core fans and it spreads", '1f525',
   [[1569960, 1576780], [1560800, 1589180], [1589820, 1596000]], ['pours', 'core', 'business'], [1, 2],
   ['core', 'pours', 'buckets', 'bucket', 'fans', 'everyone', 'spreads', 'business', 'smart', 'growth']),
 mk('sp-hours', "How many hours IShowSpeed used to stream", '1f62e',
   [[1887280, 1889380], [1881740, 1906840], [1914580, 1934240]], ['six', 'every', 'two'], [1, 2],
   ['six', 'week', 'every', 'day', 'hours', 'seven', 'casual', 'modes', 'reach', 'planning', 'Fortnite', 'FIFA']),
 mk('sp-goal', "IShowSpeed's next goal: 100 million on YouTube", '1f92f',
   [[2074300, 2078240], [1978160, 1997780], [2056900, 2082300]], ['40', '100', 'ceo'], [1, 2],
   ['100', 'million', 'YouTube', 'dream', 'goal', 'creator', 'CEO', '40', '50', 'subs', 'gold', 'medal']),
 mk('sp-growth', 'IShowSpeed: "I love the seed of growth in me"', '1f4af',
   [[2212940, 2217680], [2198960, 2223020], [2237380, 2245560], [2258440, 2275020]], ['seed', 'mistakes', 'lot', 'teenager'], [1, 3],
   ['seed', 'growth', 'mistakes', 'grown', 'travel', 'team', 'learned', 'teenager', 'enjoy', 'love', 'greatest', 'honest']),
 mk('sp-best', "What IShowSpeed wants from the next 10 years", '1f525',
   [[3298120, 3301600], [3258960, 3293400]], ['best', 'talent'], [1],
   ['best', 'talent', 'everything', 'mind', 'body', 'creativity', 'world', 'touched', 'thoughts', '10', 'years']),
 mk('sp-book', "The book that changed how IShowSpeed thinks", '1f62e',
   [[3525860, 3529920], [3492360, 3498760], [3503160, 3529920]], ['better', 'anime', 'two'], [1, 2],
   ['better', 'life', 'anime', 'book', 'two', 'system', 'cognitive', 'automatic', 'thinking', 'habit']),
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
                'strobeSegs': p['strobe'], 'fix': fix, 'colors': p['colors'], 'music': {'file': Mu[i % len(Mu)][0], 'beat': Mu[i % len(Mu)][1], 'level': 0.12},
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
