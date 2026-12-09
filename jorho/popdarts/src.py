# cut a Popdarts source clip from the 5 min cut: pieces [a, b, speed] (s); speed<1 = slow-mo with silent audio
import json, subprocess, sys
V, OUT, spec = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
fc, n = [], 0
for i, (a, b, sp) in enumerate(spec):
    d = (b - a) / sp
    fc.append(f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{sp},fps=60,format=yuv420p[v{i}]")
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000[a{i}]" if sp == 1 else
              f"anullsrc=r=48000:cl=stereo,atrim=0:{d:.4f}[a{i}]")
fc.append(''.join(f"[v{i}][a{i}]" for i in range(len(spec))) + f"concat=n={len(spec)}:v=1:a=1[v][a]")
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', V, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
                '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-c:a', 'aac', '-b:a', '256k', '-ac', '2', OUT], check=True)
