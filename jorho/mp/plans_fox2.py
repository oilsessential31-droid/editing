import json, sys, subprocess, numpy as np
D = sys.argv[1]
Y, C, G = '#F9FC35', '#21F5E6', '#58EE28'
R = json.load(open(D + '/fox.json'))
W = []; i = 0
while i < len(R):
    w, s = R[i]['w'], int(R[i]['s'] * 1000)
    if w == 'Moon' and i + 1 < len(R) and R[i + 1]['w'].lower().startswith('pay'):
        W.append({'text': 'MoonPay' + R[i + 1]['w'][3:], 'startMs': s}); i += 2; continue
    W.append({'text': w, 'startMs': s}); i += 1
fix = {'Vintech': 'fintech', 'M': 'M&A', '&A': '', '-ramping': 'ramping', '.S.': '', 'U': 'U.S.'}
# shot classes every 0.5 s: close-up of Ivan, wide two-shot, or other (graphics / host / b-roll)
w, h = 64, 36
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', D + '/fox.mp4', '-vf', f'fps=2,scale={w}:{h}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(np.float32)[:, :26]
CL = [F[100], F[300], F[470], F[880], F[580], F[940]]; WI = [F[280], F[50]]
MR = [(263000, 270000)]; WR = [(36000, 42300), (293800, 300600), (138000, 145700), (236000, 242700), (459000, 463700), (484000, 487000)]; SR = [(429200, 449700)]; BR = [(420000, 429200)]
def cls(t):
    if any(a <= t < b for a, b in BR): return '.'
    if any(a <= t < b for a, b in SR): return 'S'
    if any(a <= t < b for a, b in MR): return 'M'
    return 'W' if any(a <= t < b for a, b in WR) else 'C'
def _old(t):
    f = F[min(len(F) - 1, int(t / 500))]
    dc = min(np.abs(f - r).mean() for r in CL); dw = min(np.abs(f - r).mean() for r in WI)
    return 'C' if dc < 32 and dc <= dw else ('W' if dw < 32 else '.')
CLOSE = (900, 1.45, 300); WIDE = (640, 1.7, 230); SPLIT = (1566, 1.95, 317); MARIA = (1340, 1.5, 230)
P = [
 dict(id='fx-wallst', top='MoonPay CEO: "We see us bridging Wall Street"', emo='1f525',
  segs=[[43460, 45700], [41120, 55000], [115160, 117700]], green=[44960, 47380, 116520], red=[], strobe=[1, 2],
  fx=[['cinematic-suspense-riser', 41500, 0.0], ['bass-boosted-vine-boom', 44960, 0.4]],
  colors={'Wall': Y, 'Street.': Y, 'global': C, 'financial': C, 'capital': C, 'infrastructure': G, 'crypto': C, 'easy': G, 'America,': Y, 'York.': Y, 'everyone': G}),
 dict(id='fx-custody', top='Who really holds your crypto? MoonPay CEO explains', emo='1f440',
  segs=[[282090, 284500], [263400, 271300], [273000, 284720]], green=[283840, 268340, 282640], red=[], strobe=[1, 2],
  fx=[['cinematic-suspense-riser', 279000, 0.25], ['bass-boosted-vine-boom', 282640, 0.4]],
  colors={'self': Y, 'custody,': Y, 'charge': G, 'key.': G, 'security?': C, 'wallet?': C, 'custodians': C, 'crypto': Y, 'standards.': G, 'custodian': C, 'safe': G}),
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
Mu = [('midnight-club.mp3', 45000), ('Investigations.mp3', 30000)]
BAN = ['license', 'regulat', 'best', 'safest', 'guarantee', 'mastercard', 'visa', 'paypal', 'venmo', 'apple', 'google', 'bitcoin', 'gold', 'price']
out = []
for i, p in enumerate(P):
    sg = snap(p['segs'])
    for t in p['green'] + p['red']:
        assert any(a <= t < b for a, b in sg), (p['id'], t)
    cams = []; bad = []
    for si, (a, b) in enumerate(sg):
        last = None
        for t in range(a, b, 250):
            c = cls(t)
            if c == '.': bad.append(t); c = last or 'C'
            if c != last: q = {'C': CLOSE, 'W': WIDE, 'S': SPLIT, 'M': MARIA}[c]; cams.append([si, t - a, q[0], q[1], q[2]]); last = c
    said = ' '.join(x['text'] for x in W if any(a <= x['startMs'] < b for a, b in sg)).lower()
    out.append({'id': p['id'], 'src': 'b41/mp/fox.mp4', 'segs': sg, 'top': p['top'], 'emo': p['emo'], 'words': W, 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': fix, 'colors': p['colors'], 'music': {'file': Mu[i][0], 'beat': Mu[i][1], 'level': 0.12},
                'label': 'MOONPAY CEO', 'wordY': 1330, 'cams': cams, 'fx': p['fx'], 'cuts': []})
    print(p['id'], round(sum(b - a for a, b in sg) / 1000, 1), 's', 'cams', [(c[0], c[1], {1.45:'C',1.7:'W',1.95:'S',1.5:'M'}[c[3]]) for c in cams], 'OTHER@', bad[:8], 'BAN', [x for x in BAN if x in said])
json.dump(out, open(sys.argv[2], 'w'))
