import json, sys
S = '/tmp/claude-0/s/006186900770/scratchpad'
w = json.load(open(S + '/rtr/tx.json')); w = w['words'] if isinstance(w, dict) else w
OFF = 250.0
words = []
for x in w:
    if not (250 <= x['s'] < 434): continue
    t = x['w'].strip()
    if t.startswith(',') and words:
        words[-1]['text'] += t; continue
    words.append({'text': t, 'startMs': round((x['s'] - OFF) * 1000)})
segs = [[179920, 181900], [1900, 4300], [7080, 9280], [11840, 21100], [25000, 33900, 3000]]
T = sum(b - a + (p[0] if p else 0) for a, b, *p in segs)
drop = T - 3000
plan = {
  'id': 'clix-pc', 'src': 'rtr/pc.mp4',
  'title': 'His dad made him sign a CONTRACT for a PC [1f62d]',
  'segs': segs, 'words': words,
  'crops': [[179000, 182000, 845, 470, 560], [0, 179000, 845, 520, 640]],
  'acts': [{'at': 1900, 'text': '*MOMENTS EARLIER*', 'dur': 1500},
           {'at': 11840, 'text': '*DAD WRITES A CONTRACT*', 'dur': 1900},
           {'at': 26600, 'text': '*WAGERS 1V1S FOR $50*', 'dur': 1900}],
  'pops': [{'at': 181180, 'emo': '1f4b0'}, {'at': 1950, 'emo': '23ea'}, {'at': 8100, 'emo': '1f633'},
           {'at': 16800, 'emo': '1f480'}, {'at': 32900, 'emo': '1f92f'}],
  'wm': 'wmb.png',
  'end': {'text': '*PAID IT ALL BACK IN 2 WEEKS*', 'emo': ['1f62d', '1f480'], 'face': [845, 440, 540], 'still': 'rtr/end.jpg'},
  'music': {'file': 'music/sp-runaway-hot.mp3', 'beat': 53780 - drop, 'level': 0.04, 'dropAt': drop, 'dropLevel': 1.0},
}
json.dump([plan], open(S + '/ed/src/plans.json', 'w'))
print('T', T, 'drop', drop, 'beat', 53780 - drop)
