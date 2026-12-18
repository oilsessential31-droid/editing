import sys, json
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=8)
import numpy as np
audio = np.fromfile(sys.argv[1], dtype=np.int16).astype(np.float32) / 32768
segs, _ = m.transcribe(audio, word_timestamps=True, vad_filter=True)
W = []; T = []
for s in segs:
    T.append(f"[{s.start:.1f}] {s.text.strip()}")
    for w in s.words: W.append({'w': w.word.strip(), 's': round(w.start, 2), 'e': round(w.end, 2)})
    if len(T) % 50 == 0: print(s.end, flush=True)
json.dump(W, open(sys.argv[2], 'w')); open(sys.argv[3], 'w').write('\n'.join(T)); print('TXDONE')
