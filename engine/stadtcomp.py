"""Compositing für die Unterbau-Modellstadt: aus den Blender-Standbildern (A/B/Tiefe, engine/stadt.py) bewegte Einstellungen.
2,5D-Kamerafahrt mit echter Tiefe, Übergang A→B (Lichter aus, Regal leert sich, Tor öffnet), Lichter auf Pfaden (Warenstrom),
Uhr/Fallblatt/Schilder perspektivisch IN der Welt, Tilt-Shift, Korn, Vignette.

python3 engine/stadtcomp.py plan.json RENDERDIR OUT.mp4 [--from i --to j]
plan.json: [{"id", "dur", "move": "push|flight|pan|still", "trans": "diff|lights|wipe_down|wipe_lr|none", "t_trans": [0.2, 0.85],
             "fx": [{"type": "dots", "path": "route_autobahn", "n": 40, "speed": 0.06, "stop": 0.5},
                    {"type": "clock", "anchor": "uhr", "from": 0, "to": 360},                # Minuten
                    {"type": "tafel", "anchor": "tafel", "texts": ["TAG 1", "TAG 2"]},
                    {"type": "label", "text": "Dein Haus", "anchor": "haus"},
                    {"type": "lines", "pairs": ["de_HHH", …], "fade": [0.3, 0.8]},
                    {"type": "frame", "anchor": "milchfach"}]}]
"""
import sys, os, json, math, subprocess, argparse
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

OW, OH, FPS = 1920, 1080, 25
FB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FM = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
ORANGE = np.array([255, 120, 30], np.float32); WARM = np.array([255, 190, 120], np.float32)
BLUE = np.array([70, 130, 255], np.float32); RED = np.array([255, 60, 40], np.float32)

def ease(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)
def eo(u): u = min(max(u, 0.0), 1.0); return 1 - (1 - u) ** 3

def load_rgb(p): return cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB).astype(np.float32)

def load_depth(p, W, H):
    try:
        import OpenEXR
        ex = OpenEXR.File(p); ch = {k: v for part in ex.parts for k, v in part.channels.items()}
        zk = [k for k in ch if k.endswith("Depth.Z") or k.endswith(".Z") or k == "Z"][0]
        Z = np.array(ch[zk].pixels, np.float32)
    except Exception:
        Z = cv2.imread(p, cv2.IMREAD_ANYDEPTH | cv2.IMREAD_ANYCOLOR)
        Z = (Z[..., 0] if Z is not None and Z.ndim == 3 else Z)
        if Z is None: return np.full((H, W), 0.5, np.float32)
        Z = Z.astype(np.float32)
    Z = np.where(np.isfinite(Z), Z, np.nan); hi = np.nanpercentile(Z, 98); Z = np.nan_to_num(Z, nan=hi); Z = np.clip(Z, 0, hi)
    near = 1 - (Z - Z.min()) / (Z.max() - Z.min() + 1e-6)
    return cv2.GaussianBlur(near.astype(np.float32), (0, 0), 3)

def font(sz, bold=True): return ImageFont.truetype(FB if bold else FM, sz)

def quad_overlay(img, quad, tex_rgba):
    """RGBA-Textur perspektivisch auf ein 4-Eck (oben-links, oben-rechts, unten-rechts, unten-links) legen."""
    th, tw = tex_rgba.shape[:2]
    src = np.float32([[0, 0], [tw, 0], [tw, th], [0, th]]); dst = np.float32([q[:2] for q in quad])
    Hm = cv2.getPerspectiveTransform(src, dst)
    H, W = img.shape[:2]
    warped = cv2.warpPerspective(tex_rgba, Hm, (W, H), flags=cv2.INTER_LINEAR)
    a = warped[..., 3:4] / 255.0
    return img * (1 - a) + warped[..., :3] * a

