import json
S = '/tmp/claude-0/s/006186900770/scratchpad'
w = json.load(open(S + '/rtr/tx.json')); w = w['words'] if isinstance(w, dict) else w

def words(off, a, b, fix={}):
    out = []
    for x in w:
        if not (a <= x['s'] < b): continue
        t = x['w'].strip()
        if t.startswith(',') and out: out[-1]['text'] += t; continue
        ms = round((x['s'] - off) * 1000)
        out.append({'text': fix.get(ms, t), 'startMs': ms})
    return out

def plan(id, src, off, segs, music, hit, level, drop_level, **kw):
    T = sum(s[1] - s[0] + (s[2] if len(s) > 2 else 0) for s in segs); drop = T - 3000
    mute_level = kw.pop('mute_level', None)
    m = {'file': 'music/' + music, 'beat': hit - drop, 'level': level, 'dropAt': drop, 'dropLevel': drop_level}
    if m['beat'] < 0: m['startAt'] = -m['beat']; m['beat'] = 0
    if mute_level: m['muteLevel'] = mute_level
    print(id, 'T', T, 'drop', drop)
    kw.setdefault('wm', 'wmb.png')
    return {'id': id, 'src': src, 'segs': segs, 'music': m, **kw}

CL2, KZ = [470, 540, 640], [1040, 540, 660]  # two-shot Clix pane / Kuzma single
plans = [
  plan('clix-pc', 'rtr/pc.mp4', 250, [[179920, 181900], [1900, 4300], [7080, 9280], [11840, 21100], [25000, 33900, 3000]],
       'sp-runaway-hot.mp3', 53780, 0.04, 1.0,
       title='His dad made him sign a CONTRACT for a PC [1f62d]', words=words(250, 250, 434),
       crops=[[179000, 182000, 845, 470, 560], [0, 179000, 845, 520, 640]],
       acts=[{'at': 1900, 'text': '*MOMENTS EARLIER*', 'dur': 1500}, {'at': 11840, 'text': '*DAD WRITES A CONTRACT*', 'dur': 1900},
             {'at': 26600, 'text': '*WAGERS 1V1S FOR $50*', 'dur': 1900}],
       pops=[{'at': 181180, 'emo': '1f4b0'}, {'at': 1950, 'emo': '23ea'}, {'at': 8100, 'emo': '1f633'}, {'at': 16800, 'emo': '1f480'}, {'at': 32900, 'emo': '1f92f'}],
       end={'text': '*PAID IT ALL BACK IN 2 WEEKS*', 'emo': ['1f62d', '1f480'], 'face': [845, 440, 540], 'still': 'rtr/end.jpg'}),
  plan('clix-lacey', 'rtr/lacey.mp4', 3375, [[62750, 66970], [6500, 12700], [20550, 26650], [26700, 28000], [54900, 60950, 3000]],
       'sp-iwonder.mp3', 35180, 0.10, 0.75,
       title="No way he paid his HATER'S rent [2620]",
       words=words(3375, 3375, 3451, {56510: 'in', 56630: 'with'}),
       crops=[[62000, 68000, 470, 470, 560], [6300, 26567, 940, 540, 680], [0, 6300] + CL2, [26567, 80000] + CL2],
       acts=[{'at': 6500, 'text': '*MOMENTS EARLIER*', 'dur': 1500}, {'at': 20550, 'text': '*CALLS HIS HATER ON DISCORD*', 'dur': 2000},
             {'at': 54900, 'text': '*GETS A NEW PENTHOUSE*', 'dur': 1800}],
       pops=[{'at': 66430, 'emo': '1f4b8'}, {'at': 6550, 'emo': '23ea'}, {'at': 11750, 'emo': '1f480'}, {'at': 22670, 'emo': '1f633'}, {'at': 57600, 'emo': '1f97a'}],
       end={'text': '*FROM HATER TO ROOMMATE*', 'emo': ['1f62d', '1f480'], 'face': [470, 400, 540], 'still': 'rtr/lacey-end.jpg'}),
  plan('clix-josh', 'rtr/josh.mp4', 2230, [[21700, 23950], [5800, 9500], [9800, 15600], [16800, 18200], [88200, 91650, 3000]],
       'sp-bluesped-hot.mp3', 44370, 0.07, 1.0,
       title='He gave a random kid a free PC [1f633]', words=words(2230, 2230, 2325),
       crops=[[21000, 24500, 470, 470, 560], [0, 44900] + CL2, [44900, 90570] + KZ, [90570, 99000] + CL2],
       acts=[{'at': 5800, 'text': '*MOMENTS EARLIER*', 'dur': 1500}, {'at': 88200, 'text': '*KUZMA REACTS*', 'dur': 1600}],
       pops=[{'at': 22500, 'emo': '1f525'}, {'at': 5850, 'emo': '23ea'}, {'at': 8150, 'emo': '1f97a'}, {'at': 14700, 'emo': '1f4b0'}, {'at': 17600, 'emo': '1f3c0'}],
       end={'text': '*FROM NOBODY TO PRO*', 'emo': ['1f62d', '1f480'], 'face': [560, 400, 540], 'still': 'rtr/josh-end.jpg'}),
]

