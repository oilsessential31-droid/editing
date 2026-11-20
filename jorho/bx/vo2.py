# Voice-over for a Jorho Boxabl plan: one Kokoro line per shot, retime shots to their lines, one VO track,
# word timings from Whisper on the finished track (output ms) for one-word captions.
# usage: vo2.py <plans.json> <plan id> <public dir>
import json, sys, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
T = '/tmp/claude-0/-home-user-editing/7988f890-cf14-59a9-b649-68e489012a6c/scratchpad/tts'
VOICE, SPEED, SR = 'af_heart', 1.08, 24000
LINES = {
 'cranevo': ["This house is flying over someone's backyard.", "But nobody built it here.", "It was built inside a Boxable factory,",
             "on an assembly line, like a car.", "Then it rode here on a truck.", "A crane lifts it up,", "and sets it down, in one piece.",
             "Built in a factory. Delivered whole. That's Boxable."],
}
import os
if os.path.exists(T + '/lines.json'): LINES.update(json.load(open(T + '/lines.json')))
FIX = {'boxable': 'BOXABL', 'boxable.': 'BOXABL', "boxable's": "BOXABL's", 'box': 'BOXABL'}
q, pid, pub = sys.argv[1], sys.argv[2], sys.argv[3]
plans = json.load(open(q)); p = [x for x in plans if x['id'] == pid][0]
k = Kokoro(T + '/kokoro-v1.0.onnx', T + '/voices-v1.0.bin')
track = []
for seg, line in zip(p['segs'], LINES[pid]):
    a, _ = k.create(line, voice=VOICE, speed=SPEED, lang='en-us')
    idx = np.where(np.abs(a) > 0.02)[0]
    a = a[max(0, idx[0] - 500): idx[-1] + 1500]
    seg['b'] = seg['a'] + max(1400, int(len(a) / SR * 1000) + 160)
    seg.pop('text', None)
    n = int((seg['b'] - seg['a']) / 1000 * SR)
    track.append(np.concatenate([a, np.zeros(max(0, n - len(a)))])[:n])
out = np.concatenate(track + [np.zeros(int(0.6 * SR))]).astype(np.float32)
sf.write(f'{pub}/vo_{pid}.wav', out, SR)
p['vo'] = f'bx/vo_{pid}.wav'
m = WhisperModel('small.en', compute_type='int8')
x = out if SR == 16000 else np.interp(np.arange(0, len(out), SR / 16000), np.arange(len(out)), out).astype(np.float32)
segs, _ = m.transcribe(x, word_timestamps=True, initial_prompt='Boxable factory')
words = []
for s in segs:
    for w in s.words:
        t = w.word.strip(); b = t.lower().strip('.,!?')
        t = FIX.get(t.lower(), FIX.get(b, t)).strip('.,!?') if b.startswith('box') else t.strip('.,!?')
        words.append({'text': t, 'at': int(w.start * 1000)})
p['voWords'] = words
print(pid, round(len(out) / SR, 1), 's |', ' '.join(w['text'] for w in words))
json.dump(plans, open(q, 'w'))
