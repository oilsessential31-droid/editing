# Marlon x Reach, deag (ZipString) style. builds a cut file per plan from vlog ranges and merges the plan into src/plans/deag/plans.json.
# usage: python3 -P mk.py <vlog_tx.json> <plans.json> <id>   (prints the src.py ranges to cut)
import json, sys
W0 = json.load(open(sys.argv[1]))
fixes = {2365.8: "they've", 2366.06: 'really', 2372.04: 'conservation', 1083.34: 'tertiary', 2363.84: '', 2363.12: '', 2363.44: '', 2363.7: ''}
for w in W0:
    if w['s'] in fixes: w['w'] = fixes[w['s']]
P = {
 'mr-school': dict(title='Marlon found out how *diamonds* pay for school in Botswana [1f4da]',
   ranges=[(1080.0, 1092.85), (106.7, 112.75), (1092.95, 1106.1)], pads=[1100, 0, 2300],
   holds=[(0, 'MARLON', 1725, 330, 110)],  # hold at end of range 0, Marlon in the studio
   crops=[(1080.0, 1092.85, 1440, 540, 1), (106.7, 108.48, 975, 450, 1), (108.48, 109.99, 1000, 450, 1), (109.99, 112.75, 860, 450, 1), (1092.95, 1106.1, 1440, 540, 1)],
   end=('*FREE EDUCATION*', '1f4da'), music=('experience-einaudi.mp3', 30000, 0.168, 0.39)),
 'mr-safari': dict(title='Marlon learned what *diamonds* did for Botswana [1f48e]',
   ranges=[(2364.3, 2378.5), (2387.05, 2392.0), (2402.7, 2409.2)], pads=[0, 1100, 2300],
   holds=[(1, 'MARLON', 1200, 320, 120)],
   crops=[(2364.3, 2368.95, 860, 460, 1), (2368.95, 2369.55, 1150, 480, 1), (2369.55, 2378.5, 860, 460, 1), (2387.05, 2392.0, 1150, 500, 1),
          (2402.7, 2406.62, 860, 460, 1), (2406.62, 2409.2, 1250, 540, 1)],
   end=('*ALL ABOUT THE DIAMONDS*', '1f48e'), music=('blue-yung-kai.mp3', 20000, 0.168, 0.39)),
 'mr-blueprint': dict(title="Marlon found out where Botswana's *diamond* money goes [1f91d]",
   ranges=[(84.9, 89.95), (101.9, 106.65), (196.1, 206.6), (212.4, 216.9)], pads=[0, 1100, 0, 2300],
   holds=[(1, 'MARLON', 1600, 300, 110)],
   crops=[(84.9, 85.37, 780, 540, 1), (85.37, 88.5, 520, 540, 1), (88.5, 89.95, 420, 540, 1), (101.9, 106.65, 1000, 540, 1),
          (196.1, 198.5, 1350, 540, 1), (198.5, 203.74, 1560, 540, 1), (203.74, 205.24, 540, 540, 1), (205.24, 206.6, 920, 540, 1),
          (212.4, 212.98, 780, 540, 1), (212.98, 214.0, 900, 540, 1), (214.0, 216.9, 680, 540, 1)],
   end=('*SHARED BY EVERYONE*', '1f91d'), music=('interstellar-piano.mp3', 60000, 0.168, 0.39)),
 'mr-english': dict(title='Marlon learned how *diamonds* got Botswana reading [1f4da]',
   ranges=[(2569.3, 2582.0), (2599.5, 2604.7), (2608.74, 2612.9), (2619.68, 2623.3)], pads=[1100, 0, 0, 2300],
   holds=[(0, 'MARLON', 1440, 330, 110)],
   crops=[(2569.3, 2575.0, 540, 540, 1), (2575.0, 2582.0, 700, 540, 1), (2599.5, 2604.7, 560, 540, 1), (2608.74, 2612.9, 640, 540, 1),
          (2619.68, 2623.3, 960, 540, 1)],
   end=('*BUILT ON DIAMONDS*', '1f48e'), music=('sp-takemyhand.mp3', 25000, 0.168, 0.39)),
 'mr-school20': dict(title='Marlon found out most students in Botswana study for *FREE* [1f4da]',
   ranges=[(1081.06, 1088.98), (106.75, 109.2), (1089.65, 1092.85), (1102.5, 1105.9)], pads=[1100, 0, 0, 2300],
   holds=[(0, 'MARLON', 1725, 330, 110)],
   crops=[(1081.06, 1088.98, 1440, 540, 1), (106.75, 108.48, 975, 450, 1), (108.48, 109.2, 1000, 450, 1), (1089.65, 1092.85, 1440, 540, 1), (1102.5, 1105.9, 1440, 540, 1)],
   end=('*FREE EDUCATION*', '1f4da'), music=('experience-einaudi.mp3', 30000, 0.168, 0.39)),
 'mr-safari20': dict(title='Marlon learned what *really* runs Botswana [1f48e]',
   ranges=[(2369.56, 2374.35), (2364.32, 2367.95), (2387.05, 2391.95), (2406.62, 2408.95)], pads=[0, 0, 1100, 2300],
   holds=[(2, 'MARLON', 1200, 320, 120)],
   crops=[(2369.56, 2374.35, 860, 460, 1), (2364.32, 2367.95, 860, 460, 1), (2387.05, 2391.95, 1150, 500, 1), (2406.62, 2408.95, 1250, 540, 1)],
   end=('*ALL ABOUT THE DIAMONDS*', '1f48e'), music=('blue-yung-kai.mp3', 20000, 0.168, 0.39)),
 'mr-blueprint20': dict(title="Marlon found out *diamonds* are 80% of Botswana's money [1f48e]",
   ranges=[(86.4, 89.95), (101.9, 106.4), (197.0, 201.95), (203.85, 206.6)], pads=[0, 1100, 0, 2300],
   holds=[(1, 'MARLON', 1600, 300, 110)],
   crops=[(86.4, 88.5, 520, 540, 1), (88.5, 89.95, 420, 540, 1), (101.9, 106.4, 1000, 540, 1), (197.0, 198.5, 1350, 540, 1), (198.5, 201.95, 1560, 540, 1),
          (203.85, 205.24, 540, 540, 1), (205.24, 206.6, 920, 540, 1)],
   end=('*SHARED BY EVERYONE*', '1f91d'), music=('interstellar-piano.mp3', 60000, 0.168, 0.39)),
 'mr-english20': dict(title='Marlon learned *diamonds* got 80% of Botswana reading English [1f4da]',
   ranges=[(2572.06, 2575.95), (2577.76, 2581.95), (2600.58, 2604.7), (2619.68, 2623.3)], pads=[0, 1100, 0, 2300],
   holds=[(1, 'MARLON', 1440, 330, 110)],
   crops=[(2572.06, 2575.0, 540, 540, 1), (2575.0, 2575.95, 700, 540, 1), (2577.76, 2581.95, 700, 540, 1), (2600.58, 2604.7, 560, 540, 1), (2619.68, 2623.3, 960, 540, 1)],
   end=('*BUILT ON DIAMONDS*', '1f48e'), music=('sp-takemyhand.mp3', 25000, 0.168, 0.39)),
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
plan = {'id': pid, 'src': f'mar/{pid}.mp4', 'fz': f'mar/fz-{pid}', 'title': q['title'], 'segs': segs, 'holds': holds, 'words': words, 'crops': crops,
        'leaks': [], 'end': {'text': q['end'][0], 'emo': q['end'][1]}, 'music': {'file': f, 'beat': beat, 'level': lv, 'dropAt': T, 'dropLevel': dl}, 'fx': []}
if pid.endswith('20'): plan.update(pops={'emo': '1f48e', 're': 'diamond'}, tw=True)
old = json.load(open(sys.argv[2])); old = [p for p in old if p['id'] != pid] + [plan]
json.dump(old, open(sys.argv[2], 'w'))
print(json.dumps([[a, b, 1] for a, b in q['ranges']]))
print('segs', segs, 'holds', [h['at'] for h in holds], 'T', T)
