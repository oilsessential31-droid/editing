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
 dict(id='sp-private', top="IShowSpeed's mom has never been on stream", emo='1f62e',
  segs=[[1031440, 1032820], [1000600, 1012260], [1017580, 1037420]],
  green=[fw('mom', 1031000, 1032000), fw('everything', 1006000, 1009000), fw('sisters', 1027500, 1029000)], red=[], strobe=[1, 2],
  fx=[], colors={'mom': Y, 'stream.': C, 'private,': G, 'private.': G, 'family': G, 'family.': G, 'everything': Y, 'sisters': C, 'hard': C}),
 dict(id='sp-budget', top="Who taught IShowSpeed to watch his money", emo='1f4b0',
  segs=[[2443120, 2449620], [2427120, 2460500]],
  green=[fw('bankrupt', 2443500, 2446800), fw('business', 2432000, 2434400), fw('mom', 2454300, 2455300)], red=[], strobe=[1],
  fx=[], colors={'bankrupt,': Y, 'money.': Y, 'business': C, 'team': G, 'financials.': G, 'spend': C, 'mom.': G, 'mom': G, 'quarter': C}),
 dict(id='sp-million', top="IShowSpeed hit 1 million subscribers in one week", emo='1f92f',
  segs=[[2006840, 2008440], [1998200, 2024100], [2029920, 2042820]],
  green=[fw('week', 2007500, 2008600), fw('16', 2001500, 2002800), fw('backflip', 2017400, 2018800), fw('two', 2042000, 2042900)], red=[], strobe=[1, 2],
  fx=[], colors={'million': Y, 'week.': Y, 'one': Y, '16.': C, 'fast.': G, 'backflip.': C, 'blew': G, 'up.': G, 'boom.': Y, 'subs,': C}),
 dict(id='sp-bark', top="IShowSpeed has been barking since he was 11", emo='1f525',
  segs=[[817420, 821620], [460800, 481740], [797060, 801480], [803760, 822600]],
  green=[fw('barking', 818700, 820000), fw('laugh', 463000, 464300), fw('fast', 798300, 799600), fw('same', 814200, 815100)], red=[], strobe=[1, 3],
  fx=[], colors={'barking': Y, '11,': C, 'laugh.': G, 'laugh': G, 'jokes': C, 'entertain': Y, 'fast': C, 'football,': G, 'personality.': Y, 'same': G, 'person.': G, 'honest.': C}),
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
