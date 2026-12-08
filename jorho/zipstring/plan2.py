# ZipString x ClipHouse batch 2: Shark Tank + UGC only (no branded content)
import json, sys
D = sys.argv[1]; out_path = sys.argv[2]
Y = '#F9FC35'
def load(name, fix):
    raw = json.load(open(D + '/' + name + '.json'))
    W = [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in raw]
    for i in range(len(W) - 1):
        a, b = W[i]['text'].lower(), W[i + 1]['text'].lower().strip('.,!?')
        if a == 'zip' and b == 'string': W[i]['text'] = 'ZipString'; W[i + 1]['text'] = ''
        if b in ('%',): W[i]['text'] += '%'; W[i + 1]['text'] = ''
        if W[i]['text'].startswith('$') and W[i + 1]['text'].startswith(',000'): W[i]['text'] += ',000'; W[i + 1]['text'] = ''
    for w in W:
        if w['text'].lower().startswith('dude'): w['text'] = 'Dude'
        if w['text'].lower().startswith('perfect') and 229000 < w['startMs'] < 230000: w['text'] = 'Perfect'
        for (t0, t1), new in fix.items():
            if t0 <= w['startMs'] < t1: w['text'] = new
    return W
def fw(W, word, a, b):
    for x in W:
        if a <= x['startMs'] < b and x['text'].lower().strip('.,!?$').startswith(word): return x['startMs']
    raise SystemExit('no word ' + word)
def snap(W, segs):
    ws = sorted(x['startMs'] for x in W); o = []
    for a, b in segs:
        ins = [t for t in ws if a - 60 <= t < b]
        if ins:
            a = max(0, min(a, ins[0] - 90)); last = ins[-1]; nx = [t for t in ws if t > last]
            b = max(b, last + min(650, (nx[0] - last if nx else 900) - 60))
        o.append([a, b])
    return o
P = [dict(id='zs-bid', tx='st', fix={}, src='zs/st.mp4', top='The Sharks started a *bidding war* over this', emo='1f633',
  segs=[[280700, 285300], [354400, 359800], [360600, 363300], [363600, 366000], [372100, 374800], [91800, 112600], [476400, 483700], [500000, 505200]],
  keys=[None, None, None, None, 'nine', 'swirl', None, 'sharks'], strobe=[5, 6, 7],
  hi=['10%', '9%', 'nine', 'percent', 'royalty', 'equity', 'buck', '20%', '15%', 'deal', 'sharks', 'two', '$100,000', 'extra', '35', 'miles', 'safe', 'touch', 'swirl', 'corkscrew', 'step', 'pop', 'portal'],
  fx=[], wordY=1250, music=('zs-joyful.mp3', 80000, 0.12)),
 dict(id='zs-double', tx='st', fix={}, src='zs/st.mp4', top='Two Sharks teamed up just to get *this* toy', emo='1f633',
  segs=[[402600, 412300], [417000, 419100], [448300, 451300], [64400, 79400], [116300, 127300], [476400, 483700]],
  keys=[None, 'double', None, 'yo', 'smooth', None], strobe=[3, 5],
  hi=['together', '20%', '$100,000', 'double', 'trouble', 'two', 'sharks', '15%', 'no', 'yo', 'Rubik', 'Cube', 'future', 'toy', 'ZipString', 'smooth', 'storm', 'cool', 'deal'],
  fx=[], wordY=1250, music=('zs-pushglide.mp3', 90000, 0.12)),
 dict(id='zs-house', tx='st', fix={}, src='zs/st.mp4', top='Even the Sharks agreed this toy belongs in *every house*', emo='1f92f',
  segs=[[457100, 461500], [300100, 312400], [312600, 319400], [103300, 110400], [173100, 181300], [227000, 243600]],
  keys=[None, 'kings', None, 'corkscrew', 'handheld', 'perfect'], strobe=[3, 4, 5],
  hi=['every', 'house', 'agree', 'category', 'kings', 'toys', 'wonderful', 'corkscrew', 'step', 'pop', 'handheld', 'prototype', 'loved', 'Dude', 'Perfect', 'nationwide', 'tour', '50', 'countries', '200', 'million', 'views'],
  fx=[], wordY=1250, size=54, music=('zs-joyful.mp3', 100000, 0.12)),
 dict(id='zs-ugc', tx='ugc_a', fix={(9960, 10000): 'Arachna', (10220, 10300): '', (19680, 19700): 'tangles', (24240, 24800): '', (42420, 42500): 'glows.', (49460, 49500): 'lengths.'},
  src='zs/ugca.mp4', top='Wait until you see what *this thing* does', emo='1f92f',
  segs=[[2000, 10300], [14500, 36000], [37300, 54300]], keys=['what', 'miles', 'favorite'], strobe=[1, 2],
  hi=['gosh', 'ZipString', 'Arachna', '35', 'miles', 'instantly', 'hand', 'reload', 'up', 'down', 'sideways', 'knock', 'grab', 'favorite', 'light', 'glows', 'cool', 'retracts', 'five', 'glow', 'dark', 'USB-C'],
  fx=[('anime-wow', 44000, 0.3)], music=('zs-pushglide.mp3', 60000, 0.12))]
out = []
for p in [q for q in P if len(sys.argv) < 4 or q['id'] == sys.argv[3]]:
    W = load(p['tx'], p['fix'])
    sg = snap(W, p['segs'])
    green = [fw(W, k, a, b) for k, (a, b) in zip(p['keys'], sg) if k]
    f, beat, lvl = p['music']
    out.append({'id': p['id'], 'src': p['src'], 'segs': sg, 'top': p['top'], 'emo': p['emo'], 'words': W, 'green': green, 'red': [],
                'strobeSegs': p['strobe'], 'fix': {}, 'colors': {h: Y for h in p['hi']}, 'music': {'file': f, 'beat': beat, 'level': lvl},
                'fx': [list(x) for x in p['fx']], 'caps': 'a7', 'wordY': p.get('wordY', 1400), 'loud': True, 'light': True, 'topSize': p.get('size', 58), 'wideX': 960})
    print(p['id'], round(sum(b - a for a, b in sg) / 1000, 1), 's', green)
json.dump(out, open(out_path, 'w'))
