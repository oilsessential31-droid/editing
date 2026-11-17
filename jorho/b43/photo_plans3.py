import json, sys
S = sys.argv[1]
Y, C, G = '#F9FC35', '#21F5E6', '#58EE28'
def W(p): return [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in json.load(open(S + '/' + p + '.json'))]
fix = {'101': '1/1', 'for': 'four', 'fields': 'Fields', '$20': '', ',000': '$20,000', "Trevor's": "Trevors"}
lab = 'TREVOR LAWRENCE · NFL QB'
LS = (400, 1.55, 470); RS = (1490, 1.55, 470); MS = (960, 1.7, 430); MP = (960, 1.85, 430); TW = (715, 1.15, 500); SF = (520, 1.45, 330)
def cam(si, off, f): return [si, off, f[0], f[1], f[2]]
P = [
 dict(n='b2/r5', src='b41/r5.mp4', id='golf6', top="Who is in his dream golf foursome?",
  segs=[[32200, 34100], [11200, 13700], [17100, 18500], [23600, 25400], [26450, 28500], [34100, 36700], [45100, 53400]],
  green=[33480, 48020, 51320], red=[27400], strobe=[1, 6],
  cams=[cam(0, 0, LS), cam(1, 0, LS), cam(2, 0, LS), cam(3, 0, MS), cam(4, 0, MS), cam(5, 0, MP), cam(6, 0, MS), cam(6, 2900, MP)],
  cuts=[dict(file='tiger.png', at=48020, to=50600)],
  fx=[['cinematic-suspense-riser', 45200, 0.3], ['bass-boosted-vine-boom', 48020, 0.5]],
  colors={'Jesus': Y, 'dream': G, 'golf': C, 'Tiger': C, 'goat': G, 'week': Y, 'unbelievable': G}),
 dict(n='b7/p16', src='b41/p16.mp4', id='redeem6', top='He guessed Davis Mills… then they slid the card',
  segs=[[110960, 113100], [93400, 98100], [103000, 105400], [113800, 115700], [119440, 123600], [124400, 129300], [131400, 132700]],
  green=[112540, 97380, 122120], red=[131440], strobe=[1, 4],
  cams=[cam(0, 0, SF), cam(1, 0, SF), cam(2, 0, SF), cam(3, 0, MS), cam(4, 0, SF), cam(4, 2700, MP), cam(5, 0, SF), cam(5, 4200, MS), cam(6, 0, SF)],
  cuts=[dict(file='mills.png', at=112540, to=113050)],
  fx=[['cinematic-suspense-riser', 120000, 0.3], ['bass-boosted-vine-boom', 122120, 0.5]],
  colors={'Davis': C, 'Mills': C, 'Justin': C, 'Fields': C, 'RPA': Y, 'gold': Y, 'redemption': G, 'name': G, '$20,000': G}),
 dict(n='b2/r4', src='b41/r4.mp4', id='peyton6', top='Guess which legend told him this',
  segs=[[36660, 39200], [1200, 4900], [20600, 25500], [25500, 29700], [30500, 32400], [33900, 36600]],
  green=[38440, 24860, 31580], red=[], strobe=[1, 4],
  cams=[cam(0, 0, MS), cam(1, 0, LS), cam(2, 0, LS), cam(3, 0, TW), cam(3, 1800, MS), cam(4, 0, MP), cam(5, 0, MS)],
  cuts=[dict(file='peyton.png', at=31580, to=34800)],
  fx=[['cinematic-suspense-riser', 27400, 0.3], ['bass-boosted-vine-boom', 31580, 0.5]],
  colors={'signature': Y, 'deal': G, 'goated': G, 'pen': G, 'Peyton': C, 'Manning': C, 'beautiful': G}),
 dict(n='b2/r6', src='b41/r6.mp4', id='whack6', top='He told his biggest fans THIS to their face',
  segs=[[81300, 83300], [59100, 63000], [64200, 68500], [77800, 81300], [93280, 98500], [99000, 102000]],
  green=[60340, 98100, 101340], red=[83080], strobe=[1, 4],
  cams=[cam(0, 0, MP), cam(1, 0, LS), cam(2, 0, MS), cam(3, 0, MS), cam(4, 0, MS), cam(4, 3500, MP), cam(5, 0, TW)],
  cuts=[],
  fx=[['cinematic-suspense-riser', 79300, 0.3], ['bass-boosted-vine-boom', 97800, 0.45]],
  colors={'traveling': G, 'Trevors': G, 'whack': Y, 'funny': G, 'Jags': C, 'fans': C, 'videos': C}),
]
Mu = [('joyful-chess-slowed.mp3', 84700), ('du-bist-full.mp3', 42050), ('blue-yung-kai.mp3', 37240), ('du-bist-gut-genug.mp3', 30000)]
out = []
for i, p in enumerate(P):
    for t in p['green'] + p['red'] + [c['at'] for c in p['cuts']]:
        assert any(a <= t < b for a, b in p['segs']), (p['id'], t)
    out.append({'id': p['id'], 'src': p['src'], 'segs': p['segs'], 'top': p['top'], 'words': W(p['n']), 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': fix, 'colors': p['colors'], 'music': {'file': Mu[i][0], 'beat': Mu[i][1], 'level': 0.25},
                'label': lab, 'cams': p['cams'], 'fx': p['fx'], 'cuts': p['cuts']})
    print(p['id'], sum(b - a for a, b in p['segs']) / 1000, 's')
json.dump(out, open(sys.argv[2], 'w'))
