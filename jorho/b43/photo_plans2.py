import json, sys
S = sys.argv[1]
Y, C, G = '#F9FC35', '#21F5E6', '#58EE28'
def W(p): return [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in json.load(open(S + '/' + p + '.json'))]
fix = {'101': '1/1', 'Heinz': 'Hines', 'Del': 'Dellavedova', 'Vadova': '', 'goat': 'GOAT', 'Selly': 'celly', 'Tuddy': 'tuddy', '-10': '10', '10': '10'}
lab = 'TREVOR LAWRENCE · NFL QB'
LS = (400, 1.55, 470); RS = (1490, 1.55, 470); MS = (960, 1.7, 430); MP = (960, 1.85, 430); TW = (715, 1.15, 500); ST = (620, 1.45, 340)
def cam(si, off, f): return [si, off, f[0], f[1], f[2]]
P = [
 dict(n='b5/goat', src='b41/goat.mp4', id='goat5', top='Wait for his answer to this question',
  segs=[[2200, 3600], [0, 1800], [3600, 7500], [7500, 10500], [12900, 18750]], green=[3280, 13840], red=[14960], strobe=[1, 4],
  cams=[cam(0, 0, LS), cam(1, 0, LS), cam(2, 800, MS), cam(2, 2000, LS), cam(3, 0, MS), cam(3, 1500, MP), cam(4, 0, MP), cam(4, 2100, TW), cam(4, 4200, RS)],
  cuts=[dict(file='della.png', at=13840, to=16500)],
  fx=[['cinematic-suspense-riser', 8000, 0.3], ['bass-boosted-vine-boom', 14200, 0.55]],
  colors={'GOAT': G, 'NBA': C, 'Greatest': Y, 'Matthew': Y, 'Dellavedova': G, 'tension': C}),
 dict(n='dl/teammate', src='b41/teammate.mp4', id='josh5', top='Wait till they read the name on this card',
  segs=[[11500, 13150], [1600, 3500], [3700, 4700], [5300, 6200], [14050, 14600], [16050, 16650], [17100, 18950], [19100, 25750]],
  green=[12580, 3800, 22800], red=[19380], strobe=[1, 7],
  cams=[cam(0, 0, ST), cam(1, 0, TW), cam(2, 0, ST), cam(3, 0, TW), cam(4, 0, ST), cam(5, 0, MS), cam(6, 0, ST), cam(7, 0, ST), cam(7, 2900, MP), cam(7, 4300, TW)],
  cuts=[dict(file='josh_allen.png', at=12580, to=13100), dict(file='josh_allen.png', at=19960, to=21800), dict(file='hines_allen.png', at=22360, to=25300, x=560)],
  fx=[['cinematic-suspense-riser', 18900, 0.3], ['bass-boosted-vine-boom', 22360, 0.5]],
  colors={'gold': Y, 'Prizm': Y, 'Josh': C, 'Allen': C, 'Hines': G, 'rookie': G, 'name': G, 'fire': Y}),
 dict(n='b13/p19', src='b41/p19.mp4', id='peyton5', top='Guess which legend he calls for advice',
  segs=[[20540, 25260], [25600, 26400], [37600, 46560], [47200, 49960], [1020, 2600]], green=[44680, 48680, 1680], red=[40860], strobe=[1, 4],
  cams=[cam(0, 0, TW), cam(0, 2600, MS), cam(1, 0, MP), cam(2, 0, MS), cam(2, 5000, MP), cam(3, 0, TW), cam(4, 0, MP)],
  cuts=[dict(file='peyton.png', at=1680, to=2600)],
  fx=[['cinematic-suspense-riser', 47300, 0.3], ['bass-boosted-vine-boom', 1680, 0.55]],
  colors={'Peyton': C, 'Manning': C, 'Indy': C, 'interceptions': Y, 'rookie': G, 'challenges': Y, 'text': G, 'call': G}),
 dict(n='b13/p14', src='b41/p14.mp4', id='celly5', top='Would an NFL QB really do THIS celly after a TD?',
  segs=[[3940, 8140], [8480, 9520], [12940, 15300], [18880, 29700], [29760, 31640]], green=[22700, 27580], red=[15140], strobe=[1, 3],
  cams=[cam(0, 0, LS), cam(1, 0, MS), cam(2, 0, MP), cam(3, 0, LS), cam(3, 6500, TW), cam(4, 0, MP)],
  cuts=[],
  fx=[['cinematic-suspense-riser', 27500, 0.3], ['bass-boosted-vine-boom', 29760, 0.5]],
  colors={'celly': G, 'touchdown': Y, 'dance': Y, 'PSA': C, '10': G, 'easy': G, 'like': Y}),
]
Mu = [('du-bist-gut-genug.mp3', 30000), ('blue-yung-kai.mp3', 37240), ('joyful-chess-slowed.mp3', 84700), ('du-bist-full.mp3', 42050)]
out = []
for i, p in enumerate(P):
    for t in p['green'] + p['red'] + [c['at'] for c in p['cuts']]:
        assert any(a <= t < b for a, b in p['segs']), (p['id'], t)
    out.append({'id': p['id'], 'src': p['src'], 'segs': p['segs'], 'top': p['top'], 'words': W(p['n']), 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': fix, 'colors': p['colors'], 'music': {'file': Mu[i][0], 'beat': Mu[i][1], 'level': 0.25},
                'label': lab, 'cams': p['cams'], 'fx': p['fx'], 'cuts': p['cuts']})
    print(p['id'], sum(b - a for a, b in p['segs']) / 1000, 's')
json.dump(out, open(sys.argv[2], 'w'))
