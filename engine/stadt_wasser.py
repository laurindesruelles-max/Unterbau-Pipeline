"""Zusatz-Welt „Wasser“ für die Unterbau-Modellstadt (Video 006 Leitungswasser). Laden mit stadt.py --extra wasser.
Orte (Meter; orange = echtes Licht bzw. Markierung des Systems; Wasser blau):
  x=5000 Küche am Mittag: Spüle, Wasserhahn (fliesst 0/1), Glas, Fenster mit Sommerlicht
  x=5100 (y+2000) Dorf am Mittag: Häuser, Straße, Tanklöschfahrzeug mit Schlange (lf 0/1), Hügel mit Hochbehälter-Front
  x=5200 Untergrund-Querschnitt: Mutterboden, Sand, Kies, Grundwasser (gw 0..1), Ton, Brunnen mit Pumpenhaus, Pfad „tropfen“
  x=5300 Wasserwerk innen: Filterkessel, Rohre, Belüftungskaskade
  x=5400 Hochbehälter im Querschnitt (hb 0..1 Füllstand) + Wasserturm
  x=5500 Straßen-Querschnitt: Trinkwasser- und Abwasserrohr, Hausanschluss bis zum Hahn (leck, zerstoert)
  x=5600 (y-2000) Hamburg 1892: Fluss, Backsteinhäuser, Sandfilterbecken, Grenzstraße (links dunkel = Hamburg, rechts hell = Altona)
  x=5700 Labor-Schreibtisch mit Probenflaschen und Dokument (w_doc)
  x=5800 Abwasserpumpwerk bei Stromausfall mit Notstromaggregat (aggr 0/1)
  x=5900 Gehweg mit Notbrunnen-Schwengelpumpe und Figur mit Kanister
  x=6000 (y+4000) große Fabrikhalle im Kiefernwald
Zustände: fliesst, lf, gw, hb, leck, zerstoert, grenz, aggr, wpeople. Figuren ohne Gesicht."""
import math, random
from mathutils import Vector

S = None
_SEC = {"objs": None, "anch": None, "dy": 0.0}


def B(name, items, m, bevel=0.0): return S.boxes(name, items, m, bevel)


def cyl(name, items, m, seg=20):
    """items: (center, r, length, axis 'x'|'y'|'z'|Vector)"""
    import bmesh
    bm = bmesh.new()
    for c, r, L, ax in items:
        res = bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=L)
        q = None if isinstance(ax, str) else Vector((0, 0, 1)).rotation_difference(Vector(ax))
        for v in res["verts"]:
            x, y, z = v.co
            if q is not None: x, y, z = q @ Vector((x, y, z))
            elif ax == "x": x, y, z = z, y, x
            elif ax == "y": x, y, z = x, z, y
            v.co = Vector((c[0] + x, c[1] + y, c[2] + z))
    o = S.mesh_obj(name, bm, m)
    for p in o.data.polygons: p.use_smooth = True
    return o


def cone(name, items, m, seg=12):
    import bmesh
    bm = bmesh.new()
    for c, r, h in items:
        res = bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=0.0, depth=h)
        for v in res["verts"]: v.co += Vector((c[0], c[1], c[2] + h / 2))
    return S.mesh_obj(name, bm, m)


def _sec(dy):
    import bpy
    if _SEC["objs"] is not None and _SEC["dy"]:
        d = _SEC["dy"]
        for o in bpy.data.objects:
            if o.name not in _SEC["objs"]: o.location.y += d
        for k, v in S.ANCH.items():
            if k not in _SEC["anch"] and isinstance(v, list): S.ANCH[k] = [Vector((p.x, p.y + d, p.z)) for p in v]
    _SEC["objs"] = set(o.name for o in bpy.data.objects); _SEC["anch"] = set(S.ANCH.keys()); _SEC["dy"] = dy


def glass(m):
    b = m.node_tree.nodes["Principled BSDF"]
    for key in ("Transmission Weight", "Transmission"):
        if key in b.inputs: b.inputs[key].default_value = 0.9; break
    b.inputs["IOR"].default_value = 1.33
    return m


def house(items, wins, x, y, w, d, h, rnd, face=-1, p=0.55, wm=0):
    items.append(((x, y, h / 2), (w, d, h)))
    for fz in range(1, int(h / 2.8) + 1):
        for fx in range(-1, 2):
            if rnd.random() < p: wins.append(((x + fx * w / 3.2, y + face * (d / 2 + 0.03), fz * 2.6 - 0.6), (1.1, 0.06, 1.2), wm))


