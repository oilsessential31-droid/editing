# Popdarts phonk short (pd-px): celebration cold-open with arrow labels, CHAMPION vs PRO freeze, slow-mo knobber, +10, Christmas CTA
import json, sys
OUT = sys.argv[1]
segs = [[0, 1600], [1720, 3050], [3050, 4050], [4250, 7550], [7800, 7950, 1200], [7950, 12275], [12275, 14575], [14700, 16175], [16175, 19625, 1500]]
lead = [0, 0, 0, 0, 0, 0, 0, 125, 0]
HIT = 11380
def out(f):
    t = 0
    for s in segs:
        if s[0] <= f < s[1]: return t + f - s[0]
        t += s[1] - s[0] + (s[2] if len(s) > 2 else 0)
p = dict(id='pd-px', src='pd/px.mp4', fz='pd/fzx', title='ONE SHOT FROM 11 TO 21', titleEmo='1f92f', titleFrom=4250,
  cta=['GET POPDARTS FOR CHRISTMAS', 'GIVE THE GIFT OF POPDARTS', '1f381'], segs=segs, lead=lead, hit=HIT,
  cams=[[0, 990, 415, 1.3], [1600, 985, 415, 1.36],
        [1720, 1010, 420, 1.3], [2200, 1040, 420, 1.3], [2900, 1180, 420, 1.3], [3050, 1190, 420, 1.3],
        [3050, 900, 415, 1.3], [4050, 920, 415, 1.34],
        [4250, 950, 540, 1.0], [7550, 950, 540, 1.08],
        [7800, 955, 400, 1.4], [7950, 955, 400, 1.4],
        [7950, 955, 400, 1.4], [8850, 965, 450, 1.15], [9200, 975, 350, 1.6], [9500, 995, 520, 1.9], [9700, 1000, 690, 2.2], [11300, 997, 690, 2.3],
        [11500, 985, 640, 1.5], [11900, 960, 540, 1.0], [12275, 960, 540, 1.0],
        [12275, 960, 540, 1.15], [12900, 970, 500, 1.6], [13300, 975, 470, 2.2], [14575, 975, 460, 2.4],
        [14700, 980, 540, 1.1], [16175, 980, 540, 1.12],
        [16175, 950, 540, 1.1], [19625, 950, 540, 1.15]],
  arrows=[dict(at=0, to=1600, text='CHAMPION', emo='1f451', pts=[[0, 990, 300], [800, 1005, 260], [1600, 986, 260]], lx=760, ly=170),
          dict(at=1720, to=3050, text='BRO RIPPED HIS SHIRT', emo='1f62d', pts=[[1720, 1010, 570], [2200, 1090, 560], [2900, 1290, 600], [3050, 1300, 600]]),
          dict(at=3050, to=4050, text='BRO GOT THE COOLER DUMP', emo='1f62d', pts=[[3050, 1073, 300], [3500, 966, 270], [4050, 1015, 200]], lx=820, ly=600),
          dict(at=13550, to=14575, text='KNOBBER', emo='1f3af', pts=[[13550, 992, 385], [13900, 958, 365], [14200, 975, 365], [14575, 975, 375]])],
  notes=[dict(at=4250, to=7550, text="IT'S ALL TIED UP", emo='1f633'),
         dict(at=14700, to=16175, text='"WHAT BETTER WAY TO END IT?"'),
         dict(at=16235, to=17235, text='"YOU ARE THE CHAMPION"', emo='1f451'),
         dict(at=17235, to=19625, text='"IT\'S INSANE. I CAN\'T IMAGINE IT."')],
  vs=dict(at=7950, a=dict(text='CHAMPION', x=885, y=300), b=dict(text='PRO', x=1065, y=300)),
  pops=[dict(at=HIT, text='+10', x=997, y=690)],
  score=dict(**{'from': 4250}, names=['SLAYMAKER', 'MR. T'], steps=[[4250, 11, 11], [HIT, 21, 11]]),
  music=dict(file='pd-uranium.mp3', **{'from': 36930 - out(HIT)}, steps=[[0, 0.10], [4250, 0.08], [7950, 0.18], [HIT, 0.16]]),
  fx=[['pd-shing', 9100, 0.55], ['jorho-flash', HIT, 0.45]])
json.dump([p], open(OUT, 'w'), indent=1)
print('hit out', out(HIT), 'songFrom', p['music']['from'])
