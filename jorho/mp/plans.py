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
fix = {'mempay': 'MoonPay', 'Paybox': 'PayBox', 'paybox': 'PayBox', 'needed': 'native', '%': '', '1': '1%', 'M': 'M&A', '&A': ''}
IV = (960, 2.0, 402)  # Ivan's tile only: no show logos / tickers in frame
def cams(segs): return [[si, 0, IV[0], IV[1], IV[2]] for si in range(len(segs))]
P = [
 dict(id='mp-atm', top='MoonPay started as a crypto ATM… now it built THIS', emo='1f92f',
  segs=[[6500, 10400], [11020, 16020], [16860, 22000], [25200, 27100], [33840, 45100]],
  green=[9920, 15700, 44720], red=[], strobe=[1, 4], label='MOONPAY CEO',
  fx=[['cinematic-suspense-riser', 41000, 0.25], ['bass-boosted-vine-boom', 44720, 0.4]],
  colors={'ATM,': Y, 'ATM': Y, 'crypto': C, 'card': G, 'PayBox': G, 'chat': C, 'AI': Y, 'system': C, 'native': G}),
 dict(id='mp-spain', top='MoonPay CEO flew to Spain and PayBox booked it', emo='1f633',
  segs=[[353180, 355700], [342100, 348900], [350940, 359000], [359720, 360400]],
  green=[353840, 348340, 356680], red=[], strobe=[1, 2], label='MOONPAY CEO',
  fx=[['cinematic-suspense-riser', 345000, 0.25], ['bass-boosted-vine-boom', 348340, 0.4]],
  colors={'PayBox': G, 'Spain': Y, 'flight': C, 'boarding': Y, 'pass': Y, 'magical': G, 'wow,': Y, 'wallet': C, 'anything': G}),
 dict(id='mp-kaizen', top="MoonPay's 1% rule = 37x better in a year", emo='1f525',
  segs=[[310080, 312720], [296680, 319600]],
  green=[310300, 304740, 315440], red=[], strobe=[1],
  fx=[['cinematic-suspense-riser', 307000, 0.25], ['bass-boosted-vine-boom', 310300, 0.4]],
  colors={'37': Y, 'times': Y, 'Kaizen,': G, 'MoonPay,': G, 'PayBox': G, 'public.': C, 'public,': C, 'better,': G, '1%': Y}, label='MOONPAY CEO'),
 dict(id='mp-passkey', top='Approve with your passkey… PayBox moves the money', emo='1f4b8',
  segs=[[430660, 433840], [398800, 414180], [414180, 415180], [425900, 433840]],
  green=[433720, 402820, 413120, 432420], red=[], strobe=[1, 3], label='MOONPAY CEO',
  fx=[['cinematic-suspense-riser', 429000, 0.25], ['bass-boosted-vine-boom', 432420, 0.4]],
  colors={'passkey': Y, 'approve.': G, 'money': G, 'moves.': G, 'vault': C, 'permission.': Y, 'policy': C, 'friction,': Y, 'app.': C, 'slick.': G}),
 dict(id='mp-launch', top='MoonPay CEO: PayBox is our most impactful launch EVER', emo='1f680',
  segs=[[545260, 549100], [549600, 553000], [561700, 565300], [567900, 577420]],
  green=[546940, 564700, 575980], red=[], strobe=[1, 3], label='MOONPAY CEO',
  fx=[['cinematic-suspense-riser', 572000, 0.25], ['bass-boosted-vine-boom', 575980, 0.4]],
  colors={'impactful': Y, 'powerful': Y, 'launch': G, 'history.': G, 'overnight': C, 'years': C, '15': Y, 'acquisitions.': Y, 'PayBox': G, 'MoonPay.': G, 'phenomenal': G}),
 dict(id='mp-yours', top='Soon businesses could run their OWN PayBox', emo='1f440',
  segs=[[820560, 824700], [803160, 804300], [804540, 808300], [811300, 815460], [816300, 817400], [818660, 832400]],
  green=[812360, 814800, 830240], red=[], strobe=[1, 4], label='MOONPAY CEO',
  fx=[['cinematic-suspense-riser', 809000, 0.25], ['bass-boosted-vine-boom', 812360, 0.4]],
  colors={'AI.': Y, 'PayBox': G, 'white': Y, 'labeling': Y, 'businesses.': C, 'own': G, 'action': G, 'efficient.': C, 'first': C}),
 dict(id='mp-ai', top="MoonPay's AI CEO hit 9 MILLION impressions in 24 hrs", emo='1f633',
  segs=[[630660, 640950], [65040, 69750], [74900, 80800], [641620, 653900], [657140, 658200], [661880, 664800]],
  green=[635120, 75620, 652960], red=[], strobe=[1, 3], label='MOONPAY CEO',
  fx=[['cinematic-suspense-riser', 632000, 0.25], ['bass-boosted-vine-boom', 635120, 0.4]],
  colors={'AI': Y, 'nine': G, 'million': G, '9': G, 'impressions': Y, 'crazy.': Y, 'magical': C, 'haters,': C, 'haters.': C, 'positive': G, 'product.': G, 'new': C}),
 dict(id='mp-nocard', top="He didn't take his card out once. PayBox paid", emo='1f62e',
  segs=[[114760, 117700], [102120, 110440], [111000, 112740], [114760, 118900], [131380, 133000]],
  green=[117460, 107720, 112300, 118880], red=[], strobe=[1, 3], label='MOONPAY CEO',
  fx=[['cinematic-suspense-riser', 114900, 0.25], ['bass-boosted-vine-boom', 118880, 0.4]],
  colors={'PayBox': G, 'wallet.': C, 'card': Y, 'out.': Y, 'crypto': C, 'difference': G, 'everyday': Y, 'boom.': G, 'flight': C, 'wow,': Y}),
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
Mu = [('interstellar-piano.mp3', 30000), ('experience-einaudi.mp3', 30000), ('midnight-club.mp3', 30000), ('Investigations.mp3', 20000),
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
