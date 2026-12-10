# pd-ex2: ref losing it (QF1 hook) -> 11-11 in the final, darts traded -> title T-knobber, replay, champion interview. source:
# python3 -P src.py wc5.mp4 public/pd/ex2.mp4 '[[48.9,50.45,1],[235.6,239.7,1],[239.75,241.6,1],[249.0,250.3,1],[250.3,251.35,0.4],[251.35,252.15,1],[252.4,254.7,1],[264.7,267.8,1]]'
# file ms: hook 0-1550 | 11-11 wide 1550-5650 | split reaction 5650-7500 | pre-throw 7500-8800 | slow-mo 8800-11425 | real 11425-12225 | overhead replay 12225-14525 | interview 14525-17625
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import seg_out, merge
HIT = 11330
segs = [[0, 1550], [1550, 5650], [5650, 7500], [7500, 7900, 1200], [7900, 12225], [12225, 14525], [14525, 17625, 1500]]
ref = [[500, 1620, 110], [600, 1575, 107], [700, 1528, 122], [800, 1512, 186], [900, 1518, 242], [1000, 1520, 234], [1100, 1516, 184], [1200, 1524, 177],
       [1300, 1592, 200], [1400, 1678, 218], [1550, 1738, 206]]  # referee head, MIL tracker
p = dict(id='pd-ex2', src='pd/ex2.mp4', fz='pd/fze2', title='TIED AT 11 IN THE FINAL', titleEmo='1f633', titleFrom=1550, titleSize=56,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, hit=HIT,
  cams=[[0, 1450, 470, 1.15], [700, 1450, 470, 1.15], [1550, 1560, 470, 1.15],
        [1550, 990, 415, 1.3], [5650, 1000, 415, 1.35],
        [5650, 380, 540, 1.0], [7500, 380, 540, 1.0],
        [7500, 955, 400, 1.4], [7900, 955, 400, 1.4],
        [7900, 955, 400, 1.4], [8800, 965, 450, 1.15], [9150, 975, 350, 1.6], [9450, 995, 520, 1.9], [9650, 1000, 690, 2.2], [11250, 997, 690, 2.3],
        [11450, 985, 640, 1.5], [11850, 960, 540, 1.0], [12225, 960, 540, 1.0],
        [12225, 960, 540, 1.15], [12850, 970, 500, 1.6], [13250, 975, 470, 2.2], [14525, 975, 460, 2.4],
        [14525, 950, 540, 1.1], [17625, 950, 540, 1.15]],
  arrows=[dict(at=450, to=1550, text='REF LOST HIS MIND', emo='1f62d', size=84, fixed=[520, 1250], pts=ref),
          dict(at=13500, to=14525, text='KNOBBER', emo='1f3af', pts=[[13500, 992, 385], [13850, 958, 365], [14150, 975, 365], [14525, 975, 375]])],
  notes=[dict(at=5650, to=7500, text='"OH, NICK, GET OUT OF HERE!"'),
         dict(at=14585, to=15525, text='"YOU ARE THE CHAMPION"', emo='1f451'),
         dict(at=15585, to=17625, text='"IT\'S INSANE. I CAN\'T IMAGINE IT."')],
  vs=dict(at=7900, a=dict(text='SLAYMAKER', x=885, y=300), b=dict(text='MR. T', x=1065, y=300), size=70, w=520),
  pops=[dict(at=HIT, text='+10', x=997, y=690, dur=880)],
  score=dict(**{'from': 1550, 'to': 12225}, names=['SLAYMAKER', 'MR. T'], steps=[[1550, 11, 11], [HIT, 21, 11]]),
  music=dict(file='zs-raya.mp3', steps=[[0, 0.10], [1550, 0.07], [7900, 0.16], [HIT, 0.16], [14525, 0.09]]),
  fx=[['pd-shing', 9100, 0.55], ['jorho-flash', HIT, 0.45]])
p['music']['from'] = 78150 - seg_out(segs, HIT)  # bass drop of Raya (slowed) lands on the knob
p['music']['intro'] = [50000, 1550]
merge(sys.argv[1], p)
