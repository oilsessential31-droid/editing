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
   end=('*POSTY IS A COWBOYS FAN*', ['1f62d', '1f480']), music=('pd-uranium.mp3', 9280, 0.35, 0.85, 1000)),
 'jx-1v4': dict(file='jyn/v1v4.mp4', off=1380.0,
   title='Jynxzi lost a 1v4 for the win as Post Malone [1f62d]',
   ranges=[(1421.15, 1423.3), (1402.0, 1408.6), (1416.3, 1420.1)],
   game=[(1421.15, 1423.3, 1250, 330, 1000, -17550), (1402.0, 1403.6, 1100, 450, 1000), (1403.6, 1406.0, 1250, 330, 1000), (1406.0, 1408.6, 1100, 450, 1000), (1416.3, 1420.1, 1100, 450, 1000, -7700)],
   face=(250, 850, 540), endface=(220, 840, 300),
   acts=[(1402.0, '*10 seconds earlier*', 1100), (1403.15, '*1v4 for the dub*', 1300), (1405.6, '*gets eliminated*', 1400), (1407.1, '*places 2nd*', 1400), (1416.3, '*chat says he choked*', 1700)],
   pops=[(1402.1, '23ea'), (1405.8, '1f480'), (1407.3, '1f62d')],
   fix={1419.8: 'CLUTCHED', 1423.04: 'CLUTCHED'},
   end=('*WOULD YOU HAVE CLUTCHED IT?*', ['1f62d', '1f480']), clip=(23600, 0.5), music=('funk-do-balkan.mp3', 41950, 0.18, 0.48, 20000)),
 'jx-snipe': dict(file='jyn/vsnipe.mp4', off=3040.0,
   title='16 people came for Jynxzi as Post Malone [1f480]',
   ranges=[(3053.3, 3056.4), (3043.0, 3049.4), (3114.9, 3118.4)],
   game=[(3053.3, 3056.4, 1100, 450, 1000, -8300), (3043.0, 3049.4, 1100, 450, 1000), (3114.9, 3118.4, 1150, 480, 900)],
   face=(250, 850, 540), endface=(240, 880, 260),
   acts=[(3043.0, '*moments earlier*', 1200), (3044.4, '*gets jumped*', 1500), (3048.8, '*gets eliminated*', 1400), (3114.9, '*back in the lobby*', 1500)],
   pops=[(3043.1, '23ea'), (3047.0, '1f631'), (3049.0, '1f480'), (3116.0, '1f62d')],
   fix={},
   end=('*16 PEOPLE ON POSTY*', ['1f62d', '1f480']), clip=(6200, 0.4), music=('tipo-insta-buzeira.mp3', 57700, 0.15, 0.62, 20000)),
}
pid = sys.argv[3]; q = P[pid]; off = q['off']
ms = lambda s: int(round((s - off) * 1000))
segs = [[ms(a), ms(b)] for a, b in q['ranges']]; segs[-1].append(3000)
fx = {round(k, 2): v for k, v in q['fix'].items()}
words = [{'text': fx.get(round(w['s'], 2), w['w']), 'startMs': ms(w['s'])} for w in W if any(a <= w['s'] < b for a, b in q['ranges']) and fx.get(round(w['s'], 2), 1) != '']
T = sum(s[1] - s[0] for s in segs)
plan = {'id': pid, 'src': q['file'], 'fz': f'jyn/fz-{pid}', 'title': q['title'], 'segs': segs, 'words': words,
        'face': list(q['face']), 'game': [[ms(a), ms(b), *g] for a, b, *g in q['game']],
        'acts': [{'at': ms(t), 'text': x, 'dur': d} for t, x, d in q['acts']], 'pops': [{'at': ms(t), 'emo': e} for t, e in q['pops']],
        'end': {'text': q['end'][0], 'emo': q['end'][1], 'face': list(q['endface']), **({'clip': list(q['clip'])} if 'clip' in q else {})},
        'music': {'file': q['music'][0], 'beat': q['music'][1] - T, 'level': q['music'][2], 'dropAt': T, 'dropLevel': q['music'][3]}}
lo = q['music'][4] if len(q['music']) > 4 else 0  # earliest song time to play (skip an intro hit)
if plan['music']['beat'] < lo: plan['music'].update(startAt=lo - plan['music']['beat'], beat=lo)
old = json.load(open(sys.argv[2])); old = [p for p in old if p['id'] != pid] + [plan]
json.dump(old, open(sys.argv[2], 'w'))
print('segs', segs, 'T', T, 'total', T + 3000, 'freeze at', segs[-1][1])