# ---- Amino Club x Adam Saleh (multi-chunk source pub/amino/adam.mp4)
import re
CH = [('fn2', 52, 0, 8), ('pc4', 19, 8067, 9), ('fn2', 25, 17133, 11), ('fn2', 136, 28200, 7), ('fn7', 96, 35267, 11), ('fn7', 130, 46333, 5)]
FIX = {'belly': 'balaclava', 'sellers': 'Saleh', 'salah': 'Saleh', "larsen's": 'Licence', 'fuck': 'f*ck', 'fucking': 'f*cking'}
def chunk_words(CH=CH, fix={}):
    out = []
    for n, a, off, ln in CH:
        for x in json.load(open(f'{S}/amino/tx/{n}.json')):
            if a <= x['s'] < a + ln:
                t = x['w'].strip(); core = re.sub(r'[^\w\']', '', t).lower()
                if core in FIX: t = t.lower().replace(core, FIX[core])
                if t.startswith('-') and out: out[-1]['text'] += t; continue
                ms = round(off + (x['s'] - a) * 1000)
                out.append({'text': fix.get(ms, t), 'startMs': ms})
    return out
plans.append(plan('adam-mask', 'amino/adam.mp4', 0,
    [[2400, 5450], [9167, 15667], [18683, 20783], [25933, 26833], [28200, 31500], [36967, 38667], [42667, 44767], [48133, 49933, 3000]],
    'sp-yungkai-hot.mp3', 48360, 0.08, 1.0,
    title='He wore a SKI MASK to fight a masked man [1f62d]', words=chunk_words(),
    crops=[[0, 8067, 1100, 540, 680], [8067, 17133, 920, 445, 560], [17133, 22133, 980, 540, 680], [22133, 28200, 660, 540, 680],
           [28200, 35267, 1300, 475, 620], [35267, 41000, 940, 540, 680], [41000, 46333, 900, 540, 680], [46333, 52000, 700, 540, 680]],
    blurs=[[17133, 22133, 880, 300, 320, 170]],
    acts=[{'at': 2400, 'text': '*ADAM SALEH GEARS UP*', 'dur': 1500}, {'at': 9167, 'text': '*THE DAY BEFORE*', 'dur': 1500},
          {'at': 18683, 'text': '*FIGHT NIGHT*', 'dur': 1400}, {'at': 36967, 'text': '*THE DECISION*', 'dur': 1500}],
    pops=[{'at': 3000, 'emo': '1f977'}, {'at': 9200, 'emo': '23ea'}, {'at': 14400, 'emo': '1f480'}, {'at': 19500, 'emo': '1f633'},
          {'at': 29000, 'emo': '1f94a'}, {'at': 43300, 'emo': '1f3c6'}, {'at': 48900, 'emo': '1f976'}],
    wm_over='amino.png',
    end={'text': '*STILL WON IN A SKI MASK*', 'emo': ['1f62d', '1f480'], 'face': [690, 430, 540], 'still': 'amino/adam-end.jpg'}))