def build(stadt):
    global S
    S = stadt; M, mat, ANCH, ST = S.M, S.mat, S.ANCH, S.STATE_OBJ
    import bpy
    from stadt_notruf import person
    rnd = random.Random(7)
    mat("w_chrom", (0.8, 0.82, 0.85, 1), rough=0.12, metal=1.0); mat("w_kachel", (0.78, 0.8, 0.8, 1), rough=0.3); mat("w_arbeit", (0.25, 0.22, 0.2, 1), rough=0.4)
    mat("w_spuele", (0.7, 0.72, 0.74, 1), rough=0.2, metal=0.9); glass(mat("w_strahl", (0.75, 0.88, 1.0, 1), rough=0.02)); glass(mat("w_glas", (0.9, 0.95, 1.0, 1), rough=0.02))
    mat("w_fenster_tag", (1.0, 0.92, 0.75, 1), 6.0); mat("w_wand", (0.75, 0.72, 0.66, 1), rough=0.9); mat("w_schrank", (0.32, 0.36, 0.42, 1), rough=0.5)
    mat("w_putz", (0.82, 0.78, 0.7, 1), rough=0.9); mat("w_ziegel", (0.55, 0.22, 0.14, 1), rough=0.8); mat("w_asph", (0.12, 0.12, 0.13, 1), rough=0.8)
    mat("w_gras", (0.25, 0.4, 0.12, 1), rough=1.0); mat("w_gras_n", (0.03, 0.05, 0.03, 1), rough=1.0); mat("w_rot", (0.75, 0.06, 0.04, 1), rough=0.4)
    mat("w_blau_l", (0.1, 0.3, 1.0, 1), 8.0); mat("w_kanister", (0.85, 0.85, 0.88, 1), rough=0.5); mat("w_beton", (0.5, 0.5, 0.5, 1), rough=0.9)
    mat("w_jacke", (0.2, 0.3, 0.45, 1)); mat("w_kopf", (0.42, 0.31, 0.25, 1)); mat("w_hose", (0.12, 0.12, 0.15, 1)); mat("w_jacke2", (0.55, 0.3, 0.15, 1))
    mat("w_boden1", (0.13, 0.08, 0.05, 1), rough=1.0); mat("w_sand", (0.62, 0.5, 0.32, 1), rough=1.0); mat("w_kies", (0.4, 0.38, 0.35, 1), rough=1.0); mat("w_ton", (0.28, 0.2, 0.16, 1), rough=1.0)
    mat("w_gw", (0.05, 0.25, 0.6, 1), 0.6, 0.2); mat("w_wasser", (0.05, 0.2, 0.45, 1), 0.3, 0.05); mat("w_rohr", (0.3, 0.42, 0.55, 1), rough=0.4, metal=0.4)
    mat("w_rohr_ab", (0.45, 0.3, 0.18, 1), rough=0.6); mat("w_orange", (1.0, 0.45, 0.1, 1), 4.0); mat("w_kessel", (0.6, 0.62, 0.64, 1), rough=0.3, metal=0.8)
    mat("w_halle", (0.2, 0.22, 0.25, 1), rough=0.7); mat("w_lampe", (1.0, 0.85, 0.6, 1), 10.0); mat("w_win", (1.0, 0.62, 0.3, 1), 4.0); mat("w_win_off", (0.03, 0.035, 0.05, 1), rough=0.3)
    mat("w_matsch", (0.22, 0.16, 0.1, 1), rough=0.5); mat("w_papier", (0.92, 0.91, 0.87, 1)); mat("w_holz", (0.3, 0.2, 0.12, 1), rough=0.5); mat("w_gruen_p", (0.1, 0.32, 0.2, 1), rough=0.4, metal=0.5)
    mat("w_kiefer", (0.05, 0.12, 0.07, 1), rough=1.0); mat("w_stamm", (0.2, 0.12, 0.08, 1)); mat("w_fabrik", (0.75, 0.76, 0.78, 1), rough=0.5); mat("w_aggr", (0.85, 0.6, 0.1, 1), rough=0.5)
    mat("w_grau_h", (0.35, 0.33, 0.3, 1), rough=0.9)

    # ================= x=5000 Küche am Mittag
    _sec(0)
    X = 5000
    B("w_k_boden", [((X, 0, -0.05), (6, 6, 0.1))], M["w_kachel"]); B("w_k_wand", [((X, 1.5, 1.4), (6, 0.1, 2.8)), ((X - 3, 0, 1.4), (0.1, 6, 2.8))], M["w_wand"])
    B("w_k_unter", [((X, 1.15, 0.43), (3.2, 0.6, 0.86))], M["w_schrank"], 0.01); B("w_k_platte", [((X, 1.15, 0.89), (3.3, 0.64, 0.05))], M["w_arbeit"], 0.005)
    B("w_k_spuele", [((X, 1.15, 0.84), (0.6, 0.42, 0.1))], M["w_spuele"]); B("w_k_fliesen", [((X, 1.44, 1.25), (3.3, 0.02, 0.7))], M["w_kachel"])
    B("w_k_fenster", [((X + 0.9, 1.46, 1.75), (1.2, 0.02, 0.9))], M["w_fenster_tag"])
    cyl("w_hahn_fuss", [((X, 1.33, 1.05), 0.025, 0.32, "z")], M["w_chrom"], 24)
    cyl("w_hahn_arm", [((X, 1.23, 1.2), 0.018, 0.22, "y")], M["w_chrom"], 24)
    cyl("w_hahn_mund", [((X, 1.12, 1.17), 0.02, 0.06, "z")], M["w_chrom"], 24)
    B("w_hahn_hebel", [((X, 1.36, 1.25), (0.02, 0.12, 0.02))], M["w_chrom"])
    ST["w_strahl"] = cyl("w_strahl", [((X, 1.12, 1.0), 0.009, 0.3, "z")], M["w_strahl"], 16)
    cyl("w_glas_o", [((X + 0.35, 1.05, 0.99), 0.04, 0.12, "z")], M["w_glas"], 24)
    ANCH["hahn"] = [Vector((X, 1.12, 1.14))]
    bpy.ops.object.light_add(type="AREA", location=(X + 0.9, 1.9, 1.8), rotation=(math.radians(-90), 0, 0)); L = bpy.context.object; L.data.energy = 120; L.data.size = 1.2; L.data.color = (1.0, 0.9, 0.75)
    bpy.ops.object.light_add(type="POINT", location=(X - 0.6, -0.5, 2.2)); L = bpy.context.object; L.data.energy = 60; L.data.color = (1.0, 0.92, 0.8)

    # ================= x=5100 Dorf am Mittag
    _sec(2000)
    X = 5100
    B("w_d_boden", [((X, 0, -0.05), (220, 200, 0.1))], M["w_gras"]); B("w_d_str", [((X, -3, 0.0), (220, 7, 0.04))], M["w_asph"])
    hs, wins = [], []
    for k, (hx, hy, w, d, h) in enumerate([(-20, 8, 9, 8, 7), (-6, 9, 8, 9, 6.5), (8, 8, 9, 8, 7.5), (22, 9, 8, 8, 6.5), (-14, -14, 9, 8, 7), (4, -14, 9, 8, 6.5), (20, -14, 8, 8, 7)]):
        house(hs, wins, X + hx, hy, w, d, h, rnd, face=-1 if hy > 0 else 1, p=0.4)
    B("w_d_haeuser", hs, M["w_putz"], 0.05); B("w_d_fen", wins, M["w_win_off"])
    B("w_d_daecher", [(c[0] if False else (it[0][0], it[0][1], it[1][2] + 0.6), (it[1][0] + 0.6, it[1][1] + 0.6, 1.2)) for it in hs for c in [0]], M["w_ziegel"])
    # Tanklöschfahrzeug + Schlange mit Kanistern
    FX, FY = X - 2, -3.2
    ST["w_lf"] = [B("w_lf_body", [((FX, FY, 1.5), (8.0, 2.5, 2.6)), ((FX + 4.6, FY, 1.3), (1.8, 2.4, 2.2))], M["w_rot"], 0.08),
                  B("w_lf_raeder", [((FX + sx, FY + sy, 0.5), (1.0, 0.35, 1.0)) for sx in (-2.6, 0.2, 4.4) for sy in (-1.15, 1.15)], M["w_asph"]),
                  B("w_lf_blau", [((FX + 5.0, FY + sy, 2.5), (0.3, 0.4, 0.2)) for sy in (-0.7, 0.7)], M["w_blau_l"]),
                  B("w_lf_band", [((FX, FY - 1.26, 1.2), (7.6, 0.02, 0.25))], M["w_papier"])]
    ppl, kan = [], []
    for k in range(9):
        px, py = FX - 3.5 + 1.0 * k, FY - 2.6 - 0.15 * (k % 2)
        person(ppl, px, py, 0.02, "stand", math.pi / 2, 1.7 + 0.08 * (k % 3), (0, 1, 2) if k % 2 else (3, 1, 2))
        kan.append(((px + 0.25, py, 0.22), (0.18, 0.12, 0.3)))
    ST["w_lf_leute"] = [B("w_d_leute", ppl, [M["w_jacke"], M["w_kopf"], M["w_hose"], M["w_jacke2"]], 0.03), B("w_d_kanister", kan, M["w_kanister"], 0.02)]
    ANCH["lf"] = [Vector((FX, FY, 2.0))]
    # Hügel mit Hochbehälter-Front
    hill = []
    for k in range(12): hill.append(((X + 40 + rnd.uniform(-3, 3), 40 + k * 0.5, 0.5 + k * 0.9), (30 - k * 2, 18 - k * 1.2, 1.6)))
    B("w_d_huegel", hill, M["w_gras"], 0.5)
    B("w_d_hb_front", [((X + 40, 30.2, 2.2), (8, 0.6, 4.4))], M["w_beton"], 0.05); B("w_d_hb_tuer", [((X + 40, 29.85, 1.2), (1.4, 0.1, 2.2))], M["w_halle"])
    ANCH["hb_front"] = [Vector((X + 40, 29.8, 2.2))]
    bpy.ops.object.light_add(type="SUN", rotation=(math.radians(35), math.radians(10), math.radians(-30))); L = bpy.context.object; L.data.energy = 0.0; ST["w_sonne"] = L

    # ================= x=5200 Untergrund-Querschnitt
    _sec(0)
    X = 5200
    W, D = 30, 10
    lay = [("w_boden1", 0.0, -1.0), ("w_sand", -1.0, -4.0), ("w_kies", -4.0, -9.0), ("w_ton", -9.0, -11.0)]
    for nm, z0, z1 in lay: B(f"w_u_{nm}", [((X, 0, (z0 + z1) / 2), (W, D, z0 - z1))], M[nm], 0.02)
    B("w_u_gras", [((X, 0, 0.05), (W, D, 0.1))], M["w_gras_n"])
    ST["w_gw"] = B("w_u_gw", [((X, -0.02, -7.0), (W - 0.02, D + 0.02, 4.0))], M["w_gw"])     # oberer Rand bei -5
    cyl("w_u_brunnen", [((X + 6, -4.95, -4.0), 0.35, 8.2, "z")], M["w_rohr"], 20)
    B("w_u_pumpenhaus", [((X + 6, -3.4, 1.4), (3.2, 3.2, 2.8))], M["w_putz"], 0.05); B("w_u_ph_dach", [((X + 6, -3.4, 2.95), (3.6, 3.6, 0.3))], M["w_ziegel"])
    B("w_u_ph_fen", [((X + 6, -5.02, 1.6), (0.9, 0.04, 0.8))], M["w_win"])
    cyl("w_u_ltg", [((X + 12, -3.4, 0.6), 0.2, 12, "x")], M["w_rohr"], 16)
    tr = []
    for k in range(40): tr.append(((X - 12 + rnd.uniform(-2, 2), rnd.uniform(-3, 3), 0.2), (0.25, 0.25, 2.0 + rnd.random())))
    cone("w_u_baeume", [((X - 10 + 2.2 * k, -2 + (k % 3) * 2, 0.5), 1.0, 3.5) for k in range(6)], M["w_kiefer"])
    pts = [(X - 4, -5.05, 0.2), (X - 3.6, -5.05, -1.5), (X - 3.0, -5.05, -3.0), (X - 2.0, -5.05, -4.8), (X + 1, -5.05, -6.0), (X + 4.5, -5.05, -6.3), (X + 6, -5.05, -5.0), (X + 6, -5.05, -1.0), (X + 6, -5.05, 1.5), (X + 9, -5.05, 0.6), (X + 15, -5.05, 0.6)]
    dense = []
    for a, b in zip(pts[:-1], pts[1:]):
        for t in range(8): dense.append(Vector(a).lerp(Vector(b), t / 8))
    ANCH["tropfen"] = dense
    ANCH["gw_label"] = [Vector((X - 8, -5.05, -6.5))]
    bpy.ops.object.light_add(type="AREA", location=(X, -14, 2), rotation=(math.radians(80), 0, 0)); L = bpy.context.object; L.data.energy = 4000; L.data.size = 20; L.data.color = (0.7, 0.78, 1.0)

    # ================= x=5300 Wasserwerk innen
    _sec(0)
    X = 5300
    B("w_ww_boden", [((X, 0, -0.05), (30, 20, 0.1))], M["w_beton"]); B("w_ww_wand", [((X, 9, 4), (30, 0.2, 8)), ((X, 0, 8), (30, 20, 0.2))], M["w_halle"])
    cyl("w_ww_kessel", [((X - 9 + 4.5 * k, 4.5, 2.6), 1.5, 5.2, "z") for k in range(5)], M["w_kessel"], 32)
    cyl("w_ww_rohre", [((X, 2.6, 1.0), 0.3, 26, "x"), ((X, 2.6, 4.6), 0.25, 26, "x")], M["w_rohr"], 16)
    cyl("w_ww_stutzen", [((X - 9 + 4.5 * k, 3.0, 1.0), 0.18, 1.2, "y") for k in range(5)], M["w_rohr"], 12)
    B("w_ww_kaskade", [((X + 4, -3 + 0.8 * k, 0.3 + 0.35 * k), (6, 0.8, 0.12)) for k in range(5)], M["w_beton"])
    B("w_ww_kaskade_w", [((X + 4, -3 + 0.8 * k, 0.38 + 0.35 * k), (5.6, 0.75, 0.04)) for k in range(5)], M["w_wasser"])
    B("w_ww_steg", [((X, 2.2, 5.5), (28, 1.2, 0.1))], M["w_rohr"]); B("w_ww_gelaender", [((X, 1.65, 6.05), (28, 0.05, 0.05))], M["w_kessel"])
    B("w_ww_lampen", [((X - 10 + 5 * k, 0, 7.85), (0.4, 3.0, 0.08)) for k in range(5)], M["w_lampe"])
    B("w_ww_led", [((X - 9 + 4.5 * k, 2.96, 3.2), (0.25, 0.02, 0.15)) for k in range(5)], M["w_orange"])
    for k in range(3):
        bpy.ops.object.light_add(type="POINT", location=(X - 8 + 8 * k, 0, 7)); L = bpy.context.object; L.data.energy = 1500; L.data.color = (0.85, 0.9, 1.0)

    # ================= x=5400 Hochbehälter im Querschnitt + Wasserturm (nachts)
    _sec(0)
    X = 5400
    B("w_hb_boden", [((X, 0, -0.05), (120, 80, 0.1))], M["w_gras_n"])
    mound = [((X, 4.5 + 0.5 * k, 0.6 * k), (26 - 2 * k, 11 - 1.0 * k, 0.6)) for k in range(10)]
    B("w_hb_huegel", mound, M["w_gras_n"], 0.3)
    # Kammern (Front offen zur Kamera bei y=-4)
    B("w_hb_kammer", [((X - 4, 3, 2.6), (7, 8, 0.3)), ((X + 4, 3, 2.6), (7, 8, 0.3)), ((X, 7, 4.2), (16, 0.3, 3.5)), ((X - 7.6, 3, 4.2), (0.3, 8, 3.5)), ((X + 7.6, 3, 4.2), (0.3, 8, 3.5)), ((X, 3, 4.2), (0.3, 8, 3.5))], M["w_beton"], 0.02)
    ST["w_hb_wasser"] = [B("w_hb_w1", [((X - 3.85, 3, 4.25), (7.1, 7.6, 3.0)), ((X + 3.85, 3, 4.25), (7.1, 7.6, 3.0))], M["w_wasser"])]
    B("w_hb_erde", [((X, 3, 1.3), (16, 8, 2.6))], M["w_boden1"])
    ANCH["hb_cut"] = [Vector((X - 4, -1.2, 5.5))]
    cyl("w_hb_ltg", [((X, -4, 1.8), 0.3, 12, "y")], M["w_rohr"], 16)
    # Wasserturm
    TX = X + 30
    cyl("w_wt_schaft", [((TX, 10, 8), 1.6, 16, "z")], M["w_ziegel"], 32); cyl("w_wt_kopf", [((TX, 10, 18), 4.0, 4.5, "z")], M["w_ziegel"], 40)
    cone("w_wt_dach", [((TX, 10, 20.2), 4.6, 2.8)], M["w_grau_h"], 40)
    B("w_wt_fen", [((TX + 4.0 * math.cos(a), 10 + 4.0 * math.sin(a), 18), (0.5, 0.5, 1.2)) for a in [i * math.pi / 4 for i in range(8)]], M["w_win"])
    ANCH["wasserturm"] = [Vector((TX, 10, 18))]
    hs, wins = [], []
    for k in range(14): house(hs, wins, X - 50 + 7.5 * k, -30 + rnd.uniform(-4, 4), 6, 6, 5 + rnd.uniform(0, 4), rnd, face=1, p=0.6)
    B("w_hb_haeuser", hs, M["bld"] if "bld" in M else M["w_halle"]); B("w_hb_fen", wins, M["w_win"])
    bpy.ops.object.light_add(type="AREA", location=(X - 10, -30, 25), rotation=(math.radians(50), 0, math.radians(-15))); L = bpy.context.object; L.data.energy = 15000; L.data.size = 30; L.data.color = (0.55, 0.65, 1.0)
    bpy.ops.object.light_add(type="POINT", location=(X - 4, -2, 6)); L = bpy.context.object; L.data.energy = 600; L.data.color = (0.75, 0.85, 1.0)

    # ================= x=5500 Straßen-Querschnitt mit Hausanschluss
    _sec(0)
    X = 5500
    B("w_r_erde", [((X, 2.0, -1.5), (24, 4.0, 3.0))], M["w_boden1"]); B("w_r_str", [((X, 2.0, 0.1), (24, 4.0, 0.2))], M["w_asph"])
    ST["w_r_rohr"] = cyl("w_r_trink", [((X, 0, -1.4), 0.25, 24, "x")], M["w_rohr"], 24)
    cyl("w_r_ab", [((X, 0.1, -2.4), 0.4, 24, "x")], M["w_rohr_ab"], 24)
    cyl("w_r_anschl", [((X + 6, 2.5, -1.4), 0.08, 5.0, "y"), ((X + 6, 5.0, -0.4), 0.08, 2.0, "z")], M["w_rohr"], 12)
    B("w_r_haus", [((X + 6, 7.0, 2.3), (6, 4.0, 4.6))], M["w_putz"], 0.03); B("w_r_haus_fen", [((X + 6 + dx, 4.97, 2.6), (1.0, 0.05, 1.0)) for dx in (-1.6, 1.6)], M["w_win"])
    ST["w_r_leck"] = B("w_r_leck", [((X - 3 + rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), -1.75 - rnd.uniform(0, 0.6)), (0.06, 0.06, 0.08)) for _ in range(24)], M["w_gw"])
    ST["w_r_kaputt"] = [B("w_r_matsch", [((X, 2.0, 0.25), (24, 4.0, 0.3))], M["w_matsch"]), B("w_r_bruch", [((X - 8 + 2.6 * k, 0.15, -1.4 + rnd.uniform(-0.35, 0.35)), (1.6, 0.45, 0.45)) for k in range(7)], M["w_rohr_ab"], 0.05)]
    pts = [(X - 11, -0.3, -1.4), (X + 6, -0.3, -1.4), (X + 6, 4.6, 0.6)]
    ANCH["rohr_fluss"] = [Vector(pts[0]).lerp(Vector(pts[1]), t / 30) for t in range(31)] + [Vector(pts[1]).lerp(Vector(pts[2]), t / 8) for t in range(1, 9)]
    ANCH["rohr_label"] = [Vector((X - 6, -0.3, -1.4))]
    bpy.ops.object.light_add(type="AREA", location=(X, -12, 1), rotation=(math.radians(85), 0, 0)); L = bpy.context.object; L.data.energy = 2500; L.data.size = 16; L.data.color = (0.7, 0.78, 1.0)

    # ================= x=5600 Hamburg 1892 (grau gerendert)
    _sec(-2000)
    X = 5600
    B("w_hh_boden", [((X, 0, -0.05), (200, 120, 0.1))], M["w_asph"]); B("w_hh_fluss", [((X, 30, -0.3), (200, 30, 0.3))], M["w_wasser"])
    B("w_hh_kai", [((X, 14.5, 0.2), (200, 1.0, 0.6))], M["w_beton"])
    hs, wins = [], []
    for k in range(14): house(hs, wins, X - 50 + 7.2 * k, 8, 6.5, 6, 9 + rnd.uniform(0, 4), rnd, face=-1, p=0.5)
    B("w_hh_speicher", hs, M["w_ziegel"], 0.02); B("w_hh_fen", wins, M["w_win"])
    # Sandfilterbecken (Kaltehofe) bei x+40..: vier Becken mit Sand + Wasser
    B("w_hh_becken", [((X + 30 + 9 * (k % 2), -30 - 9 * (k // 2), 0.6), (8, 8, 1.2)) for k in range(4)], M["w_beton"], 0.05)
    B("w_hh_sand", [((X + 30 + 9 * (k % 2), -30 - 9 * (k // 2), 0.9), (7.4, 7.4, 0.5)) for k in range(4)], M["w_sand"])
    B("w_hh_bwasser", [((X + 30 + 9 * (k % 2), -30 - 9 * (k // 2), 1.18), (7.4, 7.4, 0.06)) for k in range(4)], M["w_wasser"])
    ANCH["hh_filter"] = [Vector((X + 34.5, -34.5, 1.3))]
    # Grenzstraße: links (y<0) Hamburg dunkel, rechts Altona hell
    hs, wl, wr = [], [], []
    for k in range(8):
        house(hs, wl, X - 60 + 6.4 * k, -46, 5.8, 6, 8, rnd, face=1, p=0.7)
        house(hs, wr, X - 60 + 6.4 * k, -34, 5.8, 6, 8, rnd, face=-1, p=0.7)
    B("w_hh_gstr", hs, M["w_ziegel"], 0.02); ST["w_hh_wl"] = B("w_hh_wl", wl, M["w_win"]); B("w_hh_wr", wr, M["w_win"])
    ANCH["gs_hamburg"] = [Vector((X - 38, -43, 3.0))]; ANCH["gs_altona"] = [Vector((X - 38, -37, 3.0))]
    bpy.ops.object.light_add(type="AREA", location=(X - 10, -20, 40)); L = bpy.context.object; L.data.energy = 60000; L.data.size = 80; L.data.color = (0.7, 0.75, 0.9)

    # ================= x=5700 Labor-Schreibtisch
    _sec(0)
    X = 5700
    B("w_l_boden", [((X, 0, -0.05), (8, 8, 0.1))], M["w_kachel"]); B("w_l_wand", [((X, 1.6, 1.5), (8, 0.2, 3))], M["w_wand"])
    B("w_l_tisch", [((X, 0.2, 0.74), (1.8, 0.9, 0.05))] + [((X + sx, 0.2 + sy, 0.36), (0.05, 0.05, 0.72)) for sx in (-0.85, 0.85) for sy in (-0.4, 0.4)], M["w_holz"], 0.01)
    B("w_l_papier", [((X, 0.05, 0.768), (0.42, 0.594, 0.004))], M["w_papier"])
    ANCH["w_doc"] = [Vector((X - 0.21, 0.347, 0.771)), Vector((X + 0.21, 0.347, 0.771)), Vector((X + 0.21, -0.247, 0.771)), Vector((X - 0.21, -0.247, 0.771))]
    cyl("w_l_proben", [((X + 0.45 + 0.09 * (k % 4), 0.35 + 0.1 * (k // 4), 0.84), 0.035, 0.14, "z") for k in range(8)], M["w_glas"], 20)
    cyl("w_l_deckel", [((X + 0.45 + 0.09 * (k % 4), 0.35 + 0.1 * (k // 4), 0.92), 0.036, 0.03, "z") for k in range(8)], M["w_orange"], 20)
    bpy.ops.object.light_add(type="POINT", location=(X + 0.35, 0.2, 1.3)); L = bpy.context.object; L.data.energy = 60; L.data.color = (1.0, 0.85, 0.65)

    # ================= x=5800 Abwasserpumpwerk im Stromausfall
    _sec(0)
    X = 5800
    B("w_p_boden", [((X, 0, -0.05), (80, 60, 0.1))], M["w_asph"])
    B("w_p_haus", [((X, 4, 2), (7, 5, 4))], M["w_putz"], 0.04); B("w_p_dach", [((X, 4, 4.1), (7.4, 5.4, 0.25))], M["w_halle"]); B("w_p_tuer", [((X - 1.5, 1.47, 1.1), (1.2, 0.05, 2.2))], M["w_halle"])
    ST["w_aggr"] = [B("w_p_aggr", [((X + 6, 0, 1.2), (4.5, 2.0, 2.0)), ((X + 6, 0, 0.3), (4.8, 2.1, 0.3))], M["w_aggr"], 0.05),
                    B("w_p_aggr_l", [((X + 4.4, -1.02, 1.6), (0.3, 0.02, 0.2))], M["w_orange"])]
    S.curve("w_p_kabel", [(X + 3.8, 0, 0.3), (X + 2.5, 0.5, 0.05), (X + 1.2, 1.4, 0.05), (X + 0.5, 1.5, 0.8)], 0.05, M["w_asph"])
    cyl("w_p_schacht", [((X - 4, -3, 0.02), 0.6, 0.06, "z")], M["w_halle"], 24)
    bpy.ops.object.light_add(type="POINT", location=(X + 6, -2.5, 2.8)); L = bpy.context.object; L.data.energy = 0; L.data.color = (1.0, 0.65, 0.3); ST["w_aggr_licht"] = L
    hs, wins = [], []
    for k in range(10): house(hs, wins, X - 30 + 7 * k, 18 + rnd.uniform(-2, 2), 6, 6, 8 + rnd.uniform(0, 5), rnd, face=-1, p=0.5)
    B("w_p_haeuser", hs, M["w_halle"]); B("w_p_fen", wins, M["w_win_off"])
    bpy.ops.object.light_add(type="AREA", location=(X, -20, 15), rotation=(math.radians(55), 0, 0)); L = bpy.context.object; L.data.energy = 4000; L.data.size = 30; L.data.color = (0.5, 0.6, 1.0)

    # ================= x=5900 Notbrunnen am Gehweg
    _sec(0)
    X = 5900
    B("w_n_boden", [((X, 0, -0.05), (40, 30, 0.1))], M["w_asph"]); B("w_n_geh", [((X, 2, 0.06), (40, 4, 0.12))], M["w_beton"])
    cyl("w_n_saeule", [((X, 2, 0.75), 0.14, 1.5, "z")], M["w_gruen_p"], 24); cyl("w_n_kopf", [((X, 2, 1.55), 0.18, 0.18, "z")], M["w_gruen_p"], 24)
    B("w_n_schwengel", [((X - 0.45, 2, 1.5), (0.9, 0.06, 0.06))], M["w_gruen_p"]); cyl("w_n_auslauf", [((X, 1.8, 0.95), 0.04, 0.3, "y")], M["w_gruen_p"], 12)
    B("w_n_sockel", [((X, 2, 0.15), (0.6, 0.6, 0.18))], M["w_beton"])
    ppl = []; person(ppl, X + 0.6, 1.2, 0.12, "stand", math.pi * 0.85, 1.72); B("w_n_figur", ppl, [M["w_jacke"], M["w_kopf"], M["w_hose"]], 0.03)
    B("w_n_kanister", [((X + 0.15, 1.6, 0.3), (0.3, 0.18, 0.4))], M["w_kanister"], 0.03)
    hs, wins = [], []
    for k in range(6): house(hs, wins, X - 15 + 6.5 * k, 8, 6, 6, 9, rnd, face=-1, p=0.3)
    B("w_n_haeuser", hs, M["w_halle"]); B("w_n_fen", wins, M["w_win_off"])
    ANCH["notbrunnen"] = [Vector((X, 2, 1.5))]
    bpy.ops.object.light_add(type="AREA", location=(X + 2, -4, 4), rotation=(math.radians(60), 0, math.radians(20))); L = bpy.context.object; L.data.energy = 700; L.data.size = 4; L.data.color = (0.6, 0.7, 1.0)

    # ================= x=6000 Fabrikhalle im Kiefernwald
    _sec(4000)
    X = 6000
    B("w_f_boden", [((X, 0, -0.05), (500, 400, 0.1))], M["w_gras_n"])
    B("w_f_halle", [((X, 40, 12), (160, 70, 24))], M["w_fabrik"], 0.2); B("w_f_band", [((X, 4.9, 20), (156, 0.1, 1.2))], M["w_win"])
    B("w_f_parkpl", [((X, -10, 0.02), (160, 20, 0.04))], M["w_asph"])
    trees = [((X + rnd.uniform(-240, 240), rnd.uniform(-150, -25) if rnd.random() < 0.5 else rnd.uniform(80, 180), 0), rnd.uniform(1.5, 2.5), rnd.uniform(10, 16)) for _ in range(500)]
    trees = [t for t in trees if not (abs(t[0][0] - X) < 90 and -25 < t[0][1] < 80)]
    cone("w_f_kiefern", [((c[0], c[1], h * 0.45), r * 1.6, h * 0.6) for c, r, h in trees], M["w_kiefer"], 8)
    cyl("w_f_staemme", [((c[0], c[1], h * 0.25), 0.25, h * 0.5, "z") for c, r, h in trees], M["w_stamm"], 6)
    cyl("w_f_ltg", [((X - 100, -20, 0.6), 0.5, 80, "x")], M["w_rohr"], 16)
    bpy.ops.object.light_add(type="AREA", location=(X - 60, -120, 90)); L = bpy.context.object; L.data.energy = 300000; L.data.size = 150; L.data.color = (0.5, 0.6, 1.0)
    _sec(0)

    # ================= Karten-Pins
    P = ANCH.get("karte_P")
    if P:
        for nm, ll in {"lauenau": (9.37, 52.27), "hamburg": (9.99, 53.55), "berlin": (13.4, 52.5), "muenchen": (11.58, 48.14), "ahrtal": (7.1, 50.52),
                       "gruenheide": (13.82, 52.42), "bodensee": (9.1, 47.76), "bremen": (8.8, 53.08), "harz": (10.3, 51.75), "hessen": (8.9, 50.6),
                       "hannover": (9.73, 52.37), "wien": (16.37, 48.21), "stuttgart": (9.18, 48.78), "badmergentheim": (9.77, 49.49)}.items():
            ANCH[f"pin_{nm}"] = [Vector((*P(*ll), 0.32))]


def state(stadt, st):
    S_ = stadt; ST, emit = S_.STATE_OBJ, S_.emit
    g = st.get
    if "w_strahl" not in ST: return
    def vis(key, on):
        v = ST[key]
        for o in (v if isinstance(v, list) else [v]): o.hide_render = not on
    vis("w_strahl", g("fliesst", 0)); vis("w_lf", g("lf", 1)); vis("w_lf_leute", g("lf", 1) and g("wpeople", 1))
    ST["w_sonne"].data.energy = 3.0 * g("day", 0)
    gw = g("gw", 1.0); o = ST["w_gw"]; o.scale.z = max(0.05, gw); o.location.z = -9.0 + 9.0 * o.scale.z
    for ob in ST["w_hb_wasser"]:
        ob.scale.z = max(0.02, g("hb", 1.0)); ob.location.z = 2.75 * (1 - ob.scale.z)
    vis("w_r_leck", g("leck", 0)); vis("w_r_kaputt", g("zerstoert", 0)); vis("w_r_rohr", not g("zerstoert", 0))
    emit("w_win", 4.0 * g("w_licht", 1.0))
    vis("w_aggr", g("aggr", 0)); emit("w_orange", 4.0 * max(g("aggr", 0), g("orange", 1))); ST["w_aggr_licht"].data.energy = 800 * g("aggr", 0)
    vis("w_hh_wl", not g("grenz", 0))
