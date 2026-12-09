# deagzzz-style Popdarts clip (West Coast Wild Card 2026 final) appended to the deag plans
import json, sys
D, OUT = sys.argv[1], sys.argv[2]
OFF = 230000  # public/pd/fin.mp4 starts at 230 s of the 5 min cut
raw = json.load(open(D + '/wc.json')); raw = raw['words'] if isinstance(raw, dict) else raw
W = []
for x in raw:
    s = int(x['s'] * 1000)
    if not (OFF <= s < OFF + 40000): continue
    t = x['w']
    if t.lower().startswith('nick') or 252900 <= s < 256900: t = ''
    W.append({'text': t, 'startMs': s - OFF})
o = lambda a: a - OFF
segs = [[238900, 241300, 1100], [241300, 247300], [252400, 257200], [257850, 262300], [264700, 267950, 2300]]
crops = [[238000, 240000, 960], [240000, 241300, 405], [241300, 243690, 1240], [243690, 245000, 840], [245000, 246500, 1050], [246500, 247400, 800],
         [252000, 255020, 1000], [255020, 256200, 900], [256200, 257300, 1000], [257800, 263000, 940], [264000, 268500, 960]]
p = {'id': 'pd-champ', 'src': 'pd/fin.mp4', 'words': W, 'fz': 'pd/fz',
     'title': 'The way this *championship* ended [1f62d]', 'cta': ['GET POPDARTS FOR CHRISTMAS [1f381]', 'GIVE THE GIFT OF POPDARTS'],
     'segs': [[o(a), o(b)] + s[2:] for s in segs for a, b in [s[:2]]],
     'holds': [{'at': o(241300), 'tag': 'SLAYMAKER', 'x': 340, 'y': 190, 'r': 100, 'zs': 1.0, 'more': [{'tag': 'MR. T', 'x': 410, 'y': 600, 'r': 70}]}],
     'crops': [[o(a), o(b), cx, 540, 1] for a, b, cx in crops],
     'leaks': [], 'end': {'text': '*CHAMPION*', 'emo': '1f3c6'},
     'music': {'file': 'zs-raya.mp3', 'beat': 0, 'level': 0.14, 'dropAt': 0, 'dropLevel': 0.3}, 'fx': []}
T = sum(s[1] - s[0] + (s[2] if len(s) > 2 else 0) for s in p['segs']) - p['segs'][-1][2]
p['music']['dropAt'] = T; p['music']['beat'] = 127100 - T
P = [q for q in json.load(open(OUT)) if q['id'] != p['id']] + [p]
json.dump(P, open(OUT, 'w'))
print(p['id'], T + 2300, p['music'])
