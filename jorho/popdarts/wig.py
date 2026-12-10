# pd-wig: fan losing it (hook) -> Slaymaker vs Dorman wiggle knobber (West Coast Wild Card QF). source:
# python3 -P src.py wc5.mp4 public/pd/wig.mp4 '[[216.62,219.35,1],[118.95,119.15,1],[119.15,120.75,0.4],[120.75,122.45,1],[129.1,132.25,1],[137.75,139.38,1]]'
# file ms: hook fan 0-2730 | pre 2730-2930 | slow-mo 2930-6930 | real 6930-8630 | interview 8630-11780 | answer 11780-13410
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import seg_out, merge
HIT = 4930  # dart pops up onto the knob
segs = [[0, 2730], [2730, 2930, 1200], [2930, 8630], [8630, 11780], [11780, 13410, 1500]]
fan = [[50, 995, 335], [150, 952, 307], [250, 889, 283], [350, 860, 285], [450, 810, 290], [550, 771, 305], [650, 767, 326], [750, 723, 354], [850, 721, 313],
       [950, 759, 259], [1050, 808, 243], [1150, 871, 254], [1250, 911, 280], [1350, 944, 274], [1450, 943, 250], [1550, 904, 243], [1650, 849, 260],
       [1750, 790, 280], [1850, 738, 300], [1950, 695, 312], [2050, 675, 299], [2150, 695, 262], [2250, 734, 243], [2350, 776, 254], [2450, 832, 295],
       [2550, 897, 310], [2730, 934, 282]]  # fan head, MIL tracker (track.py)
p = dict(id='pd-wig', src='pd/wig.mp4', fz='pd/fzw', title='THIS DART REFUSED TO FALL', titleEmo='1f633', titleFrom=2730, titleSize=54,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, hit=HIT,
  cams=[[0, 960, 450, 1.2], [400, 870, 450, 1.2], [800, 770, 450, 1.2], [1350, 900, 450, 1.2], [1850, 780, 450, 1.2], [2200, 720, 450, 1.25], [2730, 880, 450, 1.25],
        [2730, 945, 480, 1.6], [2930, 945, 480, 1.6],
        [2930, 945, 480, 1.6], [3300, 1050, 600, 2.0], [4200, 1060, 625, 2.6], [6930, 1060, 625, 2.7],
        [6930, 1060, 620, 2.0], [7400, 950, 520, 1.5], [8630, 945, 520, 1.5],
        [8630, 1000, 540, 1.05], [11780, 1000, 540, 1.1],
        [11780, 1000, 540, 1.1], [13410, 1030, 540, 1.15]],
  arrows=[dict(at=0, to=2730, text='BRO IS NOT OKAY', emo='1f480', size=96, fixed=[520, 1250], pts=fan)],
  notes=[dict(at=HIT, to=8630, text='WIGGLE KNOBBER', emo='1f3af'),
         dict(at=10800, to=11780, text='"REALLY RARE PLAY, RIGHT?"'),
         dict(at=11870, to=13410, text='"I WAS DEFINITELY GOING FOR IT"')],
  vs=dict(at=2930, size=62, w=470, a=dict(text='SLAYMAKER', x=840, y=345), b=dict(text='DORMAN', x=1044, y=345)),
  pops=[],
  music=dict(file='pd-sigilo.mp3', steps=[[0, 0.10], [2730, 0.08], [2930, 0.18], [HIT, 0.16], [8630, 0.09]]),
  fx=[['pd-shing', 2960, 0.55], ['jorho-flash', HIT, 0.45]])
p['music']['from'] = 36880 - seg_out(segs, HIT)
p['music']['intro'] = [12000, 2730]  # loud bars under the hook, then the build into the drop
merge(sys.argv[1], p)
