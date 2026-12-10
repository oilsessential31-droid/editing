# track a head with MIL from a hand-placed box: track.py <video> <start_ms> <end_ms> <x,y,w,h> <sheet.jpg>; prints [[ms, cx, cy], ...] every 100 ms
import cv2, sys, json, numpy as np
v, a, b, box, sheet = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), tuple(int(x) for x in sys.argv[4].split(',')), sys.argv[5]
cap = cv2.VideoCapture(v); fps = cap.get(cv2.CAP_PROP_FPS); cap.set(cv2.CAP_PROP_POS_MSEC, a)
ok, fr = cap.read(); tr = cv2.TrackerMIL_create(); tr.init(fr, box)
out, tiles, i, step = [], [], 0, max(1, round(fps / 10))
while True:
    t = a + round(i * 1000 / fps)
    if i:
        ok, fr = cap.read()
        if not ok or t > b: break
        _, bb = tr.update(fr)
    else: bb = box
    x, y, w, h = bb
    if i % step == 0:
        out.append([t, round(x + w / 2), round(y + h / 2)])
        if len(out) % 3 == 1:
            im = fr.copy(); cv2.rectangle(im, (int(x), int(y)), (int(x + w), int(y + h)), (0, 0, 255), 6)
            cv2.putText(im, str(t), (20, 60), 0, 2, (0, 255, 255), 4); tiles.append(cv2.resize(im, (384, 216)))
    i += 1
rows = [np.hstack(tiles[k:k + 6] + [np.zeros_like(tiles[0])] * (6 - len(tiles[k:k + 6]))) for k in range(0, len(tiles), 6)]
cv2.imwrite(sheet, np.vstack(rows)); print(json.dumps(out))
