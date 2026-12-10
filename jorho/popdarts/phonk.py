# Popdarts phonk short (pd-px): celebration cold-open with arrow labels, CHAMPION vs PRO freeze, slow-mo knobber, +10, Christmas CTA
# source: python3 -P src.py wc5.mp4 public/pd/px.mp4 '[[276.7,279.6,1],[243.55,245.0,1],[275.95,276.95,1],[234.6,238.1,1],[249.0,250.3,1],[250.3,251.35,0.4],[251.35,252.15,1],[252.4,254.7,1],[257.9,259.5,1],[264.7,268.15,1]]'
import json, sys
OUT = sys.argv[1]
segs = [[0, 1600], [4250, 7550], [7800, 7950, 1200], [7950, 12275], [12275, 14575], [14700, 16175], [16175, 19625, 1500]]
lead = [0, 0, 0, 0, 0, 125, 0]
HIT = 11380
def out(f):
    t = 0
    for s in segs:
        if s[0] <= f < s[1]: return t + f - s[0]
        t += s[1] - s[0] + (s[2] if len(s) > 2 else 0)
p = dict(id='pd-px', src='pd/px.mp4', fz='pd/fzx', title='ONE SHOT FROM 11 TO 21', titleEmo='1f92f', titleFrom=4250,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, lead=lead, hit=HIT,
  cams=[[0, 990, 415, 1.3], [1600, 985, 415, 1.36],
        [4250, 950, 540, 1.0], [7550, 950, 540, 1.08],
        [7800, 955, 400, 1.4], [7950, 955, 400, 1.4],
        [7950, 955, 400, 1.4], [8850, 965, 450, 1.15], [9200, 975, 350, 1.6], [9500, 995, 520, 1.9], [9700, 1000, 690, 2.2], [11300, 997, 690, 2.3],
        [11500, 985, 640, 1.5], [11900, 960, 540, 1.0], [12275, 960, 540, 1.0],
        [12275, 960, 540, 1.15], [12900, 970, 500, 1.6], [13300, 975, 470, 2.2], [14575, 975, 460, 2.4],
        [14700, 980, 540, 1.1], [16175, 980, 540, 1.12],
        [16175, 950, 540, 1.1], [19625, 950, 540, 1.15]],
  arrows=[dict(at=0, to=1600, text='CHAMPION', emo='1f451', size=110, pts=[[0, 990, 300], [800, 1005, 260], [1600, 986, 260]], lx=760, ly=170),
          dict(at=13550, to=14575, text='KNOBBER', emo='1f3af', pts=[[13550, 992, 385], [13900, 958, 365], [14200, 975, 365], [14575, 975, 375]])],
  notes=[dict(at=4250, to=7550, text="IT'S ALL TIED UP", emo='1f633'),
         dict(at=14700, to=16175, text='"WHAT BETTER WAY TO END IT?"'),
         dict(at=16235, to=17235, text='"YOU ARE THE CHAMPION"', emo='1f451'),
         dict(at=17235, to=19625, text='"IT\'S INSANE. I CAN\'T IMAGINE IT."')],
  vs=dict(at=7950, a=dict(text='CHAMPION', x=885, y=300), b=dict(text='PRO', x=1065, y=300)),
  pops=[dict(at=HIT, text='+10', x=997, y=690)],
  score=dict(**{'from': 4250}, names=['SLAYMAKER', 'MR. T'], steps=[[4250, 11, 11], [HIT, 21, 11]]),
  music=dict(file='pd-uranium.mp3', **{'from': 36930 - out(HIT)}, steps=[[0, 0.10], [4250, 0.08], [7950, 0.18], [HIT, 0.16]]),
  fx=[['pd-shing', 9100, 0.55], ['jorho-flash', HIT, 0.45]])
# the hook piece was lengthened to one continuous take (cooler dump into the shoulder lift): 1300 ms earlier start
SH = 1300
def sh(x): return x + SH if x >= 1600 else x
p['segs'] = [[0, 1600 + SH]] + [[sh(s[0]), sh(s[1])] + s[2:] for s in segs[1:]]
p['cams'] = [[0, 990, 415, 1.3], [1300, 990, 415, 1.3], [2900, 985, 415, 1.36]] + [[sh(c[0])] + c[1:] for c in p['cams'][2:]]
# head centre of the champion through the take (MIL tracker, faces.py, every 100 ms); label sits fixed, arrow tip tracks the head
p['arrows'][0].update(to=2900, fixed=[430, 1130], pts=[[0, 982, 268], [100, 990, 248], [200, 1018, 234], [300, 1040, 240], [400, 1048, 248], [500, 1048, 264], [600, 1038, 258], [700, 1028, 246], [800, 1018, 238], [900, 1018, 228], [1000, 1010, 190], [1100, 1000, 164], [1200, 992, 152], [1300, 974, 138], [1400, 958, 120], [1500, 946, 92], [1600, 934, 62], [1700, 944, 62], [1800, 960, 62], [1900, 988, 72], [2000, 1010, 106], [2100, 1008, 140], [2200, 1002, 158], [2300, 998, 158], [2400, 992, 152], [2500, 996, 164], [2600, 1004, 166], [2700, 1006, 168], [2800, 1002, 174], [2900, 1002, 174]])
p['arrows'][0].pop('lx', None); p['arrows'][0].pop('ly', None)
p['score']['to'] = 16000  # hide the score pill for the post-game trophy + interview
for a in p['arrows'][1:]: a.update(at=sh(a['at']), to=sh(a['to']), pts=[[sh(q[0])] + q[1:] for q in a['pts']])
for n in p['notes']: n.update(at=sh(n['at']), to=sh(n['to']))
p['vs']['at'] = sh(p['vs']['at']); p['hit'] = sh(HIT); p['titleFrom'] = sh(p['titleFrom'])
for q in p['pops']: q['at'] = sh(q['at'])
p['score']['from'] = sh(p['score']['from']); p['score']['steps'] = [[sh(x[0])] + x[1:] for x in p['score']['steps']]
p['music']['steps'] = [[sh(x[0]), x[1]] for x in p['music']['steps']]
p['fx'] = [[x[0], sh(x[1]), x[2]] for x in p['fx']]
t = 0
for s in p['segs']:
    if s[0] <= p['hit'] < s[1]: hout = t + p['hit'] - s[0]
    t += s[1] - s[0] + (s[2] if len(s) > 2 else 0)
p['music']['from'] = 36930 - hout
old = json.load(open(OUT)) if __import__('os').path.exists(OUT) else []
json.dump([q for q in old if q['id'] != p['id']] + [p], open(OUT, 'w'), indent=1)
print('hit out', hout, 'songFrom', p['music']['from'], 'total', t, 'freeze', [s[1] for s in p['segs'] if len(s) > 2])
