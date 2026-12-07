"""Zusatz-Welt „Gas“ für die Unterbau-Modellstadt (Video 008). Laden mit stadt.py --extra gas.
Orte (Meter, nachts, orange = echtes Licht bzw. das Gas als Schema):
  x=5000 Sheffield: Reihenhäuser, Straße mit Baugrube, Transporter mit Rundumleuchte, Techniker an der Haustür
  x=5050 Straßen-Querschnitt: Gasleitung (Schema-Kanal) + geplatzte Wasserleitung, Wasser läuft ins Gasrohr (sh_wasser)
  x=5100 Dein Haus im Schnitt: Hausanschluss, Gaszähler, Therme mit Flamme (flamme), Heizkörper, Wand ab (haus_cut)
  x=5200 Fernleitung auf dem Feld + Verdichterstation
  x=5300 Speicher: Anlage oben, Untergrund-Querschnitt mit Salzstock-Kaverne (Gas oben, fuell 0..1), Fernsehturm-Vergleich (turm),
         Porenspeicher (Gestein mit Gasperlen, fuell), Steigrohre
  x=5400 Flüssiggas-Terminal: Meer, Anleger, Spezialschiff mit Kugeltanks
  x=5500 Glashütte innen: Schmelzwanne mit glühendem Glas (glut 0..1)
  x=5600 Chemiewerk bei Nacht: Kolonnen, Rohrbrücken, Lichter (werk 0..1), Fackel
  x=5700 Schreibtisch mit Dokument (gas_doc)
  x=5800 Schule im Winter (Bulgarien 2009), Fenster dunkel (schule 0..1)
Zustände: sh_warm, sh_wasser, sh_puls, flamme, haus_cut, druck, fuell, turm, puls, glut, werk, schule, beacon, mine.
Figuren sind Modellbau-Figuren ohne Gesicht."""
import math, random
from mathutils import Vector

S = None


def B(name, items, m, bevel=0.0): return S.boxes(name, items, m, bevel)


def cyl(name, items, m, seg=20):
    """items: (center, r, length, axis 'x'|'y'|'z')"""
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


def sphere(name, items, m, seg=32, rings=16, scale=(1, 1, 1)):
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


def _mark():
    import bpy
    return set(o.name for o in bpy.data.objects), set(S.ANCH.keys())


def _shift(mk, dy):
    """Alles seit _mark() Gebaute um dy verschieben (Welten dürfen sich nicht überlappen)."""
    import bpy
    objs, anch = mk
    for o in bpy.data.objects:
        if o.name not in objs: o.location.y += dy
    for k, v in S.ANCH.items():
        if k not in anch and isinstance(v, list): S.ANCH[k] = [Vector((p.x, p.y + dy, p.z)) for p in v]


