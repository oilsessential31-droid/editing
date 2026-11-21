import json, sys
D = sys.argv[1]
Y, C, G = '#F9FC35', '#21F5E6', '#58EE28'
W = [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in json.load(open(D + '/yla.json'))]
fix = {'Jake': 'Jay', 'maga': '', '$152': '', ',000': '$152,000', 'LA.': 'LA', 'young': 'Young', 'la': 'LA', 'Terasoff,': ''}
lab = 'BODYBUILDERS vs MODELS'
LS = (470, 1.5, 430); RS = (1350, 1.5, 430); TW = (960, 1.0, 540); RW = (960, 1.05, 520)
def cam(si, off, f): return [si, off, f[0], f[1], f[2]]
P = [
 dict(id='yla-negative', top='He went NEGATIVE $152,000',
  segs=[[766200, 768900], [740600, 742400], [751100, 753200], [760100, 762500], [764200, 768900], [770200, 775200], [789900, 793400], [797900, 798700]],
  green=[767450, 742170, 798030], red=[766550], strobe=[1, 6],
  cams=[cam(0, 0, RW), cam(1, 0, LS), cam(2, 0, RS), cam(3, 0, LS), cam(4, 0, RS), cam(5, 0, RW), cam(6, 0, RW), cam(7, 0, RW)],
  fx=[['cinematic-suspense-riser', 789900, 0.3], ['bass-boosted-vine-boom', 798030, 0.5]],
  colors={'negative': Y, '$152,000': Y, 'million': G, 'taxes': C, 'equity': G, 'zero': Y}),
 dict(id='yla-aura', top='He gave MOST AURA to the last person you would expect',
  segs=[[836600, 838300], [825300, 829900], [841700, 843900], [847200, 850800], [851500, 856000], [861000, 866000]],
  green=[843610, 849690, 862230], red=[837410], strobe=[2, 5],
  cams=[cam(0, 0, RS), cam(1, 0, LS), cam(2, 0, RS), cam(3, 0, TW), cam(4, 0, RS), cam(5, 0, RS)],
  fx=[['cinematic-suspense-riser', 839700, 0.3], ['bass-boosted-vine-boom', 843390, 0.5]],
  colors={'aura': G, 'sound': Y, 'guy': Y, 'Griffin': C, 'noise': G, 'speak': C}),
 dict(id='yla-johnny', top="The host couldn't handle this model's walk",
  segs=[[413300, 419200], [421000, 427000], [427700, 432500], [433500, 437000], [439800, 442700]],
  green=[414010, 431610, 442130], red=[418870], strobe=[1, 3],
  cams=[cam(0, 0, RW), cam(1, 0, LS), cam(2, 0, RW), cam(3, 0, RW), cam(4, 0, LS)],
  fx=[['cinematic-suspense-riser', 427700, 0.3], ['bass-boosted-vine-boom', 431610, 0.5]],
  colors={'Johnny': C, 'pants': Y, 'goosebumps': G, 'miles': Y, 'toe': G, 'website': C}),
 dict(id='yla-jay', top='Bodybuilder vs model: who won the AURA battle?',
  segs=[[252600, 255900], [130200, 136700], [140500, 146000], [249900, 252500], [1061400, 1068500]],
  green=[134600, 145580, 251310], red=[], strobe=[1, 3],
  cams=[cam(0, 0, RW), cam(1, 0, LS), cam(2, 0, LS), cam(3, 0, RW), cam(4, 0, RS)],
  fx=[['cinematic-suspense-riser', 248000, 0.3], ['bass-boosted-vine-boom', 251310, 0.5]],
  colors={'aura': G, 'Jay': C, 'Cutler': C, 'Marlin': Y, 'face': Y, 'card': Y, 'first': G}),
]
out = []
for p in P:
    for t in p['green'] + p['red']:
        assert any(a <= t < b for a, b in p['segs']), (p['id'], t)
    out.append({'id': p['id'], 'src': 'b41/yla.mp4', 'segs': p['segs'], 'top': p['top'], 'words': W, 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': fix, 'colors': p['colors'], 'music': {'file': 'du-bist-full.mp3', 'beat': 40000, 'level': 0},
                'label': lab, 'cams': p['cams'], 'fx': p['fx'], 'cuts': []})
    print(p['id'], round(sum(b - a for a, b in p['segs']) / 1000, 1), 's')
json.dump(out, open(sys.argv[2], 'w'))
