"""Zusatz-Welt „Weihnachtsbaum“ für die Unterbau-Modellstadt (Video 009). Laden mit stadt.py --extra baum.
Orte (Meter, Blaue Stunde/Nacht, orange = echtes Licht):
  x=6000 Tlugi-Wald (Georgien): Berghang mit hohen Nordmanntannen, Pflücker in der Spitze (Gurt optional: gurt),
         fallende Zapfen (fall), unten Säcke, Waage mit Laterne, Lkw im Tal
  x=6100 Zapfen im Schnitt: großer Modell-Zapfen auf Werkbank, Hälfte aufgeschnitten mit Samen, daneben Samenhaufen + Waage
  x=6150 Saatgut-Lager (Dänemark): Halle mit Säcken, Reinigungsmaschine
  x=6200 Baumschule: Beete mit tausenden Sämlingen unter Folientunnel (keim 0..1)
  x=6300 Plantage im Sauerland: Hang mit Baumreihen, Wachstumsstufen (jahr 1|4|8|10), Bänder (baender), Dürre (duerre),
         Arbeiter mit Zange, Traktor
  x=6400 Ernte: Netzmaschine (Trichter), eingenetzte Bäume, Lkw
  x=6500 Verkaufsstand in der Stadt: Zaun mit eingenetzten Bäumen, Lichterkette, Hütte mit Preisschild (preis-Anker)
  x=6600 Wohnzimmer: geschmückter Baum mit warmen Lichtern (baumlicht), Spitze (spitze 0/1), Fenster, Sofa
  x=6700 Schreibtisch mit Dokument (bm_doc)
Zustände: gurt, fall, keim, jahr, baender, duerre, baumlicht, spitze, netz, kunde, lkw_b, laterne.
Figuren sind Modellbau-Figuren ohne Gesicht."""
import math, random
from mathutils import Vector

S = None


def B(name, items, m, bevel=0.0): return S.boxes(name, items, m, bevel)


def cones(name, items, m, seg=14):
    """items: (base_center, r_unten, hoehe[, r_oben])"""
    import bmesh
    bm = bmesh.new()
    for it in items:
        c, r, h = it[0], it[1], it[2]; r2 = it[3] if len(it) > 3 else 0.0
        res = bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r2, depth=h)
        for v in res["verts"]: v.co = Vector((c[0] + v.co.x, c[1] + v.co.y, c[2] + h / 2 + v.co.z))
    o = S.mesh_obj(name, bm, m)
    for p in o.data.polygons: p.use_smooth = True
    return o


def cyl(name, items, m, seg=16):
    """items: (center, r, length, axis 'x'|'y'|'z'|vector)"""
    import bmesh
    bm = bmesh.new()
    for c, r, L, ax in items:
        res = bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=L)
        for v in res["verts"]:
            x, y, z = v.co
            if isinstance(ax, tuple):
                q = Vector((0, 0, 1)).rotation_difference(Vector(ax)); x, y, z = q @ Vector((x, y, z))
            elif ax == "x": x, y, z = z, y, x
            elif ax == "y": x, y, z = x, z, y
            v.co = Vector((c[0] + x, c[1] + y, c[2] + z))
    o = S.mesh_obj(name, bm, m)
    for p in o.data.polygons: p.use_smooth = True
    return o


def sphere(name, items, m, seg=12, rings=8, scale=(1, 1, 1)):
    import bmesh
    bm = bmesh.new()
    for c, r in items:
        res = bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=r)
        for v in res["verts"]: v.co = Vector((c[0] + v.co.x * scale[0], c[1] + v.co.y * scale[1], c[2] + v.co.z * scale[2]))
    o = S.mesh_obj(name, bm, m)
    for p in o.data.polygons: p.use_smooth = True
    return o


def light(kind, loc, energy, col=(1.0, 0.7, 0.45), size=1.0, rot=(0, 0, 0)):
    import bpy
    bpy.ops.object.light_add(type=kind, location=loc, rotation=rot); L = bpy.context.object; L.data.energy = energy; L.data.color = col
    if kind == "AREA": L.data.size = size
    return L


def fir(tr, gr, x, y, z, h, r=None, tiers=None, rnd=None):
    """Tanne: Stamm in tr, Etagen-Kegel in gr. h = Höhe, r = Radius unten."""
    r = r or h * 0.28; tiers = tiers or max(3, min(9, int(h / 1.2) + 2))
    tr.append(((x, y, z), r * 0.09, h * 0.35, r * 0.06))
    for k in range(tiers):
        u = k / tiers; zz = z + h * (0.12 + 0.82 * u); rr = r * (1 - u) * (0.92 + (rnd.random() * 0.12 if rnd else 0)); hh = h * (0.36 - 0.12 * u)
        gr.append(((x, y, zz - hh * 0.25), max(rr, r * 0.08), hh))


def person(items, x, y, z, pose="stand", ang=0.0, h=1.75):
    from stadt_notruf import person as P
    P(items, x, y, z, pose, ang, h)


