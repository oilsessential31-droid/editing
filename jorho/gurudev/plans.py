# Gurudev (Finding Mastery) clips in the Speed J41 format: hook repeat, green swish + strobe transitions, a7 captions, calm bg music
import json, sys, subprocess, numpy as np
D, EP, OUT = sys.argv[1], sys.argv[2], sys.argv[3]  # work dir (shots.json), episode mp4, plans.json
W = [{'text': x['w'], 'startMs': int(x['s'] * 1000)} for x in json.load(open(D + '/tx.json'))]
L = json.load(open(D + '/shots.json'))
G, H = (1020, 1.0, 360), (750, 1.0, 300)
CAM = {2: G, 12: G, 13: G, 4: G, 8: (1420, 1.3, 345), 1: (1420, 1.3, 345), 3: H, 5: H, 6: H, 7: H, 10: H}
BAD = {0, 9, 11}
GURU = {2, 12, 13, 4, 8, 1}
def fw(word, a, b):
    for x in W:
        if a <= x['startMs'] < b and x['text'].lower().strip('.,!?"').startswith(word): return x['startMs']
    raise SystemExit(f'no word {word} in {a}-{b}')
def mk(id, top, emo, segs, keys, strobe, hi, mu):
    return dict(id=id, top=top, emo=emo, segs=segs, green=[fw(k, a, b) for k, (a, b) in zip(keys, segs)], strobe=strobe, colors={h: '#58EE28' for h in hi}, mu=mu)
P = [
 mk('gd-salt', 'Gurudev explains why stress should be like *salt in food*', '2728',
    [[1142060, 1146600], [1139780, 1167300]], ['pinch', 'too'], [1],
    ['stress', 'pinch', 'salt', 'food', 'unconsumable', 'toll', 'mental', 'health'], ('sp-beanie.mp3', 30000, 0.12)),
 mk('gd-fail', 'Gurudev says you should be *proud* of every failure', '1f64f',
    [[511280, 518380], [499240, 536660]], ['proud', 'claim'], [1],
    ['failure,', 'failure', 'proud', 'limit.', 'limit', 'success,', 'capable', 'effort,', 'best.', 'limitation.'], ('sp-takemyhand.mp3', 30000, 0.12)),
 mk('gd-time', 'Gurudev\'s answer to *"I don\'t have time to meditate"*', '1f62e',
    [[625200, 630300], [608060, 614900], [622540, 647540], [688400, 696040]], ['hungry', 'busy', 'how', 'restless'], [1, 3],
    ['hungry,', 'food.', 'excuse.', 'time.', 'benefit', 'invest?', 'restless,', 'meditation', 'needed.'], ('sp-mrsmagic.mp3', 30000, 0.12)),
 mk('gd-calm', 'Gurudev has *never* felt fight-or-flight stress', '1f633',
    [[1250440, 1254700], [1241060, 1254700], [1279240, 1295860], [1331380, 1342600]], ['never', 'last', 'flight', 'anxious'], [1, 3],
    ['never', 'calmness', 'meditating', 'calm', 'anxious.', 'flight.', 'next'], ('sp-yungkai.mp3', 30000, 0.09)),
]
def snap(segs):
    ws = sorted(x['startMs'] for x in W); o = []
    for a, b in segs:
        ins = [t for t in ws if a - 60 <= t < b]
        if ins:
            a = min(a, ins[0] - 90); last = ins[-1]; nx = [t for t in ws if t > last]
            b = max(b, last + min(650, (nx[0] - last if nx else 900) - 60))
        o.append([a, b])
    return o
def cut_near(t, win=700):
    a = max(0, t - win); n = 2 * win
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a / 1000), '-i', EP, '-t', str(n / 1000), '-vf', 'fps=25,scale=64:36', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, 36, 64).astype(np.float32)
    d = np.abs(np.diff(F, axis=0)).mean(axis=(1, 2)); i = int(d.argmax())
    return a + (i + 1) * 40 if d[i] > 18 else t
out = []
for p in P:
    sg = snap(p['segs'])
    for t in p['green']: assert any(a <= t < b for a, b in sg), (p['id'], t)
    cams = []; bad = []; g = n = 0
    for si, (a, b) in enumerate(sg):
        last = None
        for t in range(a, b, 500):
            k = L[min(len(L) - 1, t // 500)]; n += 1; g += k in GURU
            if k in BAD: bad.append(t); continue
            if k != last: q = CAM[k]; cams.append([si, max(0, t - a - 250) if t > a else 0, q[0], q[1], q[2]]); last = k
    for c in cams:
        if c[1] > 0:
            a, b = sg[c[0]]; c[1] = max(0, min(b - a - 40, cut_near(a + c[1]) - a))
    cams = sorted({(c[0], c[1]): c for c in cams}.values(), key=lambda c: (c[0], c[1]))
    f, beat, lv = p['mu']
    out.append({'id': p['id'], 'src': 'gd/gervais.mp4', 'segs': sg, 'top': p['top'], 'emo': p['emo'], 'words': W, 'green': p['green'], 'red': [],
                'strobeSegs': p['strobe'], 'fix': {}, 'colors': p['colors'], 'music': {'file': f, 'beat': beat, 'level': lv},
                'cams': cams, 'fx': [], 'cuts': [], 'caps': 'a7', 'wordY': 1400, 'loud': True, 'label': 'FINDING MASTERY PODCAST'})
    print(p['id'], round(sum(b - a for a, b in sg) / 1000, 1), 's  guru', round(100 * g / n), '%  bad', bad[:4])
ids = {o['id'] for o in out}
json.dump([q for q in json.load(open(OUT)) if q['id'] not in ids] + out, open(OUT, 'w'))
