import json, sys
S = sys.argv[1]
Y, C, G = '#F9FC35', '#21F5E6', '#58EE28'
def W(p): return [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in json.load(open(S + '/' + p + '.json'))]
base = {'101': '1/1', '-to': 'to', '-week': 'week', 'T': '', '-law': 'T-Law', 'layer': 'lair', 'shit': 'sh*t'}
lab = 'TREVOR LAWRENCE · NFL QB'
LS = (400, 1.55, 470); MS = (960, 1.7, 430); MP = (960, 1.85, 430); TW = (715, 1.15, 500); SF = (520, 1.45, 330)
def cam(si, off, f): return [si, off, f[0], f[1], f[2]]
P = [
 dict(n='b2/r1', src='b41/r1.mp4', id='plays8', top='How many plays does an NFL QB have to learn?',
  segs=[[14240, 17960], [0, 2700], [18420, 23760], [36820, 42700], [48840, 54640]], green=[17020, 640, 52600], red=[], strobe=[1, 3],
  cams=[cam(0, 0, MS), cam(1, 0, LS), cam(2, 0, MS), cam(3, 0, MS), cam(3, 3500, MP), cam(4, 0, MS), cam(4, 3700, MP)], cuts=[],
  fx=[['cinematic-suspense-riser', 49000, 0.3], ['bass-boosted-vine-boom', 52600, 0.5]],
  colors={'playbook': G, 'hundreds': Y, 'plays': C, 'eight': Y, '10': Y, 'everything': G, 'inventory': C}),
 dict(n='b7/p16', src='b41/p16.mp4', id='nt8', top='Ripping National Treasures with an NFL QB… wait for the end',
  segs=[[62000, 63800], [28160, 32000], [43540, 46000], [55500, 58800], [64800, 71000], [77000, 82400]], green=[28260, 31860, 67560], red=[78180], strobe=[1, 5],
  cams=[cam(0, 0, SF), cam(1, 0, SF), cam(2, 0, SF), cam(3, 0, MS), cam(4, 0, MS), cam(4, 2500, MP), cam(5, 0, TW), cam(5, 1200, MP)], cuts=[],
  fx=[['cinematic-suspense-riser', 76000, 0.3], ['bass-boosted-vine-boom', 78180, 0.5]],
  colors={'National': G, 'Treasures': G, 'electric': Y, 'Marino': C, 'Dan': C, 'Ew': Y, 'sling': G, 'Trevor': Y}),
 dict(n='b7/p15', src='b41/p15.mp4', id='tlaw8', top='They made a pack where EVERY card is him',
  segs=[[21600, 24600], [9580, 12600], [15500, 21600], [24600, 29237]], green=[23520, 18660, 20760], red=[22940], strobe=[1, 3],
  cams=[cam(0, 0, TW), cam(0, 1100, MP), cam(1, 0, LS), cam(2, 0, LS), cam(2, 5100, MS), cam(3, 0, MP), cam(3, 1500, LS)], cuts=[],
  fx=[['cinematic-suspense-riser', 15600, 0.3], ['bass-boosted-vine-boom', 20760, 0.5]],
  colors={'T-Law': G, 'Trevor': Y, 'Lawrence': Y, 'weird': Y, 'every': G, 'card': C, 'wax': C}),
 dict(n='b2/r7', src='b41/r7.mp4', id='coverage8', top='He knows the coverage before the ball is even snapped',
  segs=[[106700, 109000], [66580, 70500], [76460, 83100], [87260, 90300], [109000, 114000]], green=[107760, 77240, 112960], red=[], strobe=[1, 4],
  cams=[cam(0, 0, MP), cam(1, 0, MS), cam(2, 0, TW), cam(2, 2500, MS), cam(3, 0, MP), cam(4, 0, MS), cam(4, 3400, MP)], cuts=[],
  fx=[['cinematic-suspense-riser', 109500, 0.3], ['bass-boosted-vine-boom', 112960, 0.45]],
  colors={'cover': Y, 'three': Y, 'seam': G, 'coverages': G, 'wide': G, 'open': G, 'formation': C, 'motion': C, 'rip': Y}),
 dict(n='b7/p16', src='b41/p16.mp4', id='patch8', top='Why one patch is worth $15,000 and another is a NAPKIN',
  segs=[[0, 3700], [4059, 9700], [9800, 15400], [15480, 19900]], green=[2740, 13820], red=[8500], strobe=[1, 3],
  fix={',000,': '$10,000', ',000': '$15,000', '10': '', '15': ''},
  cams=[cam(0, 0, SF), cam(1, 0, SF), cam(1, 5200, MS), cam(2, 0, SF), cam(2, 2500, MS), cam(2, 3000, SF), cam(3, 0, SF)], cuts=[],
  fx=[['cinematic-suspense-riser', 6200, 0.3], ['bass-boosted-vine-boom', 8500, 0.5]],
  colors={'$15,000': G, '$10,000': G, 'patch': Y, 'jaguars': C, 'napkin': Y, 'swoosh': G, 'Nike': C}),
 dict(n='b2/r12', src='b41/r12.mp4', id='lair8', top='Would an NFL QB come back to rip cards with them?',
  segs=[[5560, 9040], [0, 3140], [3660, 5300], [9860, 14600], [15420, 20800]], green=[6980, 14460], red=[20620], strobe=[1, 3],
  cams=[cam(0, 0, LS), cam(1, 0, LS), cam(2, 0, LS), cam(2, 1300, MP), cam(3, 0, MS), cam(3, 3800, MP), cam(4, 0, MS), cam(4, 2800, TW)], cuts=[],
  fx=[['cinematic-suspense-riser', 9900, 0.3], ['bass-boosted-vine-boom', 14460, 0.45]],
  colors={'lair': G, 'Florida': C, 'golf': C, 'awesome': G, 'welcome': G, 'Jacksonville': C, 'Colts': Y, 'chill': G}),
 dict(n='b13/p18', src='b41/p18.mp4', id='sale8', top='Does he even know what his most expensive card sold for?',
  segs=[[28620, 32800], [0, 2600], [5060, 5800], [6980, 13000], [17120, 22500], [24200, 27300], [33200, 33992]], green=[31660, 1180, 8840], red=[5060], strobe=[1, 3],
  fix={'$20': '', ',000.': '$20,000', ',000': '$20,000'},
  cams=[cam(0, 0, SF), cam(1, 0, SF), cam(2, 0, SF), cam(3, 0, MS), cam(3, 2600, SF), cam(4, 0, SF), cam(5, 0, SF), cam(6, 0, MP)], cuts=[],
  fx=[['cinematic-suspense-riser', 24300, 0.3], ['bass-boosted-vine-boom', 33200, 0.5]],
  colors={'expensive': Y, 'sale': G, 'ever': Y, '$20,000': G, '$500': Y, 'redeem': C, 'time': C, 'dislike': Y}),
 dict(n='b2/r5', src='b41/r5.mp4', id='artist8', top='His favorite artist… then they surprised him',
  segs=[[60540, 62300], [65860, 71100], [71540, 76000], [76800, 80500]], green=[69020, 77400], red=[], strobe=[1, 3],
  fix={'Jeffy': 'Jeff', 'Luft,': 'Lawrence,', 'Luft': 'Lawrence'},
  cams=[cam(0, 0, LS), cam(1, 0, MS), cam(1, 3000, MP), cam(2, 0, MS), cam(3, 0, LS), cam(3, 2600, MP)],
  cuts=[dict(file='tiger.png', at=77400, to=80400)],
  fx=[['cinematic-suspense-riser', 75600, 0.3], ['bass-boosted-vine-boom', 77400, 0.5]],
  colors={'Chris': C, 'Stapleton': C, 'mom': G, 'dad': G, 'Tiger': C, 'gifts': Y, 'artist': Y, 'toes': G}),
]
Mu = [('blue-yung-kai.mp3', 37240), ('du-bist-full.mp3', 42050), ('joyful-chess-slowed.mp3', 84700), ('du-bist-gut-genug.mp3', 30000)]
out = []
for i, p in enumerate(P):
    for t in p['green'] + p['red'] + [c['at'] for c in p['cuts']]:
        assert any(a <= t < b for a, b in p['segs']), (p['id'], t)
    out.append({'id': p['id'], 'src': p['src'], 'segs': p['segs'], 'top': p['top'], 'words': W(p['n']), 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': {**base, **p.get('fix', {})}, 'colors': p['colors'],
                'music': {'file': Mu[i % 4][0], 'beat': Mu[i % 4][1], 'level': 0.25}, 'label': lab, 'cams': p['cams'], 'fx': p['fx'], 'cuts': p['cuts']})
    print(p['id'], sum(b - a for a, b in p['segs']) / 1000, 's')
json.dump(out, open(sys.argv[2], 'w'))
