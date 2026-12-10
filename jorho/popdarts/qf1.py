# pd-qf1: Cat Head Dad vs B. Slaymaker only, wide behind-the-table angle only. hook = ref flipping the boards (slow) -> Dad's throw ->
# VS freeze -> slow-mo T-knobber -> celebration -> broadcast replay. whoosh on the throw, sigilo. source:
# python3 -P src.py wc5.mp4 public/pd/qf1.mp4 '[[46.9,48.4,0.6],[43.88,44.05,1],[44.05,45.45,0.4],[45.45,46.9,1],[60.2,62.9,1]]'
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import seg_out, merge
HIT = 5850  # dart settles on the knob (src 45.322)
segs = [[0, 2500], [2500, 2670, 1200], [2670, 6170], [6170, 7620], [7620, 10320, 1500]]
W = [935, 420, 1.3]
p = dict(id='pd-qf1', src='pd/qf1.mp4', fz='pd/fzq1', title='DAD STRENGTH IS REAL', titleEmo='1f525', titleFrom=2500, titleSize=58,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, hit=HIT, smooth=[6170],
  cams=[[0, 700, 420, 1.15], [2500, 760, 420, 1.15],
        [2500] + W, [2670] + W,
        [2670] + W, [3650, 950, 380, 1.3], [4150, 950, 360, 1.5], [4450, 975, 470, 1.8], [4650, 995, 640, 2.2], [5800, 1005, 650, 2.3],
        [6000, 990, 600, 1.6], [6300, 940, 520, 1.15], [7620, 900, 480, 1.15],
        [7620] + W, [10320] + W],
  arrows=[dict(at=500, to=2500, text='THE REF STARTED FLIPPING BOARDS', emo='1f631', size=66, fixed=[540, 1250], pts=[[500, 450, 100], [833, 585, 135], [1667, 570, 210], [2500, 585, 210]])],
  notes=[dict(at=HIT, to=6170, text='T⁠-⁠KNOBBER', emo='1f3af'),
         dict(at=6170, to=7620, text='"YOU\'VE GOT TO BE KIDDING ME"', emo='1f62d'),
         dict(at=7720, to=10320, text='INSTANT REPLAY', emo='1f440')],
  vs=dict(at=2670, size=62, w=470, a=dict(text='CAT HEAD DAD', x=815, y=300), b=dict(text='B. SLAYMAKER', x=1052, y=300)),
  pops=[dict(at=HIT, text='+10', x=1012, y=640)],
  music=dict(file='pd-sigilo.mp3', steps=[[0, 0.11], [2500, 0.07], [2670, 0.16], [HIT, 0.16], [7620, 0.11]]),
  fx=[['fast-whoosh', 2700, 0.6], ['jorho-flash', HIT, 0.45]])
p['music']['from'] = 36880 - seg_out(segs, HIT)
merge(sys.argv[1], p)
