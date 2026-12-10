# pd-conf: champion gets confetti-bombed (hook) -> the 11-11 title shot (West Coast Wild Card final, Slaymaker vs Mr. T). source:
# python3 -P src.py wc5.mp4 public/pd/conf.mp4 '[[273.7,275.55,1],[235.8,238.1,1],[249.0,250.3,1],[250.3,251.35,0.4],[251.35,252.15,1],[254.95,256.45,1],[266.5,270.4,1]]'
# file ms: hook 0-1850 | tied 1850-4150 | pre-throw 4150-5450 | slow-mo 5450-8075 | real 8075-8875 | hug 8875-10375 | interview 10375-14275
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import seg_out, merge
HIT = 7980  # dart settles on the knob (same moment as pd-px)
segs = [[0, 1850], [1850, 4150], [4150, 4550, 1200], [4550, 8875], [8875, 10375], [10375, 14275, 1500]]
head = [[50, 1025, 180], [150, 1041, 188], [250, 1035, 192], [350, 1015, 194], [450, 995, 206], [550, 978, 223], [650, 972, 236], [750, 977, 235],
        [850, 986, 233], [950, 992, 223], [1050, 998, 233], [1150, 1005, 245], [1350, 1002, 250], [1550, 1005, 252], [1850, 1015, 255]]  # MIL tracker, smoothed under the confetti
p = dict(id='pd-conf', src='pd/conf.mp4', fz='pd/fzc', title='THE DART THAT WON IT ALL', titleEmo='1f3c6', titleFrom=1850, titleSize=56,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, hit=HIT,
  cams=[[0, 1000, 400, 1.4], [1850, 1000, 400, 1.45],
        [1850, 950, 540, 1.0], [4150, 950, 540, 1.08],
        [4150, 955, 400, 1.4], [4550, 955, 400, 1.4],
        [4550, 955, 400, 1.4], [5450, 965, 450, 1.15], [5800, 975, 350, 1.6], [6100, 995, 520, 1.9], [6300, 1000, 690, 2.2], [7900, 997, 690, 2.3],
        [8100, 985, 640, 1.5], [8500, 960, 540, 1.0], [8875, 960, 540, 1.0],
        [8875, 960, 491, 1.1], [10375, 915, 491, 1.1],
        [10375, 960, 540, 1.1], [14275, 950, 540, 1.15]],
  arrows=[dict(at=0, to=1850, text='CHAMPION GOT BOMBED', emo='1f62d', size=84, fixed=[520, 1250], pts=head)],
  notes=[dict(at=1850, to=4150, text='TIED 11-11 FOR THE TITLE', emo='1f633'),
         dict(at=8875, to=10375, text='RESPECT', emo='1f91d'),
         dict(at=11015, to=11800, text='"I CAN\'T IMAGINE IT."'),
         dict(at=13495, to=14275, text='"UNBELIEVABLE."')],
  vs=dict(at=4550, a=dict(text='SLAYMAKER', x=885, y=300), b=dict(text='MR. T', x=1065, y=300), size=70, w=520),
  pops=[dict(at=HIT, text='+10', x=997, y=690, dur=880)],  # gone before the hug cut
  score=dict(**{'from': 1850, 'to': 8875}, names=['SLAYMAKER', 'MR. T'], steps=[[1850, 11, 11], [HIT, 21, 11]]),
  music=dict(file='pd-pegadora.mp3', steps=[[0, 0.10], [1850, 0.08], [4550, 0.18], [HIT, 0.16], [8875, 0.12], [10375, 0.09]]),
  fx=[['pd-shing', 5750, 0.55], ['jorho-flash', HIT, 0.45]])
p['music']['from'] = 60050 - seg_out(segs, HIT)
p['music']['intro'] = [30000, 1850]  # loud bars under the hook, then the build into the drop
merge(sys.argv[1], p)
