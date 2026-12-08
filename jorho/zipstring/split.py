# split-screen reaction style plan (ZipString UGC)
import json, sys
D = sys.argv[1]
raw = json.load(open(D + '/ugc_a.json'))
W = [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in raw]
FIX = {(9600, 9650): 'ZipString', (9700, 9750): '', (9960, 10000): 'Arachna', (10220, 10300): '', (19680, 19700): 'tangles', (24240, 24800): '', (42420, 42500): 'glows', (49460, 49500): 'lengths'}
for w in W:
    for (a, b), t in FIX.items():
        if a <= w['startMs'] < b: w['text'] = t
P = [{'id': 'zs-split', 'src': 'zs/ugca_v.mp4', 'segs': [[2000, 10300], [14500, 36000], [37300, 47000], [47100, 54300]], 'words': W,
  'crops': [[0, 4900, 420, 520, 1.5, 620, 1450, 1.0], [4900, 6600, 668, 840, 1.6, 600, 1450, 1.0], [6600, 9000, 610, 650, 1.5, 560, 1450, 1.0],
            [21900, 25000, 600, 820, 1.4, 540, 1300, 1.1], [9000, 36500, 580, 760, 2.0, 560, 1080, 1.0], [36500, 60000, 600, 820, 1.4, 540, 1300, 1.1]],
  'notes': [{'at': 5540, 'to': 6700, 'text': 'NO CONTEXT', 'emo': '1f633'}, {'at': 18960, 'to': 21500, 'text': 'NO TANGLES. NO RELOADING.'},
            {'at': 41400, 'to': 43200, 'text': 'IT ACTUALLY GLOWS', 'emo': '1f92f'}],
  'gray': [[5540, 6700]], 'full': [[43280, 44100]], 'music': {'file': 'zs-pushglide.mp3', 'beat': 20000, 'level': 0.12}, 'fx': [['record-scratch', 5560, 0.4]]}]
json.dump(P, open(sys.argv[2], 'w'))