CH2 = [('pc4', 58, 0, 49), ('fn2', 135, 49067, 5), ('fn7', 102, 54133, 4), ('fn8', 73, 58200, 15)]
plans.append(plan('adam-mma', 'amino/mma.mp4', 0,
    [[43400, 45450], [45500, 48100], [1400, 4700], [50067, 53367], [55533, 57533], [59450, 61900], [62100, 63150], [68550, 71800, 3000]],
    'sp-runaway-hot.mp3', 53780, 0.04, 1.0,
    title='No way he said this to his face [2620]', words=chunk_words(CH2, {47300: 'in'}),
    crops=[[0, 7855, 880, 445, 560], [38000, 44388, 820, 445, 560], [44388, 49067, 700, 445, 560], [49067, 54133, 1230, 540, 680],
           [54133, 58200, 900, 540, 680], [58200, 66954, 1150, 540, 680], [66954, 75000, 1460, 420, 460]],
    blurs=[[69300, 75000, 1150, 500, 190, 100], [69300, 75000, 1170, 668, 190, 100], [69300, 75000, 1160, 925, 190, 100]],
    acts=[{'at': 1400, 'text': '*ASKED ABOUT AN AMBULANCE*', 'dur': 1900}, {'at': 50067, 'text': '*FIGHT NIGHT*', 'dur': 1500},
          {'at': 59450, 'text': '*LICENCE AFTER LOSING*', 'dur': 1800}],
    pops=[{'at': 44200, 'emo': '2620'}, {'at': 47000, 'emo': '1f94a'}, {'at': 3500, 'emo': '1f480'}, {'at': 51000, 'emo': '1f525'},
          {'at': 55900, 'emo': '1f3c6'}, {'at': 60000, 'emo': '1f624'}, {'at': 69800, 'emo': '1f440'}],
    wm_over='amino.png',
    end={'text': '*MMA REMATCH IN JANUARY*', 'emo': ['1f62d', '1f480'], 'face': [1460, 420, 460], 'still': 'amino/mma-end.jpg'}))

CH3 = [('pc4', 72, 0, 6), ('fn3', 24, 6067, 5), ('fn7', 102, 11134, 4), ('fn8', 2, 15201, 6), ('fn8', 91, 21268, 15)]
plans.append(plan('adam-weeks', 'amino/weeks.mp4', 0,
    [[23168, 26718], [1800, 4850], [7067, 10467], [12534, 14534], [17001, 19901], [27418, 29048], [31818, 34450, 3000]],
    'sp-yungkai-hot.mp3', 48360, 0.08, 1.0,
    title='He said this AFTER losing [2620]', words=chunk_words(CH3, {17841: 'cake'}),
    crops=[[0, 6067, 880, 445, 560], [6067, 11134, 1150, 470, 600], [11134, 15201, 900, 540, 680], [15201, 21268, 560, 540, 680],
           [21268, 27000, 470, 540, 680], [27000, 40000, 880, 540, 680]],
    blurs=[[8300, 10467, 820, 680, 760, 150], [9600, 10467, 630, 820, 540, 170]],
    acts=[{'at': 1800, 'text': '*THE DAY BEFORE*', 'dur': 1500}, {'at': 7067, 'text': '*FIGHT NIGHT*', 'dur': 1500},
          {'at': 17001, 'text': '*ADAM AFTER THE WIN*', 'dur': 1700}],
    pops=[{'at': 23600, 'emo': '1f440'}, {'at': 2300, 'emo': '1f480'}, {'at': 8000, 'emo': '1f94a'}, {'at': 13400, 'emo': '1f3c6'},
          {'at': 18800, 'emo': '1f4af'}, {'at': 28200, 'emo': '1f633'}, {'at': 32800, 'emo': '1f624'}],
    wm_over='amino.png',
    end={'text': '*ONLY TRAINED 2 WEEKS*', 'emo': ['1f62d', '1f480'], 'face': [1090, 420, 540], 'still': 'amino/weeks-end.jpg'}))
