# Build voice-over for Boxabl story plans: one Kokoro line per shot, retime shots to the lines, write one VO track per plan.
# usage: vo.py <plans.json> <public dir>
import json, sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
T = '/tmp/claude-0/-home-user-editing/7988f890-cf14-59a9-b649-68e489012a6c/scratchpad/tts'
k = Kokoro(T + '/kokoro-v1.0.onnx', T + '/voices-v1.0.bin')
VOICE, SPEED, SR = 'am_michael', 1.12, 24000
VO = {
 'truck': ["Why is this house flying over a backyard?", "Nobody built it here.", "It was built somewhere else.", "Inside a Boxable factory.",
           "Then it rode here on a truck.", "A crane picks it up,", "and sets it down.", "Built in a factory. Delivered by crane.",
           "Now you know. A Boxable home is built in a factory, then shipped, and craned into place."],
 'inside': ["There's a whole house hiding inside this building.", "Pull up to the front,", "and look. A full two story house.", "Built completely indoors.",
            "Homes move down an assembly line.", "Machines do the heavy lifting.", "Then they get wrapped,", "ready to ship out.",
            "Now you know. Boxable builds homes like cars. On an assembly line, inside a factory."],
}
plans = json.load(open(sys.argv[1]))
for p in plans:
    lines = VO[p['id']]
    clips = []
    for t in lines:
        a, sr = k.create(t, voice=VOICE, speed=SPEED, lang='en-us')
        a = np.trim_zeros(np.where(np.abs(a) < 0.01, 0, a)) if False else a
        # trim leading/trailing silence
        idx = np.where(np.abs(a) > 0.02)[0]
        a = a[max(0, idx[0] - 600): idx[-1] + 1200] if len(idx) else a
        clips.append(a)
    track = []
    for seg, a in zip(p['segs'], clips[:-1]):
        need = int(len(a) / SR * 1000) + 220
        seg['b'] = seg['a'] + max(1500, need)
        n = int((seg['b'] - seg['a']) / 1000 * SR)
        track.append(np.concatenate([a, np.zeros(max(0, n - len(a)))])[:n])
    les = clips[-1]
    p['lessonMs'] = int(len(les) / SR * 1000) + 900
    track.append(np.concatenate([np.zeros(int(0.25 * SR)), les, np.zeros(int(0.9 * SR))]))
    out = np.concatenate(track).astype(np.float32)
    sf.write(f"{sys.argv[2]}/vo_{p['id']}.wav", out, SR)
    p['vo'] = f"bx/vo_{p['id']}.wav"
    print(p['id'], round(len(out) / SR, 1), 's total, lesson', p['lessonMs'])
json.dump(plans, open(sys.argv[1], 'w'))
