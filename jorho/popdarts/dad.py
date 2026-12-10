# pd-dad: Cat Head Dad's first-dart T-knobber (West Coast Wild Card QF). source:
# python3 -P src.py wc5.mp4 public/pd/dad.mp4 '[[55.35,58.0,1],[43.88,44.05,1],[44.05,45.45,0.4],[45.45,47.35,1],[48.85,50.4,1],[67.0,70.65,1]]'
# file ms: hook ref 0-2650 | pre-throw 2650-2820 | slow-mo 2820-6320 | real 6320-8220 | close celebration 8220-9770 | interview 9770-13420
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import seg_out, merge
HIT = 6000  # dart settles on the knob
segs = [[0, 2650], [2650, 2820, 1200], [2820, 8220], [8220, 9770], [9770, 13420, 1500]]
ref = [[0, 900, 250], [700, 877, 224], [800, 848, 219], [900, 820, 221], [1000, 793, 224], [1100, 763, 230], [1200, 755, 241], [1300, 765, 252], [1400, 784, 256],
       [1500, 831, 267], [1600, 898, 261], [1700, 966, 228], [1800, 1019, 195], [1900, 1069, 177], [2000, 1112, 171], [2100, 1153, 170], [2200, 1175, 173],
       [2300, 1185, 157], [2400, 1193, 138], [2500, 1204, 125], [2650, 1215, 129]]  # referee head, MIL tracker (track.py)
p = dict(id='pd-dad', src='pd/dad.mp4', fz='pd/fzd', title='HE HIT THIS ON HIS FIRST DART', titleEmo='1f92f', titleFrom=2650, titleSize=50,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, hit=HIT,
  cams=[[0, 880, 450, 1.2], [1300, 800, 450, 1.2], [2000, 1060, 450, 1.2], [2650, 1180, 450, 1.25],
        [2650, 935, 420, 1.3], [2820, 935, 420, 1.3],
        [2820, 935, 420, 1.3], [3800, 950, 380, 1.3], [4300, 950, 360, 1.5], [4600, 975, 470, 1.8], [4800, 995, 640, 2.2], [5950, 1005, 650, 2.3],
        [6150, 990, 600, 1.6], [6450, 940, 520, 1.15], [8220, 940, 520, 1.2],
        [8220, 700, 540, 1.0], [9770, 650, 540, 1.05],
        [9770, 800, 540, 1.05], [13420, 790, 540, 1.1]],
  arrows=[dict(at=0, to=2650, text='THE REF LOST IT', emo='1f62d', size=96, fixed=[520, 1250], pts=ref)],
  notes=[dict(at=6000, to=8220, text='T-KNOBBER', emo='1f3af'),
         dict(at=10250, to=12450, text='"IT WAS GREAT TO COME OUT WITH THAT T-KNOBBER FIRST DART"'),
         dict(at=12850, to=13420, text='"UNBELIEVABLE."')],
  vs=dict(at=2820, size=62, w=470, a=dict(text='CAT HEAD DAD', x=815, y=300), b=dict(text='B. SLAYMAKER', x=1052, y=300)),
  pops=[dict(at=HIT, text='+10', x=1012, y=640)],
  music=dict(file='pd-uranium.mp3', steps=[[0, 0.10], [2650, 0.08], [2820, 0.18], [HIT, 0.16]]),
  fx=[['pd-shing', 4200, 0.55], ['jorho-flash', HIT, 0.45]])
p['music']['from'] = 36930 - seg_out(segs, HIT)
p['music']['intro'] = [21500, 2650]  # loud bars of the phonk under the hook, then the build into the drop
merge(sys.argv[1], p)