CH4 = [('fn1', 27, 0, 6), ('pc4', 46, 6067, 3), ('fn2', 128, 9134, 4), ('fn7', 102, 13201, 9), ('fn8', 19, 22268, 13)]
plans.append(plan('adam-unbeat', 'amino/unbeat.mp4', 0,
    [[2200, 6000, 0, 1], [7017, 8717], [9884, 12984], [14601, 16601], [20201, 21701], [23468, 28168], [32068, 33600, 3000]],
    'sp-runaway-hot.mp3', 53780, 0.04, 1.0, mute_level=0.35,
    title='Bro is still UNDEFEATED [1f633]', words=chunk_words(CH4, {11594: 'there', 24728: 'in'}),
    crops=[[0, 6067, 910, 445, 560], [6067, 9134, 890, 445, 560], [9134, 11688, 1000, 470, 600], [11688, 13201, 1050, 470, 600],
           [13201, 19654, 900, 540, 680], [19654, 40000, 570, 540, 680]],
    acts=[{'at': 2200, 'text': '*ADAM SALEH WALKS OUT*', 'dur': 1900}, {'at': 6917, 'text': '*THE DAY BEFORE*', 'dur': 1400},
          {'at': 9884, 'text': '*FIGHT NIGHT*', 'dur': 1400}],
    pops=[{'at': 2600, 'emo': '1f525'}, {'at': 7600, 'emo': '1f4af'}, {'at': 11300, 'emo': '1f94a'}, {'at': 15300, 'emo': '1f3c6'},
          {'at': 20500, 'emo': '1f633'}, {'at': 26100, 'emo': '1f440'}],
    wm_over='amino.png',
    end={'text': '*STILL UNDEFEATED*', 'emo': ['1f62d', '1f480'], 'face': [430, 420, 540], 'still': 'amino/unbeat-end.jpg'}))
for q in plans:
    if 'wm_over' in q: q['wm'] = q.pop('wm_over')

# phonk versions (Raya slowed), drop on the chorus at 48.0s
RAYA_HIT = 48000
import copy
for src_id in ['adam-mma', 'adam-weeks']:
    q = copy.deepcopy(next(x for x in plans if x['id'] == src_id)); q['id'] = src_id + '-phonk'
    m = q['music']; drop = m['dropAt']
    q['music'] = {'file': 'music/sp-raya.mp3', 'beat': RAYA_HIT - drop, 'level': 0.06, 'dropAt': drop, 'dropLevel': 0.6, 'muteLevel': 0.22}
    plans.append(q)


# Popdarts-style build (v3): talk at a low bed, a freeze before the payoff where the song builds, the Raya chorus (48.0s)
# drops on the payoff moment and rides through the aftermath into the frozen end. Every seg ends >=250ms after its last word.
def plan_pd(id, src, segs, k, after, at=None, song='sp-raya.mp3', hit=None, bed=0.06, fzl=0.08, pre=0.24, dropl=0.55, endl=0.6, mute=0.2, **kw):
    hit = hit or RAYA_HIT
    out = []; t = 0
    for s_ in segs: out.append(t); t += s_[1] - s_[0] + (s_[2] if len(s_) > 2 else 0)
    drop = out[k] + (at - segs[k][0] if at else 0); fz = out[k - 1] + segs[k - 1][1] - segs[k - 1][0]; endf = out[-1] + segs[-1][1] - segs[-1][0]
    steps = [[0, bed]]
    for i, s_ in enumerate(segs[:k]):
        if len(s_) > 3 and s_[3]: steps += [[out[i], mute], [out[i] + s_[1] - s_[0], bed]]
    steps += [[fz, fzl], [drop - 40, pre, 1], [drop, dropl]] + after(drop, out) + [[endf, endl]]
    print(id, 'T', t, 'drop', drop, 'beat', hit - drop)
    return {'id': id, 'src': src, 'segs': segs, 'music': {'file': 'music/' + song, 'beat': hit - drop, 'level': bed, 'dropAt': drop,
            'dropLevel': dropl, 'steps': steps}, 'wm': 'amino.png', **kw}

