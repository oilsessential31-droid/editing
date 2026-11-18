import json, sys
D = sys.argv[1]
Y, C, G = '#F9FC35', '#21F5E6', '#58EE28'
W = [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in json.load(open(D + '/ep2.json'))]
fix = {'fuck': 'f*ck', 'fucking': 'f*cking', 'shit': 'sh*t', 'neon': 'N3on', 'work.': 'workout.'}
lab = 'R3BORN · EPISODE 2'
def cam(si, off, x, z, y=520): return [si, off, x, z, y]
P = [
 dict(id='r3slip', top='He accidentally called it STRIP dancing',
  segs=[[263400, 266600], [222600, 225800], [241300, 245800], [270500, 275200], [277700, 283000]],
  green=[266160, 243680, 281260], red=[264680], strobe=[1, 3],
  cams=[cam(0, 0, 760, 1.4, 420), cam(1, 0, 960, 1.0), cam(2, 0, 640, 1.3, 450), cam(2, 2900, 1440, 1.3, 450), cam(3, 0, 1360, 1.4, 450),
        cam(4, 0, 760, 1.35, 420), cam(4, 2600, 1360, 1.3, 450), cam(4, 3200, 760, 1.35, 420)],
  fx=[['cinematic-suspense-riser', 278000, 0.3], ['bass-boosted-vine-boom', 281260, 0.45]],
  colors={'strip': Y, 'pole': G, 'dancing': G, '60': Y, 'two': G, 'excited': Y, 'intrigued': G, 'Everything': C}),
 dict(id='r3waxafter', top='N3on lost… this is what happened after',
  segs=[[769820, 771100], [760200, 764800], [764800, 767400], [767400, 769800]],
  green=[766380], red=[770180], strobe=[1, 2],
  cams=[cam(0, 0, 720, 1.3, 450), cam(1, 0, 840, 1.1, 460), cam(2, 0, 960, 1.0), cam(3, 0, 500, 1.2, 460)],
  fx=[['cinematic-suspense-riser', 762500, 0.3], ['bass-boosted-vine-boom', 766380, 0.5]],
  colors={'f*cking': Y, 'hurt': Y, 'wax': G, 'good': G, 'fall': C}),
 dict(id='r3notlosing', top='He said he would NOT lose at Pilates',
  segs=[[92000, 94200], [60980, 62100], [63200, 66700], [84580, 89700], [97120, 102300]],
  green=[93780, 66300], red=[63740], strobe=[1, 3],
  cams=[cam(0, 0, 600, 1.1, 600), cam(1, 0, 1200, 1.2, 450), cam(2, 0, 960, 1.0), cam(3, 0, 960, 1.0), cam(4, 0, 920, 1.0)],
  fx=[['cinematic-suspense-riser', 98500, 0.3], ['bass-boosted-vine-boom', 93780, 0.45]],
  colors={'easy': Y, 'losing': G, 'kidding': Y, 'Pilates': G, 'reformer': C, 'challenge': C}),
]
Mu = [('blue-yung-kai.mp3', 37240), ('du-bist-gut-genug.mp3', 30000), ('joyful-chess-slowed.mp3', 84700)]
out = []
for i, p in enumerate(P):
    for t in p['green'] + p['red']:
        assert any(a <= t < b for a, b in p['segs']), (p['id'], t)
    out.append({'id': p['id'], 'src': 'b41/ep2.mp4', 'segs': p['segs'], 'top': p['top'], 'words': W, 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': fix, 'colors': p['colors'], 'music': {'file': Mu[i][0], 'beat': Mu[i][1], 'level': 0.22},
                'label': lab, 'cams': p['cams'], 'fx': p['fx'], 'cuts': []})
    print(p['id'], sum(b - a for a, b in p['segs']) / 1000, 's')
json.dump(out, open(sys.argv[2], 'w'))
