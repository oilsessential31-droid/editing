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
    m = {'file': 'music/' + music, 'beat': hit - drop, 'level': level, 'dropAt': drop, 'dropLevel': drop_level}
    if m['beat'] < 0: m['startAt'] = -m['beat']; m['beat'] = 0
    print(id, 'T', T, 'drop', drop)
    return {'id': id, 'src': src, 'segs': segs, 'wm': 'wmb.png', 'music': m, **kw}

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
json.dump(plans, open(S + '/ed/src/plans.json', 'w'))