def build(stadt):
    global S
    S = stadt; M, mat, ANCH, ST = S.M, S.mat, S.ANCH, S.STATE_OBJ
    from stadt_notruf import person
    rnd = random.Random(8)
    mat("q_asph", (0.035, 0.037, 0.042, 1), rough=0.75); mat("q_stein", (0.11, 0.115, 0.125, 1), rough=0.9)
    mat("q_ziegel", (0.2, 0.085, 0.06, 1), rough=0.85); mat("q_dach", (0.07, 0.075, 0.09, 1), rough=0.7)
    mat("q_tuer", (0.05, 0.12, 0.1, 1), rough=0.5); mat("q_win_warm", (1.0, 0.6, 0.28, 1), 0.0); mat("q_win_kalt", (0.35, 0.45, 0.65, 1), 0.25)
    mat("q_lampe", (1.0, 0.78, 0.48, 1), 14.0); mat("q_mast", (0.3, 0.31, 0.33, 1), rough=0.4, metal=0.7)
    mat("q_van", (0.82, 0.83, 0.84, 1), rough=0.35); mat("q_beacon", (1.0, 0.45, 0.05, 1), 0.0); mat("q_bake", (0.9, 0.35, 0.08, 1), rough=0.5)
    mat("q_erde", (0.16, 0.1, 0.06, 1), rough=1.0); mat("q_erde2", (0.1, 0.065, 0.045, 1), rough=1.0)
    mat("q_gelb", (0.85, 0.62, 0.08, 1), rough=0.45); mat("q_rohrinnen", (0.03, 0.03, 0.035, 1), rough=0.6)
    mat("q_gas", (1.0, 0.42, 0.08, 1), 0.0); mat("q_wasser", (0.12, 0.35, 0.8, 1), 1.2); mat("q_wrohr", (0.25, 0.3, 0.38, 1), rough=0.5, metal=0.3)
    mat("q_weiss", (0.78, 0.79, 0.8, 1), rough=0.45); mat("q_flamme", (0.25, 0.5, 1.0, 1), 0.0); mat("q_flamme_o", (1.0, 0.5, 0.12, 1), 0.0)
    mat("q_disp", (1.0, 0.6, 0.2, 1), 3.0); mat("q_wand", (0.24, 0.23, 0.22, 1), rough=0.9); mat("q_boden_in", (0.18, 0.13, 0.09, 1), rough=0.7)
    mat("q_gras", (0.025, 0.04, 0.03, 1), rough=1.0); mat("q_beton", (0.22, 0.22, 0.23, 1), rough=0.9); mat("q_halle", (0.16, 0.18, 0.21, 1), rough=0.8)
    mat("q_salz", (0.55, 0.56, 0.6, 1), rough=0.95); mat("q_fels1", (0.12, 0.13, 0.16, 1), rough=1.0); mat("q_fels2", (0.08, 0.085, 0.1, 1), rough=1.0)
    mat("q_sand", (0.26, 0.2, 0.13, 1), rough=1.0); mat("q_hohl", (0.006, 0.006, 0.008, 1), rough=0.5); mat("q_turm", (0.85, 0.88, 0.95, 1), 1.5)
    mat("q_perle", (1.0, 0.45, 0.1, 1), 0.0); mat("q_meer", (0.01, 0.02, 0.035, 1), rough=0.1); mat("q_schiff", (0.14, 0.15, 0.18, 1), rough=0.5)
    mat("q_kugel", (0.75, 0.76, 0.78, 1), rough=0.3, metal=0.4); mat("q_fenster", (1.0, 0.8, 0.55, 1), 3.0)
    mat("q_glut", (1.0, 0.42, 0.06, 1), 0.0); mat("q_feuerfest", (0.3, 0.22, 0.18, 1), rough=0.9); mat("q_schutz", (0.7, 0.72, 0.75, 1), rough=0.35, metal=0.6)
    mat("q_werklicht", (1.0, 0.75, 0.4, 1), 0.0); mat("q_fackel", (1.0, 0.5, 0.1, 1), 0.0); mat("q_papier", (0.92, 0.91, 0.87, 1), 0.0)
    mat("q_tisch", (0.3, 0.2, 0.12, 1), rough=0.5); mat("q_schnee", (0.55, 0.6, 0.7, 1), rough=0.9); mat("q_schule_win", (1.0, 0.75, 0.45, 1), 0.0)
    mat("q_jacke", (0.9, 0.42, 0.08, 1)); mat("q_kopf", (0.35, 0.27, 0.22, 1)); mat("q_hose", (0.07, 0.08, 0.1, 1)); mat("q_heiz", (0.85, 0.85, 0.83, 1), rough=0.4)
    mat("q_win_mine", (1.0, 0.55, 0.2, 1), 0.0); mat("q_ledrot", (1.0, 0.1, 0.05, 1), 0.0)

    # ================= x=5000 Sheffield: Straße mit Reihenhäusern
    X = 5000
    B("q_sh_boden", [((X, 0, -0.05), (80, 60, 0.1))], M["q_asph"])
    B("q_sh_gehweg", [((X, 1.5, 0.04), (60, 1.0, 0.08)), ((X, -4.5, 0.04), (60, 1.0, 0.08))], M["q_stein"])
    hs, roofs, chim, doors, ww, wk = [], [], [], [], [], []
    for row, (y0, fy) in enumerate(((4.0, -1), (-7.0, 1))):
        for k in range(14):
            x = X - 15.4 + 2.2 * k; hs.append(((x, y0, 2.6), (2.16, 4.0, 5.2)))
            roofs.append(((x, y0, 5.45), (2.2, 3.4, 0.5))); roofs.append(((x, y0, 5.85), (2.2, 2.0, 0.4)))
            if k % 2 == 0: chim.append(((x + 1.1, y0, 6.3), (0.4, 0.7, 1.0)))
            fz = y0 + fy * 2.0 + fy * 0.012
            doors.append(((x - 0.55, fz, 1.0), (0.8, 0.03, 1.9)))
            for wx, wz in ((0.45, 1.3), (-0.5, 3.6), (0.45, 3.6)):
                (ww if rnd.random() < 0.3 else wk).append(((x + wx, fz, wz), (0.75, 0.03, 1.0)))
    B("q_sh_haeuser", hs, M["q_ziegel"], 0.02); B("q_sh_daecher", roofs + chim, M["q_dach"], 0.02); B("q_sh_tueren", doors, M["q_tuer"])
    ST["q_sh_ww"] = B("q_sh_win_warm", ww, M["q_win_warm"]); B("q_sh_win_kalt", wk, M["q_win_kalt"])
    # Technikerhaus (dritte Tür vorne): Tür mit kleinem Licht darüber
    TX = X - 15.4 + 2.2 * 7 - 0.55
    B("q_sh_tuerlampe", [((TX, 1.96, 2.15), (0.18, 0.06, 0.1))], M["q_lampe"])
    light("POINT", (TX, 1.6, 2.2), 25, (1.0, 0.72, 0.42))
    ppl = []; person(ppl, TX, 1.35, 0.08, "stand", 0.0, 1.78, (0, 1, 2)); B("q_sh_techniker", ppl, [M["q_jacke"], M["q_kopf"], M["q_hose"]], 0.02)
    B("q_sh_koffer", [((TX + 0.32, 1.25, 0.25), (0.35, 0.15, 0.3))], M["q_mast"], 0.02)
    ANCH["sh_tuer"] = [Vector((TX, 1.95, 1.0))]
    # Transporter mit Rundumleuchte
    VX = TX - 6.8
    B("q_sh_van", [((VX, -1.2, 1.0), (4.6, 1.9, 1.6)), ((VX + 2.6, -1.2, 0.75), (0.8, 1.85, 1.0))], M["q_van"], 0.12)
    B("q_sh_vanfen", [((VX + 2.98, -1.2, 1.3), (0.03, 1.6, 0.5))], M["q_hohl"]); B("q_sh_vanstreif", [((VX, -2.16, 0.7), (4.4, 0.02, 0.18))], M["q_bake"])
    cyl("q_sh_raeder", [((VX + dx, -1.2 + dy, 0.35), 0.35, 0.25, "y") for dx in (-1.5, 1.7) for dy in (-0.9, 0.9)], M["q_hohl"], 16)
    ST["q_beacon"] = B("q_sh_beacon", [((VX + 1.2, -1.2, 1.9), (0.3, 0.3, 0.18))], M["q_beacon"])
    ST["q_beacon_l"] = light("POINT", (VX + 1.2, -1.2, 2.2), 0, (1.0, 0.45, 0.08))
    ANCH["sh_van"] = [Vector((VX, -1.2, 1.4))]
    # Baugrube mit Baken und Warnlampen
    GX = X + 3.5
    B("q_sh_grube", [((GX, -1.0, -0.4), (3.0, 1.6, 0.9))], M["q_erde2"])
    B("q_sh_grube_rand", [((GX, -1.0 + dy, 0.03), (3.4, 0.2, 0.06)) for dy in (-0.9, 0.9)] + [((GX + dx, -1.0, 0.03), (0.2, 1.6, 0.06)) for dx in (-1.6, 1.6)], M["q_erde"])
    cyl("q_sh_grube_rohr", [((GX, -1.0, -0.45), 0.16, 3.0, "x")], M["q_gelb"], 16); cyl("q_sh_grube_wrohr", [((GX, -0.6, -0.7), 0.2, 3.0, "x")], M["q_wrohr"], 16)
    B("q_sh_grube_wasser", [((GX, -1.0, -0.5), (2.96, 1.56, 0.3))], M["q_wasser"])
    bk = [((GX - 1.9 + 0.95 * k, -2.05, 0.45), (0.85, 0.06, 0.25)) for k in range(5)] + [((GX - 1.9 + 0.95 * k, 0.05, 0.45), (0.85, 0.06, 0.25)) for k in range(5)]
    B("q_sh_baken", bk, M["q_bake"]); B("q_sh_bakenfuss", [((p[0][0], p[0][1], 0.15), (0.06, 0.06, 0.3)) for p in bk], M["q_mast"])
    ST["q_sh_warn"] = B("q_sh_warnlampen", [((GX - 1.9 + 1.9 * k, -2.05, 0.66), (0.1, 0.08, 0.1)) for k in range(3)], M["q_beacon"])
    ANCH["sh_grube"] = [Vector((GX, -1.0, 0.0))]
    # Laternen
    for k, lx in enumerate((-12, -4, 4, 12)):
        B(f"q_sh_lat{k}", [((X + lx, -4.3, 2.4), (0.1, 0.1, 4.8)), ((X + lx, -4.0, 4.75), (0.15, 0.6, 0.08))], M["q_mast"])
        B(f"q_sh_latl{k}", [((X + lx, -3.8, 4.68), (0.18, 0.3, 0.05))], M["q_lampe"])
        light("POINT", (X + lx, -3.7, 4.4), 260, (1.0, 0.68, 0.38))
    light("AREA", (X, -14, 18), 4000, (0.55, 0.65, 1.0), 20)
    ANCH["sh_haeuser"] = [Vector((X - 15.4 + 2.2 * k, 2.0, 2.5)) for k in range(14)]

    # ================= x=5050 Straßen-Querschnitt (Schema): Gasrohr, Wasserleitung, Hausanschlüsse
    X = 5050
    B("q_qs_erde", [((X, 0.735, -0.34), (16, 0.93, 0.68)), ((X, 0.735, -2.26), (16, 0.93, 1.88)), ((X, 1.1, -1.0), (16, 0.2, 0.64))], M["q_erde"])
    B("q_qs_schicht", [((X, 0.73, -0.12), (16.02, 0.94, 0.24))], M["q_stein"])
    B("q_qs_strasse", [((X, 1.6, 0.0), (16, 1.0, 0.06))], M["q_asph"])
    sh = []
    for k in range(6):
        x = X - 6.5 + 2.6 * k; sh.append(((x, 2.6, 1.3), (2.2, 1.6, 2.6))); sh.append(((x, 2.6, 2.75), (2.3, 1.7, 0.3)))
    B("q_qs_haeuser", sh, M["q_ziegel"], 0.02)
    ST["q_qs_hwin"] = B("q_qs_hauswin", [((X - 6.5 + 2.6 * k + dx, 1.79, 1.6), (0.5, 0.02, 0.6)) for k in range(6) for dx in (-0.5, 0.5)], M["q_win_warm"])
    # Gasrohr als offener Kanal (Vorderwand fehlt -> Inneres sichtbar)
    GZ = -1.0; R = 0.32
    B("q_qs_gasrohr", [((X, 0.6, GZ + R), (15.6, 0.7, 0.06)), ((X, 0.6, GZ - R), (15.6, 0.7, 0.06)), ((X, 0.95, GZ), (15.6, 0.06, 2 * R))], M["q_gelb"], 0.01)
    B("q_qs_gasinnen", [((X, 0.62, GZ), (15.6, 0.6, 2 * R - 0.06))], M["q_rohrinnen"])
    ST["q_qs_gas"] = B("q_qs_gasstrom", [((X - 7.5 + 0.6 * k, 0.29, GZ + 0.08), (0.25, 0.03, 0.08)) for k in range(26)], M["q_gas"])
    ANCH["qs_gasrohr"] = [Vector((X - 7.6 + 0.1 * k, 0.3, GZ)) for k in range(153)]
    ANCH["qs_rohr_quad"] = [Vector((X - 7.8, 0.28, GZ + R)), Vector((X + 7.8, 0.28, GZ + R)), Vector((X + 7.8, 0.28, GZ - R)), Vector((X - 7.8, 0.28, GZ - R))]
    # Hausanschlüsse nach oben
    B("q_qs_anschl", [((X - 6.5 + 2.6 * k, 0.6, -0.2), (0.12, 0.12, 1.3)) for k in range(6)], M["q_gelb"])
    # Wasserleitung darunter, Riss, Wasser im Gasrohr (sh_wasser 0..1 = Länge)
    cyl("q_qs_wrohr", [((X, 0.5, -2.3), 0.38, 15.6, "x")], M["q_wrohr"], 24)
    ST["q_qs_riss"] = B("q_qs_riss", [((X + 4.0, 0.15, -2.0), (0.35, 0.05, 0.5)), ((X + 4.0, 0.2, -1.5), (0.2, 0.05, 0.6))], M["q_wasser"])
    wl = []
    for k in range(10):
        wl.append(((X + 4.0 - 0.78 * k - 0.39, 0.55, GZ - R + 0.1), (0.78, 0.58, 0.18)))
    ST["q_qs_wasser"] = [B(f"q_qs_wasser{k}", [wl[k]], M["q_wasser"]) for k in range(10)]
    ANCH["qs_riss"] = [Vector((X + 4.0, 0.15, -1.8))]
    light("AREA", (X, -8, 3), 900, (0.75, 0.8, 1.0), 10, (math.radians(80), 0, 0))
    light("POINT", (X, -1.5, -1.0), 60, (1.0, 0.75, 0.5))

    # ================= x=5100 Dein Haus im Schnitt
    X = 5100
    B("q_dh_boden", [((X, 6.45, -0.05), (40, 17.1, 0.1))], M["q_gras"])
    B("q_dh_erde", [((X - 11.5, 6.45, -1.45), (17, 17.1, 2.7)), ((X + 11.5, 6.45, -1.45), (17, 17.1, 2.7)), ((X, 6.45, -2.05), (6, 17.1, 1.5)), ((X, 8.5, -0.7), (6, 13, 1.3))], M["q_erde"])
    ST["q_dh_vorne"] = [B("q_dh_vorgarten", [((X, -8.6, -1.4), (40, 13, 2.8))], M["q_gras"]), B("q_dh_strasse", [((X, -4.5, 0.01), (40, 2.6, 0.04))], M["q_asph"])]
    # Haus: Rückwand, Seitenwände, Decken, Dach; Vorderwand (y=-2) abnehmbar
    walls = [((X, 2.0, 1.6), (6.0, 0.2, 3.2)), ((X - 3.0, 0, 1.6), (0.2, 4.2, 3.2)), ((X + 3.0, 0, 1.6), (0.2, 4.2, 3.2)),
             ((X, 0, 1.55), (6.0, 4.2, 0.12)), ((X, 0, 3.2), (6.2, 4.4, 0.12)), ((X, 0, -1.2), (6.0, 4.2, 0.12))]
    B("q_dh_waende", walls, M["q_wand"]); B("q_dh_keller", [((X, 2.0, -0.6), (6, 0.2, 1.3)), ((X - 3.0, 0, -0.6), (0.2, 4.2, 1.3)), ((X + 3.0, 0, -0.6), (0.2, 4.2, 1.3))], M["q_beton"])
    B("q_dh_dach", [((X, 0, 3.75), (6.6, 4.8, 0.9))], M["q_dach"], 0.05); B("q_dh_boeden", [((X, 0, 0.0), (5.8, 4.0, 0.06)), ((X, 0, 1.62), (5.8, 4.0, 0.04))], M["q_boden_in"])
    fw = [((X, -2.05, 1.6), (6.0, 0.15, 3.2))]
    ST["q_dh_front"] = B("q_dh_frontwand", fw, M["q_ziegel"])
    ST["q_dh_frontwin"] = B("q_dh_frontfenster", [((X + dx, -2.14, z), (0.9, 0.03, 0.9)) for dx in (-1.6, 1.6) for z in (0.8, 2.4)], M["q_win_mine"])
    # Gasleitung: Straße -> Keller -> Zähler -> Therme
    pz = -0.8
    cyl("q_dh_zuleitung", [((X - 1.0, -3.3, pz), 0.07, 2.8, "y")], M["q_gelb"], 12)
    B("q_dh_innenrohr", [((X - 1.0, -1.0, pz), (0.12, 1.8, 0.12)), ((X - 1.0, 0.0, -0.3), (0.12, 0.12, 1.0)), ((X - 0.1, 0.0, 0.2), (1.9, 0.12, 0.12)), ((X + 0.8, 0.0, 0.85), (0.12, 0.12, 1.3))], M["q_gelb"])
    B("q_dh_zaehler", [((X - 1.0, 0.12, 0.0), (0.45, 0.25, 0.55))], M["q_weiss"], 0.02); B("q_dh_zdisp", [((X - 1.0, -0.02, 0.07), (0.25, 0.02, 0.08))], M["q_disp"])
    ANCH["zaehler"] = [Vector((X - 1.0, -0.05, 0.0))]
    B("q_dh_therme", [((X + 0.8, 1.6, 0.95), (0.55, 0.35, 0.8))], M["q_weiss"], 0.03)
    ST["q_flamme"] = B("q_dh_flamme", [((X + 0.8 + dx, 1.41, 0.78), (0.05, 0.01, 0.12)) for dx in (-0.12, -0.04, 0.04, 0.12)], M["q_flamme"])
    ST["q_flamme_l"] = light("POINT", (X + 0.8, 1.2, 0.85), 0, (0.5, 0.65, 1.0))
    ANCH["therme"] = [Vector((X + 0.8, 1.4, 0.85))]
    B("q_dh_heizkoerper", [((X + 1.6 + 0.07 * k, 1.85, 2.15), (0.04, 0.08, 0.6)) for k in range(14)] + [((X - 1.8 + 0.07 * k, 1.85, 2.15), (0.04, 0.08, 0.6)) for k in range(10)], M["q_heiz"])
    # Wohnzimmer: Sofa, Lampe; Figur im Sessel
    B("q_dh_sofa", [((X - 1.2, 0.9, 1.85), (1.6, 0.7, 0.4)), ((X - 1.2, 1.2, 2.15), (1.6, 0.2, 0.5))], M["q_hose"], 0.05)
    ST["q_dh_raumlicht"] = light("POINT", (X, 0, 2.8), 60, (1.0, 0.7, 0.45))
    ST["q_dh_kellerlicht"] = light("POINT", (X, 0, 1.2), 25, (1.0, 0.75, 0.5))
    ANCH["haus_druck"] = [Vector((X - 1.0, -3.3, pz))]
    ANCH["dh_rohr"] = [Vector((X - 1.0, -4.6 + 0.1 * k, pz)) for k in range(36)] + [Vector((X - 1.0, -1.0, pz + 0.1 * k)) for k in range(11)]
    B("q_dh_baum", [((X + 6, -1, 1.2), (0.2, 0.2, 2.4))], M["q_wand"]); sphere("q_dh_krone", [((X + 6, -1, 3.0), 1.2)], M["q_gras"])
    B("q_dh_nachbar", [((X - 9, 0.5, 1.6), (5, 4, 3.2)), ((X + 10, 0.5, 1.6), (5, 4, 3.2))], M["q_ziegel"], 0.03)
    B("q_dh_nachbarwin", [((X - 9 + dx, -1.53, z), (0.8, 0.03, 0.8)) for dx in (-1.4, 1.4) for z in (0.8, 2.3)] + [((X + 10 + dx, -1.53, z), (0.8, 0.03, 0.8)) for dx in (-1.4, 1.4) for z in (0.8, 2.3)], M["q_win_warm"])
    B("q_dh_laterne", [((X - 4.5, -3.4, 2.0), (0.08, 0.08, 4.0)), ((X - 4.5, -3.4, 4.0), (0.3, 0.3, 0.1))], M["q_mast"])
    B("q_dh_laternel", [((X - 4.5, -3.4, 3.93), (0.24, 0.24, 0.04))], M["q_lampe"]); light("POINT", (X - 4.5, -3.4, 3.7), 180, (1.0, 0.68, 0.38))
    light("AREA", (X - 4, -12, 9), 1500, (0.55, 0.65, 1.0), 10)

    # ================= x=5200 Fernleitung + Verdichterstation (y+1000)
    mk = _mark()
    X = 5200
    B("q_fl_boden", [((X, 0, -0.05), (300, 300, 0.1))], M["q_gras"])
    route = [(X - 120, -90), (X - 60, -40), (X - 20, -8), (X, 0), (X + 6, 8)]
    pipes = []
    for (x1, y1), (x2, y2) in zip(route, route[1:]):
        L = math.hypot(x2 - x1, y2 - y1); n = int(L / 1.2)
        for k in range(n):
            u = k / n; pipes.append(((x1 + (x2 - x1) * u, y1 + (y2 - y1) * u, 0.9), 0.55))
    segs = []
    for (x1, y1), (x2, y2) in zip(route, route[1:]):
        L = math.hypot(x2 - x1, y2 - y1); segs.append((((x1 + x2) / 2, (y1 + y2) / 2, 0.9), 0.55, L + 0.6, ((x2 - x1) / L, (y2 - y1) / L, 0.0)))
    cyl("q_fl_rohr", segs, M["q_gelb"], 24)
    cyl("q_fl_flansch", [((c[0], c[1], 0.9), 0.62, 0.12, ((route[1][0] - route[0][0]), (route[1][1] - route[0][1]), 0.0)) for c, r in pipes[::8]], M["q_mast"], 24)
    B("q_fl_stuetzen", [((c[0], c[1], 0.3), (0.25, 0.25, 0.6)) for c, r in pipes[::4]], M["q_beton"])
    ANCH["fern_route"] = [Vector((c[0], c[1], 1.6)) for c, r in pipes]
    B("q_fl_halle", [((X + 10, 14, 4), (16, 9, 8)), ((X + 10, 14, 8.4), (16.4, 9.4, 0.8))], M["q_halle"], 0.05)
    B("q_fl_hallefen", [((X + 4 + 2.5 * k, 9.47, 5.5), (1.6, 0.05, 1.0)) for k in range(5)], M["q_fenster"])
    cyl("q_fl_kamine", [((X + 4 + 4 * k, 18, 11), 0.5, 6, "z") for k in range(4)], M["q_mast"], 16)
    cyl("q_fl_schieber", [((X + 2, 6, 1.6), 0.6, 0.15, "y"), ((X - 2, 2, 1.6), 0.6, 0.15, "y")], M["q_bake"], 20)
    B("q_fl_zaun", [((X + 10 + dx, 2, 1), (0.06, 0.06, 2)) for dx in range(-14, 16, 2)] + [((X + 11, 2, 1.8), (30, 0.04, 0.05))], M["q_mast"])
    for k, lx in enumerate((-6, 6, 18, 26)):
        B(f"q_fl_mast{k}", [((X + lx, 0, 4), (0.2, 0.2, 8))], M["q_mast"]); B(f"q_fl_mastl{k}", [((X + lx, 0, 8.05), (0.6, 0.6, 0.15))], M["q_lampe"])
        light("POINT", (X + lx, 0, 7.6), 2500, (1.0, 0.72, 0.42))
    light("AREA", (X - 40, -60, 50), 60000, (0.5, 0.6, 1.0), 50)
    ANCH["verdichter"] = [Vector((X + 10, 9.4, 6))]

    _shift(mk, 1000)
    # ================= x=5300 Speicher: Anlage oben + Untergrund-Querschnitt
    X = 5300
    B("q_sp_oben", [((X, 4, -0.05), (60, 8, 0.1))], M["q_gras"])
    # Querschnitt (Vorderseite y=0): Schichten
    B("q_sp_s1", [((X, 4, -0.6), (60, 8, 1.2))], M["q_erde"]); B("q_sp_s2", [((X, 4, -3.0), (60, 8, 3.6))], M["q_fels1"])
    B("q_sp_s3", [((X, 4, -9.0), (60, 8, 8.4))], M["q_fels2"]); B("q_sp_s4", [((X, 4, -14.5), (60, 8, 2.6))], M["q_fels1"])
    # Salzstock links (x=X-10): Dom aus Quadern
    salt = []
    for k in range(14):
        z = -15.5 + k; w = 7.5 - 0.04 * k * k
        salt.append(((X - 10, 3.99, z), (w, 8.04, 1.02)))
    B("q_sp_salz", salt, M["q_salz"])
    # Kaverne: dunkler Hohlraum (y vorne), Gas oben in 10 Scheiben
    KX, KZ0, KZ1 = X - 10, -12.5, -5.0
    cav, gasl = [], []
    for k in range(15):
        z = KZ0 + (KZ1 - KZ0) * (k + 0.5) / 15; w = 1.6 * math.sin(math.pi * (k + 0.5) / 15) ** 0.6 + 0.3
        cav.append(((KX, -0.02, z), (w, 0.08, (KZ1 - KZ0) / 15 + 0.01)))
        gasl.append(((KX, -0.07, z), (w * 0.92, 0.04, (KZ1 - KZ0) / 15 + 0.01)))
    B("q_sp_kav", cav, M["q_hohl"])
    ST["q_kav_gas"] = [B(f"q_sp_kavgas{k}", [gasl[k]], M["q_gas"]) for k in range(15)]
    ANCH["kaverne"] = [Vector((KX, -0.1, (KZ0 + KZ1) / 2))]
    ANCH["kav_quad"] = [Vector((KX - 1.1, -0.1, KZ1)), Vector((KX + 1.1, -0.1, KZ1)), Vector((KX + 1.1, -0.1, KZ0)), Vector((KX - 1.1, -0.1, KZ0))]
    # Fernsehturm-Vergleich (368 m vs 500 m Kaverne): Kaverne 7,5 hoch -> Turm 5,52
    TXX = KX + 3.2; th = 7.5 * 368 / 500
    tz0 = KZ0
    ST["q_turm"] = [B("q_sp_turm", [((TXX, -0.12, tz0 + th * 0.4), (0.09, 0.03, th * 0.8)), ((TXX, -0.12, tz0 + th * 0.9), (0.03, 0.03, th * 0.2))], M["q_turm"]),
                    sphere("q_sp_turmkugel", [((TXX, -0.12, tz0 + th * 0.68), 0.28)], M["q_turm"], 20, 10)]
    ANCH["turm"] = [Vector((TXX, -0.15, tz0 + th + 0.3))]
    # Porenspeicher rechts (x=X+10): Sandstein-Gewölbe mit Gasperlen
    PX = X + 10
    sand, perlen = [], [[] for _ in range(10)]
    for k in range(12):
        z = -11.5 + 0.5 * k; w = 14 - 0.09 * k * k
        sand.append(((PX, -0.01, z), (w, 0.06, 0.52)))
    B("q_sp_sand", sand, M["q_sand"])
    for _ in range(700):
        x = rnd.uniform(-7, 7); z = rnd.uniform(-11.7, -6.0)
        k = int((-6.0 - z) / ((-6.0 + 11.7) / 1) * 0)  # Platzhalter
        top = -11.5 + 0.5 * 11.5
        wz = -11.7 + 0.5 * max(0, min(11, int((z + 11.75) / 0.5)))
        half = (14 - 0.09 * (int((z + 11.75) / 0.5)) ** 2) / 2
        if abs(x) > half - 0.1: continue
        b = min(9, max(0, int((z + 11.7) / 5.7 * 10)))
        perlen[b].append(((PX + x, -0.07, z), (0.07, 0.03, 0.07)))
    ST["q_poren"] = [B(f"q_sp_perlen{b}", perlen[b] or [((PX, -0.07, -20), (0.01, 0.01, 0.01))], M["q_perle"]) for b in range(10)]
    ANCH["poren"] = [Vector((PX, -0.1, -8.5))]
    ANCH["poren_quad"] = [Vector((PX - 7, -0.1, -5.8)), Vector((PX + 7, -0.1, -5.8)), Vector((PX + 7, -0.1, -11.8)), Vector((PX - 7, -0.1, -11.8))]
    # Steigrohre + Anlage oben
    B("q_sp_bohr", [((KX, 2.0, (KZ1 + 0.5) / 2), (0.15, 0.15, -KZ1 + 0.5)), ((PX, 2.0, -3.0), (0.15, 0.15, 6.0))], M["q_mast"])
    ANCH["sp_steig_k"] = [Vector((KX, -0.1, KZ1 + 0.2 + 0.25 * k)) for k in range(21)]
    ANCH["sp_steig_p"] = [Vector((PX, -0.1, -6.0 + 0.25 * k)) for k in range(25)]
    B("q_sp_steigsicht", [((KX, -0.09, (KZ1 + 0.0) / 2), (0.1, 0.02, -KZ1)), ((PX, -0.09, -3.0), (0.1, 0.02, 6.0))], M["q_gelb"])
    tree = []
    for bx in (KX, PX, X - 3, X + 3):
        tree += [((bx, 2.0, 0.5), (0.5, 0.5, 1.0)), ((bx, 2.0, 1.1), (0.9, 0.2, 0.2)), ((bx, 2.0, 1.4), (0.3, 0.3, 0.5))]
    B("q_sp_koepfe", tree, M["q_bake"], 0.03)
    B("q_sp_gebaeude", [((X, 5.5, 1.5), (8, 3, 3)), ((X + 18, 5.5, 1.2), (5, 3, 2.4))], M["q_halle"], 0.05)
    B("q_sp_gebfen", [((X - 2.5 + 1.7 * k, 3.98, 2.0), (1.0, 0.05, 0.6)) for k in range(4)], M["q_fenster"])
    B("q_sp_rohre", [((X, 3.0, 0.6), (40, 0.25, 0.25)), ((X, 3.4, 0.6), (40, 0.25, 0.25))], M["q_gelb"])
    for k, lx in enumerate((-16, 0, 16)):
        B(f"q_sp_mast{k}", [((X + lx, 6.5, 3), (0.15, 0.15, 6))], M["q_mast"]); B(f"q_sp_mastl{k}", [((X + lx, 6.5, 6.05), (0.5, 0.5, 0.12))], M["q_lampe"])
        light("POINT", (X + lx, 6.0, 5.7), 900, (1.0, 0.72, 0.42))
    light("AREA", (X, -30, -6), 30000, (0.75, 0.8, 1.0), 40, (math.radians(90), 0, 0))
    light("AREA", (X, -20, 20), 8000, (0.5, 0.6, 1.0), 30)

    # ================= x=5400 Flüssiggas-Terminal (y-1000)
    mk = _mark()
    X = 5400
    B("q_lng_meer", [((X, -60, -0.05), (500, 200, 0.1))], M["q_meer"]); B("q_lng_land", [((X, 70, 0.6), (500, 60, 1.2))], M["q_gras"])
    B("q_lng_kai", [((X, 38, 0.8), (140, 6, 1.6))], M["q_beton"]); B("q_lng_steg", [((X, 30, 1.6), (6, 12, 0.4))], M["q_beton"])
    SXX, SYY = X, 18
    B("q_lng_rumpf", [((SXX, SYY, 3.0), (110, 16, 7.0))], M["q_schiff"], 0.4); B("q_lng_rumpfrot", [((SXX, SYY, 0.4), (110.2, 16.2, 1.0))], M["q_bake"])
    B("q_lng_aufbau", [((SXX - 48, SYY, 10), (10, 14, 8))], M["q_weiss"], 0.1); B("q_lng_aufbfen", [((SXX - 42.95, SYY + dy, 12), (0.05, 1.4, 1.0)) for dy in range(-5, 6, 2)], M["q_fenster"])
    sphere("q_lng_kugeln", [((SXX - 30 + 17 * k, SYY, 7.5), 6.8) for k in range(4)], M["q_kugel"], 40, 20)
    B("q_lng_arme", [((X + 4, 27, 6), (0.5, 0.5, 9)), ((X + 4, 24, 10.3), (0.5, 6, 0.5)), ((X - 4, 27, 6), (0.5, 0.5, 9)), ((X - 4, 24, 10.3), (0.5, 6, 0.5))], M["q_gelb"])
    cyl("q_lng_landrohr", [((X + 40, 34, 2.4), 0.8, 80, "x")], M["q_gelb"], 16)
    ANCH["lng_route"] = [Vector((X + 0.8 * k, 34, 3.4)) for k in range(100)]
    B("q_lng_lichter", [((SXX - 54 + 9 * k, SYY - 8.1, 6.8), (0.4, 0.1, 0.4)) for k in range(13)], M["q_lampe"])
    for k, lx in enumerate((-30, 0, 30)):
        B(f"q_lng_mast{k}", [((X + lx, 38, 8), (0.4, 0.4, 14))], M["q_mast"]); B(f"q_lng_mastl{k}", [((X + lx, 38, 15.1), (1.4, 1.4, 0.3))], M["q_lampe"])
        light("POINT", (X + lx, 34, 14), 30000, (1.0, 0.72, 0.42))
    B("q_lng_kuestenlichter", [((X + rnd.uniform(-240, 240), 95 + rnd.uniform(-5, 20), 1.6), (0.8, 0.8, 0.8)) for _ in range(160)], M["q_fenster"])
    light("AREA", (X - 60, -90, 70), 200000, (0.5, 0.6, 1.0), 80)
    ANCH["lng_schiff"] = [Vector((SXX, SYY, 12))]

    _shift(mk, -1000)
    # ================= x=5500 Glashütte innen
    X = 5500
    B("q_gl_boden", [((X, 0, -0.05), (30, 24, 0.1))], M["q_beton"]); B("q_gl_wand", [((X, 8, 5), (30, 0.3, 10)), ((X - 12, 0, 5), (0.3, 24, 10))], M["q_halle"])
    B("q_gl_wanne", [((X, 1.5, 0.9), (12, 4.6, 1.8))], M["q_feuerfest"], 0.05)
    B("q_gl_gewoelbe", [((X, 1.5, 2.3), (12.2, 4.8, 1.0))], M["q_feuerfest"], 0.2)
    ST["q_glut"] = B("q_gl_schmelze", [((X, 1.5, 1.82), (11.4, 4.0, 0.06))], M["q_glut"])
    B("q_gl_oeffnung", [((X - 5 + 2.5 * k, -0.82, 1.95), (0.8, 0.05, 0.35)) for k in range(5)], M["q_glut"])
    ST["q_glut_l"] = [light("POINT", (X - 4 + 4 * k, -0.6, 2.2), 0, (1.0, 0.45, 0.1)) for k in range(3)]
    cyl("q_gl_brenner", [((X - 6.4, 1.5 - 1.5 + 1.0 * k, 1.9), 0.12, 0.8, "x") for k in range(3)], M["q_schutz"], 12)
    B("q_gl_rohre", [((X, 6.8, 4.5), (28, 0.4, 0.4)), ((X, 6.2, 5.5), (28, 0.3, 0.3))], M["q_gelb"])
    ppl = []; person(ppl, X + 3, -2.6, 0.0, "stand", 0.3, 1.8); B("q_gl_arbeiter", ppl, [M["q_schutz"], M["q_schutz"], M["q_hose"]], 0.02)
    ANCH["glas"] = [Vector((X, 1.5, 2.0))]
    light("AREA", (X, -6, 8), 400, (0.55, 0.65, 1.0), 12)

    # ================= x=5600 Chemiewerk bei Nacht (y+2000)
    mk = _mark()
    X = 5600
    B("q_cw_boden", [((X, 0, -0.05), (300, 300, 0.1))], M["q_beton"])
    cyl("q_cw_kolonnen", [((X - 20 + 6 * k, 10 + 4 * (k % 2), 9 + 3 * (k % 3)), 1.2 + 0.3 * (k % 2), 18 + 6 * (k % 3), "z") for k in range(8)], M["q_schutz"], 20)
    cyl("q_cw_tanks", [((X - 30 + 9 * k, -12, 3), 3.5, 6, "z") for k in range(6)], M["q_weiss"], 32)
    rack = [((X, 2, 5), (70, 2, 0.3)), ((X, 2, 3), (70, 2, 0.3))] + [((X - 34 + 4 * k, 2, 2.5), (0.3, 2, 5)) for k in range(18)]
    B("q_cw_rohrbruecke", rack, M["q_mast"]); B("q_cw_rohre", [((X, 1.6 + 0.5 * k, 5.4), (70, 0.35, 0.35)) for k in range(3)], M["q_gelb"])
    wl = [((X - 20 + 6 * k + rnd.uniform(-1, 1), 8.6 + 4 * (k % 2), rnd.uniform(1, 25)), (0.3, 0.3, 0.3)) for k in range(8) for _ in range(12)]
    wl += [((X + rnd.uniform(-34, 34), 2, rnd.choice((5.3, 3.3))), (0.25, 0.25, 0.25)) for _ in range(60)]
    ST["q_werklicht"] = B("q_cw_lichter", wl, M["q_werklicht"])
    cyl("q_cw_fackel", [((X + 30, 20, 20), 0.6, 40, "z")], M["q_mast"], 12)
    ST["q_fackel"] = sphere("q_cw_flamme", [((X + 30, 20, 41.2), 1.3)], M["q_fackel"], 16, 8, (1, 1, 1.8))
    ST["q_werk_l"] = [light("POINT", (X - 15 + 15 * k, -2, 12), 0, (1.0, 0.72, 0.42)) for k in range(3)]
    light("AREA", (X - 40, -80, 60), 80000, (0.5, 0.6, 1.0), 60)
    ANCH["chemie"] = [Vector((X, 8, 12))]

    _shift(mk, 2000)
    # ================= x=5700 Schreibtisch mit Dokument
    X = 5700
    B("q_d_boden", [((X, 0, -0.05), (8, 8, 0.1))], M["q_hohl"]); B("q_d_wand", [((X, 1.6, 1.5), (8, 0.2, 3))], M["q_halle"])
    B("q_d_tisch", [((X, 0.2, 0.74), (1.8, 0.9, 0.05))] + [((X + sx, 0.2 + sy, 0.36), (0.05, 0.05, 0.72)) for sx in (-0.85, 0.85) for sy in (-0.4, 0.4)], M["q_tisch"], 0.01)
    B("q_d_papier", [((X, 0.05, 0.768), (0.42, 0.594, 0.004))], M["q_papier"])
    ANCH["gas_doc"] = [Vector((X - 0.21, 0.347, 0.771)), Vector((X + 0.21, 0.347, 0.771)), Vector((X + 0.21, -0.247, 0.771)), Vector((X - 0.21, -0.247, 0.771))]
    B("q_d_lampe", [((X + 0.65, 0.45, 0.95), (0.04, 0.04, 0.4)), ((X + 0.5, 0.3, 1.15), (0.3, 0.2, 0.08))], M["q_mast"])
    light("POINT", (X + 0.35, 0.2, 1.1), 40, (1.0, 0.75, 0.5))
    B("q_d_stapel", [((X - 0.6, 0.35, 0.77 + 0.012 * k), (0.4, 0.55, 0.01)) for k in range(6)], M["q_papier"])
    B("q_d_tasse", [((X + 0.45, -0.1, 0.81), (0.08, 0.08, 0.1))], M["q_weiss"])

    # ================= x=5800 Schule im Winter
    X = 5800
    B("q_su_boden", [((X, 0, -0.05), (80, 60, 0.1))], M["q_schnee"])
    B("q_su_schule", [((X, 6, 3), (18, 7, 6)), ((X, 6, 6.3), (18.4, 7.4, 0.6))], M["q_halle"], 0.05)
    sw = [((X - 7.5 + 1.9 * k, 2.47, z), (1.2, 0.05, 1.1)) for k in range(9) for z in (1.6, 4.2)]
    ST["q_su_win"] = B("q_su_fenster", sw, M["q_schule_win"]); B("q_su_fenster_dunkel", [((p[0][0], 2.49, p[0][2]), (1.22, 0.04, 1.12)) for p in sw], M["q_win_kalt"])
    B("q_su_tor", [((X, 2.46, 1.1), (2.0, 0.06, 2.2))], M["q_tuer"]); B("q_su_zaun", [((X - 12 + 1.0 * k, -4, 0.6), (0.06, 0.06, 1.2)) for k in range(25)] + [((X, -4, 1.1), (24, 0.04, 0.05))], M["q_mast"])
    for k, lx in enumerate((-8, 8)):
        B(f"q_su_lat{k}", [((X + lx, -3, 2.2), (0.1, 0.1, 4.4))], M["q_mast"]); B(f"q_su_latl{k}", [((X + lx, -3, 4.42), (0.3, 0.3, 0.05))], M["q_lampe"])
        light("POINT", (X + lx, -3, 4.1), 300, (1.0, 0.68, 0.38))
    light("AREA", (X, -20, 15), 3500, (0.55, 0.65, 1.0), 20)
    ANCH["schule"] = [Vector((X, 2.4, 3))]

    # ================= Karten-Pins + Leitungen (Modell-Karte bei y=200)
    P = ANCH.get("karte_P")
    if P:
        pins = {"norwegen": (5.0, 60.6), "nordsee": (3.5, 57.5), "emden": (7.2, 53.37), "rehden": (8.48, 52.61), "wilhelmshaven": (8.12, 53.52),
                "brunsbuettel": (9.14, 53.9), "mukran": (13.62, 54.5), "bonn": (7.1, 50.73), "ludwigshafen": (8.44, 49.48), "sheffield": (-1.47, 53.38),
                "sofia": (23.32, 42.7), "breitbrunn": (12.4, 47.88), "berlin": (13.4, 52.5), "niederlande": (5.5, 52.6), "belgien": (4.4, 50.85)}
        for nm, ll in pins.items(): ANCH[f"pin_{nm}"] = [Vector((*P(*ll), 0.35))]
        def line(name, pts, n=40):
            out = []
            for (a, b), (c, d) in zip(pts, pts[1:]):
                A, Bp = P(a, b), P(c, d)
                out += [Vector((A[0] + (Bp[0] - A[0]) * k / n, A[1] + (Bp[1] - A[1]) * k / n, 0.4)) for k in range(n)]
            ANCH[name] = out
        line("rt_norwegen", [(5.0, 60.6), (4.5, 58.0), (6.0, 55.0), (7.2, 53.37), (8.48, 52.61)])
        line("rt_nl", [(4.4, 52.0), (6.5, 52.3), (8.48, 52.61)])
        line("rt_be", [(3.2, 51.3), (6.1, 50.8), (8.0, 50.6)])
        line("rt_lng", [(8.12, 53.52), (8.48, 52.61)])
        line("rt_ukraine", [(30.5, 50.4), (28.0, 46.5), (25.0, 44.0), (23.32, 42.7)])


