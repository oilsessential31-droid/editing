# deagzzz-style full-bleed Shark Tank edit (ZipString bidding war)
import json, sys
D = sys.argv[1]
raw = json.load(open(D + '/st.json'))
raw = raw['words'] if isinstance(raw, dict) else raw
W = [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in raw]
for i in range(len(W) - 1):
    a, b = W[i]['text'].lower(), W[i + 1]['text'].lower().strip('.,!?')
    if a == 'zip' and b == 'string': W[i]['text'] = 'ZipString'; W[i + 1]['text'] = ''
    if b == '%': W[i]['text'] += '%'; W[i + 1]['text'] = ''
    if W[i]['text'].startswith('$') and W[i + 1]['text'].startswith(',000'): W[i]['text'] += ',000'; W[i + 1]['text'] = ''
    if a == 'nine' and b == 'percent': W[i]['text'] = '9%'; W[i + 1]['text'] = ''
X = lambda f: int(f * 1920)
P = [{'id': 'zs-deag', 'src': 'zs/st.mp4',
  'title': 'The sharks are fighting *all out* for this *product* [2620]', 'fz': 'zs/fz',
  'segs': [[354750, 360050, 1100], [360050, 363500, 1100], [363600, 365800], [370400, 374750], [91850, 112900], [402550, 407200, 1100], [476500, 483500, 2300]],
  'holds': [{'at': 360050, 'tag': 'ROBERT', 'x': 930, 'y': 245, 'r': 170, 'zs': 1.4}, {'at': 363500, 'tag': 'KEVIN', 'x': 935, 'y': 233, 'r': 185, 'zs': 1.4},
            {'at': 407200, 'tag': 'MARK', 'x': 1028, 'y': 274, 'r': 175, 'zs': 1.4}],
  'words': W,
  'crops': [[354000, 356620, X(.55), 540, 1], [356620, 360130, X(.5), 540, 1], [360130, 362260, 650, 420, 1.2], [362260, 363600, X(.45), 420, 1.2],
            [363600, 366000, X(.45), 420, 1.2], [369000, 370500, X(.4), 540, 1], [370500, 371600, X(.48), 540, 1], [371600, 374040, 672, 540, 1],
            [374040, 375000, X(.45), 540, 1], [89000, 96760, 1160, 540, 1], [96760, 97730, X(.45), 540, 1], [97730, 102800, 1150, 540, 1], [102800, 103770, 576, 540, 1], [103770, 106500, 960, 540, 1], [106500, 111080, 1150, 540, 1], [111080, 111980, 960, 540, 1], [111980, 113500, 1000, 540, 1],
            [402000, 403140, 1210, 540, 1], [403140, 404500, 460, 540, 1], [404500, 406040, 330, 540, 1], [406040, 409000, 1018, 540, 1],
            [476000, 477040, 960, 540, 1], [477040, 478580, 900, 540, 1], [478580, 479950, 1094, 540, 1], [479950, 481080, 864, 540, 1],
            [481080, 482110, 960, 540, 1], [482110, 484000, 1000, 540, 1], [501000, 506000, 960, 540, 1]],
  'leaks': [],
  'end': {'text': '*W PRODUCT?*', 'emo': '1f525'},
  'music': {'file': 'zs-raya.mp3', 'beat': 0, 'level': 0.3, 'dropAt': 0, 'dropLevel': 0.62},
  'fx': []}]
p = P[0]; T = sum(sg[1] - sg[0] + (sg[2] if len(sg) > 2 else 0) for sg in p['segs']) - p['segs'][-1][2]  # drop on the end freeze
p['music']['dropAt'] = T; p['music']['beat'] = 127100 - T
json.dump(P, open(sys.argv[2], 'w'))
