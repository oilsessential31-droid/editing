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
 dict(id='sp-mom', top="IShowSpeed's mom found out he was streaming at 15", emo='1f62e',
  segs=[[908300, 913320], [872340, 895820], [928340, 944080], [957320, 963780]],
  green=[fw('paycheck', 910000, 913000), fw('secret', 873000, 876000), fw('reason', 942000, 944000), fw('moved', 958000, 961000)], red=[], strobe=[1, 3],
  fx=[['cinematic-suspense-riser', 905000, 0.22], ['bass-boosted-vine-boom', fw('paycheck', 910000, 913000), 0.35]],
  colors={'paycheck.': Y, 'secret': Y, '15': C, 'internet.': C, 'YouTube.': C, 'scared.': Y, 'mom': G, 'mom.': G, 'love': G, 'dad': G, 'streaming': C, 'career.': G, 'humble': G}),
 dict(id='sp-fame', top="IShowSpeed can't even buy a pack of gum anymore", emo='1f633',
  segs=[[1084380, 1087480], [1076900, 1122360]],
  green=[fw('gum', 1086000, 1088000), fw('restaurant', 1093000, 1095000), fw('earth', 1110000, 1112000)], red=[], strobe=[1],
  fx=[['cinematic-suspense-riser', 1081000, 0.22], ['bass-boosted-vine-boom', fw('gum', 1086000, 1088000), 0.35]],
  colors={'gum.': Y, 'deli': C, 'mall': C, 'restaurant': C, 'family': G, 'relax.': G, 'earth.': Y, 'worldwide.': G, 'dominoes': Y, 'regular': Y, 'asked': C}),
 dict(id='sp-world', top='IShowSpeed has been to 100+ countries. What it taught him', emo='1f92f',
  segs=[[1408140, 1410300], [1406200, 1438200], [1340040, 1355080]],
  green=[fw('100', 1408000, 1410000), fw('humble', 1422500, 1424000), fw('mirrors', 1340000, 1342000)], red=[], strobe=[1, 2],
  fx=[['cinematic-suspense-riser', 1405000, 0.22], ['bass-boosted-vine-boom', fw('100', 1408000, 1410000), 0.35]],
  colors={'100': Y, 'countries.': Y, 'humble.': G, 'villages,': C, 'tribes,': C, 'cultures,': C, 'religions,': C, 'curiosity': G, 'mirrors': Y, 'world.': G, 'Ghana.': C, 'Peru.': C}),
 dict(id='sp-hype', top='IShowSpeed asked Emma Grede how to keep the hype going', emo='1f525',
  segs=[[2964420, 2986060], [2986240, 3018160]],
  green=[fw('hype', 2969000, 2971500), fw('successful', 2988000, 2990000), fw('customer', 3017000, 3018100)], red=[], strobe=[1],
  fx=[['cinematic-suspense-riser', 2982000, 0.22], ['bass-boosted-vine-boom', fw('successful', 2988000, 2990000), 0.35]],
  colors={'hype': Y, 'hype?': Y, 'successful': G, 'cake,': Y, 'cake.': Y, 'product': C, 'customer.': G, 'two': C, 'business': C, 'famous': Y}),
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
