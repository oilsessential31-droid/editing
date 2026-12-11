# pd-qf2: Dad game remix, wide angle only. hook = Dad arms up (slow) -> his throw -> VS freeze -> slow-mo T-knobber -> celebration -> ref flipping boards -> replay. raya (slowed). source:
# python3 -P src.py wc5.mp4 public/pd/qf2.mp4 '[[45.5,46.4,0.5],[43.88,44.05,1],[44.05,45.45,0.4],[45.45,48.4,1],[60.2,62.9,1]]'
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import seg_out, merge
HIT = 5150  # src 45.322
segs = [[0, 1800], [1800, 1970, 1200], [1970, 5470], [5470, 8420], [8420, 11120, 1500]]
W = [935, 420, 1.3]
p = dict(id='pd-qf2', src='pd/qf2.mp4', fz='pd/fzq2', title='IT TOOK TWO DARTS', titleEmo='1f633', titleFrom=1800, titleSize=58,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, hit=HIT, smooth=[5470],
  cams=[[0, 870, 400, 1.45], [1800, 880, 410, 1.38],
        [1800] + W, [1970] + W,
        [1970] + W, [2950, 950, 380, 1.3], [3450, 950, 360, 1.5], [3750, 975, 470, 1.8], [3950, 995, 640, 2.2], [5100, 1005, 650, 2.3],
        [5300, 990, 600, 1.6], [5600, 940, 520, 1.15], [6700, 900, 480, 1.15], [7100, 760, 420, 1.15], [8420, 760, 420, 1.15],
        [8420] + W, [11120] + W],
  arrows=[dict(at=0, to=1800, text='HE HIT A T⁠-⁠KNOBBER', emo='1f525', size=80, fixed=[540, 330], pts=[[0, 815, 235], [900, 819, 235], [1800, 824, 235]]),
          dict(at=7100, to=8420, text='THE REF STARTED FLIPPING BOARDS', emo='1f631', size=62, fixed=[540, 1250], pts=[[7100, 560, 150], [7420, 585, 135], [7920, 570, 210], [8420, 585, 210]])],
  notes=[dict(at=HIT, to=5470, text='T⁠-⁠KNOBBER', emo='1f3af'),
         dict(at=5470, to=7000, text='"YOU\'VE GOT TO BE KIDDING ME"', emo='1f62d'),
         dict(at=8520, to=11120, text='INSTANT REPLAY', emo='1f440')],
  vs=dict(at=1970, size=62, w=470, a=dict(text='CAT HEAD DAD', x=815, y=300), b=dict(text='B. SLAYMAKER', x=1052, y=300)),
  pops=[dict(at=HIT, text='+10', x=1012, y=640)],
  music=dict(file='zs-raya.mp3', steps=[[0, 0.11], [1800, 0.07], [1970, 0.16], [HIT, 0.16], [8420, 0.11]]),
  fx=[['fast-whoosh', 2020, 0.6], ['jorho-flash', HIT, 0.45]])
p['music']['from'] = 78150 - seg_out(segs, HIT)
merge(sys.argv[1], p)