def state(stadt, st):
    S_ = stadt; ST, emit = S_.STATE_OBJ, S_.emit
    g = st.get
    if "q_flamme" not in ST: return
    def vis(key, on):
        v = ST[key]
        for o in (v if isinstance(v, list) else [v]): o.hide_render = not on
    # Sheffield
    emit("q_win_warm", 4.5 * g("sh_warm", 1.0)); emit("q_beacon", 12.0 * g("beacon", 1)); ST["q_beacon_l"].data.energy = 120 * g("beacon", 1)
    emit("q_win_mine", 4.5 * g("mine", 1))
    w = g("sh_wasser", 0.0)
    for k, o in enumerate(ST["q_qs_wasser"]): o.hide_render = not (k < round(w * 10))
    vis("q_qs_riss", w > 0)
    emit("q_gas", 6.0 * g("puls", 1.0) * (1 - 0.8 * w))
    vis("q_qs_gas", g("puls", 1.0) > 0)
    # Dein Haus
    f = g("flamme", 1)
    emit("q_flamme", 9.0 * f); ST["q_flamme_l"].data.energy = 15 * f
    cut = g("haus_cut", 0); vis("q_dh_front", not cut); vis("q_dh_frontwin", not cut); vis("q_dh_vorne", not cut)
    # Speicher
    fu = g("fuell", 0.5)
    n = len(ST["q_kav_gas"])
    for k, o in enumerate(ST["q_kav_gas"]): o.hide_render = not (k >= n - round(fu * n))
    for b, o in enumerate(ST["q_poren"]): o.hide_render = not (b >= 10 - round(fu * 10))
    emit("q_perle", 5.0)
    vis("q_turm", g("turm", 0))
    # Industrie
    gl = g("glut", 1.0); emit("q_glut", 8.0 * gl)
    for L in ST["q_glut_l"]: L.data.energy = 600 * gl
    wk = g("werk", 1.0); emit("q_werklicht", 9.0 * wk); emit("q_fackel", 14.0 * wk)
    for L in ST["q_werk_l"]: L.data.energy = 9000 * wk
    emit("q_schule_win", 4.0 * g("schule", 0))
    emit("q_ledrot", 8.0 * g("alarm_rot", 0))
