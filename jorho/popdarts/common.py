# shared helpers for the Popdarts phonk shorts: timeline maths and merging a plan into src/plans/pdx/plans.json by id
import json, os
def seg_out(segs, f):
    t = 0
    for s in segs:
        if s[0] <= f < s[1]: return t + f - s[0]
        t += s[1] - s[0] + (s[2] if len(s) > 2 else 0)
    raise ValueError(f)
def total(segs): return sum(s[1] - s[0] + (s[2] if len(s) > 2 else 0) for s in segs)
def merge(path, plan):
    old = json.load(open(path)) if os.path.exists(path) else []
    old = [p for p in old if p['id'] != plan['id']] + [plan]
    json.dump(old, open(path, 'w'), indent=1)
    print(plan['id'], 'total', total(plan['segs']), 'hit out', seg_out(plan['segs'], plan['hit']), 'songFrom', plan['music']['from'],
          'freeze', [s[1] for s in plan['segs'] if len(s) > 2])
