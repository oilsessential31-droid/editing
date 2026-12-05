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
 dict(id='sp-rules', top="IShowSpeed's rules for making it as a streamer", emo='1f4af',
  segs=[[1768040, 1773820], [1742300, 1749600], [1751520, 1789680]],
  green=[fw('speed', 1768100, 1768300), fw('discipline', 1757700, 1758000), fw('find', 1765800, 1765950), fw('comfortable', 1775500, 1775600)], red=[], strobe=[1, 2],
  fx=[], colors={'speed': Y, 'fastest': Y, 'alive': Y, 'bark': Y, 'rules': Y, 'content': Y, 'king': Y, 'discipline': Y, 'hours': Y, 'reps': Y, 'niece': Y, 'yourself': Y, 'comfortable': Y, 'relationship': Y, 'connection': Y}),
 dict(id='sp-motivation', top='IShowSpeed: "Discipline beats motivation"', emo='1f525',
  segs=[[2101400, 2105660], [2093400, 2105660], [2126800, 2145320]],
  green=[fw('discipline', 2104600, 2104800), fw('stop', 2097300, 2097500), fw('better', 2142300, 2142500)], red=[], strobe=[1, 2],
  fx=[], colors={'discipline': Y, 'motivation': Y, 'stop': Y, 'enjoyed': Y, 'enjoy': Y, 'want': Y, 'better': Y, 'speed': Y, 'business': Y}),
 dict(id='sp-classical', top="IShowSpeed listens to classical music while working out", emo='1f62e',
  segs=[[3477780, 3479780], [3433000, 3438620], [3444580, 3463800], [3473700, 3489960]],
  green=[fw('classical', 3478800, 3479000), fw('work', 3438100, 3438200), fw('sleep', 3460800, 3460900), fw('classical', 3486800, 3489000)], red=[], strobe=[1, 3],
  fx=[], colors={'classical': Y, 'music': Y, 'work': Y, 'out': Y, 'morning': Y, 'redo': Y, 'whole': Y, 'day': Y, 'sleep': Y, 'stream': Y, 'review': Y, 'surprised': Y, 'working': Y}),
 dict(id='sp-barriers', top="IShowSpeed is worried about streaming less", emo='1f440',
  segs=[[1486840, 1488300], [1473440, 1497240], [1498300, 1510600], [1511260, 1528080]],
  green=[fw('worried', 1487100, 1487300), fw('three', 1491200, 1491400), fw('three', 1498600, 1498800), fw('connection', 1525900, 1526000)], red=[], strobe=[1, 3],
  fx=[], colors={'worried': Y, 'business': Y, 'three': Y, 'four': Y, 'streams': Y, 'quality': Y, 'time': Y, 'barriers': Y, 'TikTok': Y, 'inner': Y, 'connection': Y, 'lose': Y}),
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
