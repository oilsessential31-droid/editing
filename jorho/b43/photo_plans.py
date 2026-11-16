import json, sys
S = sys.argv[1]
Y, C, G = '#F9FC35', '#21F5E6', '#58EE28'
def W(p): return [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in json.load(open(S + '/' + p + '.json'))]
fix = {'101': '1/1', 'Cohen': 'Coen', 'shit': 'sh*t'}
lab = 'TREVOR LAWRENCE · NFL QB'
# framings: (face x, zoom, face y) in the 1920x1080 source
LS = (400, 1.55, 470); RS = (1490, 1.55, 470); MS = (960, 1.7, 430); MP = (960, 1.85, 430); TW = (715, 1.15, 500); ST = (620, 1.45, 340)
def cam(si, off, f): return [si, off, f[0], f[1], f[2]]
P = [
 dict(n='b2/r11', src='b41/r11.mp4', id='mills4', top='Wait for the roast when this card came out',
  segs=[[8860, 10400], [0, 7800], [8860, 12000], [14200, 16750]], green=[5860, 9920], red=[7200], strobe=[1, 2],
  cams=[cam(0, 0, RS), cam(1, 0, ST), cam(1, 7100, RS), cam(2, 0, RS), cam(2, 2300, MP), cam(3, 0, MS)],
  cuts=[dict(file='mills.png', at=5860, to=7700), dict(file='glennon.png', at=10420, to=12000, x=560)],
  fx=[['cinematic-suspense-riser', 7700, 0.3], ['bass-boosted-vine-boom', 10420, 0.5]],
  colors={'Davis': C, 'Mills': C, 'Ew': Y, 'neck': G, 'longer': Y, 'Mike': C, 'Glennon': C, 'nothing': Y}),
 dict(n='b2/r4', src='b41/r4.mp4', id='ant4', top='Some hobby players have NO respect… wait for it',
  segs=[[15150, 16400], [1200, 4900], [9200, 14700], [16400, 20300], [20600, 23600]], green=[16180, 12760], red=[11300], strobe=[1, 3],
  cams=[cam(0, 0, LS), cam(1, 0, LS), cam(2, 0, LS), cam(2, 5300, MS), cam(3, 0, LS), cam(4, 0, TW)],
  cuts=[dict(file='richardson.png', at=12760, to=14700)],
  fx=[['cinematic-suspense-riser', 10800, 0.3], ['bass-boosted-vine-boom', 12760, 0.5]],
  colors={'ant': G, 'Anthony': C, "Richardson's": C, 'respect': Y, 'signature': Y, 'goated': G, 'pen': G, 'consistent': G}),
 dict(n='b2/r7', src='b41/r7.mp4', id='coen4', top='His coach changed EVERYTHING for him… here is how',
  segs=[[5800, 7800], [8960, 15200], [15900, 17800], [18300, 20500], [30600, 36400]], green=[6600, 14380, 32600], red=[], strobe=[1, 3],
  cams=[cam(0, 0, LS), cam(1, 0, LS), cam(1, 4500, MS), cam(2, 0, LS), cam(3, 0, MS), cam(4, 0, MS), cam(4, 3000, MP)],
  cuts=[dict(file='coen.png', at=6600, to=7800)],
  fx=[['cinematic-suspense-riser', 16000, 0.3], ['bass-boosted-vine-boom', 18320, 0.45]],
  colors={'Liam': C, 'Coen': C, 'football': G, 'defensive': Y, 'recognition': Y, 'definitely': G, 'taught': G}),
 dict(n='b2/r5', src='b41/r5.mp4', id='tiger4', top='Wait till you see what he pulled out for him',
  segs=[[82300, 84000], [45100, 49300], [76800, 80500], [84000, 91000], [97500, 102800]], green=[48020, 86260, 88780], red=[], strobe=[1, 3],
  cams=[cam(0, 0, LS), cam(1, 0, MS), cam(2, 0, LS), cam(3, 0, LS), cam(3, 2200, MP), cam(4, 0, LS), cam(4, 5000, MP)],
  cuts=[dict(file='tiger.png', at=48020, to=49300), dict(file='tiger.png', at=86260, to=88900, x=560)],
  fx=[['cinematic-suspense-riser', 84200, 0.3], ['bass-boosted-vine-boom', 86260, 0.5]],
  colors={'Tiger': C, "Tiger's": C, 'exquisite': Y, 'patch': G, 'auto': G, 'worn': Y, 'gifts': G, 'Wow': Y}),
]
Mu = [('du-bist-full.mp3', 42050), ('blue-yung-kai.mp3', 37240), ('joyful-chess-slowed.mp3', 84700), ('du-bist-gut-genug.mp3', 30000)]
out = []
for i, p in enumerate(P):
    for t in p['green'] + p['red'] + [c['at'] for c in p['cuts']]:
        assert any(a <= t < b for a, b in p['segs']), (p['id'], t)
    out.append({'id': p['id'], 'src': p['src'], 'segs': p['segs'], 'top': p['top'], 'words': W(p['n']), 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': fix, 'colors': p['colors'], 'music': {'file': Mu[i][0], 'beat': Mu[i][1], 'level': 0.25},
                'label': lab, 'cams': p['cams'], 'fx': p['fx'], 'cuts': p['cuts']})
    print(p['id'], sum(b - a for a, b in p['segs']) / 1000, 's')
json.dump(out, open(sys.argv[2], 'w'))
