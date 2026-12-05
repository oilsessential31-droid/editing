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
 dict(id='sp-crowds', top="The moment IShowSpeed knew he had something", emo='1f92f',
  segs=[[544440, 547000], [516580, 547000], [578080, 584580]],
  green=[fw('whoa', 544400, 545500), fw('19', 533500, 534200), fw('team', 579500, 580500)], red=[], strobe=[1, 2],
  fx=[], colors={'whoa,': Y, 'something': Y, 'here.': Y, 'curiosity.': C, 'love': G, '19.': C, 'Europe': G, 'crowds.': Y, 'thousands': C, 'team.': G, 'alone': C}),
 dict(id='sp-notmoney', top='IShowSpeed: "I got this far not thinking about the money"', emo='1f4af',
  segs=[[1711820, 1713800], [1677360, 1685540], [1689680, 1725440]],
  green=[fw('money', 1713000, 1714000), fw('dream', 1684500, 1685600), fw('streams', 1698000, 1700000), fw('content', 1724000, 1725500)], red=[], strobe=[1, 2],
  fx=[], colors={'money.': Y, 'money': Y, 'dream.': G, 'streams.': C, 'audience.': G, 'content,': C, 'content.': C, 'satisfying': G, 'rule': Y, 'games.': C}),
 dict(id='sp-future', top="IShowSpeed wants a family by 26", emo='1f62e',
  segs=[[3329540, 3331500], [3306520, 3311920], [3319440, 3343420], [3374220, 3394580]],
  green=[fw('26', 3330500, 3331600), fw('fast', 3323500, 3324500), fw('ready', 3341500, 3342000), fw('ronaldo', 3381000, 3382000)], red=[], strobe=[1, 3],
  fx=[], colors={'family': G, '26.': Y, 'fast,': C, 'fast.': C, 'ready': G, 'five': C, 'years.': C, 'Ronaldo,': Y, 'discipline,': G, 'grind.': Y, 'kids': G, 'step.': C}),
 dict(id='sp-unexpected', top="Why IShowSpeed always leaves room for the unexpected", emo='1f440',
  segs=[[679820, 685580], [640700, 656440], [671940, 699040]],
  green=[fw('unexpected', 680000, 681000), fw('africa', 652000, 653000), fw('cultural', 674800, 675500), fw('improver', 698000, 699100)], red=[], strobe=[1, 2],
  fx=[], colors={'unexpected': Y, 'unexpected.': Y, 'Africa': G, 'tour,': G, 'months': C, 'cultural.': G, 'best': Y, 'stream.': C, 'career': G, 'improver.': Y, 'room': C}),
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
