# ZipString x ClipHouse: Shark Tank clip, white layout, red title, a7 captions
import json, sys
D = sys.argv[1]; out_path = sys.argv[2]
Y = '#F9FC35'
RAW = json.load(open(D + '/' + (sys.argv[3] if len(sys.argv) > 3 else 'st') + '.json'))
W = [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in RAW]
END = {int(x['s'] * 1000): int(x['e'] * 1000) for x in RAW}
for i in range(len(W) - 1):  # "zip string" -> ZipString
    if W[i]['text'].lower() == 'zip' and W[i + 1]['text'].lower().strip('.,!?') == 'string':
        W[i]['text'] = 'ZipString'; W[i + 1]['text'] = ''
for w in W:
    if w['text'].lower() == 'reddit': w['text'] = 'Reddit'
    if w['text'].lower().startswith('arachnid'): w['text'] = ''  # product name spelling unsure
def fw(word, a, b):
    for x in W:
        if a <= x['startMs'] < b and x['text'].lower().strip('.,!?$').startswith(word): return x['startMs']
    raise SystemExit('no word ' + word)
def snap(segs):
    ws = sorted(x['startMs'] for x in W); o = []
    for a, b in segs:
        ins = [t for t in ws if a - 60 <= t < b]
        if ins:
            a = max(0, min(a, ins[0] - 90)); last = ins[-1]; nx = [t for t in ws if t > last]
            b = max(b, last + min(650, (nx[0] - last if nx else 900) - 60))
        o.append([a, b])
    return o
P = [dict(id='zs-tank', src='zs/st.mp4', top="The *Sharks* weren't expecting this", emo='1f633',
  segs=[[91800, 127300], [192400, 204700]], keys=['swirl', 'social'], strobe=[1],
  hi=['35', 'miles', 'safe', 'touch', 'swirl', 'corkscrew', 'step', 'pop', 'portal', 'ZipString', 'smooth', 'storm', 'cool', '20', 'million', 'views', 'Reddit', 'nuts', 'toy'],
  fx=[('anime-wow', 127150, 0, 0.35), ('vine-boom', 197800, 1, 0.4)],
  music=('zs-joyful.mp3', 45000, 0.13)),
 dict(id='zs-shooter', src='zs/inv.mp4', top='He actually built a real-life *web shooter*', emo='1f92f',
  segs=[[0, 11000], [15600, 24100], [25100, 34320], [70000, 76700], [94600, 106500]], keys=['perfected', 'wheels', 'frankenstein', 'uv', 'screens'], strobe=[1, 2, 3, 4],
  hi=['first', 'web', 'shooter', 'mess', 'retracts', 'instantly', 'ZipString', 'two', 'years', 'perfected', '35', 'miles', 'touch', 'hurt', 'grab', 'Frankenstein', 'prototypes', 'sleek', 'UV', 'glow', 'trillion', 'screens', 'real', 'toys'],
  fx=[('vine-boom', 7550, 0, 0.4), ('mg-shimmer', 70100, 3, 0.35)],
  music=('zs-pushglide.mp3', 30000, 0.12))]
out = []
for p in [q for q in P if len(sys.argv) < 5 or q['id'] == sys.argv[4]]:
    sg = snap(p['segs'])
    green = [fw(k, a, b) for k, (a, b) in zip(p['keys'], sg)]
    f, beat, lvl = p['music']
    out.append({'id': p['id'], 'src': p['src'], 'segs': sg, 'top': p['top'], 'emo': p['emo'], 'words': W, 'green': green, 'red': [],
                'strobeSegs': p['strobe'], 'fix': {}, 'colors': {h: Y for h in p['hi']}, 'music': {'file': f, 'beat': beat, 'level': lvl},
                'fx': [[n, t, v] for n, t, si, v in p['fx']], 'caps': 'a7', 'wordY': 1400, 'loud': True, 'light': True, 'topSize': 58, 'wideX': 960})
    print(p['id'], round(sum(b - a for a, b in sg) / 1000, 1), 's', green)
json.dump(out, open(out_path, 'w'))
