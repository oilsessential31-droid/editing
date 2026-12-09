# Popdarts suspense clips: build-up, name freeze, slow-mo flight with WAIT FOR IT, beat drop + punch on the landing
import json, sys
D, OUT = sys.argv[1], sys.argv[2]
raw = json.load(open(D + '/wc.json')); raw = raw['words'] if isinstance(raw, dict) else raw
def words(pieces, slow):  # pieces: (src a, src b, file offset) real-time parts; slow: file ms where the slow-mo starts
    W = [{'text': x['w'], 'startMs': int(round((x['s'] - a) * 1000)) + off} for a, b, off in pieces for x in raw if a <= x['s'] < b - 0.05]
    W += [{'text': t, 'startMs': slow + 120 + 380 * i} for i, t in enumerate(['WAIT', 'FOR', 'IT...'])]
    return sorted(W, key=lambda w: w['startMs'])
CTA = ['GET POPDARTS FOR CHRISTMAS [1f381]', 'GIVE THE GIFT OF POPDARTS']
P = [
  # tk.mp4 = [16.0-19.75] [44.0-44.45] [44.45-45.33 @0.4x] [45.33-57.15] [67.0-69.75]
  {'id': 'pd-tknob', 'src': 'pd/tk.mp4', 'fz': 'pd/fz', 'title': 'He ended the whole match on his *first dart* [1f633]', 'cta': CTA,
   'words': words([(16.0, 19.75, 0), (45.33, 57.15, 6400), (67.0, 69.75, 18220)], 4200),
   'segs': [[0, 3750], [3750, 4200, 1100], [4200, 18220], [18220, 20970, 2300]],
   'holds': [{'at': 4200, 'tag': 'CAT HEAD DAD', 'x': 842, 'y': 330, 'r': 40, 'zs': 1.35}],
   'crops': [[0, 3750, 1150, 540, 1], [3750, 4200, 900, 540, 1], [4200, 6400, 960, 560, 1.5], [6400, 9770, 900, 540, 1],
             [9770, 11000, 760, 540, 1], [11000, 13700, 700, 540, 1], [13700, 14300, 600, 540, 1], [14300, 15000, 860, 540, 1],
             [15000, 18220, 1000, 540, 1], [18220, 21000, 760, 540, 1]],
   'end': {'text': '*T-KNOBBER*', 'emo': '1f92f'}, 'hit': 6400, 'fx': [['heartbeat-loud', 4200, 0.7, 2200]]},
  # wg.mp4 = [117.85-119.0] [119.0-120.9 @0.5x] [120.9-123.0] [126.8-128.5 unused] [129.18-139.75]
  {'id': 'pd-wiggle', 'src': 'pd/wg.mp4', 'fz': 'pd/fz', 'title': 'Watch how this dart *refused to fall* [1f633]', 'cta': CTA,
   'words': words([(117.85, 119.0, 0), (120.9, 123.0, 4950), (129.18, 139.75, 8750)], 1150),
   'segs': [[0, 1150, 1100], [1150, 7050], [8750, 19320, 2300]],
   'holds': [{'at': 1150, 'tag': 'SLAYMAKER', 'x': 840, 'y': 335, 'r': 40, 'zs': 1.35}],
   'crops': [[0, 1150, 950, 540, 1], [1150, 4950, 1000, 560, 1.8], [4950, 7050, 960, 540, 1.1], [8750, 19400, 950, 540, 1]],
   'end': {'text': '*CALCULATED*', 'emo': '1f9e0'}, 'hit': 4950, 'fx': [['heartbeat-loud', 1150, 0.7, 3800]]},
]
for p in P:
    tl, t = 0, {}
    for a, b, *pad in p['segs']:
        if a <= p['hit'] <= b: hitOut = tl + p['hit'] - a
        tl += b - a + (pad[0] if pad else 0)
    p['leaks'] = []
    p['music'] = {'file': 'zs-raya.mp3', 'beat': 127100 - hitOut, 'level': 0.14, 'dropAt': hitOut, 'dropLevel': 0.3}
    print(p['id'], tl, p['music'])
ids = {p['id'] for p in P}
json.dump([q for q in json.load(open(OUT)) if q['id'] not in ids] + P, open(OUT, 'w'))
