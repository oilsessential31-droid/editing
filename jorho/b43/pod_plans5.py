import json, sys
S = sys.argv[1]
Y, C, G = '#F9FC35', '#21F5E6', '#58EE28'
def W(p): return [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in json.load(open(S + '/' + p + '.json'))]
fix = {'101': '1/1', '-stamps': 'snaps', 'stamps': 'snaps', '%': '%', 'Rogers': 'Rodgers', '-given': 'given', '2': '', ',000': '$2,000', 'gym': 'championship'}
lab = 'TREVOR LAWRENCE · NFL QB'
LS = (400, 1.55, 470); RS = (1490, 1.55, 470); MS = (960, 1.7, 430); MP = (960, 1.85, 430); TW = (715, 1.15, 500)
def cam(si, off, f): return [si, off, f[0], f[1], f[2]]
P = [
 dict(n='b2/r3', src='b41/r3.mp4', id='presnap7', top='Guess how often he KNOWS the play will work before the snap',
  segs=[[0, 5800], [5820, 9000], [9740, 10600], [13100, 18300], [20400, 23100], [29100, 34700]],
  green=[1720, 16760, 29340], red=[22420], strobe=[1, 3, 5],
  cams=[cam(0, 0, LS), cam(1, 0, LS), cam(2, 0, MS), cam(3, 0, MS), cam(3, 3600, MP), cam(4, 0, MS), cam(5, 0, MS), cam(5, 3500, MP)],
  cuts=[], fx=[['cinematic-suspense-riser', 9740, 0.3], ['bass-boosted-vine-boom', 16760, 0.5]],
  colors={'pre': G, 'snaps': G, 'open': Y, '50': Y, '65': Y, '15': Y, 'coverage': C, 'move': C}),
 dict(n='b2/r6', src='b41/r6.mp4', id='left7', top='Is his arm God-given or trained? His answer',
  segs=[[4340, 7300], [11300, 13500], [15400, 19460], [32100, 39300], [45000, 50700]],
  green=[5440, 36060, 49380], red=[38920], strobe=[1, 3],
  cams=[cam(0, 0, LS), cam(1, 0, MS), cam(2, 0, MS), cam(3, 0, MS), cam(3, 4000, MP), cam(4, 0, MS), cam(4, 3800, MP)],
  cuts=[], fx=[['cinematic-suspense-riser', 43500, 0.3], ['bass-boosted-vine-boom', 49380, 0.45]],
  colors={'God': Y, 'given': Y, 'drills': C, 'kid': G, 'left': G, 'right': Y, 'better': G, 'hated': Y}),
 dict(n='b2/r8', src='b41/r8.mp4', id='college7', top='Guess the price gap between these two 1/1s',
  segs=[[72400, 74800], [64100, 69000], [69900, 72400], [74800, 83100]],
  green=[72860, 80420], red=[76740], strobe=[1, 3],
  cams=[cam(0, 0, LS), cam(1, 0, MS), cam(2, 0, LS), cam(3, 0, LS), cam(3, 5800, MP)],
  cuts=[], fx=[['cinematic-suspense-riser', 77500, 0.3], ['bass-boosted-vine-boom', 80420, 0.5]],
  colors={'1/1': Y, 'NFL': C, 'Clemson': C, '$2,000': Y, 'million': G, 'potentially': G, 'ticket': C, 'hobby': G}),
 dict(n='b2/r13', src='b41/r13.mp4', id='realm7', top='Two QB fan clubs might actually have to fight',
  segs=[[13500, 16700], [0, 6100], [9200, 13500], [17550, 20300], [22180, 26560]],
  green=[11260, 17580], red=[14720], strobe=[1, 3],
  cams=[cam(0, 0, MP), cam(1, 0, TW), cam(2, 0, TW), cam(2, 2000, MS), cam(3, 0, TW), cam(4, 0, MS)],
  cuts=[], fx=[['cinematic-suspense-riser', 9300, 0.3], ['bass-boosted-vine-boom', 11260, 0.45]],
  colors={'Rodgers': C, 'realm': C, 'traveling': G, 'Trevor': G, 'box': Y, 'Eagles': C, 'insane': Y, 'Steelers': Y}),
]
Mu = [('blue-yung-kai.mp3', 37240), ('du-bist-full.mp3', 42050), ('joyful-chess-slowed.mp3', 84700), ('du-bist-gut-genug.mp3', 30000)]
out = []
for i, p in enumerate(P):
    for t in p['green'] + p['red']:
        assert any(a <= t < b for a, b in p['segs']), (p['id'], t)
    out.append({'id': p['id'], 'src': p['src'], 'segs': p['segs'], 'top': p['top'], 'words': W(p['n']), 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': fix, 'colors': p['colors'], 'music': {'file': Mu[i][0], 'beat': Mu[i][1], 'level': 0.25},
                'label': lab, 'cams': p['cams'], 'fx': p['fx'], 'cuts': p['cuts']})
    print(p['id'], sum(b - a for a, b in p['segs']) / 1000, 's')
json.dump(out, open(sys.argv[2], 'w'))
