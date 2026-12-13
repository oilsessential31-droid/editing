# Jynxzi x Reach: split face/gameplay edit (src/jorho/jynx.tsx). usage: python3 -P jx.py <tx.json> <plans.json> <id>
import json, sys
W = json.load(open(sys.argv[1]))
P = {
 'jx-cowboys': dict(file='jyn/cow.mp4', off=290.0,
   title='Jynxzi found out Post Malone is a Cowboys fan [1f62d][1f480]',
   ranges=[(300.7, 302.98), (305.0, 307.9), (352.2, 355.6), (367.5, 369.3)],
   game=[(300.7, 302.98, 520, 380, 700, 56600), (305.0, 307.9, 520, 360, 700), (352.2, 355.6, 520, 400, 760, 2300), (367.5, 369.3, 900, 420, 720)],
   face=(250, 860, 540), endface=(210, 850, 300),
   acts=[(301.3, '*sees the cowboys jersey*', 1700), (352.3, '*sees the cowboy hat*', 1600)],
   pops=[(302.96, '1f480'), (368.88, '1f979')],
   fix={301.58: "MALONE'S", 305.74: 'F*CKING', 355.3: 'POSTY', 368.44: 'MALONE', 368.26: 'POST', 368.6: '', 353.72: 'CEEDEE', 353.9: 'LAMB', 301.28: 'POST'},
   end=('*POSTY IS A COWBOYS FAN*', ['1f62d', '1f480']), music=('pd-sigilo.mp3', 36880, 0.08, 0.18)),
}
pid = sys.argv[3]; q = P[pid]; off = q['off']
ms = lambda s: int(round((s - off) * 1000))
segs = [[ms(a), ms(b)] for a, b in q['ranges']]; segs[-1].append(2300)
fx = {round(k, 2): v for k, v in q['fix'].items()}
words = [{'text': fx.get(round(w['s'], 2), w['w']), 'startMs': ms(w['s'])} for w in W if any(a <= w['s'] < b for a, b in q['ranges']) and fx.get(round(w['s'], 2), 1) != '']
T = sum(s[1] - s[0] for s in segs)
plan = {'id': pid, 'src': q['file'], 'fz': f'jyn/fz-{pid}', 'title': q['title'], 'segs': segs, 'words': words,
        'face': list(q['face']), 'game': [[ms(a), ms(b), *g] for a, b, *g in q['game']],
        'acts': [{'at': ms(t), 'text': x, 'dur': d} for t, x, d in q['acts']], 'pops': [{'at': ms(t), 'emo': e} for t, e in q['pops']],
        'end': {'text': q['end'][0], 'emo': q['end'][1], 'face': list(q['endface'])},
        'music': {'file': q['music'][0], 'beat': q['music'][1] - T, 'level': q['music'][2], 'dropAt': T, 'dropLevel': q['music'][3]}}
old = json.load(open(sys.argv[2])); old = [p for p in old if p['id'] != pid] + [plan]
json.dump(old, open(sys.argv[2], 'w'))
print('segs', segs, 'T', T, 'total', T + 2300, 'freeze at', segs[-1][1])
