# ZipString x ClipHouse: Shark Tank clip, white layout, red title, a7 captions
import json, sys
D = sys.argv[1]; out_path = sys.argv[2]
Y = '#F9FC35'
RAW = json.load(open(D + '/st.json'))
W = [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in RAW]
END = {int(x['s'] * 1000): int(x['e'] * 1000) for x in RAW}
for i in range(len(W) - 1):  # "zip string" -> ZipString
    if W[i]['text'].lower() == 'zip' and W[i + 1]['text'].lower().strip('.,!?') == 'string':
        W[i]['text'] = 'ZipString'; W[i + 1]['text'] = ''
for w in W:
    if w['text'].lower() == 'reddit': w['text'] = 'Reddit'
def fw(word, a, b):
    for x in W:
        if a <= x['startMs'] < b and x['text'].lower().strip('.,!?$').startswith(word): return x['startMs']
    raise SystemExit('no word ' + word)
def snap(segs):
    ws = sorted(x['startMs'] for x in W); o = []
    for a, b in segs:
        ins = [t for t in ws if a - 60 <= t < b]
        if ins:
            a = min(a, ins[0] - 90); last = ins[-1]; nx = [t for t in ws if t > last]
            b = max(b, last + min(650, (nx[0] - last if nx else 900) - 60))
        o.append([a, b])
    return o
P = [dict(id='zs-tank', top="The *Sharks* weren't expecting this", emo='1f633',
  segs=[[91800, 127300], [192400, 204700]], keys=['swirl', 'social'], strobe=[1],
  hi=['35', 'miles', 'safe', 'touch', 'swirl', 'corkscrew', 'step', 'pop', 'portal', 'ZipString', 'smooth', 'storm', 'cool', '20', 'million', 'views', 'Reddit', 'nuts', 'toy'],
  fx=[('anime-wow', 127150, 0, 0.35), ('vine-boom', 197800, 1, 0.4)],
  music=('zs-joyful.mp3', 45000, 0.13))]
out = []
for p in P:
    sg = snap(p['segs'])
    green = [fw(k, a, b) for k, (a, b) in zip(p['keys'], sg)]
    f, beat, lvl = p['music']
    out.append({'id': p['id'], 'src': 'zs/st.mp4', 'segs': sg, 'top': p['top'], 'emo': p['emo'], 'words': W, 'green': green, 'red': [],
                'strobeSegs': p['strobe'], 'fix': {}, 'colors': {h: Y for h in p['hi']}, 'music': {'file': f, 'beat': beat, 'level': lvl},
                'fx': [[n, t, v] for n, t, si, v in p['fx']], 'caps': 'a7', 'wordY': 1400, 'loud': True, 'light': True, 'topSize': 58, 'wideX': 960})
    print(p['id'], round(sum(b - a for a, b in sg) / 1000, 1), 's', green)
json.dump(out, open(out_path, 'w'))
