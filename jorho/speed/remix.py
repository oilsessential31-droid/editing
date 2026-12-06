# new bg music: serious/family -> beanie/take my hand/mrs magic/yung kai; money/business -> love story/frank saint/runaway
# no riser/boom fx (green swish + flash transitions stay). music kept low under voice.
import json, sys
c9 = sys.argv[1]
P = json.load(open(c9 + '/plans.json')) + json.load(open(c9 + '/plans2.json')) + json.load(open(c9 + '/plans3.json')) + json.load(open(c9 + '/plans4.json')) + json.load(open(c9 + '/plans5.json')) + json.load(open(c9 + '/plans6.json')) + json.load(open(c9 + '/plans7.json')) + json.load(open(c9 + '/plans8.json')) + json.load(open(c9 + '/plans9.json')) + json.load(open(c9 + '/plans10.json')) + json.load(open(c9 + '/plans11.json')) + json.load(open(c9 + '/plans12.json'))
MU = {'sp-lonely': ('sp-beanie.mp3', 21000), 'sp-school': ('sp-takemyhand.mp3', 8000), 'sp-mom': ('sp-mrsmagic.mp3', 9000),
      'sp-fame': ('sp-yungkai.mp3', 8000), 'sp-world': ('sp-beanie.mp3', 50000), 'sp-money': ('sp-lovestory.mp3', 10000),
      'sp-slow': ('sp-franksaint.mp3', 8000), 'sp-hype': ('sp-runaway.mp3', 42000),
      'sp-chat': ('sp-mrsmagic.mp3', 70000), 'sp-fear': ('sp-takemyhand.mp3', 60000), 'sp-grind': ('sp-franksaint.mp3', 50000), 'sp-boxes': ('sp-lovestory.mp3', 45000),
      'sp-private': ('sp-beanie.mp3', 90000), 'sp-budget': ('sp-runaway.mp3', 70000), 'sp-million': ('sp-lovestory.mp3', 50000), 'sp-bark': ('sp-yungkai.mp3', 100000),
      'sp-crowds': ('sp-franksaint.mp3', 30000), 'sp-notmoney': ('sp-lovestory.mp3', 20000), 'sp-future': ('sp-takemyhand.mp3', 90000), 'sp-unexpected': ('sp-runaway.mp3', 40000),
      'sp-rules': ('sp-franksaint.mp3', 60000), 'sp-motivation': ('sp-beanie.mp3', 30000), 'sp-classical': ('sp-mrsmagic.mp3', 40000), 'sp-barriers': ('sp-takemyhand.mp3', 20000),
      'sp-yesman': ('sp-yungkai.mp3', 30000), 'sp-suit': ('sp-runaway.mp3', 60000), 'sp-visualize': ('sp-lovestory.mp3', 30000), 'sp-risk': ('sp-franksaint.mp3', 20000),
      'sp-cost': ('sp-mrsmagic.mp3', 110000), 'sp-cars': ('sp-runaway.mp3', 80000),
      'sp-momstory': ('sp-beanie.mp3', 60000), 'sp-blowup': ('sp-franksaint.mp3', 40000),
      'sp-explorer': ('sp-yungkai.mp3', 60000), 'sp-tv': ('sp-lovestory.mp3', 40000), 'sp-core': ('sp-runaway.mp3', 20000), 'sp-hours': ('sp-franksaint.mp3', 70000),
      'sp-goal': ('sp-franksaint.mp3', 10000), 'sp-growth': ('sp-mrsmagic.mp3', 140000), 'sp-best': ('sp-takemyhand.mp3', 40000), 'sp-book': ('sp-beanie.mp3', 100000),
      'sp-losing': ('sp-takemyhand.mp3', 70000), 'sp-moneythink': ('sp-lovestory.mp3', 70000), 'sp-shoe': ('sp-runaway.mp3', 100000), 'sp-keyman': ('sp-franksaint.mp3', 90000),
      'sp-talk': ('sp-beanie.mp3', 75000), 'sp-business': ('sp-runaway.mp3', 30000), 'sp-responsible': ('sp-franksaint.mp3', 25000), 'sp-free': ('sp-yungkai.mp3', 140000)}
