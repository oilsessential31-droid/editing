# pd-fin2: final only, wide behind-the-table angle only. hook = Slaymaker celebrating (slow) -> 11-11 exchange (Mr. T throws, Slaymaker throws)
# -> VS freeze -> winning throw slow-mo zoom, +10 -> celebration. whoosh on every throw, uranium. source:
# python3 -P src.py wc5.mp4 public/pd/fin2.mp4 '[[251.35,252.15,0.5],[234.75,239.75,1],[249.1,250.3,1],[250.3,251.35,0.4],[251.35,252.15,1]]'
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import seg_out, merge
HIT = 10330
segs = [[0, 1600], [1600, 6600], [6600, 6900, 1200], [6900, 7800], [7800, 10425], [10425, 11225, 1500]]
W = [990, 415, 1.32]
p = dict(id='pd-fin2', src='pd/fin2.mp4', fz='pd/fzf2', title='THIS FINAL WAS INSANE', titleEmo='1f92f', titleFrom=1600, titleSize=58,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, hit=HIT, smooth=[7800, 10425],
  cams=[[0, 880, 400, 1.45], [1600, 900, 410, 1.35],
        [1600] + W, [6600] + W,
        [6600, 955, 400, 1.4], [6900, 955, 400, 1.4],
        [6900, 955, 400, 1.4], [7800, 965, 450, 1.15], [8150, 975, 350, 1.6], [8450, 995, 520, 1.9], [8650, 1000, 690, 2.2], [10250, 997, 690, 2.3],
        [10450, 985, 640, 1.5], [10850, 960, 540, 1.0], [11225, 960, 540, 1.0]],
  arrows=[dict(at=0, to=1600, text='HE JUST WON THE FINAL', emo='1f3c6', size=80, fixed=[540, 520], pts=[[0, 842, 330], [1600, 842, 330]])],
  notes=[dict(at=1700, to=4000, text='ALL TIED UP 11-11', emo='1f633')],
  vs=dict(at=6900, a=dict(text='SLAYMAKER', x=885, y=300), b=dict(text='MR. T', x=1065, y=300), size=70, w=520),
  pops=[dict(at=HIT, text='+10', x=997, y=690, dur=880)],
  score=dict(**{'from': 1600, 'to': 11225}, names=['SLAYMAKER', 'MR. T'], steps=[[1600, 11, 11], [HIT, 21, 11]]),
  music=dict(file='pd-uranium.mp3', steps=[[0, 0.11], [1600, 0.07], [6900, 0.16], [HIT, 0.16]]),
  fx=[['fast-whoosh', 3150, 0.6], ['fast-whoosh', 5900, 0.6], ['fast-whoosh', 7980, 0.7], ['jorho-flash', HIT, 0.45]])
p['music']['from'] = 36930 - seg_out(segs, HIT)
merge(sys.argv[1], p)
