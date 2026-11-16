import json, sys
S = sys.argv[1]
Y, C, G = '#F9FC35', '#21F5E6', '#58EE28'
def W(p): return [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in json.load(open(S + '/' + p + '.json'))]
fix = {'101': '1/1', 'Heinz': 'Hines', 'fields': 'Fields', 'shit': 'sh*t'}
lab = 'TREVOR LAWRENCE · NFL QB'
# framings: (face x, zoom, face y) in the 1920x1080 source
LS = (400, 1.55, 470); MS = (960, 1.7, 430); MP = (960, 1.85, 430); TW = (715, 1.15, 500); ST = (620, 1.45, 340); SF = (520, 1.45, 330)
def cam(si, off, f): return [si, off, f[0], f[1], f[2]]
P = [
 dict(n='b2/r8', src='b41/r8.mp4', id='gift3', top='Wait till you see what he brought him',
  segs=[[9800, 11800], [13900, 17350], [20800, 29950], [30400, 33000]], green=[11440, 22480, 24560], red=[15760], strobe=[1, 2],
  cams=[cam(0, 0, LS), cam(1, 0, TW), cam(1, 1860, MP), cam(2, 0, LS), cam(2, 3500, TW), cam(2, 5200, MP), cam(3, 0, MS), cam(3, 1200, LS), cam(3, 1900, MS)],
  fx=[['cinematic-suspense-riser', 20800, 0.35], ['bass-boosted-vine-boom', 22480, 0.5]],
  colors={'gift': G, 'weird': Y, 'gifting': Y, 'ticket': C, 'national': G, 'championship': G, 'signature': Y, 'sweet': G}),
 dict(n='dl/teammate', src='b41/teammate.mp4', id='josh3', top='They thought they pulled a Josh Allen rookie… wait for it',
  segs=[[11500, 13150], [1600, 3500], [3700, 4700], [5300, 6200], [14050, 14600], [16050, 16650], [17100, 18950], [19100, 25750]],
  green=[12580, 3800, 22800], red=[19380], strobe=[1, 7],
  cams=[cam(0, 0, ST), cam(1, 0, TW), cam(2, 0, ST), cam(3, 0, TW), cam(4, 0, ST), cam(5, 0, MS), cam(6, 0, ST), cam(7, 0, ST), cam(7, 2900, MP), cam(7, 4300, TW)],
  fx=[['cinematic-suspense-riser', 18900, 0.35], ['bass-boosted-vine-boom', 22040, 0.5]],
  colors={'gold': Y, 'Prizm': Y, 'Josh': C, 'Allen': C, 'Hines': G, 'rookie': G, 'name': G, 'fire': Y}),
 dict(n='b2/r4', src='b41/r4.mp4', id='peyton3', top='Guess who called him about this',
  segs=[[27300, 29700], [1200, 3000], [3040, 4900], [20600, 25500], [25500, 27300], [30500, 32400], [33900, 39300]], green=[24860, 31580], red=[], strobe=[1, 5],
  cams=[cam(0, 0, MS), cam(1, 0, LS), cam(2, 0, TW), cam(3, 0, LS), cam(4, 0, TW), cam(5, 0, MP), cam(6, 0, MS), cam(6, 2800, MP)],
  fx=[['cinematic-suspense-riser', 25500, 0.35], ['bass-boosted-vine-boom', 31580, 0.5]],
  colors={'signature': Y, 'goated': G, 'pen': G, 'Peyton': C, 'Manning': C, 'beautiful': G, 'deal': Y}),
 dict(n='b7/p16', src='b41/p16.mp4', id='fields3', top='Wait for the name on this card',
  segs=[[119400, 121400], [95500, 98400], [103000, 105700], [110900, 113500], [121400, 123900], [124400, 129500], [131400, 132700]],
  green=[96700, 122120], red=[131440], strobe=[1, 4],
  cams=[cam(0, 0, SF), cam(1, 0, TW), cam(2, 0, SF), cam(3, 0, SF), cam(3, 1500, MS), cam(4, 0, TW), cam(4, 800, MP), cam(5, 0, SF), cam(5, 4200, MS), cam(6, 0, SF)],
  fx=[['cinematic-suspense-riser', 113000, 0.35], ['bass-boosted-vine-boom', 122120, 0.5]],
  colors={'Justin': C, 'Fields': C, 'gold': Y, 'RPA': Y, 'redemption': G, 'name': G, '2021': Y}),
]
Mu = [('blue-yung-kai.mp3', 37240), ('du-bist-full.mp3', 42050), ('joyful-chess-slowed.mp3', 84700), ('du-bist-gut-genug.mp3', 30000)]
out = []
for i, p in enumerate(P):
    for t in p['green'] + p['red']:
        assert any(a <= t < b for a, b in p['segs']), (p['id'], t)
    out.append({'id': p['id'], 'src': p['src'], 'segs': p['segs'], 'top': p['top'], 'words': W(p['n']), 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': fix, 'colors': p['colors'], 'music': {'file': Mu[i][0], 'beat': Mu[i][1], 'level': 0.25},
                'label': lab, 'cams': p['cams'], 'fx': p['fx']})
    print(p['id'], sum(b - a for a, b in p['segs']) / 1000, 's')
json.dump(out, open(sys.argv[2], 'w'))
