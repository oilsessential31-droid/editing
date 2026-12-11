# pd-mrt: Mr. T vs Campbell only (QF), wide angle (the wide panel of the split screen, cropped). no knobber: VS cold open -> Campbell throws ->
# Mr. T throws -> slow-mo landing. whoosh on throws, uranium. source (then crop=1140:772:750:52,scale=1595:1080,pad=1920:1080:162:0):
# python3 -P src.py wc5.mp4 raw_mrt.mp4 '[[84.95,89.6,1],[89.6,90.3,0.4],[90.3,91.1,1]]'
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import seg_out, merge
HIT = 5525  # Mr. T's dart lands (src 89.95)
segs = [[0, 250, 1200], [250, 4650], [4650, 6400], [6400, 7200, 1500]]
W = [940, 600, 1.15]
p = dict(id='pd-mrt', src='pd/mrt.mp4', fz='pd/fzmt', title="IT'S ANYBODY'S GAME", titleEmo='1f440', titleFrom=0, titleSize=58,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, hit=HIT, smooth=[4650, 6400],
  cams=[[0] + W, [250] + W, [250] + W, [4000] + W, [4650, 950, 700, 1.5], [5300, 950, 780, 1.9], [6400, 950, 780, 2.0], [6700, 940, 650, 1.3], [7200, 940, 620, 1.2]],
  arrows=[],
  notes=[dict(at=1500, to=3200, text='"CHRIS WASN\'T THROWING BAD DARTS"', emo='1f440'),
         dict(at=3300, to=4650, text='"HE WAS HITTING THE BASE"', emo='1f62d'),
         dict(at=6400, to=7200, text='"CAUSING HIS DARTS TO BOUNCE"', emo='1f633')],
  vs=dict(at=250, size=62, w=470, a=dict(text='CAMPBELL', x=802, y=382), b=dict(text='MR. T', x=1072, y=398)),
  pops=[],
  score=dict(**{'from': 250, 'to': 7200}, names=['CAMPBELL', 'MR. T'], steps=[[250, 5, 19]]),
  music=dict(file='pd-uranium.mp3', steps=[[0, 0.14], [250, 0.07], [4650, 0.16], [HIT, 0.16]]),
  fx=[['fast-whoosh', 500, 0.6], ['fast-whoosh', 4100, 0.6]])
p['music']['from'] = 36930 - seg_out(segs, HIT)
merge(sys.argv[1], p)
