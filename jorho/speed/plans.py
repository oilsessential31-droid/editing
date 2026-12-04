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
P = [
 dict(id='sp-lonely', top='IShowSpeed on the loneliness nobody sees', emo='1f62d',
  segs=[[1165600, 1170200], [1153000, 1165600], [1165600, 1180700], [1189900, 1206300]],
  green=[1169560, 1173320, 1205000], red=[], strobe=[1, 3],
  fx=[['cinematic-suspense-riser', 1162000, 0.22], ['bass-boosted-vine-boom', 1166420, 0.35]],
  colors={'lonely': Y, 'lonely.': Y, 'hotel': C, 'mirror': C, 'whoa.': Y, 'human.': G, 'emotions': G, 'family': G, 'family.': G, 'Indonesia': C, 'famous': Y, 'energy': C}),
 dict(id='sp-money', top='IShowSpeed made six figures at 15. Where it went', emo='1f4b0',
  segs=[[2424300, 2426700], [2300800, 2307350], [2314500, 2331800], [2385800, 2390400], [2392800, 2398600], [2417200, 2426700]],
  green=[2307300, 2316540, 2388580, 2426280], red=[], strobe=[1, 4],
  fx=[['cinematic-suspense-riser', 2382000, 0.22], ['bass-boosted-vine-boom', 2386000, 0.35]],
  colors={'money': Y, 'six': G, 'figures.': G, 'PC': C, 'investing.': G, 'career.': G, 'house': Y, 'car.': C, 'mom': G, 'dad': G, 'turn': Y, '15,': C}),
 dict(id='sp-school', top='IShowSpeed tried to go back to school at 16…', emo='1f62e',
  segs=[[336900, 342500], [332200, 336900], [342000, 355350], [355800, 369200]],
  green=[341240, 350220, 367660], red=[341240], strobe=[1, 3],
  fx=[['cinematic-suspense-riser', 338000, 0.22], ['bass-boosted-vine-boom', 341240, 0.35]],
  colors={'school': Y, 'kicked': Y, 'out.': Y, 'isolated.': C, 'friends': G, 'famous': C, 'brother': G, 'mom.': G, 'dad': G, 'family': G, 'teenage': C}),
 dict(id='sp-slow', top="IShowSpeed: the hardest part of 200M followers", emo='1f4af',
  segs=[[1817100, 1821500], [1800200, 1823600], [1829800, 1847500]],
  green=[1820740, 1806340, 1832820, 1843680], red=[], strobe=[1, 2],
  fx=[['cinematic-suspense-riser', 1814000, 0.22], ['bass-boosted-vine-boom', 1818560, 0.35]],
  colors={'hardest': Y, 'maintaining': C, 'maintenance.': C, '200': G, 'million': G, 'slow': Y, 'business': G, 'community': C, 'oversaturated.': Y, 'famous': Y, 'gaming': C}),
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
Mu = [('experience-einaudi.mp3', 30000), ('interstellar-piano.mp3', 30000), ('Investigations.mp3', 20000), ('midnight-club.mp3', 30000)]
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
