import json, sys
D = sys.argv[1]
Y, C, G = '#F9FC35', '#21F5E6', '#58EE28'
W = [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in json.load(open(D + '/ep2.json'))]
fix = {'fuck': 'f*ck', 'fucking': 'f*cking', 'shit': 'sh*t', 'neon': 'N3on', '-man': 'Spider-Man', 'spider': '', "i'm": "I'm", 'burn': 'burned', '-ending': 'ending'}
lab = 'R3BORN · EPISODE 2'
def cam(si, off, x, z, y=520): return [si, off, x, z, y]
P = [
 dict(id='r3tuck', top='N3on vs Sarah: who can hold it LONGER?',
  segs=[[535800, 537600], [550600, 555000], [555000, 562900], [567600, 568700]],
  green=[536960, 554540], red=[562300], strobe=[1, 3],
  cams=[cam(0, 0, 760, 1.2, 420), cam(1, 0, 700, 1.0), cam(2, 0, 700, 1.0), cam(3, 0, 700, 1.0)],
  fx=[['cinematic-suspense-riser', 556000, 0.35], ['bass-boosted-vine-boom', 567740, 0.5]],
  colors={'hard': Y, 'Seriously': Y, 'longest': G, 'go': G, 'holding': Y, 'Sarah': C, 'tuck': C}),
 dict(id='r3pilates2', top='This is what Pilates did to N3on',
  segs=[[174400, 177300], [166500, 170500], [185100, 187800], [195100, 202600], [205300, 210600]],
  green=[200940, 209760], red=[168600, 176200], strobe=[1, 4],
  cams=[cam(0, 0, 960, 1.1), cam(1, 0, 600, 1.1), cam(2, 0, 500, 1.1), cam(3, 0, 1380, 1.0), cam(4, 0, 960, 1.0)],
  fx=[['cinematic-suspense-riser', 205400, 0.3], ['bass-boosted-vine-boom', 209760, 0.5]],
  colors={'f*cking': Y, 'hard': Y, 'Nope': Y, 'dream': C, 'impossible': G, 'literally': G, 'calories': G, 'Respect': C}),
 dict(id='r3calories', top='He did NOT believe this calorie number',
  segs=[[697880, 701820], [701820, 705200], [705500, 710900], [710880, 717500]],
  green=[698960, 713880], red=[715540], strobe=[1, 3],
  cams=[cam(0, 0, 1100, 1.3, 450), cam(1, 0, 760, 1.2, 450), cam(2, 0, 960, 1.0), cam(3, 0, 960, 1.0), cam(3, 3700, 1380, 1.3, 450)],
  fx=[['cinematic-suspense-riser', 711000, 0.3], ['bass-boosted-vine-boom', 714560, 0.45]],
  colors={'50': Y, 'calories': G, 'sue': Y, 'silks': C, 'best': G, 'bad': Y, 'fun': G}),
]
Mu = [('du-bist-gut-genug.mp3', 30000), ('joyful-chess-slowed.mp3', 84700), ('du-bist-full.mp3', 42050)]
out = []
for i, p in enumerate(P):
    for t in p['green'] + p['red']:
        assert any(a <= t < b for a, b in p['segs']), (p['id'], t)
    out.append({'id': p['id'], 'src': 'b41/ep2.mp4', 'segs': p['segs'], 'top': p['top'], 'words': W, 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': fix, 'colors': p['colors'], 'music': {'file': Mu[i][0], 'beat': Mu[i][1], 'level': 0.22},
                'label': lab, **({'blurBand': [1335, 1470], 'blurWhen': [[174400, 177300]]} if p['id'] == 'r3pilates2' else {}), 'cams': p['cams'], 'fx': p['fx'], 'cuts': []})
    print(p['id'], sum(b - a for a, b in p['segs']) / 1000, 's')
json.dump(out, open(sys.argv[2], 'w'))