CH6 = [('pc4', 46.8, 0, 4.4), ('fn2', 127.0, 4467, 5), ('fn7', 108.8, 9534, 2.1), ('fn8', 25.3, 11701, 6.7)]
plans.append(plan_pd('adam-unbeat-phonk', 'amino/unbeat2.mp4',
    [[170, 2280], [2470, 4200], [4617, 9440], [9734, 11620], [11851, 15001, 1000], [15221, 18001, 2500]], 5,
    lambda d, o: [],
    title='Bro is still UNDEFEATED [1f633]', words=chunk_words(CH6, {7927: 'there'}),
    crops=[[0, 4467, 910, 445, 560], [4467, 8021, 1050, 445, 560], [8021, 9534, 1100, 445, 560], [9534, 11701, 640, 540, 680], [11701, 20000, 600, 540, 680]],
    acts=[{'at': 2470, 'text': '*THE DAY BEFORE*', 'dur': 1500}, {'at': 4617, 'text': '*FIGHT NIGHT*', 'dur': 1500},
          {'at': 14800, 'text': "*AND HE'S STILL...*", 'dur': 1400}],
    pops=[{'at': 1200, 'emo': '1f4af'}, {'at': 3400, 'emo': '1f440'}, {'at': 7000, 'emo': '1f94a'}, {'at': 10400, 'emo': '1f3c6'},
          {'at': 13600, 'emo': '1f631'}, {'at': 15400, 'emo': '1f525'}],
    end={'text': '*STILL UNDEFEATED*', 'emo': ['1f62d', '1f480'], 'face': [430, 420, 540], 'still': 'amino/unbeat-end.jpg'}))

CH7 = [('pc4', 20.0, 0, 16.6), ('fn1', 103, 16667, 5), ('fn5', 55, 21734, 5), ('fn7', 97.5, 26801, 8.7), ('fn7', 128.9, 35568, 2.7), ('fn8', 11.9, 38335, 1.7)]
plans.append(plan_pd('adam-spidey-phonk', 'amino/spidey2.mp4',
    [[3450, 6980], [150, 3150], [10850, 16250], [17300, 19000, 0, 1], [23250, 25750, 0, 1], [26901, 28051, 1200], [28051, 31701],
     [35718, 38218], [38535, 39835, 2300]], 6,
    lambda d, o: [[o[7], 0.11]], at=28851,
    title="He didn't even know who he was fighting [2620]", words=chunk_words(CH7),
    crops=[[0, 16667, 920, 445, 560], [16667, 21734, 880, 445, 560], [21734, 26801, 860, 470, 600], [26801, 27221, 1300, 540, 680],
           [27221, 31188, 780, 540, 680], [31188, 35568, 900, 540, 680], [35568, 42000, 700, 540, 680]],
    blurs=[[27221, 31188, 1030, 360, 140, 420], [27221, 31188, 380, 795, 760, 60], [27221, 31188, 380, 920, 760, 65]],
    acts=[{'at': 150, 'text': '*THE DAY BEFORE*', 'dur': 1500}, {'at': 17300, 'text': '*FIGHT NIGHT*', 'dur': 1500},
          {'at': 27850, 'text': '*WHO WON?*', 'dur': 1400}, {'at': 35718, 'text': '*ADAM AFTER THE WIN*', 'dur': 1600}],
    pops=[{'at': 5000, 'emo': '1f602'}, {'at': 2400, 'emo': '1f977'}, {'at': 14800, 'emo': '2620'}, {'at': 23800, 'emo': '1f94a'},
          {'at': 29300, 'emo': '1f3c6'}, {'at': 37000, 'emo': '1f64f'}],
    end={'text': '*FROM TRASH TALK TO RESPECT*', 'emo': ['1f62d', '1f480'], 'face': [710, 420, 540], 'still': 'amino/spidey-end.jpg'}))

