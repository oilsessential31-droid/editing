# Samham x Nike (Clip Farm), deag (ZipString) style. builds a cut file per plan from vlog ranges and merges the plan into src/plans/deag/plans.json.
# usage: python3 -P mk.py <vlog_tx.json> <plans.json> <id>   (prints the src.py ranges to cut)
import json, sys
W0 = json.load(open(sys.argv[1]))
fixes = {}
for w in W0:
    if w['s'] in fixes: w['w'] = fixes[w['s']]
P = {
 'nk-pump': dict(title='Nike let Samham try a jacket you can *PUMP UP* [1f92f]',
   ranges=[(499.0, 499.85), (477.36, 480.9), (483.58, 486.3), (489.4, 492.4), (493.08, 497.4), (517.2, 519.9)], pads=[0, 0, 0, 1100, 0, 2300],
   holds=[(3, 'SAMHAM', 1054, 280, 60)],
   crops=[(499.0, 499.85, 960, 540, 1), (477.36, 479.8, 1250, 540, 1), (479.8, 480.9, 1080, 540, 1), (483.58, 486.3, 900, 540, 1),
          (489.4, 490.0, 1150, 540, 1), (490.0, 492.4, 980, 540, 1), (493.08, 497.4, 980, 540, 1), (517.2, 519.9, 1080, 540, 1)],
   end=('*NO WAY*', '1f92f'), music=('pd-uranium.mp3', ('drop', 36930), 0.08, 0.18),
   pops=[{'emo': '1f92f', 're': '^(pump|way)'}]),
 'nk-fleece': dict(title='Samham settled London vs New York for *Nike Tech* [1f440]',
   ranges=[(541.6, 545.4), (625.6, 626.4), (630.06, 635.85), (639.7, 641.5), (647.5, 648.55), (651.7, 655.6)], pads=[0, 0, 0, 1100, 0, 2300],
   holds=[(3, 'SAMHAM', 1415, 330, 80)],
   crops=[(541.6, 542.84, 850, 540, 1), (542.84, 545.4, 1450, 540, 1), (625.6, 626.4, 1300, 540, 1), (630.06, 635.85, 420, 540, 1),
          (639.7, 641.5, 1500, 540, 1), (647.5, 648.55, 420, 540, 1), (651.7, 654.9, 420, 540, 1), (654.9, 655.6, 1450, 540, 1)],
   end=('*LONDON MADE IT A UNIFORM*', '1f525'), music=('pd-pegadora.mp3', ('drop', 60050), 0.08, 0.18),
   pops=[{'emo': '1f525', 're': '^(tech|uniform)'}]),
}
pid = sys.argv[3]; q = P[pid]
offs = []; t = 0
for a, b in q['ranges']: offs.append((a, b, t)); t += int(round((b - a) * 1000))
def fm(s):
    for a, b, o in offs:
        if a - 1e-6 <= s < b + 1e-6: return o + int(round((s - a) * 1000))
    return None
words = []
for a, b, o in offs:
    for w in W0:
        if a <= w['s'] < b and w['w']: words.append({'text': w['w'], 'startMs': o + int(round((w['s'] - a) * 1000))})
segs = [[o, o + int(round((b - a) * 1000))] + ([q['pads'][i]] if q['pads'][i] else []) for i, (a, b, o) in enumerate(offs)]
holds = [{'at': segs[i][1], 'tag': tg, 'x': x, 'y': y, 'r': r, 'zs': 1.4} for i, tg, x, y, r in q['holds']]
crops = []
for a, b, cx, cy, s in q['crops']:
    o0, o1 = fm(a), fm(b - 0.001)
    crops.append([o0 - (300 if o0 == 0 else 0), o1 + 300, cx, cy, s])
T = sum(s[1] - s[0] + (s[2] if len(s) > 2 else 0) for s in segs) - (segs[-1][2] if len(segs[-1]) > 2 else 0)
f, beat, lv, dl = q['music']
if isinstance(beat, tuple): beat = beat[1] - T  # song's peak drop lands on the end freeze
plan = {'id': pid, 'src': f'nike/{pid}.mp4', 'fz': f'nike/fz-{pid}', 'title': q['title'], 'segs': segs, 'holds': holds, 'words': words, 'crops': crops,
        'leaks': [], 'end': {'text': q['end'][0], 'emo': q['end'][1]}, 'music': {'file': f, 'beat': beat, 'level': lv, 'dropAt': T, 'dropLevel': dl}, 'fx': []}
plan.update(pops=q['pops'], tw=True)
old = json.load(open(sys.argv[2])); old = [p for p in old if p['id'] != pid] + [plan]
json.dump(old, open(sys.argv[2], 'w'))
print(json.dumps([[a, b, 1] for a, b in q['ranges']]))
print('segs', segs, 'holds', [h['at'] for h in holds], 'T', T)
