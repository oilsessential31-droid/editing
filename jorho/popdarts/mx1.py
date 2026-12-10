# pd-mx1: shirt rip (hook) -> calm darts traded around the bracket -> Cat Head Dad's T-knobber, ref flipping the boards. source:
# python3 -P src.py wc5.mp4 public/pd/mx1.mp4 '[[243.68,244.68,0.6],[85.1,86.1,1],[88.0,89.4,1],[102.6,104.1,1],[167.6,169.8,1],[43.88,44.05,1],[44.05,45.45,0.4],[45.45,48.5,1]]'
# file ms: hook 0-1667 | Campbell 1667-2667 | Mr. T 2667-4067 | Mr. G 4067-5567 | Dad (semi) 5567-7767 | pre-throw 7767-7937 | slow-mo 7937-11437 | real + ref 11437-14487
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import seg_out, merge
HIT = 11117
segs = [[0, 1667], [1667, 2667], [2667, 4067], [4067, 5567], [5567, 7767], [7767, 7937, 1200], [7937, 14487, 1500]]
fan = [[0, 1045, 470], [330, 1040, 450], [630, 1105, 430], [930, 1140, 405], [1230, 1180, 420], [1530, 1170, 430], [1667, 1170, 430]]
SPLIT = [380, 540, 1.0]  # split screen: both player boxes stacked
p = dict(id='pd-mx1', src='pd/mx1.mp4', fz='pd/fzm1', title='WAIT FOR THE REF', titleEmo='1f62d', titleFrom=1667, titleSize=58,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, hit=HIT,
  cams=[[0, 1000, 400, 1.35], [900, 1060, 400, 1.35], [1667, 1060, 400, 1.38],
        [1667] + SPLIT, [2667] + SPLIT, [2667] + SPLIT, [4067] + SPLIT, [4067] + SPLIT, [5567] + SPLIT,
        [5567, 900, 470, 1.3], [7767, 910, 470, 1.35],
        [7767, 935, 420, 1.3], [7937, 935, 420, 1.3],
        [7937, 935, 420, 1.3], [8917, 950, 380, 1.3], [9417, 950, 360, 1.5], [9717, 975, 470, 1.8], [9917, 995, 640, 2.2], [11067, 1005, 650, 2.3],
        [11267, 990, 600, 1.6], [11567, 940, 520, 1.15], [12187, 780, 491, 1.1], [12800, 760, 491, 1.1], [14487, 760, 491, 1.12]],
  arrows=[dict(at=0, to=1667, text='BRO RIPPED HIS SHIRT OFF', emo='1f62d', size=80, fixed=[520, 1350], pts=fan)],
  notes=[dict(at=HIT, to=12187, text='T-KNOBBER', emo='1f3af'),
         dict(at=12187, to=14487, text='THE REF STARTED FLIPPING BOARDS', emo='1f62d')],
  vs=dict(at=7937, size=62, w=470, a=dict(text='CAT HEAD DAD', x=815, y=300), b=dict(text='B. SLAYMAKER', x=1052, y=300)),
  pops=[dict(at=HIT, text='+10', x=1012, y=640, dur=1000)],
  music=dict(file='zs-raya.mp3', steps=[[0, 0.10], [1667, 0.09], [7937, 0.18], [HIT, 0.18]]),
  fx=[['pd-shing', 9317, 0.55], ['jorho-flash', HIT, 0.45]])
p['music']['from'] = 78150 - seg_out(segs, HIT)  # Raya (slowed): quiet breakdown under the trading, bass drop on the knob
p['music']['intro'] = [50000, 1667]
merge(sys.argv[1], p)