# new phonks (Internet Archive / Jamendo, CC BY 3.0 and CC BY-SA 3.0), chorus found from the bass envelope:
#   MKHLSDRV - This Is Phonk: silence 30.40-30.65, chorus slam 30.68s;  D-Forest - Dr Livesey Phonk: gap 56.7-57.3, chorus 57.33s
CH8 = [('fn6', 59.4, 0, 9.1), ('fn7', 101.8, 9167, 9.2)]
plans.append(plan_pd('adam-ring-phonk', 'amino/ring.mp4',
    [[200, 6200], [7050, 9050], [9767, 10717, 1000], [10717, 13517], [16367, 18217, 2500]], 3,
    lambda d, o: [[o[4], 0.11]], at=12017, song='pf-thisis-hot.mp3', hit=30680, bed=0.2, fzl=0.25, pre=0.8, dropl=0.55, endl=0.6,
    title='Bro rolled OUT of the ring mid fight [1f62d]', words=chunk_words(CH8),
    crops=[[0, 687, 1040, 445, 560], [687, 5700, 860, 475, 600], [5700, 7421, 640, 445, 560], [7421, 9167, 1150, 445, 560], [9167, 16450, 900, 540, 680], [16450, 20000, 640, 540, 680]],
    acts=[{'at': 200, 'text': '*ROUND 4*', 'dur': 1200}, {'at': 9767, 'text': '*THE DECISION*', 'dur': 1500}],
    blurs=[[5700, 7421, 360, 0, 560, 250], [5700, 7421, 360, 260, 190, 320]],
    pops=[{'at': 1500, 'emo': '1f633'}, {'at': 4600, 'emo': '1f480'}, {'at': 7600, 'emo': '1f602'}, {'at': 12100, 'emo': '1f3c6'}, {'at': 16900, 'emo': '1f525'}],
    end={'text': '*AND STILL WON*', 'emo': ['1f62d', '1f480'], 'face': [600, 470, 540], 'still': 'amino/ring-end.jpg'}))

CH9 = [('fn7', 75.8, 0, 3.9), ('fn1', 103, 3967, 5), ('fn2', 132.9, 9034, 1.9), ('fn6', 122.2, 11001, 4.2), ('fn7', 96.8, 15268, 4.4),
       ('fn8', 38.1, 19735, 5.9), ('fn8', 74.1, 25702, 1.2)]
plans.append(plan_pd('adam-debut-phonk', 'amino/debut.mp4',
    [[150, 3700], [5067, 7067, 0, 1], [9234, 10570], [11201, 15101], [15418, 16168, 1200], [16168, 19468], [19885, 25535], [25852, 26852, 2500]], 5,
    lambda d, o: [[o[6], 0.11]], at=18018, song='pf-livesey-hot.mp3', hit=57330, bed=0.2, fzl=0.25, pre=0.8, dropl=0.9, endl=0.95, mute=0.45,
    title='His opponent had NEVER boxed before [1f62d]', words=chunk_words(CH9, {240: "Licence's", 11971: 'Licence'}),
    crops=[[0, 3967, 1480, 540, 680], [3967, 9034, 880, 445, 560], [9034, 11001, 920, 445, 560], [11001, 15268, 1120, 470, 600],
           [15268, 16388, 1160, 540, 680], [16388, 19735, 780, 540, 680], [19735, 25702, 1050, 540, 680], [25702, 28000, 1000, 540, 680]],
    blurs=[[9034, 11001, 900, 640, 280, 110], [13551, 15268, 1080, 0, 560, 200], [13551, 15268, 800, 830, 650, 130],
           [16388, 19735, 1030, 360, 140, 420], [16388, 19735, 380, 795, 760, 60], [16388, 19735, 380, 920, 760, 65]],
    acts=[{'at': 5067, 'text': '*HIS FIRST EVER WALKOUT*', 'dur': 1900}, {'at': 15418, 'text': '*THE DECISION*', 'dur': 1500}],
    pops=[{'at': 1800, 'emo': '1f633'}, {'at': 9800, 'emo': '1f94a'}, {'at': 13300, 'emo': '1f440'}, {'at': 18100, 'emo': '1f3c6'},
          {'at': 22400, 'emo': '1f64f'}, {'at': 26200, 'emo': '1f624'}],
    end={'text': '*NOW HE WANTS THE REMATCH*', 'emo': ['1f62d', '1f480'], 'face': [880, 430, 540], 'still': 'amino/debut-end.jpg'}))
json.dump(plans, open(S + '/ed/src/plans.json', 'w'))