for p in P:
    f, beat = MU[p['id']]
    p['music'] = {'file': f, 'beat': beat, 'level': 0.07 if 'yungkai' in f else 0.10}
    p['fx'] = []
    p['music']['level'] = {'sp-slow': 0.045, 'sp-mom': 0.05, 'sp-lonely': 0.06, 'sp-world': 0.06, 'sp-hype': 0.07, 'sp-chat': 0.13, 'sp-fear': 0.13, 'sp-grind': 0.13, 'sp-boxes': 0.13, 'sp-private': 0.13, 'sp-budget': 0.13, 'sp-million': 0.13, 'sp-bark': 0.09, 'sp-crowds': 0.13, 'sp-notmoney': 0.13, 'sp-future': 0.13, 'sp-unexpected': 0.13, 'sp-rules': 0.13, 'sp-motivation': 0.13, 'sp-classical': 0.13, 'sp-barriers': 0.13, 'sp-yesman': 0.13, 'sp-suit': 0.19, 'sp-visualize': 0.19, 'sp-risk': 0.19, 'sp-cost': 0.19, 'sp-cars': 0.19, 'sp-momstory': 0.19, 'sp-blowup': 0.19, 'sp-explorer': 0.13, 'sp-tv': 0.19, 'sp-core': 0.19, 'sp-hours': 0.19, 'sp-goal': 0.19, 'sp-growth': 0.19, 'sp-best': 0.19, 'sp-book': 0.19, 'sp-losing': 0.19, 'sp-moneythink': 0.19, 'sp-shoe': 0.19, 'sp-keyman': 0.19, 'sp-talk': 0.19, 'sp-business': 0.19, 'sp-responsible': 0.19, 'sp-free': 0.13}.get(p['id'], p['music']['level'])
for p in P:
    if p['id'] in ('sp-rules', 'sp-motivation', 'sp-classical', 'sp-barriers', 'sp-yesman', 'sp-suit', 'sp-visualize', 'sp-risk', 'sp-cost', 'sp-cars', 'sp-momstory', 'sp-blowup', 'sp-explorer', 'sp-tv', 'sp-core', 'sp-hours', 'sp-goal', 'sp-growth', 'sp-best', 'sp-book', 'sp-losing', 'sp-moneythink', 'sp-shoe', 'sp-keyman', 'sp-talk', 'sp-business', 'sp-responsible', 'sp-free'): p['caps'] = 'a7'; p['wordY'] = 1400
for p in P:
    if p['id'] == 'sp-suit':
        m = {'high': 'IShowSpeed', 'show': '', 'speed': '', 'speeding': ''}
        p['words'] = [dict(w, text=m.get(w['text'].lower(), w['text'])) if 3144000 <= w['startMs'] < 3149500 else w for w in p['words']]
    if p['id'] == 'sp-yesman':
        p['words'] = [dict(w, text='streaming,') if w['text'].lower().startswith('stringing') else w for w in p['words']]
for p in P:
    if p['id'] == 'sp-shoe':  # brand name spelling unsure: no caption for it
        p['words'] = [dict(w, text='') if 2681500 <= w['startMs'] < 2682900 else w for w in p['words']]
for p in P:
    if p['id'] == 'sp-talk':
        p['words'] = [dict(w, text='$250,000') if w['text'].startswith('$250') else dict(w, text='') if w['text'].startswith(',000') else w for w in p['words']]
    if p['id'] == 'sp-business':  # unsure mishear
        p['words'] = [dict(w, text='') if 2600000 <= w['startMs'] < 2601900 and w['text'].lower().startswith('content') else w for w in p['words']]
json.dump(P, open(sys.argv[2], 'w'))
print([(p['id'], p['music']['file']) for p in P])
