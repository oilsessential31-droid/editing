import json, sys
D = sys.argv[1]
Y, C, G = '#F9FC35', '#21F5E6', '#58EE28'
def W(p): return [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in json.load(open(D + '/' + p + '.json'))]
fix = {'$10': '$10,000', ',000': '', '60': '60%', '%': '', 'padding': 'pad in', 'Higgsfield': 'Higgsfield'}
P = [
 dict(n='pA', id='hf-4m', top='Higgsfield spends over $4M a MONTH on AI', emo='1f4b8',
  segs=[[35600, 40320], [20020, 31400], [32320, 34800], [35600, 40320], [42520, 44100], [44700, 49800], [50080, 55500]],
  green=[39880, 45980, 54100], red=[42520], strobe=[1, 3], music=('joyful-chess-slowed.mp3', 84700),
  fx=[['cinematic-suspense-riser', 33000, 0.25], ['bass-boosted-vine-boom', 39880, 0.4]],
  colors={'$4': Y, 'million': Y, '$10,000': G, '400': C, 'Higgsfield': G, 'Wow': Y}),
 dict(n='pA', id='hf-legal', top='He thought AI would replace these jobs. He was wrong', emo='1f914',
  segs=[[239020, 242500], [203480, 205400], [207400, 215700], [216680, 222600], [224780, 233900], [235800, 242500], [243740, 255700]],
  green=[209660, 231560, 245420, 254000], red=[218280], strobe=[2, 5], music=('du-bist-full.mp3', 42050),
  fx=[['cinematic-suspense-riser', 249500, 0.25], ['bass-boosted-vine-boom', 254000, 0.4]],
  colors={'legal': Y, 'support': Y, 'replaced': Y, 'mistakes': Y, '10': C, '40': C, 'elimination': G, '60%': C, 'B2B': G, 'AI': G}),
 dict(n='pB', id='hf-homes', top='He made over $1M… and owns ZERO property', emo='1f979',
  segs=[[16760, 20700], [21620, 22900], [23280, 45500], [46420, 46700], [48820, 53200], [53400, 59600], [60140, 63500], [64160, 68500]],
  green=[29640, 33280, 52440, 61160], red=[20580], strobe=[2, 6], music=('blue-yung-kai.mp3', 37240),
  fx=[['cinematic-suspense-riser', 26000, 0.25], ['bass-boosted-vine-boom', 29640, 0.4]],
  colors={'property': Y, 'million': G, 'apartments': C, 'parents': C, 'sacrificed': Y, 'Tesla': G, 'Lamborghini': Y, 'Porsche': Y}),
 dict(n='pB', id='hf-son', top='One full day with his son in 3 months', emo='1f979',
  segs=[[105360, 114200], [74740, 81900], [83240, 93300], [94320, 104600], [114920, 121500]],
  green=[107460, 77540, 91360, 121060], red=[], strobe=[1, 4], music=('blue-yung-kai.mp3', 37240),
  fx=[['cinematic-suspense-riser', 102500, 0.25], ['bass-boosted-vine-boom', 107460, 0.4]],
  colors={'one': Y, 'day': Y, 'son': G, '90': C, 'Higgsfield': G, 'wife': C, 'five': C, 'luckier': G, 'hard': Y}),
]
out = []
for p in P:
    for t in p['green'] + p['red']:
        assert any(a <= t < b for a, b in p['segs']), (p['id'], t)
    out.append({'id': p['id'], 'src': f"b41/hf/{p['n']}.mp4", 'segs': p['segs'], 'top': p['top'], 'emo': p['emo'], 'words': W(p['n']), 'green': p['green'], 'red': p['red'],
                'strobeSegs': p['strobe'], 'fix': fix, 'colors': p['colors'], 'wideX': 940, 'music': {'file': p['music'][0], 'beat': p['music'][1], 'level': 0.1},
                'wm': 'b41/hf/wm.png', 'fx': p['fx'], 'cuts': []})
    print(p['id'], round(sum(b - a for a, b in p['segs']) / 1000, 1), 's')
json.dump(out, open(sys.argv[2], 'w'))

# snap cuts so no word is clipped: start just before the first word, end after the last word finishes
def snap(n, segs):
    ws = sorted(x['startMs'] for x in W(n))
    out2 = []
    for a, b in segs:
        inside = [t for t in ws if a - 60 <= t < b]
        if inside:
            a = min(a, inside[0] - 90)
            last = inside[-1]; nxt = [t for t in ws if t > last]
            gap = (nxt[0] - last) if nxt else 900
            b = max(b, last + min(650, gap - 60))
        out2.append([a, b])
    return out2
for q, p in zip(out, P):
    q['segs'] = snap(p['n'], q['segs']); p['segs'] = q['segs']
# per-shot framing: wide shots crop to the speaker (Alex left / Harry right), close-ups stay centered
WIDE = {'pA': [(21.6, 35.4), (58.4, 62.4), (75.0, 85.0), (109.0, 113.8), (137.2, 137.8), (159.0, 168.4), (223.4, 232.2), (245.2, 251.2), (262.8, 270.4)],
        'pB': [(12.0, 18.8), (40.2, 43.2), (58.6, 72.0), (86.0, 93.8), (115.0, 127.4)]}
HARRY = {'pA': [(32.3, 34.8), (42.5, 44.1)], 'pB': [(16.7, 18.9), (21.6, 22.9)]}
CLOSE, ALEX, HAR = (940, 1.0, 540), (290, 2.1, 430), (1490, 2.1, 430)
def frame_at(n, t):
    w = any(a <= t < b for a, b in WIDE[n])
    if not w: return CLOSE
    return HAR if any(a <= t < b for a, b in HARRY[n]) else ALEX
for q, p in zip(out, P):
    cams = []
    for si, (a, b) in enumerate(q['segs']):
        last = None; t = a
        while t < b:
            fr = frame_at(p['n'], t / 1000)
            if fr != last: cams.append([si, t - a, fr[0], fr[1], fr[2]]); last = fr
            t += 200
    q['cams'] = cams
json.dump(out, open(sys.argv[2], 'w'))
