# track the champion's head through the hook take with MIL, seeded by hand; writes a check sheet
import cv2, sys, json, numpy as np
cap = cv2.VideoCapture(sys.argv[1]); fps = cap.get(cv2.CAP_PROP_FPS)
ok, fr = cap.read()
tr = cv2.TrackerMIL_create(); tr.init(fr, (925, 205, 115, 125))
out, tiles, i = [], [], 0
while True:
    t = round(i * 1000 / fps)
    if i:
        ok, fr = cap.read()
        if not ok or t > 2900: break
        ok2, b = tr.update(fr)
    else: b = (925, 205, 115, 125)
    x, y, w, h = b
    if i % 6 == 0:
        out.append([t, round(x + w / 2), round(y + h / 2)])
        im = fr[0:700, 600:1400].copy(); cv2.rectangle(im, (int(x) - 600, int(y)), (int(x + w) - 600, int(y + h)), (0, 0, 255), 4)
        cv2.putText(im, str(t), (10, 40), 0, 1.4, (0, 255, 255), 3); tiles.append(cv2.resize(im, (320, 280)))
    i += 1
rows = [np.hstack(tiles[k:k + 10] + [np.zeros_like(tiles[0])] * (10 - len(tiles[k:k + 10]))) for k in range(0, len(tiles), 10)]
cv2.imwrite(sys.argv[2], np.vstack(rows)); print(json.dumps(out))
