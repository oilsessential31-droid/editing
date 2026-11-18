import json, sys
D = sys.argv[1]
Y, C, G = '#F9FC35', '#21F5E6', '#58EE28'
W = [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in json.load(open(D + '/ep2.json'))]
fix = {'fuck': 'f*ck', 'shit': 'sh*t', 'shit,': 'sh*t,', 'neon': 'N3on', 'Ariel': 'aerial', '-man': 'Spider-Man', 'spider': '', 'i\'m': "I'm"}
lab = 'R3BORN · EPISODE 2'
def cam(si, off, x, z, y=520): return [si, off, x, z, y]
P = [
 dict(id='r3pole', top='He said this would be EASY…',
  segs=[[283700, 285560], [285560, 290300], [301100, 305200], [310300, 314000], [327900, 331700]],
  green=[285220, 302060], red=[311560], strobe=[1, 4],
  cams=[cam(0, 0, 860, 1.2, 480), cam(1, 0, 960, 1.0), cam(2, 0, 1000, 1.0), cam(3, 0, 960, 1.0), cam(4, 0, 740, 1.2, 500)],
  fx=[['cinematic-suspense-riser', 325000, 0.3], ['bass-boosted-vine-boom', 328420, 0.5]],
  colors={'tough': Y, 'easy': Y, 'struggling': Y, 'pole': G, 'turn': G, 'visual': C}),
 dict(id='r3silks', top='N3on tried AERIAL SILKS for the first time',
  segs=[[616060, 618620], [465200, 468900], [508100, 511000], [511000, 514000], [599500, 603380], [611000, 612800], [618620, 622600]],
  green=[617140, 467140, 509520, 621900], red=[468220, 602900], strobe=[1, 4],
  cams=[cam(0, 0, 820, 1.15, 420), cam(1, 0, 700, 1.0), cam(2, 0, 1450, 1.3, 450), cam(3, 0, 500, 1.2, 430), cam(4, 0, 960, 1.0),
        cam(5, 0, 700, 1.0), cam(6, 0, 840, 1.1, 450)],
  fx=[['cinematic-suspense-riser', 599600, 0.3], ['bass-boosted-vine-boom', 602900, 0.5]],
  colors={'doing': G, 'silks': G, 'aerial': G, 'f*ck': Y, 'hundred': Y, 'sh*t': Y, 'god': G, 'N3on': C, 'slay': G}),
]
Mu = [('du-bist-full.mp3', 42050), ('blue-yung-kai.mp3', 37240)]
out = []
for i, p in enumerate(P):
    for t in p['green'] + p['red']:
        assert any(a <= t < b for a, b in p['segs']), (p['id'], t)
    out.append({'id': p['id'], 'src': 'b41/ep2.mp4', 'segs': p['segs'], 'top': p['top'], 'words': W, 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': fix, 'colors': p['colors'], 'music': {'file': Mu[i][0], 'beat': Mu[i][1], 'level': 0.22},
                'label': lab, **({'blurBand': [1335, 1470], 'blurWhen': [[301100, 305200], [310300, 314000]]} if p['id'] == 'r3pole' else {}), 'cams': p['cams'], 'fx': p['fx'], 'cuts': []})
    print(p['id'], sum(b - a for a, b in p['segs']) / 1000, 's')
json.dump(out, open(sys.argv[2], 'w'))