def build(stadt):
    global S
    S = stadt; M, mat, ANCH, ST = S.M, S.mat, S.ANCH, S.STATE_OBJ
    rnd = random.Random(9)
    mat("b_tanne", (0.03, 0.09, 0.055, 1), rough=0.85); mat("b_tanne2", (0.045, 0.12, 0.07, 1), rough=0.85); mat("b_stamm", (0.16, 0.1, 0.06, 1), rough=0.9)
    mat("b_hang", (0.05, 0.065, 0.05, 1), rough=1.0); mat("b_fels", (0.13, 0.135, 0.15, 1), rough=1.0); mat("b_schnee", (0.6, 0.65, 0.75, 1), rough=0.9)
    mat("b_zapfen", (0.32, 0.2, 0.1, 1), rough=0.8); mat("b_samen", (0.5, 0.33, 0.16, 1), rough=0.7); mat("b_sack", (0.62, 0.55, 0.4, 1), rough=0.95)
    mat("b_jacke", (0.9, 0.42, 0.08, 1)); mat("b_kopf", (0.35, 0.27, 0.22, 1)); mat("b_hose", (0.07, 0.08, 0.1, 1))
    mat("b_jacke2", (0.25, 0.3, 0.36, 1)); mat("b_seil", (1.0, 0.5, 0.1, 1), 0.0); mat("b_laterne", (1.0, 0.62, 0.28, 1), 0.0)
    mat("b_holz", (0.3, 0.19, 0.11, 1), rough=0.6); mat("b_metall", (0.45, 0.46, 0.48, 1), rough=0.35, metal=0.7); mat("b_weg", (0.09, 0.08, 0.07, 1), rough=1.0)
    mat("b_lkw", (0.75, 0.76, 0.78, 1), rough=0.4); mat("b_hl", (1.0, 0.75, 0.45, 1), 0.0); mat("b_erde", (0.12, 0.08, 0.05, 1), rough=1.0)
    mat("b_folie", (0.7, 0.8, 0.9, 1), rough=0.15); mat("b_beetlicht", (1.0, 0.7, 0.4, 1), 0.0); mat("b_braun", (0.3, 0.2, 0.08, 1), rough=0.95)
    mat("b_band_o", (1.0, 0.45, 0.05, 1), rough=0.5); mat("b_band_b", (0.15, 0.4, 0.9, 1), rough=0.5); mat("b_netz", (0.75, 0.75, 0.72, 1), rough=0.8)
    mat("b_traktor", (0.55, 0.12, 0.06, 1), rough=0.45); mat("b_lichterkette", (1.0, 0.68, 0.35, 1), 0.0); mat("b_huette", (0.22, 0.14, 0.08, 1), rough=0.8)
    mat("b_schild", (0.9, 0.88, 0.82, 1), 0.4); mat("b_wand", (0.32, 0.27, 0.22, 1), rough=0.9); mat("b_boden", (0.2, 0.13, 0.08, 1), rough=0.6)
    mat("b_sofa", (0.15, 0.22, 0.3, 1), rough=0.9); mat("b_kugel_r", (0.75, 0.08, 0.05, 1), rough=0.25, metal=0.3); mat("b_kugel_g", (0.85, 0.6, 0.15, 1), rough=0.2, metal=0.6)
    mat("b_baumlicht", (1.0, 0.62, 0.25, 1), 0.0); mat("b_stern", (1.0, 0.78, 0.4, 1), 0.0); mat("b_fenster", (0.25, 0.35, 0.6, 1), 0.6)
    mat("b_paket", (0.6, 0.12, 0.08, 1), rough=0.6); mat("b_papier", (0.92, 0.91, 0.87, 1), 0.0); mat("b_tisch", (0.3, 0.2, 0.12, 1), rough=0.5)
    mat("b_halle", (0.16, 0.18, 0.21, 1), rough=0.8); mat("b_lampe", (1.0, 0.8, 0.55, 1), 6.0); mat("b_maschine", (0.3, 0.32, 0.36, 1), rough=0.4, metal=0.5)

    # ================= x=6000 Tlugi-Wald, Georgien
    X = 6000
    B("b_ge_hang", [((X, 0, -0.5), (140, 120, 1.0))], M["b_hang"])
    # Berge im Hintergrund (Kegel mit Schneespitzen)
    mts, snow = [], []
    for k in range(9):
        mx = X - 90 + k * 22 + rnd.uniform(-6, 6); my = 70 + rnd.uniform(0, 25); mh = rnd.uniform(45, 80)
        mts.append(((mx, my, -1), mh * 0.9, mh)); snow.append(((mx, my, mh * 0.72 - 1), mh * 0.9 * 0.28 + 0.5, mh * 0.28))
    cones("b_ge_berge", mts, M["b_fels"], 10); cones("b_ge_schnee", snow, M["b_schnee"], 10)
    tr, gr, gr2 = [], [], []
    for k in range(70):
        tx = X - 60 + rnd.uniform(0, 120); ty = rnd.uniform(-10, 55)
        if abs(tx - X) < 7 and abs(ty - 2) < 7: continue
        if ty < 9 and -15 < tx - X < 45: ty += 14   # Lichtung für Waage, Säcke, Weg
        h = rnd.uniform(24, 38); fir(tr, gr if k % 2 else gr2, tx, ty, 0, h, h * 0.2, 10, rnd)
    # Haupt-Tanne (Pflücker): x=X, y=2, 34 m
    HT = (X, 2.0); HH = 34.0
    fir(tr, gr, HT[0], HT[1], 0, HH, 6.0, 12, rnd)
    cones("b_ge_staemme", tr, M["b_stamm"], 8); cones("b_ge_tannen", gr, M["b_tanne"], 12); cones("b_ge_tannen2", gr2, M["b_tanne2"], 12)
    # Zapfen in der Spitze: stehende Zylinder auf den obersten Ästen
    zp = [((HT[0] + math.cos(a) * rr, HT[1] + math.sin(a) * rr, HH * 0.86 + dz), 0.09, 0.22, "z")
          for a, rr, dz in [(k * 0.9, 0.6 + (k % 3) * 0.25, (k % 4) * 0.35) for k in range(14)]]
    cyl("b_ge_zapfen", zp, M["b_zapfen"], 8)
    # Pflücker in der Spitze (klammert am Stamm, oranger Helm/Jacke)
    pp = []; person(pp, HT[0] - 0.35, HT[1] - 0.25, HH * 0.82, "stand", 0.6, 1.75)
    B("b_ge_pfluecker", pp, [M["b_jacke"], M["b_kopf"], M["b_hose"]])
    ANCH["ge_pfluecker"] = [Vector((HT[0] - 0.35, HT[1] - 0.25, HH * 0.82 + 1.6))]
    ANCH["ge_spitze"] = [Vector((HT[0], HT[1], HH * 0.9))]
    # Gurt + Seil (Zustand gurt)
    ST["b_gurt"] = cyl("b_ge_seil", [((HT[0] - 0.25, HT[1] - 0.1, HH * 0.82 + 1.0), 0.045, 1.0, (0.3, 0.2, 1.0)),
                                       ((HT[0] - 0.1, HT[1] + 0.05, HH * 0.82 - 6), 0.025, 12.0, "z")], M["b_seil"], 8)
    # fallende Zapfen (Zustand fall)
    ST["b_fall"] = cyl("b_ge_fall", [((HT[0] - 1.5 + rnd.uniform(-1, 1), HT[1] - 1.8 + rnd.uniform(-1, 1), z), 0.09, 0.22, (rnd.uniform(-1, 1), rnd.uniform(-1, 1), 1))
                                    for z in (24, 19, 13, 8, 4)], M["b_zapfen"], 8)
    # Boden: Säcke, Waage, Laterne, Helfer
    sk = [((X - 4 + (k % 4) * 0.7, -4.5 + (k // 4) * 0.6, 0.35), (0.55, 0.5, 0.7)) for k in range(10)]
    B("b_ge_saecke", sk, M["b_sack"], 0.12)
    B("b_ge_waage", [((X + 1.2, -5.0, 0.45), (1.0, 0.8, 0.9)), ((X + 1.2, -5.0, 1.1), (0.9, 0.9, 0.08)), ((X + 1.2, -5.5, 1.6), (0.12, 0.12, 1.1))], M["b_metall"])
    B("b_ge_zapfenhaufen", [((X + 1.2 + rnd.uniform(-0.3, 0.3), -5.0 + rnd.uniform(-0.3, 0.3), 1.2 + rnd.uniform(0, 0.2)), (0.12, 0.12, 0.24)) for _ in range(18)], M["b_zapfen"])
    ST["b_lat"] = B("b_ge_laterne", [((X + 2.3, -5.4, 1.2), (0.25, 0.25, 0.35))], M["b_laterne"])
    ST["b_lat_l"] = light("POINT", (X + 2.3, -5.6, 1.5), 260, (1.0, 0.62, 0.3))
    hp = []; person(hp, X + 0.4, -5.6, 0, "stand", 0.2); person(hp, X - 2.6, -5.8, 0, "kneel", -0.4); person(hp, X + 2.0, -6.4, 0, "stand", 2.6)
    B("b_ge_helfer", hp, [M["b_jacke2"], M["b_kopf"], M["b_hose"]])
    ANCH["ge_waage"] = [Vector((X + 1.2, -5.0, 1.4))]; ANCH["ge_saecke"] = [Vector((X - 3, -4.2, 0.8))]
    # Weg + Lkw im Tal
    B("b_ge_weg", [((X + 20 + k * 3, -18 - k * 1.2, 0.02), (3.4, 3.2, 0.04)) for k in range(14)], M["b_weg"])
    LX, LY = X + 32, -23
    B("b_ge_lkw", [((LX, LY, 1.3), (5.0, 2.2, 2.2)), ((LX + 3.3, LY, 1.0), (1.6, 2.2, 1.7))], M["b_lkw"], 0.06)
    B("b_ge_lkw_saecke", [((LX - 1.8 + (k % 5) * 0.8, LY - 0.6 + (k // 5) * 0.6, 2.6), (0.6, 0.55, 0.6)) for k in range(10)], M["b_sack"], 0.1)
    ST["b_ge_hl"] = B("b_ge_lkw_hl", [((LX + 4.12, LY + s, 0.8), (0.05, 0.3, 0.2)) for s in (-0.75, 0.75)], M["b_hl"])
    ANCH["ge_lkw"] = [Vector((LX, LY, 3.2))]
    light("SUN", (X, 0, 50), 0.0)  # Platzhalter (Sonne der Stadt gilt)
    light("AREA", (X - 20, -40, 60), 9000, (0.5, 0.62, 1.0), 60)
    light("AREA", (X + 30, 40, 30), 2500, (1.0, 0.55, 0.3), 40)   # Abendrot hinter den Bergen

    # ================= x=6100 Zapfen im Schnitt (Werkbank)
    X = 6100
    B("b_zs_raum", [((X, 0, -0.02), (10, 8, 0.04)), ((X, 3.0, 2.0), (10, 0.05, 4))], M["b_wand"])
    B("b_zs_tisch", [((X, 0.5, 0.85), (3.2, 1.4, 0.08))] + [((X + sx, 0.5 + sy, 0.42), (0.08, 0.08, 0.84)) for sx in (-1.5, 1.5) for sy in (-0.6, 0.6)], M["b_tisch"])
    # großer Zapfen liegend: Schuppen als Ringe aus kleinen Quadern, eine Hälfte aufgeschnitten
    sch, sam = [], []
    for k in range(16):
        zx = X - 0.8 + k * 0.1; rr = 0.25 * math.sin(math.pi * (k + 0.5) / 16) + 0.06
        for a in range(12):
            ang = a * math.pi / 6
            if math.sin(ang) < -0.2: continue   # untere Hälfte offen (Schnitt zum Betrachter)
            sch.append(((zx, 0.5 + math.cos(ang) * rr, 1.15 + math.sin(ang) * rr * 0.9), (0.09, 0.1, 0.06)))
        for a in range(3):
            sam.append(((zx, 0.5 + (a - 1) * rr * 0.5, 1.07), (0.06, 0.035, 0.02)))
    B("b_zs_schuppen", sch, M["b_zapfen"], 0.01); B("b_zs_samen_innen", sam, M["b_samen"])
    B("b_zs_spindel", [((X, 0.5, 1.1), (1.6, 0.05, 0.05))], M["b_holz"])
    B("b_zs_samenhaufen", [((X + 1.0 + rnd.uniform(-0.25, 0.25), 0.35 + rnd.uniform(-0.2, 0.2), 0.9 + rnd.uniform(0, 0.08)), (0.05, 0.03, 0.015)) for _ in range(160)], M["b_samen"])
    B("b_zs_waage", [((X - 1.1, 0.2, 0.92), (0.5, 0.5, 0.06)), ((X - 1.1, 0.2, 1.0), (0.4, 0.4, 0.02))], M["b_metall"])
    light("AREA", (X, -0.5, 2.6), 160, (1.0, 0.75, 0.5), 1.5); light("AREA", (X - 2, -3, 2), 60, (0.5, 0.65, 1.0), 3)
    ANCH["zs_zapfen"] = [Vector((X - 0.1, 0.5, 1.45))]; ANCH["zs_samen"] = [Vector((X + 1.0, 0.35, 1.05))]

    # ================= x=6150 Saatgut-Lager Dänemark
    X = 6150
    B("b_sl_halle", [((X, 0, -0.02), (16, 12, 0.04)), ((X, 6, 3), (16, 0.1, 6)), ((X, 0, 6), (16, 12, 0.1))], M["b_halle"])
    sacks = [((X - 6 + c * 1.2, 4.5 - r * 1.6, 0.3 + lv * 0.45), (1.0, 0.8, 0.42)) for c in range(10) for r in range(3) for lv in range(3)]
    B("b_sl_saecke", sacks, M["b_sack"], 0.1)
    B("b_sl_maschine", [((X + 4, -2, 1.2), (2.4, 1.6, 2.4)), ((X + 4, -2, 2.8), (1.0, 1.0, 0.8))], M["b_maschine"], 0.05)
    B("b_sl_lampen", [((X + dx, dy, 5.9), (2.0, 0.2, 0.05)) for dx in (-5, 0, 5) for dy in (-3, 2)], M["b_lampe"])
    light("AREA", (X, 0, 5.5), 900, (1.0, 0.85, 0.65), 10)
    ANCH["sl_saecke"] = [Vector((X - 1, 2, 1.8))]; ANCH["sl_maschine"] = [Vector((X + 4, -2, 3.3))]

    # ================= x=6200 Baumschule
    X = 6200
    B("b_bs_boden", [((X, 0, -0.02), (30, 24, 0.04))], M["b_erde"])
    seed_on, seed_off = [], []
    for row in range(6):
        y0 = -6 + row * 2.4
        B(f"b_bs_beet{row}", [((X, y0, 0.08), (20, 1.4, 0.16))], M["b_erde"])
        for k in range(110):
            for j in range(4):
                c = ((X - 9.8 + k * 0.18, y0 - 0.5 + j * 0.33, 0.16), 0.05, 0.16)
                (seed_on if rnd.random() < 0.34 else seed_off).append(c)
    ST["b_keim_on"] = cones("b_bs_saemlinge", seed_on, M["b_tanne2"], 6)
    ST["b_keim_off"] = cones("b_bs_saemlinge_rest", seed_off, M["b_tanne2"], 6)
    # Folientunnel-Bögen
    arcs = []
    for k in range(11):
        xx = X - 10 + k * 2
        for a in range(10):
            an = math.pi * a / 9
            arcs.append(((xx, -7.5 + 15 * (0.5 - 0.5 * math.cos(an)), 2.4 * math.sin(an) + 0.05), 0.03, 0.4, "x"))
    cyl("b_bs_boegen", arcs, M["b_metall"], 6)
    B("b_bs_lampen", [((X - 8 + 4 * k, 0, 2.3), (0.4, 12, 0.04)) for k in range(5)], M["b_beetlicht"])
    ST["b_bs_licht"] = [light("AREA", (X, 0, 3.2), 500, (1.0, 0.7, 0.45), 14)]
    ANCH["bs_beet"] = [Vector((X, -1.2, 0.5))]

    # ================= x=6300 Plantage Sauerland
    X = 6300
    B("b_pl_hang", [((X, 0, -0.3), (120, 90, 0.6))], M["b_hang"])
    stages = {1: 0.35, 4: 0.9, 8: 1.8, 10: 2.2}
    ST["b_pl"] = {}
    pos = [(X - 30 + c * 1.5, -20 + r * 1.6) for r in range(30) for c in range(40)]
    for yr, hh in stages.items():
        t1, g1 = [], []
        for (px, py) in pos:
            h = hh * (0.8 + rnd.random() * 0.4)
            if yr == 10 and rnd.random() < 0.33: continue  # ein Drittel schon geerntet/aussortiert
            fir(t1, g1, px, py, 0, h, h * 0.36, 4 if yr < 4 else 5, rnd)
        o1 = cones(f"b_pl_st{yr}", t1, M["b_stamm"], 6); o2 = cones(f"b_pl_tn{yr}", g1, M["b_tanne2"], 10)
        ST["b_pl"][yr] = [o1, o2]
    # Dürre: braune Jungpflanzen in Reihe vorne
    dt = [((X - 30 + c * 1.5, -23 + r * 1.2, 0), 0.14, 0.35) for r in range(3) for c in range(40)]
    ST["b_duerre"] = cones("b_pl_duerre", dt, M["b_braun"], 6)
    ST["b_frisch"] = cones("b_pl_frisch", [(c[0], c[1], c[2]) for c in dt], M["b_tanne2"], 6)
    # Bänder (Händler markieren)
    bd = []
    for (px, py) in pos[::7]:
        bd.append(((px, py, 1.25), (0.06, 0.06, 0.2), 0 if rnd.random() < 0.6 else 1))
    ST["b_baender"] = B("b_pl_baender", bd, [M["b_band_o"], M["b_band_b"]])
    # Arbeiter mit Zange + Traktor
    wp = []; person(wp, X - 4.8, -19.2, 0, "stand", 0.4); person(wp, X + 2.2, -17.5, 0, "stand", -0.3)
    B("b_pl_arbeiter", wp, [M["b_jacke"], M["b_kopf"], M["b_hose"]])
    B("b_pl_zange", [((X - 4.6, -18.85, 1.2), (0.05, 0.3, 0.05))], M["b_metall"])
    TRX, TRY = X + 8, -24
    B("b_pl_traktor", [((TRX, TRY, 1.0), (2.6, 1.6, 1.0)), ((TRX + 0.6, TRY, 1.9), (1.2, 1.4, 1.0))], M["b_traktor"], 0.05)
    cyl("b_pl_raeder", [((TRX - 0.9, TRY + s, 0.65), 0.65, 0.4, "y") for s in (-0.9, 0.9)] + [((TRX + 1.0, TRY + s, 0.45), 0.45, 0.3, "y") for s in (-0.9, 0.9)], M["road"], 16)
    ST["b_pl_hl"] = B("b_pl_trhl", [((TRX + 1.32, TRY + s, 1.2), (0.04, 0.2, 0.15)) for s in (-0.5, 0.5)], M["b_hl"])
    light("AREA", (X - 10, -50, 40), 14000, (0.55, 0.66, 1.0), 50)
    light("AREA", (X + 25, 30, 25), 4000, (1.0, 0.6, 0.35), 40)
    ANCH["pl_arbeiter"] = [Vector((X - 4.8, -19.2, 2.0))]; ANCH["pl_reihe"] = [Vector((X, -15, 2.0))]; ANCH["pl_duerre"] = [Vector((X - 4, -22, 0.6))]

    # ================= x=6400 Ernte: Netzmaschine + Lkw
    X = 6400
    B("b_ne_boden", [((X, 0, -0.05), (40, 30, 0.1))], M["b_weg"])
    B("b_ne_gestell", [((X, 0, 0.6), (2.4, 1.2, 0.1))] + [((X + sx, sy, 0.3), (0.08, 0.08, 0.6)) for sx in (-1.1, 1.1) for sy in (-0.5, 0.5)], M["b_metall"])
    cones("b_ne_trichter", [((X + 1.2, 0, 1.0), 0.75, 1.0, 0.28)], M["b_metall"], 18)
    for o in [S.bpy.data.objects["b_ne_trichter"]] if hasattr(S, "bpy") else []: pass
    # Baum halb im Trichter (Spitze voraus, liegend entlang -x)
    tt, tg = [], []
    fir(tt, tg, 0, 0, 0, 2.2, 0.75, 5, rnd)
    def lay(items, dx, dz):
        out = []
        for c, r, h, *rest in items:
            out.append(((X + dx - c[2], c[1], dz), r, h, *rest))
        return out
    import bmesh
    bm = bmesh.new()
    for c, r, h in [(g[0], g[1], g[2]) for g in tg]:
        res = bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=r, radius2=0, depth=h)
        for v in res["verts"]:
            x0, y0, z0 = v.co.x, v.co.y, v.co.z + h / 2 + c[2]
            v.co = Vector((X - 1.0 + z0, y0, 1.0 + x0))   # Spitze zeigt Richtung +x (in den Trichter)
    o = S.mesh_obj("b_ne_baum", bm, M["b_tanne2"])
    # eingenetzte Bäume (schlanke Kegel, Netzmaterial) auf Stapel + Ladefläche
    nets = [((X - 4 + (k % 4) * 0.5, -3.5 + (k // 4) * 0.55, 0.3 + (k % 2) * 0.1), 0.22, 2.0) for k in range(16)]
    bm = bmesh.new()
    for c, r, h in nets:
        res = bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=r, radius2=0.03, depth=h)
        for v in res["verts"]: v.co = Vector((c[0] + v.co.z, c[1] + v.co.y, c[2] + v.co.x))
    S.mesh_obj("b_ne_netzbaeume", bm, M["b_tanne"])
    bm = bmesh.new()
    for c, r, h in nets:
        res = bmesh.ops.create_cone(bm, cap_ends=False, segments=8, radius1=r * 1.04, radius2=0.035, depth=h)
        for v in res["verts"]: v.co = Vector((c[0] + v.co.z, c[1] + v.co.y, c[2] + v.co.x))
    on = S.mesh_obj("b_ne_netze", bm, M["b_netz"]); md = on.modifiers.new("w", "WIREFRAME"); md.thickness = 0.012
    wp = []; person(wp, X - 1.5, -0.9, 0, "stand", 0.3); person(wp, X + 2.6, 0.8, 0, "stand", 3.4)
    B("b_ne_arbeiter", wp, [M["b_jacke"], M["b_kopf"], M["b_hose"]])
    LX, LY = X + 6, -6
    B("b_ne_lkw", [((LX, LY, 1.6), (8.0, 2.5, 0.2)), ((LX + 5, LY, 1.6), (2.0, 2.5, 2.6))], M["b_lkw"], 0.05)
    cyl("b_ne_raeder", [((LX + dx, LY + s, 0.5), 0.5, 0.35, "y") for dx in (-3, -1.5, 4.8) for s in (-1.1, 1.1)], M["road"], 14)
    bm = bmesh.new()
    for k in range(24):
        c = (LX - 3.4 + (k % 6) * 1.3 * 0.55, LY - 0.9 + (k // 6) * 0.6, 1.95 + (k % 2) * 0.25)
        res = bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=0.24, radius2=0.03, depth=2.0)
        for v in res["verts"]: v.co = Vector((c[0] + v.co.z * 0.6, c[1] + v.co.y, c[2] + v.co.x))
    ST["b_ladung"] = S.mesh_obj("b_ne_ladung", bm, M["b_tanne"])
    ST["b_ne_hl"] = B("b_ne_lkw_hl", [((LX + 6.02, LY + s, 1.0), (0.05, 0.35, 0.2)) for s in (-0.9, 0.9)], M["b_hl"])
    B("b_ne_lampen", [((X - 6, 4, 4), (0.3, 0.3, 0.2)), ((X + 6, 4, 4), (0.3, 0.3, 0.2))], M["b_lampe"])
    B("b_ne_masten", [((X - 6, 4, 2), (0.1, 0.1, 4)), ((X + 6, 4, 2), (0.1, 0.1, 4))], M["b_metall"])
    light("POINT", (X - 6, 3.6, 3.8), 600, (1.0, 0.7, 0.4)); light("POINT", (X + 6, 3.6, 3.8), 600, (1.0, 0.7, 0.4))
    light("AREA", (X, -20, 18), 2500, (0.55, 0.66, 1.0), 20)
    ANCH["ne_trichter"] = [Vector((X + 1.2, 0, 2.2))]; ANCH["ne_lkw"] = [Vector((LX, LY, 3.4))]

    # ================= x=6500 Verkaufsstand in der Stadt
    X = 6500
    B("b_vs_platz", [((X, 0, -0.05), (30, 24, 0.1))], M["road"])
    B("b_vs_pflaster", [((X, -2, 0.01), (18, 8, 0.02))], M["b_weg"])
    fence = [((X - 6 + k * 0.6, 2.0, 0.6), (0.05, 0.05, 1.2)) for k in range(21)] + [((X, 2.0, 1.1), (12, 0.04, 0.05)), ((X, 2.0, 0.4), (12, 0.04, 0.05))]
    B("b_vs_zaun", fence, M["b_holz"])
    bm = bmesh.new()
    for k in range(18):
        c = (X - 5.6 + k * 0.62, 1.7, 0.0); h = 1.6 + (k % 4) * 0.25
        res = bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=0.26, radius2=0.03, depth=h)
        for v in res["verts"]: v.co = Vector((c[0] + v.co.x, c[1] + v.co.y + (v.co.z + h / 2) * 0.12, c[2] + v.co.z + h / 2))
    S.mesh_obj("b_vs_netzbaeume", bm, M["b_tanne"])
    # offene, aufgestellte Bäume vorn
    vt, vg = [], []
    for k, (px, py, h) in enumerate([(X - 3.5, -0.8, 2.0), (X - 1.6, -1.2, 1.7), (X + 2.4, -0.9, 2.2), (X + 4.2, -1.3, 1.5)]):
        fir(vt, vg, px, py, 0.05, h, h * 0.33, 6, rnd)
    cones("b_vs_st", vt, M["b_stamm"], 6); cones("b_vs_tn", vg, M["b_tanne2"], 12)
    # Hütte mit Preisschild
    B("b_vs_huette", [((X + 6.5, -0.5, 1.2), (2.4, 2.0, 2.4)), ((X + 6.5, -0.5, 2.55), (2.8, 2.4, 0.3))], M["b_huette"], 0.03)
    B("b_vs_schild", [((X + 5.2, -1.6, 1.6), (0.04, 1.2, 0.8))], M["b_schild"])
    ANCH["preis"] = [Vector((X + 5.17, -2.2, 2.0)), Vector((X + 5.17, -1.0, 2.0)), Vector((X + 5.17, -1.0, 1.2)), Vector((X + 5.17, -2.2, 1.2))]
    # Lichterkette über dem Stand
    lk = []
    for k in range(40):
        u = k / 39; lk.append(((X - 6 + 12 * u, 1.6, 2.6 - 0.5 * math.sin(math.pi * u)), 0.05))
    ST["b_lk"] = sphere("b_vs_lichterkette", lk, M["b_lichterkette"], 6, 4)
    B("b_vs_pfosten", [((X - 6, 1.6, 1.4), (0.08, 0.08, 2.8)), ((X + 6, 1.6, 1.4), (0.08, 0.08, 2.8))], M["b_holz"])
    cp = []; person(cp, X + 0.4, -3.2, 0, "stand", 3.0); person(cp, X + 5.0, -2.6, 0, "stand", 1.4)
    ST["b_kunde"] = B("b_vs_leute", cp, [M["b_jacke2"], M["b_kopf"], M["b_hose"]])
    ST["b_vs_l"] = [light("POINT", (X + dx, 0.5, 2.4), 90, (1.0, 0.66, 0.35)) for dx in (-4, 0, 4)]
    light("AREA", (X, -14, 12), 900, (0.5, 0.62, 1.0), 14)
    # Häuser im Hintergrund
    hh = [((X - 12 + k * 4.2, 9, 4), (3.8, 4, 8)) for k in range(7)]
    B("b_vs_haeuser", hh, M["bld"]); B("b_vs_fenster", [((X - 12 + k * 4.2 + dx, 6.98, z), (0.7, 0.04, 0.9)) for k in range(7) for dx in (-1, 1) for z in (2, 4.5, 7) if rnd.random() < 0.55], M["win"])
    ANCH["vs_stand"] = [Vector((X, 1.5, 2.2))]; ANCH["vs_kunde"] = [Vector((X + 0.4, -3.2, 2.0))]

    # ================= x=6600 Wohnzimmer
    X = 6600
    B("b_wz_boden", [((X, 0, -0.02), (8, 7, 0.04))], M["b_boden"])
    B("b_wz_waende", [((X, 3.0, 1.4), (8, 0.1, 2.8)), ((X - 3.8, 0, 1.4), (0.1, 7, 2.8))], M["b_wand"])
    B("b_wz_fenster", [((X - 1.5, 2.94, 1.6), (1.6, 0.04, 1.5))], M["b_fenster"])
    B("b_wz_sofa", [((X + 1.8, 1.8, 0.3), (2.6, 0.9, 0.6)), ((X + 1.8, 2.3, 0.75), (2.6, 0.25, 0.9))], M["b_sofa"], 0.05)
    wt, wg = [], []
    TXW, TYW = X - 2.6, 1.9
    fir(wt, wg, TXW, TYW, 0.25, 2.0, 0.72, 7, rnd)
    cones("b_wz_st", wt, M["b_stamm"], 8); cones("b_wz_tn", wg, M["b_tanne2"], 16)
    B("b_wz_fuss", [((TXW, TYW, 0.13), (0.45, 0.45, 0.26))], M["b_kugel_r"], 0.04)
    kl, kg, li = [], [], []
    for k in range(60):
        u = rnd.random(); zz = 0.5 + 1.55 * u; rr = 0.72 * (1 - (zz - 0.25) / 2.0) * 0.95 + 0.02; a = rnd.random() * 6.28
        p = (TXW + math.cos(a) * rr, TYW + math.sin(a) * rr, zz)
        (li if k % 2 else (kl if k % 3 else kg)).append((p, 0.025 if k % 2 else 0.055))
    sphere("b_wz_kugeln_r", kl, M["b_kugel_r"]); sphere("b_wz_kugeln_g", kg, M["b_kugel_g"]); ST["b_wz_lichter"] = sphere("b_wz_lichter", li, M["b_baumlicht"], 6, 4)
    # Spitze (Zustand spitze: 1 = aufgesteckt, 0 = in der Hand darüber)
    ST["b_spitze"] = cones("b_wz_spitze", [((TXW, TYW, 2.18), 0.06, 0.3)], M["b_stern"], 10)
    ANCH["wz_spitze"] = [Vector((TXW, TYW, 2.35))]; ANCH["wz_baum"] = [Vector((TXW, TYW, 1.3))]
    B("b_wz_pakete", [((TXW + 0.5, TYW - 0.6, 0.15), (0.35, 0.3, 0.3)), ((TXW - 0.3, TYW - 0.8, 0.1), (0.3, 0.25, 0.2))], M["b_paket"], 0.02)
    ST["b_wz_l"] = [light("POINT", (TXW + 0.3, TYW - 0.6, 1.3), 25, (1.0, 0.6, 0.3))]
    light("AREA", (X + 1, -2, 2.6), 60, (1.0, 0.75, 0.5), 2); light("AREA", (X - 1.5, 4.5, 1.6), 150, (0.4, 0.55, 1.0), 2, (math.radians(90), 0, math.radians(180)))

    # ================= x=6700 Schreibtisch mit Dokument
    X = 6700
    B("b_doc_tisch", [((X, 0, 0.72), (2.4, 1.3, 0.05))], M["b_tisch"])
    B("b_doc_papier", [((X, 0.05, 0.75), (0.62, 0.86, 0.004))], M["b_papier"])
    ANCH["bm_doc"] = [Vector((X - 0.31, 0.48, 0.753)), Vector((X + 0.31, 0.48, 0.753)), Vector((X + 0.31, -0.38, 0.753)), Vector((X - 0.31, -0.38, 0.753))]
    B("b_doc_lampe", [((X + 0.9, 0.4, 1.1), (0.25, 0.25, 0.1))], M["b_lampe"])
    light("SPOT", (X + 0.3, 0.1, 1.6), 40, (1.0, 0.8, 0.55))
    B("b_doc_zapfen", [((X - 0.8, -0.2, 0.86), (0.12, 0.25, 0.12))], M["b_zapfen"], 0.03)

    # ================= Karten-Pins + Wege (Modell-Karte bei y=200)
    P = ANCH.get("karte_P")
    if P:
        pins = {"tlugi": (43.1, 42.55), "tiflis": (44.8, 41.7), "daenemark": (9.4, 56.0), "sauerland": (8.3, 51.2), "sachsen": (13.2, 51.0),
                "bw": (9.0, 48.6), "hessen": (9.0, 50.6), "berlin": (13.4, 52.5)}
        for nm, ll in pins.items(): ANCH[f"pin_{nm}"] = [Vector((*P(*ll), 0.35))]
        def line(name, pts, n=40):
            out = []
            for (a, b), (c, d) in zip(pts, pts[1:]):
                A, Bp = P(a, b), P(c, d)
                out += [Vector((A[0] + (Bp[0] - A[0]) * k / n, A[1] + (Bp[1] - A[1]) * k / n, 0.4)) for k in range(n)]
            ANCH[name] = out
        line("rt_saat", [(43.1, 42.55), (44.8, 41.7), (41.0, 44.5), (32.0, 47.5), (22.0, 51.0), (14.0, 54.0), (9.4, 56.0)])
        line("rt_dk_de", [(9.4, 56.0), (9.0, 54.5), (8.3, 51.2)])
        line("rt_tlugi_de", [(43.1, 42.55), (30.0, 46.5), (18.0, 50.0), (8.3, 51.2)])


def state(stadt, st):
    S_ = stadt; ST, emit = S_.STATE_OBJ, S_.emit
    g = st.get
    if "b_gurt" not in ST: return
    def vis(key, on):
        v = ST[key]
        for o in (v if isinstance(v, list) else [v]): o.hide_render = not on
    vis("b_gurt", g("gurt", 0)); vis("b_fall", g("fall", 0))
    la = g("laterne", 1); emit("b_laterne", 8.0 * la); ST["b_lat_l"].data.energy = 260 * la
    emit("b_hl", 20.0 * g("lkw_b", 1))
    k = g("keim", 0.34); vis("b_keim_on", True); vis("b_keim_off", k > 0.5)
    yr = g("jahr", 10)
    for y, objs in ST["b_pl"].items():
        for o in objs: o.hide_render = (y != yr)
    vis("b_baender", g("baender", 0)); d = g("duerre", 0); vis("b_duerre", d > 0.5); vis("b_frisch", d <= 0.5)
    vis("b_ladung", g("netz", 1))
    emit("b_lichterkette", 6.0 * g("lk", 1)); emit("b_beetlicht", 5.0)
    vis("b_kunde", g("kunde", 1))
    bl = g("baumlicht", 1); emit("b_baumlicht", 9.0 * bl); emit("b_stern", 6.0 * g("spitze", 1))
    for L in ST["b_wz_l"]: L.data.energy = 25 * bl
    sp = ST["b_spitze"]; sp.location.z = 0.0 if g("spitze", 1) else 0.45
    emit("b_papier", 0.0)
