import sys, subprocess, numpy as np
# per-second loudness (full band and bass <150Hz) to locate the hard chorus section
for f in sys.argv[1:]:
    def load(af):
        a = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout, np.int16).astype(float)/32768
        n = len(a)//4000; return 20*np.log10(np.sqrt((a[:n*4000].reshape(n,4000)**2).mean(1))+1e-6)
    full = load('anull'); bass = load('lowpass=f=150')
    print(f)
    print(' '.join(f'{i/2:.0f}:{full[i]:.0f}/{bass[i]:.0f}' for i in range(0, len(full), 2)))
