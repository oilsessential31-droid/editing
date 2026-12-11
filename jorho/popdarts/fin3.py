# pd-fin3: final remix, wide angle only. hook = Mr. T reacting (slow) -> 11-11 exchange -> VS freeze -> winning throw slow-mo, +10 -> celebration. sigilo. source:
# python3 -P src.py wc5.mp4 public/pd/fin3.mp4 '[[251.4,252.15,0.5],[234.75,239.75,1],[249.1,250.3,1],[250.3,251.35,0.4],[251.35,252.15,1]]'
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import seg_out, merge
HIT = 10230
segs = [[0, 1500], [1500, 6500], [6500, 6800, 1200], [6800, 7700], [7700, 10325], [10325, 11125, 1500]]
W = [990, 415, 1.32]
p = dict(id='pd-fin3', src='pd/fin3.mp4', fz='pd/fzf3', title='THE FINAL CAME DOWN TO THIS', titleEmo='1f633', titleFrom=1500, titleSize=50,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, hit=HIT, smooth=[7700, 10325],
  cams=[[0, 1060, 400, 1.5], [1500, 1050, 410, 1.42],
        [1500] + W, [6500] + W,
        [6500, 955, 400, 1.4], [6800, 955, 400, 1.4],
        [6800, 955, 400, 1.4], [7700, 965, 450, 1.15], [8050, 975, 350, 1.6], [8350, 995, 520, 1.9], [8550, 1000, 690, 2.2], [10150, 997, 690, 2.3],
        [10350, 985, 640, 1.5], [10750, 960, 540, 1.0], [11125, 960, 540, 1.0]],
  arrows=[dict(at=0, to=1500, text='LOOK AT MR. T', emo='1f633', size=86, fixed=[540, 560], pts=[[0, 1080, 320], [1500, 1075, 323]])],
  notes=[dict(at=1600, to=3800, text='"BACK TO ALL 11s"', emo='1f440')],
  vs=dict(at=6800, a=dict(text='SLAYMAKER', x=885, y=300), b=dict(text='MR. T', x=1065, y=300), size=70, w=520),
  pops=[dict(at=HIT, text='+10', x=997, y=690, dur=880)],
  score=dict(**{'from': 1500, 'to': 11125}, names=['SLAYMAKER', 'MR. T'], steps=[[1500, 11, 11], [HIT, 21, 11]]),
  music=dict(file='pd-sigilo.mp3', steps=[[0, 0.11], [1500, 0.07], [6800, 0.16], [HIT, 0.16]]),
  fx=[['fast-whoosh', 3050, 0.6], ['fast-whoosh', 5800, 0.6], ['fast-whoosh', 7880, 0.7], ['jorho-flash', HIT, 0.45]])
p['music']['from'] = 36880 - seg_out(segs, HIT)
merge(sys.argv[1], p)
