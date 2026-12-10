# pd-sf1: Slaymaker vs Dorman only, wide behind-the-table angle only. hook = Slaymaker fist pump (slow) -> his throw -> VS freeze ->
# slow-mo wiggle knobber -> wiggle -> next throw -> handshake. whoosh on every throw, pegadora. source:
# python3 -P src.py wc5.mp4 public/pd/sf1.mp4 '[[120.25,121.25,0.55],[117.85,119.15,1],[119.15,120.75,0.4],[120.75,123.05,1],[124.65,127.65,1]]'
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import seg_out, merge
HIT = 5118  # dart settles on the knob (src 119.95)
segs = [[0, 1818], [1818, 2218, 1200], [2218, 3118], [3118, 7118], [7118, 9418], [9418, 12418, 1500]]
W = [950, 415, 1.32]
p = dict(id='pd-sf1', src='pd/sf1.mp4', fz='pd/fzs1', title='THIS DART REFUSED TO FALL', titleEmo='1f633', titleFrom=1818, titleSize=54,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, hit=HIT, smooth=[3118, 7118],
  cams=[[0, 880, 400, 1.45], [1818, 870, 410, 1.38],
        [1818] + W, [2218] + W,
        [2218] + W, [2700] + W, [3118, 945, 480, 1.6],
        [3118, 945, 480, 1.6], [3488, 1050, 600, 2.0], [4388, 1060, 625, 2.6], [7118, 1060, 625, 2.7],
        [7118, 1060, 620, 2.0], [7588, 950, 520, 1.5], [9418, 945, 520, 1.5],
        [9418] + W, [12418] + W],
  arrows=[dict(at=0, to=1818, text='HE HIT A WIGGLE KNOBBER', emo='1f3af', size=76, fixed=[540, 560], pts=[[0, 840, 285], [1818, 832, 287]])],
  notes=[dict(at=HIT, to=7118, text='WIGGLE KNOBBER', emo='1f3af'),
         dict(at=7200, to=9418, text='"OH, WE GOT A WIGGLE"', emo='1f633'),
         dict(at=10500, to=12418, text='"NOW HE\'S JUST POURING IT ON"', emo='1f525')],
  vs=dict(at=2218, size=62, w=470, a=dict(text='SLAYMAKER', x=840, y=300), b=dict(text='DORMAN', x=1044, y=300)),
  pops=[],
  music=dict(file='pd-pegadora.mp3', steps=[[0, 0.11], [1818, 0.07], [2218, 0.16], [HIT, 0.16], [9418, 0.10]]),
  fx=[['fast-whoosh', 2450, 0.6], ['fast-whoosh', 10100, 0.6], ['jorho-flash', HIT, 0.45]])
p['music']['from'] = 60050 - seg_out(segs, HIT)
merge(sys.argv[1], p)
