# pd-mrg: Cat Head Kid vs Mr. G only (QF), wide angle (wide panel of the split screen, cropped). no knobber: dart bouncing (slow, hook) ->
# Mr. G throws -> VS freeze -> Cat Head Kid throws -> slow-mo bounce. whoosh on throws, pegadora. source (then same crop as pd-mrt):
# python3 -P src.py wc5.mp4 raw_mrg.mp4 '[[105.15,105.95,0.5],[101.5,104.2,1],[104.2,105.15,1],[105.15,105.95,0.4]]'
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import seg_out, merge
HIT = 5625  # dart's first bounce (src 105.3)
segs = [[0, 1600], [1600, 4300, 1200], [4300, 5250], [5250, 7250, 1500]]
W = [1000, 598, 1.12]
p = dict(id='pd-mrg', src='pd/mrg.mp4', fz='pd/fzmg', title='"WE NEED THIS FROM G"', titleEmo='1f633', titleFrom=1600, titleSize=56,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, hit=HIT, smooth=[5250],
  cams=[[0, 780, 720, 1.5], [1600, 760, 720, 1.55],
        [1600] + W, [4300] + W,
        [4300] + W, [5000] + W, [5250, 850, 700, 1.35], [7250, 760, 720, 1.55]],
  arrows=[dict(at=0, to=1600, text='WATCH THIS DART', emo='1f440', size=86, fixed=[540, 520], pts=[[0, 665, 900], [1600, 665, 895]])],
  notes=[dict(at=3500, to=4300, text='"YOU\'VE GOT TO GET CLOSE"', emo='1f62d')],
  vs=dict(at=4300, size=62, w=470, a=dict(text='MR. G', x=775, y=400), b=dict(text='CAT HEAD KID', x=1200, y=440)),
  pops=[],
  score=dict(**{'from': 1600, 'to': 7250}, names=['CAT HEAD KID', 'MR. G'], steps=[[1600, 19, 15]]),
  music=dict(file='pd-pegadora.mp3', steps=[[0, 0.13], [1600, 0.07], [4300, 0.16], [HIT, 0.16]]),
  fx=[['fast-whoosh', 3250, 0.6], ['fast-whoosh', 4550, 0.6]])
p['music']['from'] = 60050 - seg_out(segs, HIT)
merge(sys.argv[1], p)
