import json, sys
C = sys.argv[1]
Y, Cy, G = '#F9FC35', '#21F5E6', '#58EE28'
def remap(W, pieces):
    out = []
    for w in W:
        for s0, s1, o in pieces:
            if s0 <= w['s'] < s1: out.append({'text': w['w'], 'startMs': int((o + w['s'] - s0) * 1000)})
    return out
def T(t, pieces):  # source seconds -> combined ms
    for s0, s1, o in pieces:
        if s0 <= t <= s1: return int((o + t - s0) * 1000)
    raise ValueError(t)
OP = [(3338, 3392, 0), (5028, 5090, 54)]; BP = [(56, 93, 0), (273, 302, 37)]
OW = remap(json.load(open(C + '/ov.json')), OP); BW = remap(json.load(open(C + '/bam.json')), BP)
OVI = dict(y=0, zoom=1.9, fx=729, fy=290); TWO = dict(y=0, zoom=1.86, fx=580, fy=290); TOPC = TWO; CARD = dict(y=100, zoom=1.15); BAM = dict(y=5, zoom=1.08)
def seg(src, a, b, P, cam, text=None):
    d = {'src': src, 'a': T(a, P), 'b': T(b, P), **cam}
    if text: d['text'] = text
    return d
O = 'bx/eb/ovi.mp4'; B = 'bx/eb/bam.mp4'
plans = [
 {'id': 'eb-ovi', 'top': 'Alex Ovechkin pulled HIS OWN rookie card on eBay Live', 'badge': 'eBay LIVE', 'audio': True,
  'segs': [seg(O, 5030.0, 5036.2, OP, OVI, 'ALEX *OVECHKIN*'), seg(O, 5043.4, 5047.6, OP, CARD), seg(O, 3340.8, 3350.1, OP, TOPC),
           seg(O, 3383.3, 3388.0, OP, TOPC), seg(O, 5052.6, 5059.8, OP, TOPC), seg(O, 5082.0, 5087.8, OP, TOPC)],
  'reveal': 1, 'words': OW,
  'fix': {'gold': 'goal', 'scar': 'scorer', 'score': 'scorer', 'mr.': 'Mr.', '-time': 'time', 'all': 'all'},
  'colors': {'Ovechkin': Y, 'Alexander': Y, 'Ovi': Y, 'rookie': G, 'rookies': G, 'victory': G, 'bare': Cy, 'hands': Cy, 'signature': G, 'own': Y, 'card': G, 'goal': Cy, 'scorer': Cy, 'NHL': Cy, 'Martin': Cy},
  'music': {'file': 'midnight-club.mp3', 'from': 45000, 'level': 0.25}},
 {'id': 'eb-bam', 'top': 'Nobody told me Bam Margera was on eBay Live', 'badge': 'eBay LIVE', 'audio': True,
  'segs': [seg(B, 287.9, 293.45, BP, BAM, 'BAM *MARGERA*'), seg(B, 274.9, 287.4, BP, BAM), seg(B, 293.6, 300.2, BP, BAM),
           seg(B, 59.1, 72.4, BP, BAM), seg(B, 86.3, 92.3, BP, BAM)],
  'reveal': 3, 'words': BW,
  'fix': {'1': '1,999', ',999.': '', 'Jackass,': 'Jackass'},
  'colors': {'Jackass': Y, 'fax': Cy, 'drawings': G, 'drew': G, 'eBay': Y, 'Live': Y, '1999': G, '1,999': G, 'shopping': Cy, 'trolleys.': Cy, 'cart': Cy, 'Nope,': Y, 'story': G, 'computer': Cy},
  'music': {'file': 'funk-abnormal.mp3', 'from': 37570, 'level': 0.25}},
]
for p in plans: print(p['id'], round(sum(s['b'] - s['a'] for s in p['segs']) / 1000, 1), 's')
json.dump(plans, open(sys.argv[2], 'w'))
