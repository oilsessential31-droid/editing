import json, sys
D = sys.argv[1]
Y, C, G = '#F9FC35', '#21F5E6', '#58EE28'
W = [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in json.load(open(D + '/yla.json'))]
base = {'Marlin': 'Marlon', "Marlin's": "Marlon's", 'Jake': 'Jay', 'maga': 'mog-off', 'toggy': 'Togi', 'fucking': 'f***ing', 'young': 'YoungLA', 'la': '', 'LA': '',
        'younger': 'YoungLA', 'lay': '', 'leaf': '', 'Scully': 'skully', 'very': 'Gary'}
lab = 'BODYBUILDERS vs MODELS'
TOGI = (1320, 1.5, 330); LUKE = (500, 1.5, 330); TABLE = (925, 1.0, 540)
RUN = (1000, 1.0, 540); MARL = (880, 1.4, 300); INT = (1080, 1.0, 540)
def cam(si, off, f): return [si, off, f[0], f[1], f[2]]
P = [
 dict(id='yla2-burberry', top='A Burberry model compared Burberry to YoungLA', emo='1f440',
  segs=[[282900, 286300], [272000, 275000], [275190, 286300], [287530, 292000], [293700, 300000]],
  green=[284830, 291010, 298410], red=[274170], strobe=[1, 3],
  cams=[cam(0, 0, MARL), cam(1, 0, MARL), cam(2, 0, INT), cam(2, 5500, MARL), cam(3, 0, INT), cam(3, 2500, MARL), cam(4, 0, MARL)],
  fx=[['cinematic-suspense-riser', 289500, 0.3], ['bass-boosted-vine-boom', 291010, 0.5]],
  colors={'Burberry': Y, 'comparison': Y, 'belong': G, 'Calvin': C, 'Klein': C, 'YoungLA': G, 'cake': G, 'lungs': Y}),
 dict(id='yla2-walk', top='A real BURBERRY model just hit the YoungLA runway', emo='1f633',
  segs=[[170880, 173900], [165180, 170400], [173900, 175400], [175480, 183100], [259000, 268100], [272000, 275000]],
  green=[173400, 166280, 182560, 261050], red=[274170], strobe=[1, 4],
  cams=[cam(0, 0, RUN), cam(1, 0, RUN), cam(2, 0, RUN), cam(3, 0, TABLE), cam(4, 0, TABLE), cam(4, 5500, MARL), cam(5, 0, MARL)],
  fx=[['cinematic-suspense-riser', 259000, 0.3], ['bass-boosted-vine-boom', 261050, 0.5]],
  colors={'Burberry': Y, 'model': Y, 'professional': C, 'Marlon': G, 'YoungLA': G, 'skully': C, 'Gary': C, 'losing': Y}),
 dict(id='yla2-togi', top="Togi told his mom he'd walk the runway…", emo='1f480',
  segs=[[146120, 148900], [150120, 156100], [165180, 170400], [170880, 173900], [282900, 286300]],
  green=[147700, 154680, 166280, 284830], red=[148520], strobe=[2, 4], nogary=True,
  cams=[cam(0, 0, TOGI), cam(1, 0, LUKE), cam(1, 500, TOGI), cam(2, 0, RUN), cam(3, 0, RUN), cam(4, 0, MARL)],
  fx=[['cinematic-suspense-riser', 163500, 0.3], ['bass-boosted-vine-boom', 166280, 0.5]],
  colors={'model': Y, 'commentating': Y, 'childhood': C, 'dreams': C, 'mom': G, 'runway': G, 'Marlon': G, 'belong': G, 'Burberry': Y}),
 dict(id='yla2-aura', top='Marlon vs Jay Cutler: who has more AURA?', emo='1f440',
  segs=[[141000, 145900], [130280, 138700], [165180, 170400], [234370, 237500], [249970, 255900], [282900, 286300]],
  green=[142960, 134600, 166280, 251310], red=[], strobe=[2, 4],
  cams=[cam(0, 0, TOGI), cam(1, 0, TOGI), cam(2, 0, RUN), cam(3, 0, RUN), cam(4, 0, RUN), cam(5, 0, MARL)],
  fx=[['cinematic-suspense-riser', 248000, 0.3], ['bass-boosted-vine-boom', 251310, 0.5]],
  colors={'Marlon': G, "Marlon's": G, 'face': Y, 'card': Y, 'aura': G, 'Jay': C, 'Cutler': C, 'favorite': Y, 'belong': G}),
]
def snap(segs):
    ws = sorted(x['startMs'] for x in W); o = []
    for a, b in segs:
        ins = [t for t in ws if a - 60 <= t < b]
        if ins:
            a = min(a, ins[0] - 90); last = ins[-1]; nx = [t for t in ws if t > last]
            b = max(b, last + min(650, (nx[0] - last if nx else 900) - 60))
        o.append([a, b])
    return o
out = []
for p in P:
    for t in p['green'] + p['red']:
        assert any(a <= t < b for a, b in p['segs']), (p['id'], t)
    fx = dict(base)
    if p.get('nogary'): fx.pop('very')
    out.append({'id': p['id'], 'src': 'b41/yla.mp4', 'segs': snap(p['segs']), 'top': p['top'], 'emo': p['emo'], 'words': W, 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': fx, 'colors': p['colors'], 'music': {'file': 'du-bist-full.mp3', 'beat': 40000, 'level': 0},
                'label': lab, 'cams': p['cams'], 'fx': p['fx'], 'cuts': []})
    print(p['id'], round(sum(b - a for a, b in out[-1]['segs']) / 1000, 1), 's')
json.dump(out, open(sys.argv[2], 'w'))
