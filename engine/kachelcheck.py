"""Findet Motion-Clips, die Remotion als 2x2-Kacheln gerendert hat (Überschrift oben links taucht unten links noch einmal auf), und löscht sie.
python3 kachelcheck.py MOTIONDIR [--dry]"""
import cv2, glob, os, sys, numpy as np
bad = 0
for f in sorted(glob.glob(sys.argv[1] + "/*.mp4")):
    c = cv2.VideoCapture(f); rs = []; k = 0
    while True:
        ok, fr = c.read()
        if not ok: break
        k += 1
        if k % 3: continue
        g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY); h, w = g.shape
        tpl = g[int(h * 0.005):int(h * 0.085), int(w * 0.005):int(w * 0.25)]
        if tpl.std() < 2: continue
        rs.append(cv2.matchTemplate(g[h // 2 - 20:, :w // 2], tpl, cv2.TM_CCOEFF_NORMED).max())
    if k == 0: print("kaputt", f); bad += 1; "--dry" in sys.argv or os.remove(f); continue
    if rs and max(rs) > 0.85: print("kachel", f, round(float(max(rs)), 2), sum(r > 0.85 for r in rs), "von", len(rs)); bad += 1; "--dry" in sys.argv or os.remove(f)
print(bad, "defekt")
