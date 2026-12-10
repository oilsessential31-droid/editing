# pd-rip: fan rips his shirt (slow-mo hook, 11-11 in the final) -> Cat Head Dad's first-dart T-knobber (QF1). source:
# python3 -P src.py wc5.mp4 public/pd/rip.mp4 '[[243.68,244.68,0.6],[43.88,44.05,1],[44.05,45.45,0.4],[45.45,47.35,1],[48.85,52.9,1],[76.7,78.55,1]]'
# file ms: hook 0-1667 | pre-throw 1667-1837 | slow-mo 1837-5337 | real 5337-7237 | celebration 7237-11287 | interview 11287-13137
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import seg_out, merge
HIT = 5017  # dart settles on the knob (same moment as pd-dad)
segs = [[0, 1667], [1667, 1837, 1200], [1837, 7237], [7237, 11287], [11287, 13137, 1500]]
fan = [[0, 1045, 470], [330, 1040, 450], [630, 1105, 430], [930, 1140, 405], [1230, 1180, 420], [1530, 1170, 430], [1667, 1170, 430]]  # shirtless fan's head, by eye
p = dict(id='pd-rip', src='pd/rip.mp4', fz='pd/fzr', title='DAD STRENGTH IS REAL', titleEmo='1f525', titleFrom=1667, titleSize=58,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, hit=HIT,
  cams=[[0, 1000, 400, 1.35], [900, 1060, 400, 1.35], [1667, 1060, 400, 1.38],
        [1667, 935, 420, 1.3], [1837, 935, 420, 1.3],
        [1837, 935, 420, 1.3], [2817, 950, 380, 1.3], [3317, 950, 360, 1.5], [3617, 975, 470, 1.8], [3817, 995, 640, 2.2], [4967, 1005, 650, 2.3],
        [5167, 990, 600, 1.6], [5467, 940, 520, 1.15], [7237, 940, 520, 1.2],
        [7237, 700, 540, 1.0], [9000, 560, 540, 1.05], [11287, 640, 540, 1.05],
        [11287, 900, 540, 1.05], [13137, 900, 540, 1.1]],
  arrows=[dict(at=0, to=1667, text='BRO RIPPED HIS SHIRT OFF', emo='1f62d', size=80, fixed=[520, 1350], pts=fan)],
  notes=[dict(at=HIT, to=7237, text='T-KNOBBER', emo='1f3af'),
         dict(at=7907, to=11087, text='"YOU HAVE GOT TO BE KIDDING ME"'),
         dict(at=11387, to=13137, text='"CAN WE EXPECT ANOTHER T\u2060-\u2060KNOBBER?"')],
  vs=dict(at=1837, size=62, w=470, a=dict(text='CAT HEAD DAD', x=815, y=300), b=dict(text='B. SLAYMAKER', x=1052, y=300)),
  pops=[dict(at=HIT, text='+10', x=1012, y=640)],
  music=dict(file='pd-sigilo.mp3', steps=[[0, 0.10], [1667, 0.08], [1837, 0.18], [HIT, 0.16], [7237, 0.12], [11287, 0.09]]),
  fx=[['pd-shing', 3217, 0.55], ['jorho-flash', HIT, 0.45]])
p['music']['from'] = 36880 - seg_out(segs, HIT)
p['music']['intro'] = [20000, 1667]  # loud bars under the hook, then the build into the drop
merge(sys.argv[1], p)
