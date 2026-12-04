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
 dict(id='sp-chat', top="IShowSpeed: \"Chat is my family\"", emo='1f4af',
  segs=[[243760, 246700], [230740, 265780]],
  green=[fw('family', 243000, 245000), fw('relationship', 250000, 253000), fw('homies', 264000, 266000)], red=[], strobe=[1],
  fx=[], colors={'family.': Y, 'chat.': C, 'chat': C, '13.': Y, 'streaming,': C, 'relationship': G, 'true': G, 'homies.': Y, 'fans.': G, 'connect': G, 'camera.': C}),
 dict(id='sp-grind', top="IShowSpeed's longest break from streaming? One month", emo='1f62e',
  segs=[[488540, 491500], [394160, 411320], [482020, 496300]],
  green=[fw('one', 490000, 491200), fw('disciplined', 399000, 400300), fw('setup', 409000, 411000), fw('13', 494900, 495400)], red=[], strobe=[1, 2],
  fx=[], colors={'disciplined.': Y, 'every': C, 'day,': C, 'day.': C, 'Gatlinburg': G, 'family': G, 'setup': Y, 'month': Y, 'one': Y, 'career.': G, '13': C, 'crazy.': G}),
 dict(id='sp-boxes', top="IShowSpeed's 3 boxes before he says yes to a deal", emo='1f440',
  segs=[[2158720, 2160420], [2151900, 2183080], [2194180, 2202540]],
  green=[fw('three', 2159000, 2160400), fw('fit', 2165000, 2167200), fw('sustainable', 2176000, 2178200), fw('mistakes', 2201200, 2202600)], red=[], strobe=[1, 2],
  fx=[], colors={'three': Y, 'boxes.': Y, 'fit': G, 'fans': C, 'love': G, 'fake.': Y, 'sustainable?': G, 'lasting?': G, 'mistakes.': Y, 'opportunities': C}),
 dict(id='sp-fear', top="IShowSpeed on failing streams and why he's not scared", emo='1f525',
  segs=[[3254520, 3258500], [3223360, 3258500]],
  green=[fw('scared', 3255000, 3256500), fw('persistent', 3230600, 3231500), fw('failing', 3243000, 3245000)], red=[], strobe=[1],
  fx=[], colors={'scared': Y, 'consistent.': G, 'persistent.': G, 'successful': G, 'years.': C, 'mental': Y, 'failing': Y, 'streams.': C, 'going': G, 'life': C, 'concerned': C}),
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
