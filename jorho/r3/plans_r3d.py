import json, sys
D = sys.argv[1]
Y, C, G = '#F9FC35', '#21F5E6', '#58EE28'
W = [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in json.load(open(D + '/ep2.json'))]
fix = {'fuck': 'f*ck', 'Fuck': 'F*ck', 'fucking': 'f*cking', 'shit': 'sh*t', 'neon': 'N3on', 'ask': 'a**'}
lab = 'R3BORN · EPISODE 2'
def cam(si, off, x, z, y=520): return [si, off, x, z, y]
P = [
 dict(id='r3handup', top='Can N3on do a HANDSTAND? Wait for it',
  segs=[[377900, 379500], [359900, 363000], [364000, 368600], [368600, 377900]],
  green=[378320, 360340], red=[], strobe=[1, 3],
  cams=[cam(0, 0, 820, 1.25, 600), cam(1, 0, 960, 1.0), cam(2, 0, 1120, 1.2, 600), cam(3, 0, 880, 1.0), cam(3, 3500, 640, 1.1), cam(3, 7600, 1000, 1.2, 600)],
  fx=[['cinematic-suspense-riser', 372500, 0.35], ['bass-boosted-vine-boom', 376360, 0.45]],
  colors={'glad': Y, 'Headstand': G, 'handstand': G, 'chin': C, 'legs': C, 'She': Y}),
 dict(id='r3smoked', top='The instructor said he is getting SMOKED',
  segs=[[514720, 516700], [528160, 534400], [537760, 543400], [543400, 547600]],
  green=[516320, 543020], red=[547440], strobe=[1, 3],
  cams=[cam(0, 0, 960, 1.0), cam(1, 0, 560, 1.2, 450), cam(2, 0, 960, 1.0), cam(3, 0, 560, 1.15, 420)],
  fx=[['cinematic-suspense-riser', 540000, 0.3], ['bass-boosted-vine-boom', 543400, 0.45]],
  colors={'smoked': Y, 'backbend': C, 'hold': G, 'nice': G, 'burns': Y, 'hands': Y}),
 dict(id='r3upside', top='N3on goes UPSIDE DOWN for the first time',
  segs=[[596600, 599500], [573580, 577300], [586400, 591300], [591300, 596600]],
  green=[597300, 589140], red=[573580], strobe=[1, 2],
  cams=[cam(0, 0, 900, 1.0), cam(1, 0, 840, 1.2, 480), cam(2, 0, 700, 1.0), cam(3, 0, 620, 1.1)],
  fx=[['cinematic-suspense-riser', 592500, 0.35], ['bass-boosted-vine-boom', 596600, 0.45]],
  colors={'inversion': G, 'Really': Y, 'dude': Y, 'knot': C, 'backpack': G, 'straddle': C, 'legs': C}),
 dict(id='r3credit', top='N3on had to give credit after THIS',
  segs=[[427980, 429700], [405000, 413000], [421700, 426000], [426000, 428000]],
  green=[428600, 423560], red=[], strobe=[1, 2],
  cams=[cam(0, 0, 600, 1.1), cam(1, 0, 900, 1.0), cam(2, 0, 960, 1.3, 420), cam(3, 0, 1380, 1.2, 450)],
  fx=[['cinematic-suspense-riser', 411000, 0.3], ['bass-boosted-vine-boom', 423560, 0.45]],
  colors={'him': Y, 'brother': G, 'hard': Y, 'work': Y, 'salute': G, 'real': C}),
]
Mu = [('du-bist-full.mp3', 42050), ('blue-yung-kai.mp3', 37240), ('du-bist-gut-genug.mp3', 30000), ('joyful-chess-slowed.mp3', 84700)]
out = []
for i, p in enumerate(P):
    for t in p['green'] + p['red']:
        assert any(a <= t < b for a, b in p['segs']), (p['id'], t)
    out.append({'id': p['id'], 'src': 'b41/ep2.mp4', 'segs': p['segs'], 'top': p['top'], 'words': W, 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': fix, 'colors': p['colors'], 'music': {'file': Mu[i][0], 'beat': Mu[i][1], 'level': 0.22},
                'label': lab, 'cams': p['cams'], 'fx': p['fx'], 'cuts': []})
    print(p['id'], sum(b - a for a, b in p['segs']) / 1000, 's')
json.dump(out, open(sys.argv[2], 'w'))
