# pd-ex1: trophy lift (hook) -> the final's back-and-forth (6-11, stolen limpee to 11-11) -> title T-knobber. source:
# python3 -P src.py wc5.mp4 public/pd/ex1.mp4 '[[257.95,259.55,1],[223.75,227.95,1],[229.0,231.25,1],[235.0,238.0,1],[249.0,250.3,1],[250.3,251.35,0.4],[251.35,252.15,1],[254.95,256.45,1]]'
# file ms: hook 0-1600 | exchange 1600-5800 | ref measures 5800-8050 | 11-11 wide 8050-11050 | pre-throw 11050-12350 | slow-mo 12350-14975 | real 14975-15775 | hug 15775-17275
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import seg_out, merge
HIT = 14880
segs = [[0, 1600], [1600, 5800], [5800, 8050], [8050, 11050], [11050, 11450, 1200], [11450, 15775], [15775, 17275, 1500]]
kid = [[30, 865, 280], [130, 866, 289], [230, 873, 290], [330, 900, 263], [430, 922, 250], [530, 950, 228], [630, 979, 217], [730, 1009, 215], [830, 1034, 217],
       [930, 1058, 240], [1030, 1076, 277], [1130, 1083, 321], [1230, 1092, 362], [1330, 1076, 372], [1430, 1074, 349], [1600, 1069, 327]]  # MIL tracker
P, O = [380, 540, 1.0], [1245, 415, 1.3]  # split screen: players column / overhead table (both keep the baked scoreboard out)
p = dict(id='pd-ex1', src='pd/ex1.mp4', fz='pd/fze1', title='WAIT FOR THE LAST DART', titleEmo='1f440', titleFrom=1600, titleSize=56,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, hit=HIT,
  cams=[[0, 880, 415, 1.3], [700, 1000, 415, 1.3], [1600, 1070, 415, 1.3],
        [1600] + P, [2300] + P, [2650] + O, [3900] + O, [4200] + P, [4750] + P, [5050] + O, [5800] + O,
        [5800, 1180, 415, 1.3], [8050, 1180, 415, 1.35],
        [8050, 990, 415, 1.3], [11050, 1000, 415, 1.35],
        [11050, 955, 400, 1.4], [11450, 955, 400, 1.4],
        [11450, 955, 400, 1.4], [12350, 965, 450, 1.15], [12700, 975, 350, 1.6], [13000, 995, 520, 1.9], [13200, 1000, 690, 2.2], [14800, 997, 690, 2.3],
        [15000, 985, 640, 1.5], [15400, 960, 540, 1.0], [15775, 960, 540, 1.0],
        [15775, 960, 491, 1.1], [17275, 915, 491, 1.1]],
  arrows=[dict(at=0, to=1600, text='HE JUST WON IT ALL', emo='1f3c6', size=84, fixed=[520, 1250], pts=kid)],
  notes=[dict(at=6180, to=8050, text='"IT IS STOLEN!"', emo='1f631'),
         dict(at=8050, to=11050, text='ALL TIED UP', emo='1f633')],
  vs=dict(at=11450, a=dict(text='SLAYMAKER', x=885, y=300), b=dict(text='MR. T', x=1065, y=300), size=70, w=520),
  pops=[dict(at=HIT, text='+10', x=997, y=690, dur=880)],
  score=dict(**{'from': 1600, 'to': 15775}, names=['SLAYMAKER', 'MR. T'], steps=[[1600, 11, 6], [7000, 11, 11], [HIT, 21, 11]]),
  music=dict(file='zs-raya.mp3', steps=[[0, 0.10], [1600, 0.07], [11450, 0.16], [HIT, 0.16], [15775, 0.12]]),
  fx=[['pd-shing', 12650, 0.55], ['jorho-flash', HIT, 0.45]])
p['music']['from'] = 166280 - seg_out(segs, HIT)  # bass drop of Raya (slowed) lands on the knob
p['music']['intro'] = [130000, 1600]
merge(sys.argv[1], p)