def tex_text(text, w=1024, h=290, fg=(245, 230, 200), bg=(8, 10, 14, 255), size=170):
    im = Image.new("RGBA", (w, h), bg); d = ImageDraw.Draw(im); f = font(size)
    # Fallblatt-Raster: Kacheln mit Trennfuge
    n = max(1, len(text)); cw = w / max(n, 8)
    tw = d.textlength(text, font=f)
    if tw > w * 0.92:
        f = font(int(size * w * 0.92 / tw)); tw = d.textlength(text, font=f)
    d.text(((w - tw) / 2, h / 2), text, font=f, fill=fg, anchor="lm")
    d.line([(0, h / 2), (w, h / 2)], fill=(0, 0, 0, 255), width=4)
    return np.array(im)

def tex_clock(minutes, size=512):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = size / 2
    d.ellipse([8, 8, size - 8, size - 8], fill=(236, 228, 210, 255), outline=(40, 40, 46, 255), width=10)
    for k in range(12):
        a = k / 12 * 2 * math.pi; r1, r2 = c * 0.78, c * 0.9
        d.line([(c + r1 * math.sin(a), c - r1 * math.cos(a)), (c + r2 * math.sin(a), c - r2 * math.cos(a))], fill=(30, 30, 36, 255), width=12 if k % 3 == 0 else 6)
    h = (minutes / 60.0) % 12; m = minutes % 60
    for ang, ln, wd, col in ((h / 12 * 2 * math.pi, 0.5, 18, (20, 20, 26, 255)), (m / 60 * 2 * math.pi, 0.74, 10, (20, 20, 26, 255))):
        d.line([(c, c), (c + c * ln * math.sin(ang), c - c * ln * math.cos(ang))], fill=col, width=wd)
    d.ellipse([c - 16, c - 16, c + 16, c + 16], fill=(255, 110, 20, 255))
    return np.array(im)

def label(img, text, x, y, alpha=1.0, size=44, sub=None):
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA"); ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    # 006: Kasten bleibt in den inneren 88 % (Kamerafahrt schneidet sonst ab), Unterzeile liegt IM Kasten (auf hellem Bild lesbar)
    f = font(size); fs = font(int(size * 0.62), False); w = d.textlength(text, font=f); ws = d.textlength(sub, font=fs) if sub else 0; bw = max(w, ws)
    m = im.width * 0.06; x = int(min(max(x - bw / 2 - 30, m), im.width - m - bw - 60)); y = int(min(max(y, im.height * 0.07), im.height - 140))
    hh = size + 34 + (int(size * 0.62) + 14 if sub else 0)
    d.rounded_rectangle([x, y, x + bw + 60, y + hh], 8, fill=(8, 14, 28, int(205 * alpha)))
    d.rectangle([x, y, x + 7, y + hh], fill=(255, 110, 20, int(255 * alpha)))
    d.text((x + 30, y + 14), text, font=f, fill=(238, 240, 246, int(255 * alpha)))
    if sub: d.text((x + 30, y + size + 30), sub, font=fs, fill=(190, 198, 215, int(255 * alpha)))
    im.alpha_composite(ov); return np.array(im.convert("RGB")).astype(np.float32)

def glow_dots(img, pts, rad=5, col=WARM, gain=1.0):
    if not pts: return img
    H, W = img.shape[:2]; ov = np.zeros((H, W), np.float32)
    for x, y, a in pts:
        if -20 < x < W + 20 and -20 < y < H + 20: cv2.circle(ov, (int(x), int(y)), rad, float(a), -1, cv2.LINE_AA)
    core = ov; halo = cv2.GaussianBlur(ov, (0, 0), rad * 2.5)
    return img + (core * 0.9 + halo * 1.6)[..., None] * col * 0.9 * gain

def path_point(P, u):
    """u in [0,1] entlang der Polylinie, gleichmäßig nach Index (Punkte sind in 3D gleich weit verteilt); None hinter der Kamera"""
    n = len(P); x = (u % 1.0) * (n - 1); i = int(x); f = x - i; a, b = P[i], P[min(i + 1, n - 1)]
    if a[2] <= 0.05 or b[2] <= 0.05: return None
    return (a[0] * (1 - f) + b[0] * f, a[1] * (1 - f) + b[1] * f)

