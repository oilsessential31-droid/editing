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
 'jx-mute': dict(file='jyn/vmute.mp4', off=1925.0,
   title='Random teammate muted Jynxzi while he played as Post Malone [1f62d]',
   ranges=[(1934.28, 1937.95), (1930.1, 1932.75), (1946.3, 1948.35), (2036.8, 2039.5), (2063.8, 2069.95), (2071.7, 2075.2)],
   game=[(1930.0, 2080.0, 1100, 450, 1000)],
   face=(260, 830, 560), endface=(230, 800, 320),
   acts=[(1930.1, '*moments earlier*', 1300), (1946.3, '*begs to get unmuted*', 1900), (2036.8, '*still muted*', 1500), (2063.8, '*tries one more time*', 1800)],
   pops=[(1930.2, '23ea'), (1934.9, '1f633'), (1947.9, '1f64f'), (2037.5, '1f62d'), (2074.5, '1f480')],
   fix={1932.42: 'F*CK'},
   end=('*MUTED BY A RANDOM*', ['1f62d', '1f480']), still=2069.2, music=('funk-abnormal.mp3', 43650, 0.16, 0.55, 20000)),
 'jx-tilt': dict(file='jyn/vtilt.mp4', off=3580.0,
   title='Kid wanted to 1v1 Jynxzi at Tilted in First Person [1f480]',
   ranges=[(3604.54, 3608.95), (3598.28, 3603.9), (3610.18, 3622.4)],
   game=[(3590.0, 3640.0, 1000, 520, 1150)],
   face=(260, 830, 560), endface=(320, 800, 420),
   acts=[(3598.28, '*10 seconds earlier*', 1500), (3613.4, '*looks down*', 1800), (3618.98, '*sees tilted*', 1500)],
   pops=[(3598.4, '23ea'), (3601.1, '1f94a'), (3611.2, '1f440'), (3619.6, '1f631')],
   fix={},
   end=('*OKAY YOU GOT ME*', ['1f62d', '1f480']), still=3617.5, music=('vem-pere-reka.mp3', 63500, 0.16, 0.55, 20000)),
 'jx-nips': dict(file='jyn/vn.mp4', off=140.0,
   title='No way he said that [2620][1f62d]',
   ranges=[(166.55, 170.3), (148.1, 150.75), (155.9, 159.4), (162.0, 166.6), (175.6, 179.0), (182.6, 185.25)],
   game=[(140.0, 200.0, 1350, 560, 1000)],
   face=(250, 840, 560), endface=(250, 830, 300),
   acts=[(148.1, '*looking for posty*', 1600), (155.9, '*sees shirtless posty*', 1800), (175.6, '*checks the other style*', 1800), (182.6, '*sees the emote*', 1500)],
   pops=[(148.2, '23ea'), (157.2, '1f633'), (166.1, '1f440'), (177.7, '1f525'), (183.3, '1f480')],
   fix={168.0: 'TATTOO', 168.22: '', 168.88: 'CHAT?'},
   end=('*TATTOO YOUR NIPPLES CHAT?*', ['1f62d', '1f480']), still=165.0, music=('funk-do-balkan.mp3', 41950, 0.18, 0.48, 20000)),
 'jx-chest': dict(file='jyn/vc.mp4', off=778.0,
   title='Bro did NOT mean it like that [2620]',
   ranges=[(792.2, 795.45), (782.3, 790.5), (798.4, 802.55), (814.3, 818.85)],
   game=[(778.0, 822.0, 1000, 480, 1050)],
   face=(250, 840, 560), endface=(240, 810, 300),
   acts=[(782.3, '*hunting the pirate token*', 1900), (787.0, '*finds a chest*', 1500), (798.4, '*no pirate token*', 1700)],
   pops=[(782.4, '23ea'), (789.6, '2620'), (799.4, '1f62d'), (817.3, '1f480')],
   fix={798.4: 'CHAT'},
   end=('*COME INSIDE MY CHEST*', ['1f62d', '1f480']), still=794.5, music=('tipo-insta-buzeira.mp3', 57700, 0.15, 0.62, 20000)),
 'jx-brian': dict(file='jyn/vw.mp4', off=1318.0,
   title='He really said this on stream [2620][1f62d]',
   ranges=[(1341.18, 1343.6), (1332.3, 1343.6)],
   game=[(1318.0, 1365.0, 1000, 480, 1050)],
   face=(250, 840, 560), endface=(280, 800, 320),
   acts=[(1332.3, '*finds a chest*', 1500), (1336.4, '*waits for brian*', 1700), (1339.8, '*tries to open it*', 1500)],
   pops=[(1332.4, '23ea'), (1335.7, '1f440'), (1340.8, '1f633'), (1343.1, '1f480')],
   fix={},
   end=("*SORRY BRIAN I'M FLACCID*", ['1f62d', '1f480']), still=1342.67, music=('funk-abnormal.mp3', 43650, 0.16, 0.55, 20000)),
 'jx-bounce': dict(file='jyn/vb.mp4', off=822.0,
   title='Why did he say it like that [2620]',
   ranges=[(838.6, 840.95), (827.5, 840.95), (845.1, 848.0)],
   game=[(822.0, 852.0, 1000, 480, 1050)],
   face=(250, 840, 560), endface=(280, 845, 290),
   acts=[(827.5, '*moments earlier*', 1300), (829.9, '*finds a bounce mushroom*', 2000), (845.1, '*says it again*', 1500)],
   pops=[(827.6, '23ea'), (831.0, '1f440'), (835.3, '1f633'), (846.4, '1f480')],
   fix={},
   end=('*FROM TIME TO TIME THOUGH*', ['1f62d', '1f480']), still=842.0, music=('vem-pere-reka.mp3', 63500, 0.16, 0.55, 20000)),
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
        'end': {'text': q['end'][0], 'emo': q['end'][1], 'face': list(q['endface']), **({'clip': list(q['clip'])} if 'clip' in q else {}), **({'still': f'jyn/fz-{pid}/end.jpg'} if 'still' in q else {})},
        'music': {'file': q['music'][0], 'beat': q['music'][1] - T, 'level': q['music'][2], 'dropAt': T, 'dropLevel': q['music'][3]}}
lo = q['music'][4] if len(q['music']) > 4 else 0  # earliest song time to play (skip an intro hit)
if plan['music']['beat'] < lo: plan['music'].update(startAt=lo - plan['music']['beat'], beat=lo)
old = json.load(open(sys.argv[2])); old = [p for p in old if p['id'] != pid] + [plan]
json.dump(old, open(sys.argv[2], 'w'))
for a, b in q['ranges']:
  for w in W:
    if a <= w['s'] < b and w['e'] > b + 0.05: print('CUT WORD', w['w'], w['s'], w['e'], 'range end', b)
    if a - 0.3 < w['e'] and w['s'] < a - 0.05: print('CUT START', w['w'], w['s'], 'range start', a)
if 'still' in q: print('STILL file ms', ms(q['still']))
print('segs', segs, 'T', T, 'total', T + 3000, 'freeze at', segs[-1][1])
