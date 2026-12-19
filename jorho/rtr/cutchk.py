import json, sys
S = '/tmp/claude-0/s/006186900770/scratchpad'
def words(CH):
    out = []
    for n, a, off, ln in CH:
        for x in json.load(open(f'{S}/amino/tx/{n}.json')):
            if a - 1 <= x['s'] < a + ln + 1:
                out.append((round(off + (x['s'] - a) * 1000), round(off + (x['e'] - a) * 1000), x['w'].strip(), n, x['s']))
    return out
def check(CH, segs):
    W = words(CH)
    for sg in segs:
        a, b = sg[0], sg[1]
        inside = [w for w in W if w[1] > a and w[0] < b]
        txt = ' '.join(w[2] for w in inside)
        flag = []
        for w in inside:
            if w[0] < a - 30: flag.append(f'START-CUT "{w[2]}" {w[0]}-{w[1]}')
            if w[1] > b + 30: flag.append(f'END-CUT "{w[2]}" {w[0]}-{w[1]}')
        nxt = [w for w in W if b <= w[0] < b + 1500]
        print(f'[{a},{b}] {txt!r}\n   next: {" ".join(w[2]+"@"+str(w[0]) for w in nxt[:5])} {" ".join(flag)}')
if __name__ == '__main__':
    CH = json.loads(sys.argv[1]); segs = json.loads(sys.argv[2]); check(CH, segs)
