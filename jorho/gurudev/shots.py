# cluster camera angles: 2 fps thumbnails -> kmeans; save cluster per 0.5 s and a montage of examples per cluster
import json, sys, subprocess, numpy as np
from PIL import Image
src = sys.argv[1]; W, H = 64, 36
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'fps=2,scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.float32)
X = F.reshape(len(F), -1); X = X - X.mean(1, keepdims=True)
K = 14; rng = np.random.default_rng(0); C = X[rng.choice(len(X), K, replace=False)]
for _ in range(25):
    d = ((X[:, None, :] - C[None]) ** 2).sum(2) if len(X) < 0 else np.stack([((X - c) ** 2).sum(1) for c in C], 1)
    L = d.argmin(1)
    C = np.stack([X[L == k].mean(0) if (L == k).any() else C[k] for k in range(K)])
json.dump(L.tolist(), open('shots.json', 'w'))
rows = []
for k in range(K):
    idx = np.where(L == k)[0]; pick = idx[np.linspace(0, len(idx) - 1, 6).astype(int)] if len(idx) else []
    row = [F[i].astype(np.uint8) for i in pick] + [np.zeros((H, W, 3), np.uint8)] * (6 - len(pick))
    rows.append(np.concatenate(row, 1)); print(k, len(idx))
Image.fromarray(np.concatenate(rows, 0)).resize((W * 6 * 3, H * K * 3)).save('clusters.png')
