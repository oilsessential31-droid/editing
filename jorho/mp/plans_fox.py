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
WR = [(293800, 300600), (138000, 145700), (236000, 242700), (459000, 463700), (484000, 487000)]; SR = [(429200, 449700)]; BR = [(420000, 429200)]
def cls(t):
    if any(a <= t < b for a, b in BR): return '.'
    if any(a <= t < b for a, b in SR): return 'S'
    return 'W' if any(a <= t < b for a, b in WR) else 'C'
def _old(t):
    f = F[min(len(F) - 1, int(t / 500))]
    dc = min(np.abs(f - r).mean() for r in CL); dw = min(np.abs(f - r).mean() for r in WI)
    return 'C' if dc < 32 and dc <= dw else ('W' if dw < 32 else '.')
CLOSE = (900, 1.45, 300); WIDE = (640, 1.7, 230); SPLIT = (1566, 1.95, 317)
P = [
 dict(id='fx-keys', top='MoonPay CEO: you should control your OWN keys', emo='1f440',
  segs=[[297160, 302500], [284700, 302500]], green=[299340, 287820, 302020], red=[], strobe=[1],
  fx=[['cinematic-suspense-riser', 294000, 0.25], ['bass-boosted-vine-boom', 297660, 0.4]],
  colors={'private': Y, 'keys.': Y, 'key,': Y, 'wallet.': G, 'future': G, 'finance.': G, 'safe': C, 'safely?': C, 'innovation': C}),
 dict(id='fx-future', top='MoonPay CEO: stocks and bonds are going on-chain', emo='1f92f',
  segs=[[149860, 153900], [138940, 154950], [484880, 486380]], green=[152080, 144120, 485840], red=[], strobe=[1, 2],
  fx=[['cinematic-suspense-riser', 150500, 0.25], ['bass-boosted-vine-boom', 152080, 0.4]],
  colors={'tokenized': Y, 'bonds.': C, 'stocks.': C, 'dollar': G, 'blockchain.': G, 'wallets': Y, 'easy': G, 'started.': Y, 'change': G, 'world.': G}),
 dict(id='fx-enabler', top='Should big banks fear MoonPay? The CEO answers', emo='1f633',
  segs=[[237540, 244120], [249460, 257700], [437400, 441180], [444280, 447920], [448540, 453000]], green=[238620, 250100, 449620], red=[], strobe=[1, 3],
  fx=[['cinematic-suspense-riser', 235000, 0.0], ['bass-boosted-vine-boom', 238620, 0.4]],
  colors={'enabler.': Y, 'hard': C, 'work': C, 'white': Y, 'label': Y, 'infrastructure.': G, 'trusted': G, 'partner?': G, 'bigger': C, 'easy': G, 'developer': Y}),
 dict(id='fx-bank', top='MoonPay wants your wallet to beat your BANK', emo='1f525',
  segs=[[484880, 486380], [429300, 432900], [460240, 475500]], green=[485840, 429460, 468780], red=[], strobe=[1, 2],
  fx=[['cinematic-suspense-riser', 466000, 0.25], ['bass-boosted-vine-boom', 468780, 0.4]],
  colors={'better': G, 'bank': Y, 'account.': Y, 'fintech': C, 'M&A': Y, 'trading': C, 'distribution': G, 'early': Y, 'change': G, 'world.': G}),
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
Mu = [('interstellar-piano.mp3', 45000), ('experience-einaudi.mp3', 45000), ('midnight-club.mp3', 45000), ('Investigations.mp3', 30000)]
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
            if c != last: q = {'C': CLOSE, 'W': WIDE, 'S': SPLIT}[c]; cams.append([si, t - a, q[0], q[1], q[2]]); last = c
    said = ' '.join(x['text'] for x in W if any(a <= x['startMs'] < b for a, b in sg)).lower()
    out.append({'id': p['id'], 'src': 'b41/mp/fox.mp4', 'segs': sg, 'top': p['top'], 'emo': p['emo'], 'words': W, 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': fix, 'colors': p['colors'], 'music': {'file': Mu[i][0], 'beat': Mu[i][1], 'level': 0.12},
                'label': 'MOONPAY CEO', 'wordY': 1330, 'cams': cams, 'fx': p['fx'], 'cuts': []})
    print(p['id'], round(sum(b - a for a, b in sg) / 1000, 1), 's', 'cams', [(c[0], c[1], {1.45:'C',1.7:'W',1.95:'S'}[c[3]]) for c in cams], 'OTHER@', bad[:8], 'BAN', [x for x in BAN if x in said])
json.dump(out, open(sys.argv[2], 'w'))
