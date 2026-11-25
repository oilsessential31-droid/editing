import json, sys
D = sys.argv[1]
Y, C, G = '#F9FC35', '#21F5E6', '#58EE28'
R = json.load(open(D + '/ivan.json'))
# merge mis-heard product words into single caption words
W = []
i = 0
while i < len(R):
    w, s = R[i]['w'], int(R[i]['s'] * 1000); b = w.lower().strip('.,!?')
    nx = R[i + 1]['w'].lower().strip('.,!?') if i + 1 < len(R) else ''
    tail = R[i + 1]['w'][-1] if i + 1 < len(R) and R[i + 1]['w'][-1] in '.,!?' else ''
    if b in ('pay', 'a') and nx == 'box': W.append({'text': 'PayBox' + tail, 'startMs': s}); i += 2; continue
    if b == 'past' and nx == 'key': W.append({'text': 'passkey' + tail, 'startMs': s}); i += 2; continue
    if b == 'payments' and nx == 'ball': W.append({'text': 'payments', 'startMs': s}); W.append({'text': 'vault', 'startMs': int(R[i + 1]['s'] * 1000)}); i += 2; continue
    W.append({'text': w, 'startMs': s}); i += 1
fix = {'-custodial': 'custodial', 'non': 'non-', 'mempay': 'MoonPay', 'Paybox': 'PayBox', 'paybox': 'PayBox', 'needed': 'native', '%': '', '1': '1%', 'M': 'M&A', '&A': ''}
IV = (960, 2.0, 402)  # Ivan's tile only: no show logos / tickers in frame
def cams(segs): return [[si, 0, IV[0], IV[1], IV[2]] for si in range(len(segs))]
P = [
 dict(id='mp-carddie', top="MoonPay CEO: taking your card out will DIE", emo='1f633',
  segs=[[198820, 203100], [134380, 141500], [156380, 168300], [203160, 205900]], green=[202620, 141380, 157760, 167420], red=[], strobe=[1, 3], label='MOONPAY CEO',
  fx=[['cinematic-suspense-riser', 163000, 0.25], ['bass-boosted-vine-boom', 167420, 0.4]],
  colors={'card': Y, 'die,': Y, 'website.': C, 'prompts': C, 'magical.': G, 'PayBox': G, 'secure': G, 'wallets,': C, 'vault,': Y, 'chat': C, 'interface.': C, 'birth,': Y, 'seat': Y}),
 dict(id='mp-hype', top='Why is everyone going crazy over PayBox?', emo='1f440',
  segs=[[229700, 240400], [240880, 259000], [262380, 265200], [266380, 268300], [280700, 283400]], green=[231860, 256840, 264860, 281980], red=[], strobe=[1, 3], label='MOONPAY CEO',
  fx=[['cinematic-suspense-riser', 253000, 0.25], ['bass-boosted-vine-boom', 256840, 0.4]],
  colors={'PayBox': G, 'crazy': Y, 'excited?': Y, 'signal': C, 'noise': C, 'first': G, 'non': Y, '-custodial': Y, 'DeFi.': C, 'swap': G, 'magical': G, 'celebrate': Y}),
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
Mu = [('midnight-club.mp3', 45000), ('interstellar-piano.mp3', 90000), ('interstellar-piano.mp3', 30000), ('experience-einaudi.mp3', 30000), ('midnight-club.mp3', 30000), ('Investigations.mp3', 20000),
      ('interstellar-piano.mp3', 60000), ('experience-einaudi.mp3', 60000), ('Investigations.mp3', 40000), ('midnight-club.mp3', 60000)]
BAN = ['claude', 'cloud', 'chatgpt', 'gbt', 'easyjet', 'coinbase', 'usdc', 'x402', 'venice', 'license', 'regulat', 'best', 'safest', 'guarantee', 'polymarket', 'store', 'channel', 'airdrop']
out = []
for i, p in enumerate(P):
    sg = snap(p['segs'])
    for t in p['green'] + p['red']:
        assert any(a <= t < b for a, b in sg), (p['id'], t)
    said = ' '.join(w['text'] for w in W if any(a <= w['startMs'] < b for a, b in sg)).lower()
    bad = [x for x in BAN if x in said]
    out.append({'id': p['id'], 'src': 'b41/mp/ivan.mp4', 'segs': sg, 'top': p['top'], 'emo': p['emo'], 'words': W, 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': fix, 'colors': p['colors'], 'music': {'file': Mu[i][0], 'beat': Mu[i][1], 'level': 0.12},
                'label': p['label'], 'wordY': 1330, 'cams': cams(sg), 'fx': p['fx'], 'cuts': []})
    print(p['id'], round(sum(b - a for a, b in sg) / 1000, 1), 's', 'BANNED:' + str(bad) if bad else '')
json.dump(out, open(sys.argv[2], 'w'))