_CAPS = {}
def video_frame(path, t, W=1600, H=900, hold=False):
    """Bild eines Clips (echter Pixabay-Clip oder 2D-Motion) zur Zeit t; Schleife, wenn der Clip kürzer ist."""
    c = _CAPS.get(path)
    if c is None:
        cap = cv2.VideoCapture(path); c = _CAPS[path] = [cap, -1, None, max(1, int(cap.get(cv2.CAP_PROP_FRAME_COUNT))), cap.get(cv2.CAP_PROP_FPS) or 25]
    i = min(int(t * c[4]), c[3] - 1) if hold else int(t * c[4]) % c[3]   # 2D-Grafiken bleiben am Ende stehen statt zu springen
    if i != c[1]:
        if i != c[1] + 1: c[0].set(cv2.CAP_PROP_POS_FRAMES, i)
        ok, fr = c[0].read()
        if ok: c[1], c[2] = i, cv2.resize(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)
    return c[2].copy() if c[2] is not None else np.zeros((H, W, 3), np.float32)

class VShot:
    """Vollbild-Clip (Match-Cut echter Clip / 2D-Motion-Grafik) mit leichter Fahrt."""
    def __init__(s, spec):
        s.sp = spec; s.W, s.H = 1600, 900; s.anc = {}
    def frame(s, t):
        sp = s.sp; img = video_frame(sp["video"], sp.get("ss", 0.0) + t, s.W, s.H, hold=sp.get("kind") == "mo")
        if sp.get("kind") == "clip":
            z = 1.0 + 0.018 * (sp.get("ss", 0.0) + t); cx, cy = s.W / 2, s.H / 2   # Zoom an der Clip-Zeit: Fortsetzungen schließen nahtlos an
            M = np.float32([[z, 0, cx - z * cx], [0, z, cy - z * cy]]); img = cv2.warpAffine(img, M, (s.W, s.H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            g = img.mean(axis=2, keepdims=True); img = img * 0.8 + g * 0.2; img = img * np.array([0.92, 0.97, 1.08], np.float32)   # Kanal-Grade: kühler, etwas entsättigt
        for fx in sp.get("fx", []):
            if fx["type"] in ("card", "label", "fadein"): img = Shot.effect(s, img, fx, t, t / sp["dur"])
        return img

class Shot:
    def __init__(s, spec, rdir, W, H):
        s.sp = spec; b = os.path.join(rdir, spec["id"])
        s.A = load_rgb(b + "_A.png"); s.H, s.W = s.A.shape[:2]
        s.B = load_rgb(b + "_B.png") if os.path.exists(b + "_B.png") else None
        s.near = load_depth(b + "_Z.exr", s.W, s.H)
        s.anc = json.load(open(b + ".json"))["anchors"] if os.path.exists(b + ".json") else {}
        s.YY, s.XX = np.mgrid[:s.H, :s.W].astype(np.float32)
        if s.B is not None:
            diff = np.abs(s.A - s.B).mean(axis=2)
            s.dm = cv2.GaussianBlur((diff > 6).astype(np.float32), (0, 0), 1.5)
            rng = np.random.default_rng(abs(hash(spec["id"])) % 2**32)
            blocks = cv2.resize(rng.random((9, 16)).astype(np.float32), (s.W, s.H), interpolation=cv2.INTER_NEAREST)
            tr = spec.get("trans", "diff")
            if tr == "wipe_down": s.order = s.YY / s.H
            elif tr == "wipe_lr": s.order = s.XX / s.W
            elif tr == "rows": s.order = 0.7 * (1 - s.YY / s.H) + 0.3 * blocks
            elif tr == "fade": s.order = np.zeros_like(s.YY) + 0.5
            else: s.order = 0.5 * (s.XX / s.W) + 0.2 * (1 - s.YY / s.H) + 0.3 * blocks
        h = abs(hash(spec["id"])) % 1000 / 1000.0
        s.dir = (1 if h > 0.5 else -1)
        s.TS = np.clip((np.abs(s.YY - s.H * 0.5) - s.H * 0.28) / (s.H * 0.3), 0, 1) * 0.7 if spec.get("tilt", True) else None

    def warp(s, img, u):
        """Keine 2,5D-Verzerrung mehr (Laurin 22.11.2026: bei Blender-Objekten verschwommen). Ruhige, gleichmäßige Kamerafahrt
        (Zoom + Schwenk) über die ganze Folge am selben Schauplatz; das Bild bleibt scharf."""
        mv = s.sp.get("run_move", s.sp.get("move", "push")); d = s.sp.get("run_dir", s.dir)
        r0, r1 = s.sp.get("run_u", [0.0, 1.0]); ur = r0 + (r1 - r0) * u
        if mv == "flight": z0, z1, px, py = 1.0, 1.14, 90 * d, -30
        elif mv == "pan": z0, z1, px, py = 1.06, 1.06, 100 * d, 0
        elif mv == "pull": z0, z1, px, py = 1.12, 1.0, -40 * d, 15
        elif mv == "still": z0, z1, px, py = 1.0, 1.03, 10 * d, 0
        else: z0, z1, px, py = 1.0, 1.08, 40 * d, -10
        e = ease(ur) if s.sp.get("run_len", 1) == 1 else ur          # in längeren Folgen gleichmäßig, damit es an den Übergängen nicht stockt
        z = z0 + (z1 - z0) * e; dx = -px / 2 + px * e; dy = -py / 2 + py * e
        lim_x = (z - 1) * s.W / 2; lim_y = (z - 1) * s.H / 2
        dx = max(-lim_x, min(lim_x, dx)); dy = max(-lim_y, min(lim_y, dy))
        cx, cy = s.W / 2, s.H / 2
        M = np.float32([[z, 0, cx - z * cx - dx * z], [0, z, cy - z * cy - dy * z]])
        return cv2.warpAffine(img, M, (s.W, s.H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

    def frame(s, t):
        sp = s.sp; dur = sp["dur"]; u = t / dur
        img = s.A.copy()
        if s.B is not None:
            a0, a1 = sp.get("t_trans", [0.2, 0.8]); g = (u - a0) / max(a1 - a0, 1e-3)
            if sp.get("trans") == "fade":
                m = np.full(s.order.shape, ease(g), np.float32)
            else:
                m = np.clip((g * 1.25 - s.order) * 7, 0, 1)
                if sp.get("trans") in ("lights",): m = m * s.dm
            img = img * (1 - m[..., None]) + s.B * m[..., None]
        for fx in sp.get("fx", []):
            img = s.effect(img, fx, t, u)
        fr = s.warp(img.astype(np.float32), u)
        if s.TS is not None:
            bl = cv2.GaussianBlur(fr, (0, 0), 4); fr = fr * (1 - s.TS[..., None]) + bl * s.TS[..., None]
        return fr

    def effect(s, img, fx, t, u):
        ty = fx["type"]; A = s.anc
        if ty == "dots" and fx["path"] in A:
            P = A[fx["path"]]; n = fx.get("n", 30); sp = fx.get("speed", 0.05); pts = []
            stop = fx.get("stop"); fade = 1.0
            if stop is not None:
                tt = min(u, stop); fade = 1 - ease((u - stop) / 0.25) if u > stop else 1.0
            else: tt = u
            for k in range(n):
                q = path_point(P, k / n + tt * sp * s.sp["dur"])
                if q is not None: pts.append((q[0], q[1], fade))
            col = BLUE if fx.get("col") == "blue" else (RED if fx.get("col") == "red" else WARM)
            if fx.get("blink"): pts = [(x, y, a * (0.35 + 0.65 * (math.sin(t * 14 + k) > 0))) for k, (x, y, a) in enumerate(pts)]
            return glow_dots(img, pts, fx.get("r", 4), col)
        if ty == "blink":    # Blaulicht an Ankerpunkten (pulsierend)
            out = img
            for k in fx["anchors"]:
                if k in A:
                    a = 0.25 + 0.75 * max(0.0, math.sin(t * 13.0)) ** 2
                    out = glow_dots(out, [(p[0], p[1], a) for p in A[k][:1]], fx.get("r", 7), BLUE, fx.get("gain", 1.6))
            return out
        if ty == "wash":     # Blaulicht wandert über die Wand: blauer Lichtschein von links nach rechts, pulsierend
            H_, W_ = img.shape[:2]; xx = np.linspace(0, 1, W_)[None, :]; c = (t * 0.9) % 1.6 - 0.3
            band = np.exp(-((xx - c) / 0.22) ** 2) * (0.5 + 0.5 * max(0.0, math.sin(t * 9))) * fx.get("gain", 0.8)
            return img + band[..., None] * np.ones((H_, 1, 1)) * BLUE * 0.6
        if ty == "card":     # Titel-/Kapitelkarte (Unterbau-Look): Bild abdunkeln, Kapitelnummer, Titel, oranger Strich
            al = min(1.0, u / 0.08, (1 - u) / 0.08) if fx.get("fade", True) else 1.0
            img = img * (1 - 0.62 * al)
            im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA"); ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
            Wd, Hd = im.size; sc = Wd / 1920
            top = fx.get("top"); title = fx["title"]; sub = fx.get("sub")
            f1 = font(int(118 * sc)); w1 = d.textlength(title, font=f1); y0 = Hd * 0.42
            if top: f0 = font(int(34 * sc), False); w0 = d.textlength(top, font=f0); d.text(((Wd - w0) / 2, y0 - 70 * sc), top, font=f0, fill=(255, 140, 50, int(255 * al)))
            d.text(((Wd - w1) / 2, y0), title, font=f1, fill=(240, 242, 248, int(255 * al)))
            gl = ease((u - 0.1) / 0.3) * 260 * sc; d.rectangle([Wd / 2 - gl / 2, y0 + 150 * sc, Wd / 2 + gl / 2, y0 + 156 * sc], fill=(255, 110, 20, int(255 * al)))
            if sub: f2 = font(int(40 * sc), False); w2 = d.textlength(sub, font=f2); d.text(((Wd - w2) / 2, y0 + 180 * sc), sub, font=f2, fill=(190, 198, 215, int(255 * al)))
            im.alpha_composite(ov); return np.array(im.convert("RGB")).astype(np.float32)
        if ty == "lines":
            fa = fx.get("fade"); al = 1.0
            if fa: al = 1 - ease((u - fa[0]) / (fa[1] - fa[0]))
            if fx.get("grow"): al = ease(u / fx["grow"])
            ov = np.zeros(img.shape[:2], np.float32)
            for k in fx["pairs"]:
                if k in A:
                    (x1, y1, _), (x2, y2, _) = A[k]
                    cv2.line(ov, (int(x1), int(y1)), (int(x2), int(y2)), 1.0, 3, cv2.LINE_AA)
            if "cities" in fx and fx["cities"] in A:
                for x, y, _ in A[fx["cities"]]: cv2.circle(ov, (int(x), int(y)), 6, 1.0, -1, cv2.LINE_AA)
            g = ov + cv2.GaussianBlur(ov, (0, 0), 8) * 2
            return img + (g * al)[..., None] * ORANGE * 0.6
        if ty == "clock" and fx["anchor"] in A:
            mins = fx["from"] + (fx["to"] - fx["from"]) * eo((u - fx.get("t0", 0.1)) / fx.get("tl", 0.6))
            return quad_overlay(img, A[fx["anchor"]], tex_clock(mins))
        if ty == "tafel" and fx["anchor"] in A:
            texts = fx["texts"]; k = min(len(texts) - 1, int(u * len(texts) * fx.get("rate", 1.0)))
            tx = tex_text(texts[k], fg=tuple(fx.get("fg", (245, 225, 190))))
            # Fallblatt-Klappen: kurz nach jedem Wechsel die obere Hälfte zusammenstauchen
            ph = (u * len(texts) * fx.get("rate", 1.0)) % 1
            if ph < 0.08 and k > 0:
                sq = int(tx.shape[0] / 2 * (ph / 0.08)); tx = tx.copy(); tx[:tx.shape[0] // 2 - sq] = (8, 10, 14, 255)
            return quad_overlay(img, A[fx["anchor"]], tx)
        if ty == "label":
            al = min(1, (u - fx.get("t0", 0.15)) / 0.1, (fx.get("t1", 0.95) - u) / 0.1)
            if al <= 0: return img
            if "anchor" in fx and fx["anchor"] in A:
                x, y, _ = A[fx["anchor"]][0]; y = y - 150
            else:
                x, y = fx.get("pos", (s.W * 0.5, s.H * 0.12))
            return label(img, fx["text"], x, y, al, fx.get("size", int(58 * s.W / 1920 * 1.33)), fx.get("sub"))
        if ty == "frame" and fx["anchor"] in A:
            # Markierung: Rahmen zeichnet sich ein, Fläche füllt sich orange und pulsiert (Laurin 22.11.: Stelle mit Farbe zeigen)
            q = np.array([p[:2] for p in A[fx["anchor"]]], np.float32); g = (u - fx.get("t0", 0.2)) / 0.25
            if g <= 0: return img
            per = np.vstack([q, q[:1]]); seg = np.linalg.norm(np.diff(per, axis=0), axis=1); L = seg.sum(); dl = min(1, g) * L
            ov = np.zeros(img.shape[:2], np.float32); fill = np.zeros_like(ov)
            for k in range(4):
                if dl <= 0: break
                f = min(1, dl / seg[k]); p1 = per[k] + (per[k + 1] - per[k]) * f
                cv2.line(ov, tuple(int(v) for v in per[k]), tuple(int(v) for v in p1), 1.0, 5, cv2.LINE_AA); dl -= seg[k]
            if g > 1:
                cv2.fillPoly(fill, [q.astype(np.int32)], 1.0, cv2.LINE_AA)
                fill *= (0.22 + 0.12 * math.sin((u * s.sp["dur"]) * 4.5)) * min(1, (g - 1) * 2)
            return img * (1 - fill[..., None] * 0.5) + (ov + cv2.GaussianBlur(ov, (0, 0), 6) * 1.4)[..., None] * ORANGE * 0.85 + fill[..., None] * ORANGE * 0.9
        if ty == "grey":
            g = img.mean(axis=2, keepdims=True); a = fx.get("amount", 0.6) * ease((u - fx.get("t0", 0.3)) / 0.4)
            return img * (1 - a) + g * a * np.array([0.9, 0.95, 1.05])
        if ty == "screen" and fx["anchor"] in A:
            if not hasattr(s, "_scrs"): s._scrs = {}
            if "video" in fx:
                im = video_frame(fx["video"], fx.get("ss", 0.0) + t, 960, 540)
                g = im * 0.85 + 12; g[..., 2] += 8; sl = (np.arange(540) % 4 < 1)[:, None, None] * 10
                tex = np.dstack([np.clip(g - sl, 0, 255).astype(np.uint8), np.full((540, 960), 255, np.uint8)])
                al = ease(u / 0.12); out = quad_overlay(img, A[fx["anchor"]], tex)
                return img * (1 - al) + out * al
            if fx["img"] not in s._scrs:
                im = cv2.cvtColor(cv2.imread(fx["img"]), cv2.COLOR_BGR2RGB); im = cv2.resize(im, (960, 540))
                g = im.astype(np.float32); g = g * 0.85 + 12                                   # Bildschirm: etwas flacher, leicht bläulich
                g[..., 2] += 8; sl = (np.arange(540) % 4 < 1)[:, None, None] * 10              # feine Zeilen
                s._scrs[fx["img"]] = np.dstack([np.clip(g - sl, 0, 255).astype(np.uint8), np.full((540, 960), 255, np.uint8)])
            al = ease(u / 0.12)
            out = quad_overlay(img, A[fx["anchor"]], s._scrs[fx["img"]])
            return img * (1 - al) + out * al
        if ty == "hl":
            al = ease((u - fx.get("t0", 0.1)) / 0.15); ov = np.zeros(img.shape[:2], np.float32)
            for k in fx["anchors"]:
                if k in A: cv2.fillPoly(ov, [np.array([p[:2] for p in A[k]], np.int32)], 1.0, cv2.LINE_AA)
            return img + (ov * 0.35 + cv2.GaussianBlur(ov, (0, 0), 10) * 0.6)[..., None] * ORANGE * al
        if ty == "scatter":
            if not hasattr(s, "_sc"):
                pts = np.array([p[:2] for v in A.values() for p in v if p[2] > 0], np.float32) if A else np.array([[s.W / 2, s.H / 2]], np.float32)
                lo, hi = pts.min(0), pts.max(0); rng = np.random.default_rng(7)
                if hi[0] - lo[0] < 50: lo, hi = np.array([s.W * 0.3, s.H * 0.3]), np.array([s.W * 0.7, s.H * 0.75])
                s._sc = lo + rng.random((fx.get("n", 100), 2)) * (hi - lo); s._sct = rng.random(fx.get("n", 100))
            al = np.clip((u - fx.get("t0", 0.0) - s._sct * 0.5) / 0.1, 0, 1)
            if fx.get("fade") is not None: al = al * (1 - ease((u - fx["fade"]) / 0.4))
            return glow_dots(img, [(x, y, a) for (x, y), a in zip(s._sc, al)], 4, RED if fx.get("col") == "red" else ORANGE)
        if ty == "fadein":
            return img * ease(u / 0.3)
        if ty == "flicker":
            return img * (0.9 + 0.1 * math.sin(t * 31) * math.sin(t * 7.3))
        return img

def grade(fr, grain_rng):
    H, W = fr.shape[:2]
    fr = cv2.resize(fr, (OW, OH), interpolation=cv2.INTER_CUBIC) if (W, H) != (OW, OH) else fr
    bl = cv2.GaussianBlur(fr, (0, 0), 1.2); fr = fr * 1.35 - bl * 0.35            # leicht schärfen nach Hochskalieren
    YY, XX = np.ogrid[:OH, :OW]
    vig = 1 - 0.32 * (((XX - OW / 2) / (OW / 2)) ** 2 + ((YY - OH / 2) / (OH / 2)) ** 2)
    fr = fr * vig[..., None]
    fr = fr + grain_rng.normal(0, 3.2, (OH // 2, OW // 2, 1)).repeat(2, 0).repeat(2, 1).astype(np.float32)
    return np.clip(fr, 0, 255).astype(np.uint8)

def mk(spec, rdir): return VShot(spec) if "video" in spec else Shot(spec, rdir, OW, OH)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("plan"); ap.add_argument("rdir"); ap.add_argument("out")
    ap.add_argument("--from", dest="i0", type=int, default=0); ap.add_argument("--to", dest="i1", type=int, default=10**6)
    a = ap.parse_args()
    plan = json.load(open(a.plan))[a.i0:a.i1]
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", a.out], stdin=subprocess.PIPE)
    rng = np.random.default_rng(1); n = 0; tacc = 0.0
    prev = None
    full = json.load(open(a.plan))
    if a.i0 > 0 and plan and (plan[0].get("run_k", 0) > 0 or plan[0].get("xfade")):      # Teil beginnt mitten in einer Folge: letztes Bild davor vorbereiten
        ps = full[a.i0 - 1]; prev = mk(ps, a.rdir).frame(ps["dur"] - 1 / FPS)
    for spec in plan:
        sh = mk(spec, a.rdir)
        tacc += spec["dur"]; frames = int(round(tacc * FPS)) - n
        last = None
        for k in range(frames):
            fr = sh.frame(k / FPS)
            if prev is not None and (spec.get("run_k", 0) > 0 or spec.get("xfade")) and k / FPS < 0.4:   # gleicher Ort: weich überblenden statt schneiden
                w = ease(k / FPS / 0.4); fr = prev * (1 - w) + fr * w
            last = fr; p.stdin.write(grade(fr, rng).tobytes())
        prev = last
        n += frames; print("comp", spec["id"], flush=True)
    p.stdin.close(); p.wait()

if __name__ == "__main__":
    main()
