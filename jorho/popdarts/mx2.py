# pd-mx2: confetti + cooler dump on the champion (hook) -> semi trading (gun show, Cat Head Kid) -> the wiggle knobber -> fan losing it -> answer. source:
# python3 -P src.py wc5.mp4 public/pd/mx2.mp4 '[[273.7,276.9,1],[182.3,184.6,1],[188.5,189.8,1],[118.0,119.15,1],[119.15,120.75,0.4],[120.75,121.6,1],[217.0,218.7,1],[137.75,139.38,1]]'
# file ms: hook 0-3200 | gun show 3200-5500 | Cat Head Kid throw 5500-6800 | pre 6800-7950 | slow-mo 7950-11950 | real 11950-12800 | fan 12800-14500 | answer 14500-16130
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import seg_out, merge
HIT = 9950
segs = [[0, 3200], [3200, 5500], [5500, 6800], [6800, 7950, 1200], [7950, 12800], [12800, 14500], [14500, 16130, 1500]]
kid = [[50, 1025, 180], [150, 1041, 188], [250, 1035, 192], [350, 1015, 194], [450, 995, 206], [550, 978, 223], [650, 972, 236], [750, 977, 235],
       [850, 986, 233], [950, 992, 223], [1050, 998, 233], [1150, 1005, 245], [1350, 1002, 250], [1550, 1005, 252], [1850, 1025, 265], [1950, 1053, 311],
       [2050, 1058, 329], [2150, 1044, 344], [2250, 1025, 369], [2350, 1009, 355], [2450, 972, 337], [2550, 933, 313], [2650, 898, 282], [2750, 891, 252],
       [2850, 878, 234], [2950, 879, 230], [3050, 897, 217], [3200, 912, 190]]  # MIL tracker
p = dict(id='pd-mx2', src='pd/mx2.mp4', fz='pd/fzm2', title='WAIT FOR THE WIGGLE', titleEmo='1f633', titleFrom=3200, titleSize=58,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, hit=HIT,
  cams=[[0, 1000, 400, 1.35], [1500, 1000, 400, 1.35], [2300, 900, 400, 1.35], [3200, 920, 400, 1.35],
        [3200, 1150, 450, 1.2], [5500, 1150, 450, 1.25],
        [5500, 380, 540, 1.0], [6800, 380, 540, 1.0],
        [6800, 945, 480, 1.6], [7950, 945, 480, 1.6],
        [7950, 945, 480, 1.6], [8320, 1050, 600, 2.0], [9220, 1060, 625, 2.6], [11950, 1060, 625, 2.7],
        [11950, 1060, 620, 2.0], [12420, 950, 520, 1.5], [12800, 945, 520, 1.5],
        [12800, 870, 450, 1.2], [13220, 770, 450, 1.2], [13770, 900, 450, 1.2], [14270, 780, 450, 1.2], [14500, 750, 450, 1.22],
        [14500, 1000, 540, 1.1], [16130, 1030, 540, 1.15]],
  arrows=[dict(at=0, to=3200, text='BRO GOT DUMPED ON', emo='1f62d', size=90, fixed=[520, 1250], pts=kid)],
  notes=[dict(at=3200, to=4800, text='"UH-OH, THE GUN SHOW."', emo='1f525'),
         dict(at=HIT, to=12800, text='WIGGLE KNOBBER', emo='1f3af'),
         dict(at=14620, to=16130, text='"I WAS DEFINITELY GOING FOR IT"')],
  vs=dict(at=7950, size=62, w=470, a=dict(text='SLAYMAKER', x=840, y=345), b=dict(text='DORMAN', x=1044, y=345)),
  pops=[],
  music=dict(file='zs-raya.mp3', steps=[[0, 0.10], [3200, 0.09], [7950, 0.18], [HIT, 0.18], [14500, 0.10]]),
  fx=[['pd-shing', 7980, 0.55], ['jorho-flash', HIT, 0.45]])
p['music']['from'] = 166280 - seg_out(segs, HIT)  # Raya (slowed): quiet breakdown under the trading, bass drop on the knob
p['music']['intro'] = [130000, 3200]
merge(sys.argv[1], p)
