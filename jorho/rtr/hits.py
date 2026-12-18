import sys, subprocess, numpy as np
for f in sys.argv[1:]:
    a = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout, np.int16).astype(float)/32768
    h = 400; n = len(a)//h; r = 20*np.log10(np.sqrt((a[:n*h].reshape(n,h)**2).mean(1))+1e-6)
    best = []
    for i in range(20, n-20):
        pre = r[i-15:i].mean(); post = r[i:i+15].mean()
        best.append((post-pre, i*h/8000, pre, post))
    best.sort(reverse=True); out=[]
    for b in best:
        if all(abs(b[1]-o[1])>5 for o in out): out.append(b)
        if len(out)==3: break
    print(f.split('/')[-1], ' | '.join(f'{t:.2f}s {pre:.0f}->{post:.0f}' for d,t,pre,post in out))
