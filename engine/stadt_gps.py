"""Zusatz-Welt „GPS“ für die Unterbau-Modellstadt (Video 006). Laden mit stadt.py --extra gps.
Orte (Meter, nachts, orange = echtes Licht bzw. das Signal):
  x=3000 Weltall: Erdbogen mit Stadtlichtern, GPS-Satellit (Solarflügel, Antennen), weitere Satelliten, Umlaufbahn,
         Signal-Kegel zur Erde (Zustand sig), Querschnitt mit 3 Atomuhren (sat_cut)
  x=3100 Anflug bei Nacht: Linienflugzeug über dunklem Land, Ortslichter, Landebahn mit Anflugbefeuerung (turn = Umkehrkurve)
  x=3200 Cockpit von hinten: zwei Piloten (ohne Gesicht), Instrumente mit Displays (cp_disp_l, cp_disp_c), Landebahnlichter draußen
  x=3300 Deine Straße: Häuser, Mobilfunkmast mit kleiner GPS-Antenne, Technikschrank (schrank_cut zeigt die eigene Uhr), Rettungswagen
  x=3400 Rechenzentrum/Börse: Serverreihen mit Lämpchen, Zeitanzeige (srv_uhr), Atomuhr-Einschub
  x=3600 Frachtschiff auf dem Meer, Küste mit Flughafenlichtern; x=3660 Schiffsbrücke mit Kartenbildschirm (br_disp)
  x=3700 Umspannwerk (Licht bleibt an)
  x=3800 Langwellensender: Sendemasten mit roten Lichtern
  x=3900 Schreibtisch mit Dokument (g_doc)
  x=4000 kleiner Flughafen bei Nacht: Terminal, Landebahn, Kameramast (rwy = Bahnbefeuerung)
Zustände: sig, sat_cut, sats, turn, plane, rwy, cp_warn, schrank_cut, drift, rtw, blau, navi, srv_alarm, ship_lost, mine.
Figuren sind Modellbau-Figuren ohne Gesicht."""
import math, random
from mathutils import Vector

S = None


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


def sphere(name, c, r, m, seg=96, rings=48):
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=r)
    for v in bm.verts: v.co += Vector(c)
    o = S.mesh_obj(name, bm, m)
    for p in o.data.polygons: p.use_smooth = True
    return o


def earth_mat():
    """Nachtseite der Erde: dunkles Blau, Stadtlichter (orange) aus Rauschen, Ozean glatter."""
    m = S.mat("erde", (0.006, 0.012, 0.03, 1), rough=0.6)
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); n1 = nt.nodes.new("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value = 0.9; n1.inputs["Detail"].default_value = 6
    r1 = nt.nodes.new("ShaderNodeValToRGB"); r1.color_ramp.elements[0].position = 0.52; r1.color_ramp.elements[1].position = 0.56   # Land/Meer
    n2 = nt.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 60; n2.inputs["Detail"].default_value = 2
    r2 = nt.nodes.new("ShaderNodeValToRGB"); r2.color_ramp.elements[0].position = 0.62; r2.color_ramp.elements[1].position = 0.7    # Städte
    mul = nt.nodes.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; sc = nt.nodes.new("ShaderNodeMath"); sc.operation = "MULTIPLY"; sc.inputs[1].default_value = 6.0
    nt.links.new(tc.outputs["Object"], n1.inputs["Vector"]); nt.links.new(tc.outputs["Object"], n2.inputs["Vector"])
    nt.links.new(n1.outputs["Fac"], r1.inputs["Fac"]); nt.links.new(n2.outputs["Fac"], r2.inputs["Fac"])
    nt.links.new(r1.outputs["Color"], mul.inputs[0]); nt.links.new(r2.outputs["Color"], mul.inputs[1]); nt.links.new(mul.outputs[0], sc.inputs[0])
    nt.links.new(sc.outputs[0], b.inputs["Emission Strength"]); b.inputs["Emission Color"].default_value = (1.0, 0.55, 0.2, 1)
    S.M["erde_emit_node"] = sc
    return m


def lattice_mast(name, x, y, h, w, m):
    """Gittermast (Langwelle): vier Eckstiele + Querstreben."""
    it = []
    for sx in (-1, 1):
        for sy in (-1, 1): it.append(((x + sx * w / 2, y + sy * w / 2, h / 2), (0.08, 0.08, h)))
    k = 0
    z = 1.0
    while z < h:
        it.append(((x, y - w / 2, z), (w, 0.05, 0.05))); it.append(((x, y + w / 2, z), (w, 0.05, 0.05)))
        it.append(((x - w / 2, y, z), (0.05, w, 0.05))); it.append(((x + w / 2, y, z), (0.05, w, 0.05))); z += 3.0; k += 1
    return B(name, it, m)


_SEC = {"objs": None, "anch": None, "dy": 0.0}


def _sec(dy):
    """Objekte/Anker, die seit dem letzten Aufruf entstanden sind, um die vorige Verschiebung dy versetzen; neue Verschiebung merken."""
    import bpy
    if _SEC["objs"] is not None and _SEC["dy"]:
        d = _SEC["dy"]
        for o in bpy.data.objects:
            if o.name not in _SEC["objs"]: o.location.y += d
        for k, v in S.ANCH.items():
            if k not in _SEC["anch"] and isinstance(v, list): S.ANCH[k] = [Vector((p.x, p.y + d, p.z)) for p in v]
    _SEC["objs"] = set(o.name for o in bpy.data.objects); _SEC["anch"] = set(S.ANCH.keys()); _SEC["dy"] = dy


def build(stadt):
    global S
    S = stadt; M, mat, ANCH, ST = S.M, S.mat, S.ANCH, S.STATE_OBJ
    import bpy
    from stadt_notruf import person
    mat("g_gold", (0.75, 0.52, 0.18, 1), rough=0.35, metal=0.9); mat("g_panel", (0.03, 0.05, 0.12, 1), rough=0.25, metal=0.4)
    mat("g_panel_rahmen", (0.55, 0.56, 0.6, 1), rough=0.3, metal=0.8); mat("g_weiss", (0.75, 0.76, 0.78, 1), rough=0.5)
    mat("g_signal", (1.0, 0.45, 0.1, 1), 0.0); mat("g_uhr", (1.0, 0.5, 0.15, 1), 0.0); mat("g_bahn", (1.0, 0.5, 0.15, 1), 1.2)
    mat("g_stern", (0.85, 0.9, 1.0, 1), 6.0); mat("g_atmo", (0.15, 0.35, 0.9, 1), 0.0)
    mat("g_rumpf", (0.72, 0.74, 0.77, 1), rough=0.35, metal=0.3); mat("g_fenster", (1.0, 0.8, 0.55, 1), 3.0)
    mat("g_navrot", (1.0, 0.05, 0.03, 1), 25.0); mat("g_navgruen", (0.1, 1.0, 0.25, 1), 25.0); mat("g_weisslicht", (1.0, 0.95, 0.85, 1), 18.0)
    mat("g_boden", (0.012, 0.016, 0.02, 1), rough=1.0); mat("g_ortlicht", (1.0, 0.6, 0.25, 1), 8.0); mat("g_rwy", (1.0, 0.85, 0.6, 1), 0.0)
    mat("g_asphalt", (0.04, 0.04, 0.045, 1), rough=0.8); mat("g_cockpit", (0.06, 0.065, 0.075, 1), rough=0.6); mat("g_disp", (0.02, 0.03, 0.05, 1), rough=0.2)
    mat("g_sitz", (0.08, 0.08, 0.09, 1), rough=0.8); mat("g_hemd", (0.82, 0.84, 0.88, 1)); mat("g_haar", (0.1, 0.08, 0.06, 1)); mat("g_hose", (0.06, 0.07, 0.1, 1))
    mat("g_warn", (1.0, 0.55, 0.05, 1), 0.0); mat("g_mast", (0.55, 0.57, 0.6, 1), rough=0.4, metal=0.7); mat("g_antenne", (0.85, 0.86, 0.87, 1), rough=0.5)
    mat("g_schrank", (0.42, 0.44, 0.46, 1), rough=0.5, metal=0.3); mat("g_led", (0.2, 1.0, 0.35, 1), 6.0); mat("g_ledrot", (1.0, 0.1, 0.05, 1), 0.0)
    mat("g_haus", (0.16, 0.18, 0.22, 1), rough=0.8); mat("g_dach", (0.2, 0.12, 0.1, 1), rough=0.8); mat("g_win", (1.0, 0.62, 0.3, 1), 4.0)
    mat("g_win_mine", (1.0, 0.55, 0.2, 1), 0.0); mat("g_rtw", (0.92, 0.92, 0.9, 1), rough=0.4); mat("g_rtw_rot", (0.85, 0.12, 0.06, 1)); mat("g_blau", (0.1, 0.3, 1.0, 1), 0.0)
    mat("g_server", (0.05, 0.055, 0.065, 1), rough=0.4, metal=0.5); mat("g_srvled", (0.3, 0.7, 1.0, 1), 5.0); mat("g_srvled2", (1.0, 0.55, 0.15, 1), 5.0)
    mat("g_wasser", (0.01, 0.02, 0.035, 1), rough=0.12); mat("g_schiff", (0.12, 0.13, 0.16, 1), rough=0.5); mat("g_cont1", (0.5, 0.15, 0.08, 1)); mat("g_cont2", (0.1, 0.22, 0.35, 1))
    mat("g_trafo", (0.25, 0.3, 0.28, 1), rough=0.5, metal=0.4); mat("g_beton", (0.22, 0.22, 0.23, 1), rough=0.9); mat("g_tisch", (0.3, 0.2, 0.12, 1), rough=0.5)
    mat("g_papier", (0.92, 0.91, 0.87, 1), 0.0); mat("g_lampe", (1.0, 0.8, 0.5, 1), 10.0); mat("g_gras", (0.02, 0.035, 0.025, 1), rough=1.0)
    rnd = random.Random(6)

    _sec(0)
    # ================= x=3000 Weltall
    X = 3000
    earth_mat(); sphere("g_erde", (X, 0, -64), 60, M["erde"])
    sphere("g_atmo", (X, 0, -64), 60.6, M["g_atmo"], 96, 48)
    a = M["g_atmo"].node_tree.nodes["Principled BSDF"]
    for key in ("Transmission Weight", "Transmission"):
        if key in a.inputs: a.inputs[key].default_value = 0.0
    a.inputs["Alpha"].default_value = 0.12
    a.inputs["Emission Strength"].default_value = 0.35
    st = []
    for _ in range(900):
        th = rnd.uniform(0, 2 * math.pi); ph = rnd.uniform(-0.15, 1.25); r = 230
        st.append(((X + r * math.cos(ph) * math.cos(th), r * math.cos(ph) * math.sin(th), -30 + r * math.sin(ph)), (0.25, 0.25, 0.25)))
    B("g_sterne", st, M["g_stern"])
    # Satellit (GPS-III-artig): Körper, zwei Solarflügel, Antennenfeld nach unten (zur Erde), orange Uhr-Licht innen
    SX, SY, SZ = X, 0, 12
    ST["g_sat_huelle"] = B("g_sat_huelle", [((SX, SY + 0.78, SZ), (1.6, 0.04, 2.0)), ((SX - 0.78, SY, SZ), (0.04, 1.6, 2.0)), ((SX + 0.78, SY, SZ), (0.04, 1.6, 2.0)), ((SX, SY, SZ + 0.98), (1.6, 1.6, 0.04))], M["g_gold"], 0.01)
    B("g_sat_boden", [((SX, SY, SZ - 1.08), (1.5, 1.5, 0.16))], M["g_weiss"])
    cyl("g_sat_ant", [((SX + dx, SY + dy, SZ - 1.3), 0.12, 0.3, "z") for dx in (-0.45, 0, 0.45) for dy in (-0.45, 0, 0.45)], M["g_antenne"], 16)
    for sgn in (-1, 1):
        B(f"g_sat_arm{sgn}", [((SX + sgn * 1.6, SY, SZ), (1.6, 0.12, 0.12))], M["g_panel_rahmen"])
        B(f"g_sat_fl{sgn}", [((SX + sgn * (2.6 + 1.9 * k), SY, SZ), (1.8, 0.04, 2.6)) for k in range(3)], M["g_panel"])
        B(f"g_sat_fr{sgn}", [((SX + sgn * (2.6 + 1.9 * k), SY, SZ + dz), (1.82, 0.06, 0.05)) for k in range(3) for dz in (-1.3, 0, 1.3)], M["g_panel_rahmen"])
    # Querschnitt: Innenleben mit 3 Atomuhren (orange)
    ST["g_sat_innen"] = [B("g_sat_uhren", [((SX - 0.45 + 0.45 * k, SY - 0.2, SZ + 0.1), (0.32, 0.5, 0.5)) for k in range(3)], M["g_uhr"], 0.03),
                         B("g_sat_innenteile", [((SX, SY + 0.4, SZ - 0.5), (1.3, 0.4, 0.5)), ((SX, SY + 0.4, SZ + 0.6), (1.3, 0.4, 0.4))], M["g_server"], 0.02)]
    ST["g_sat_cutwall"] = B("g_sat_cutwall", [((SX, SY - 0.78, SZ), (1.6, 0.04, 2.0))], M["g_gold"], 0.01)
    bpy.ops.object.light_add(type="POINT", location=(SX, SY - 1.2, SZ + 0.2)); L = bpy.context.object; L.data.energy = 0; L.data.color = (1.0, 0.55, 0.2); ST["g_sat_innenlicht"] = L
    ANCH["sat_body"] = [Vector((SX, SY, SZ))]; ANCH["sat_uhren"] = [Vector((SX, SY - 0.6, SZ + 0.1))]
    # Signal-Kegel zur Erde
    sig = []
    for k in range(9):
        ang = k / 9 * 2 * math.pi; e = Vector((SX + 9 * math.cos(ang), SY + 9 * math.sin(ang), -4.6)); s0 = Vector((SX, SY, SZ - 1.4)); d = e - s0
        sig.append(((s0 + e) / 2, 0.025, d.length, d))
    ST["g_sig"] = cyl("g_sig", sig, M["g_signal"], 8)
    # weitere Satelliten in der Ferne + Umlaufbahn
    sats = []; orbit = []
    for k in range(7):
        ang = math.radians(-60 + k * 20); R = 44
        p = Vector((X + R * math.sin(ang) * 1.3, 30 + R * math.cos(ang) * 0.5, 14 + 8 * math.sin(ang * 0.7)))
        sats += [((p.x, p.y, p.z), (0.5, 0.5, 0.6), 0), ((p.x - 1.2, p.y, p.z), (1.6, 0.03, 0.8), 1), ((p.x + 1.2, p.y, p.z), (1.6, 0.03, 0.8), 1)]
    ST["g_sats"] = B("g_sats", sats, [M["g_gold"], M["g_panel"]])
    pts = [(X + 60 * math.sin(t / 80 * 2 * math.pi) * 1.0, 24 + 60 * math.cos(t / 80 * 2 * math.pi) * 0.45, 12 + 3 * math.sin(t / 80 * 2 * math.pi)) for t in range(81)]
    ST["g_bahn"] = S.curve("g_bahn", pts, 0.05, M["g_bahn"])
    ANCH["orbit"] = [Vector(p) for p in pts]
    bpy.ops.object.light_add(type="SUN", rotation=(math.radians(70), 0, math.radians(110))); L = bpy.context.object; L.data.energy = 0.0; ST["g_space_sun"] = L
    bpy.ops.object.light_add(type="AREA", location=(X + 8, -10, 20), rotation=(math.radians(50), 0, math.radians(30))); L = bpy.context.object; L.data.energy = 3000; L.data.size = 6; L.data.color = (1.0, 0.95, 0.9)

    _sec(3000)
    # ================= x=3100 Anflug bei Nacht (Flugzeug in Weltkoordinaten, Länge ~38 m)
    X = 3100
    B("g_land", [((X, 150, -0.1), (900, 900, 0.2))], M["g_boden"])
    ol = []
    for _ in range(700):
        cx, cy = rnd.choice([(X - 80, 120), (X + 120, 260), (X - 160, 330), (X + 40, -60), (X + 200, 80)])
        ol.append(((cx + rnd.gauss(0, 30), cy + rnd.gauss(0, 30), 0.3), (0.6, 0.6, 0.6)))
    for _ in range(250): ol.append(((X + rnd.uniform(-400, 400), rnd.uniform(-300, 600), 0.3), (0.5, 0.5, 0.5)))
    B("g_ortlichter", ol, M["g_ortlicht"])
    RY0 = 230
    B("g_rwy_asph", [((X, RY0 + 75, 0.02), (45, 150, 0.05))], M["g_asphalt"])
    rw = [((X + sx, RY0 + 6 * k, 0.15), (0.6, 0.6, 0.3)) for k in range(26) for sx in (-21, 21)] + [((X + sx, RY0 - 4 - 6 * k, 0.4), (0.8, 0.8, 0.5)) for k in range(14) for sx in (-6, 0, 6)]
    ST["g_rwy"] = B("g_rwylichter", rw, M["g_rwy"])
    ANCH["rwy"] = [Vector((X, RY0, 0.2))]
    PX, PY, PZ = X, 0, 60

    def plane(name, px, py, pz, m_body):
        it = [cyl(f"{name}_rumpf", [((px, py, pz), 2.0, 34, "y")], m_body, 28),
              cyl(f"{name}_nase", [((px, py + 17.8, pz - 0.2), 1.5, 1.6, "y")], m_body, 28),
              B(f"{name}_fl", [((px - 9, py + 1, pz - 0.8), (16, 4.0, 0.35)), ((px + 9, py + 1, pz - 0.8), (16, 4.0, 0.35))], m_body, 0.1),
              B(f"{name}_hl", [((px, py - 15.5, pz + 0.6), (10, 2.0, 0.25)), ((px, py - 16, pz + 3.4), (0.35, 3.0, 5.5))], m_body, 0.05),
              cyl(f"{name}_tw", [((px + sx, py + 2.5, pz - 1.8), 1.0, 4.5, "y") for sx in (-6, 6)], M["g_cockpit"], 20),
              B(f"{name}_fen", [((px + sx, py - 12 + 1.1 * k, pz + 0.55), (0.06, 0.45, 0.5)) for k in range(24) for sx in (-1.99, 1.99)], M["g_fenster"]),
              B(f"{name}_navr", [((px - 17, py + 1.2, pz - 0.75), (0.4, 0.4, 0.3))], M["g_navrot"]), B(f"{name}_navg", [((px + 17, py + 1.2, pz - 0.75), (0.4, 0.4, 0.3))], M["g_navgruen"]),
              B(f"{name}_ll", [((px + sx, py + 3.2, pz - 1.0), (0.4, 0.2, 0.25)) for sx in (-3, 3)], M["g_weisslicht"])]
        return it
    ST["g_plane"] = plane("g_pl", PX, PY, PZ, M["g_rumpf"])
    bpy.ops.object.light_add(type="SPOT", location=(PX, PY + 4, PZ - 1.3), rotation=(math.radians(-60), 0, 0)); L = bpy.context.object; L.data.energy = 80000; L.data.spot_size = math.radians(30); L.data.color = (1, 0.95, 0.85); ST["g_pl_spot"] = L
    ANCH["plane"] = [Vector((PX, PY, PZ))]
    bpy.ops.object.light_add(type="AREA", location=(PX + 25, PY - 20, PZ + 25)); L = bpy.context.object; L.data.energy = 60000; L.data.size = 30; L.data.color = (0.55, 0.65, 1.0)

    _sec(1500)
    # ================= x=3200 Cockpit von hinten
    X = 3200
    B("g_cp_boden", [((X, 0, 0), (3.6, 4, 0.05))], M["g_cockpit"]); B("g_cp_decke", [((X, 0.3, 2.1), (3.6, 3.2, 0.05))], M["g_cockpit"])
    B("g_cp_wand", [((X + sx, 0, 1.05), (0.05, 4, 2.1)) for sx in (-1.8, 1.8)], M["g_cockpit"])
    B("g_cp_panel", [((X, 1.25, 0.75), (3.2, 0.5, 0.5)), ((X, 1.45, 1.05), (3.2, 0.12, 0.2)), ((X, 0.55, 0.3), (0.45, 0.7, 0.4))], M["g_cockpit"], 0.02)
    B("g_cp_rahmen", [((X + sx, 1.6, 1.55), (0.12, 0.12, 0.9)) for sx in (-1.6, -0.55, 0.55, 1.6)] + [((X, 1.6, 2.02), (3.4, 0.12, 0.08)), ((X, 1.6, 1.12), (3.4, 0.12, 0.06))], M["g_cockpit"])
    dsp = []
    for name, cx in (("cp_disp_l", -1.05), ("cp_disp_c", -0.32), ("cp_disp_c2", 0.32), ("cp_disp_r", 1.05)):
        dsp.append(((X + cx, 1.0, 0.85), (0.5, 0.04, 0.38)))
        ANCH[name] = [Vector((X + cx - 0.24, 0.975, 1.03)), Vector((X + cx + 0.24, 0.975, 1.03)), Vector((X + cx + 0.24, 0.975, 0.67)), Vector((X + cx - 0.24, 0.975, 0.67))]
    B("g_cp_disp", dsp, M["g_disp"])
    ST["g_cp_warn"] = B("g_cp_warnl", [((X + sx, 1.36, 1.19), (0.12, 0.03, 0.05)) for sx in (-0.5, 0.5)], M["g_warn"])
    ppl = []; person(ppl, X - 0.75, -0.1, 0.45, "sit", 0.0, 1.75); person(ppl, X + 0.75, -0.1, 0.45, "sit", 0.0, 1.75)
    B("g_cp_piloten", ppl, [M["g_hemd"], M["g_haar"], M["g_hose"]], 0.03)
    B("g_cp_sitze", [((X + sx, -0.45, 0.75), (0.6, 0.15, 0.8)) for sx in (-0.75, 0.75)] + [((X + sx, -0.2, 0.4), (0.6, 0.6, 0.15)) for sx in (-0.75, 0.75)], M["g_sitz"], 0.04)
    out = [((X + rnd.uniform(-60, 60), 80 + rnd.uniform(0, 200), -8 + rnd.uniform(-1, 0)), (0.2, 0.2, 0.2)) for _ in range(500)]
    B("g_cp_draussen", out, M["g_ortlicht"])
    ST["g_cp_rwy"] = B("g_cp_rwy", [((X + sx, 120 + 5 * k, -7.5), (0.25, 0.25, 0.25)) for k in range(30) for sx in (-4, 4)], M["g_rwy"])
    bpy.ops.object.light_add(type="POINT", location=(X, 0.6, 1.6)); L = bpy.context.object; L.data.energy = 18; L.data.color = (0.6, 0.75, 1.0)
    bpy.ops.object.light_add(type="AREA", location=(X, 0.9, 1.3), rotation=(math.radians(90), 0, 0)); L = bpy.context.object; L.data.energy = 25; L.data.size = 2.5; L.data.color = (0.5, 0.65, 1.0)

    _sec(0)
    # ================= x=3300 Deine Straße mit Mobilfunkmast
    X = 3300
    B("g_str_boden", [((X, 0, -0.05), (80, 60, 0.1))], M["g_gras"]); B("g_str", [((X, -4, 0.0), (80, 7, 0.04))], M["g_asphalt"])
    B("g_geh", [((X, sy, 0.05), (80, 2.0, 0.1)) for sy in (-8.5, 0.5)], M["g_beton"])
    hs = []; wins = []; minew = []
    for k, (hx, hy, w, d, h) in enumerate([(-22, 6, 8, 7, 7), (-12, 7, 7, 8, 9), (12, 6.5, 8, 7, 7.5), (22, 7, 7, 7, 6.5), (-16, -16, 8, 7, 8), (2, -16, 9, 8, 7), (18, -16, 8, 7, 9)]):
        hs.append(((X + hx, hy, h / 2), (w, d, h)))
        for fz in range(1, int(h / 2.8) + 1):
            for fx in range(-1, 2):
                pos = ((X + hx + fx * w / 3.2, hy - d / 2 - 0.03 if hy > 0 else hy + d / 2 + 0.03, fz * 2.6 - 0.6), (1.1, 0.06, 1.2))
                if k == 1 and fz == 1 and fx == 0: minew.append(pos)
                elif rnd.random() < 0.55: wins.append(pos)
    B("g_haeuser", hs, M["g_haus"], 0.05); B("g_win", wins, M["g_win"]); ST["g_mine"] = B("g_win_mine", minew, M["g_win_mine"])
    B("g_daecher", [((X + hx, hy, h + 0.4), (w + 0.4, d + 0.4, 0.8)) for hx, hy, w, d, h in [(-22, 6, 8, 7, 7), (-12, 7, 7, 8, 9), (12, 6.5, 8, 7, 7.5), (22, 7, 7, 7, 6.5), (-16, -16, 8, 7, 8), (2, -16, 9, 8, 7), (18, -16, 8, 7, 9)]], M["g_dach"])
    ANCH["haus_mine"] = [Vector((X - 12, 2.9, 2.0))]
    # Mast (Monopol 24 m), Antennen oben, Zaun, Technikschrank mit GPS-Antenne
    MX, MY = X + 2, 6
    cyl("g_mast", [((MX, MY, 12), 0.35, 24, "z")], M["g_mast"], 24)
    B("g_mast_ant", [((MX + 0.9 * math.cos(a_), MY + 0.9 * math.sin(a_), 22.5), (0.35, 0.35, 2.6)) for a_ in (0, 2.1, 4.2)], M["g_antenne"], 0.05)
    B("g_mast_arm", [((MX, MY, 22.5), (2.0, 2.0, 0.12))], M["g_mast"])
    ST["g_mast_led"] = B("g_mast_led", [((MX, MY, 24.2), (0.25, 0.25, 0.25))], M["g_navrot"])
    B("g_zaun", [((MX + 0.7 * k - 3.5, MY + sy, 0.9), (0.05, 0.05, 1.8)) for k in range(11) for sy in (-3, 3)] + [((MX + sx, MY + 0.75 * k - 3, 0.9), (0.05, 0.05, 1.8)) for k in range(9) for sx in (-3.5, 3.5)]
      + [((MX, MY + sy, z_), (7, 0.03, 0.03)) for sy in (-3, 3) for z_ in (0.3, 1.75)] + [((MX + sx, MY, z_), (0.03, 6, 0.03)) for sx in (-3.5, 3.5) for z_ in (0.3, 1.75)], M["g_mast"])
    SCX, SCY = MX - 1.6, MY - 1.6
    B("g_schrank_seiten", [((SCX, SCY + 0.4, 1.0), (1.6, 0.06, 2.0)), ((SCX - 0.78, SCY, 1.0), (0.06, 0.8, 2.0)), ((SCX + 0.78, SCY, 1.0), (0.06, 0.8, 2.0)), ((SCX, SCY, 2.02), (1.62, 0.84, 0.06))], M["g_schrank"], 0.02)
    ST["g_schrank_tuer"] = B("g_schrank_tuer", [((SCX, SCY - 0.4, 1.0), (1.6, 0.05, 2.0))], M["g_schrank"], 0.02)
    # GPS-Antenne: kleiner weißer Pilz auf dem Schrank
    cyl("g_gpsant_stiel", [((SCX + 0.5, SCY, 2.2), 0.03, 0.35, "z")], M["g_mast"], 12)
    cyl("g_gpsant", [((SCX + 0.5, SCY, 2.42), 0.09, 0.12, "z")], M["g_antenne"], 24)
    ANCH["gps_ant"] = [Vector((SCX + 0.5, SCY, 2.45))]
    ST["g_schrank_innen"] = [B("g_schrank_racks", [((SCX, SCY + 0.05, 0.35 + 0.32 * k), (1.4, 0.6, 0.26)) for k in range(5)], M["g_server"], 0.01),
                             B("g_schrank_leds", [((SCX - 0.6 + 0.08 * j, SCY - 0.26, 0.35 + 0.32 * k), (0.03, 0.01, 0.03)) for k in range(5) for j in range(8) if (j + k) % 3], M["g_led"])]
    ST["g_schrank_uhr"] = B("g_schrank_uhr", [((SCX, SCY - 0.26, 1.85), (0.8, 0.02, 0.2))], M["g_uhr"])
    ST["g_schrank_rot"] = B("g_schrank_rot", [((SCX + 0.55, SCY - 0.27, 1.85), (0.08, 0.02, 0.08))], M["g_ledrot"])
    ANCH["schrank_uhr"] = [Vector((SCX - 0.4, SCY - 0.28, 1.95)), Vector((SCX + 0.4, SCY - 0.28, 1.95)), Vector((SCX + 0.4, SCY - 0.28, 1.75)), Vector((SCX - 0.4, SCY - 0.28, 1.75))]
    bpy.ops.object.light_add(type="POINT", location=(SCX, SCY - 0.8, 1.5)); L = bpy.context.object; L.data.energy = 0; L.data.color = (1.0, 0.7, 0.45); ST["g_schrank_licht"] = L
    # Laternen
    for k, lx in enumerate((-26, -8, 8, 26)):
        B(f"g_lat{k}", [((X + lx, -0.9, 2.5), (0.15, 0.15, 5.0)), ((X + lx, -1.4, 5.0), (0.4, 1.2, 0.12))], M["g_mast"]); B(f"g_latk{k}", [((X + lx, -1.8, 4.92), (0.35, 0.35, 0.05))], M["g_lampe"])
        bpy.ops.object.light_add(type="POINT", location=(X + lx, -2.0, 4.6)); L = bpy.context.object; L.data.energy = 900; L.data.color = (1.0, 0.72, 0.42)
    # Rettungswagen (Straße), Auto mit Navi
    RX, RY = X - 6, -5.5
    ST["g_rtw"] = [B("g_rtw_body", [((RX, RY, 1.35), (6.0, 2.3, 2.5)), ((RX + 3.6, RY, 1.0), (1.6, 2.2, 1.8))], M["g_rtw"], 0.08),
                   B("g_rtw_streifen", [((RX + 0.6, RY, 1.1), (7.0, 2.32, 0.3))], M["g_rtw_rot"]),
                   B("g_rtw_raeder", [((RX + sx, RY + sy, 0.4), (0.8, 0.3, 0.8)) for sx in (-1.8, 3.0) for sy in (-1.05, 1.05)], M["g_cockpit"]),
                   B("g_rtw_blau", [((RX + 4.2, RY + sy, 2.0), (0.3, 0.4, 0.18)) for sy in (-0.7, 0.7)] + [((RX - 2.9, RY + sy, 2.7), (0.2, 0.3, 0.15)) for sy in (-0.9, 0.9)], M["g_blau"])]
    bpy.ops.object.light_add(type="POINT", location=(RX + 4.4, RY, 2.4)); L = bpy.context.object; L.data.energy = 0; L.data.color = (0.15, 0.35, 1.0); ST["g_blaulicht"] = L
    ANCH["rtw"] = [Vector((RX, RY, 1.5))]
    CX, CY = X + 12, -2.5
    B("g_auto", [((CX, CY, 0.6), (4.2, 1.8, 0.8)), ((CX - 0.3, CY, 1.25), (2.4, 1.6, 0.6))], M["g_rtw_rot"], 0.1)
    B("g_auto_hl", [((CX + 2.12, CY + sy, 0.65), (0.05, 0.3, 0.15)) for sy in (-0.6, 0.6)], M["g_weisslicht"])
    # weitere Masten in der Ferne (rote Lichter)
    far = []
    for k in range(6):
        fx_, fy_ = X + rnd.uniform(-60, 60), rnd.uniform(25, 60); far.append(((fx_, fy_, 11), (0.4, 0.4, 22)))
    B("g_ferne_masten", far, M["g_mast"]); B("g_ferne_led", [((p[0][0], p[0][1], 22.3), (0.35, 0.35, 0.35)) for p in far], M["g_navrot"])
    ANCH["masten_fern"] = [Vector((p[0][0], p[0][1], 22.3)) for p in far]

    _sec(0)
    # ================= x=3400 Rechenzentrum / Börse
    X = 3400
    B("g_rz_boden", [((X, 0, -0.05), (10, 24, 0.1))], M["g_beton"]); B("g_rz_decke", [((X, 0, 3.2), (10, 24, 0.1))], M["g_cockpit"])
    B("g_rz_wand", [((X, 11, 1.6), (10, 0.1, 3.2))], M["g_cockpit"])
    racks = []; leds = []; leds2 = []
    for sx in (-1.3, 1.3):
        for k in range(14):
            ry = -9 + 1.3 * k; racks.append(((X + sx, ry, 1.05), (0.9, 1.2, 2.1)))
            for j in range(22):
                lz = 0.2 + j * 0.085
                if rnd.random() < 0.6: (leds2 if rnd.random() < 0.12 else leds).append(((X + sx - 0.46 * (1 if sx > 0 else -1), ry + rnd.uniform(-0.45, 0.45), lz), (0.02, 0.05, 0.015)))
    B("g_racks", racks, M["g_server"], 0.01); B("g_rz_led", leds, M["g_srvled"]); B("g_rz_led2", leds2, M["g_srvled2"])
    B("g_rz_lampen", [((X, -9 + 3 * k, 3.12), (0.25, 2.4, 0.05)) for k in range(7)], M["deckenl"] if "deckenl" in M else M["g_lampe"])
    B("g_rz_uhr_rahmen", [((X, 10.9, 2.3), (3.0, 0.1, 0.9))], M["g_server"])
    ANCH["srv_uhr"] = [Vector((X - 1.4, 10.84, 2.72)), Vector((X + 1.4, 10.84, 2.72)), Vector((X + 1.4, 10.84, 1.88)), Vector((X - 1.4, 10.84, 1.88))]
    B("g_rz_atom", [((X + 1.3, -9.62, 1.2), (0.7, 0.02, 0.18))], M["g_uhr"]); ANCH["atomuhr"] = [Vector((X + 1.3, -9.65, 1.2))]
    ST["g_rz_alarm"] = B("g_rz_alarm", [((X, -9 + 3 * k, 3.0), (0.12, 0.12, 0.12)) for k in range(7)], M["g_ledrot"])
    bpy.ops.object.light_add(type="AREA", location=(X, 0, 3.0), rotation=(0, 0, 0)); L = bpy.context.object; L.data.energy = 300; L.data.size = 6; L.data.color = (0.6, 0.72, 1.0)

    _sec(-3000)
    # ================= x=3600 Frachtschiff auf dem Meer
    X = 3600
    B("g_meer", [((X, 0, -0.05), (900, 900, 0.1))], M["g_wasser"])
    hull = [((X, 0, 2.5), (14, 90, 6)), ((X, 47, 3.0), (10, 6, 5))]
    B("g_rumpf_s", hull, M["g_schiff"], 0.3); B("g_rumpf_rot", [((X, 0, 0.2), (14.1, 90.1, 1.0))], M["g_rtw_rot"])
    cont = [((X - 5 + 2.5 * cx, -36 + 6.2 * cy, 6.6 + 2.6 * cz), (2.4, 6.0, 2.5), (cx + cy + cz) % 2) for cx in range(5) for cy in range(11) for cz in range(rnd.randint(1, 3))]
    B("g_container", cont, [M["g_cont1"], M["g_cont2"]])
    B("g_bruecke_s", [((X, -40, 10), (13, 6, 9))], M["g_weiss"], 0.1); B("g_bruecke_fen", [((X + dx, -36.97, 13.0), (1.6, 0.05, 1.0)) for dx in (-4.5, -2.25, 0, 2.25, 4.5)], M["g_fenster"])
    B("g_schiff_navl", [((X - 7.2, -40, 13.5), (0.3, 0.3, 0.3))], M["g_navrot"]); B("g_schiff_navg", [((X + 7.2, -40, 13.5), (0.3, 0.3, 0.3))], M["g_navgruen"])
    B("g_schiff_top", [((X, -40, 16), (0.3, 0.3, 3)), ((X, 40, 9), (0.3, 0.3, 3))], M["g_mast"]); B("g_schiff_topl", [((X, -40, 17.6), (0.4, 0.4, 0.4)), ((X, 40, 10.6), (0.4, 0.4, 0.4))], M["g_weisslicht"])
    ANCH["schiff"] = [Vector((X, -40, 12))]
    kst = [((X + rnd.uniform(-300, 300), 330 + rnd.gauss(0, 15), 0.5), (1.0, 1.0, 1.0)) for _ in range(500)]
    B("g_kueste", [((X, 380, 1.0), (900, 100, 2.0))], M["g_boden"]); B("g_kuestenlichter", kst, M["g_ortlicht"])
    B("g_flughafen_k", [((X + 60 + 8 * k, 335, 2.4), (1.2, 1.2, 0.6)) for k in range(30)], M["g_weisslicht"])
    bpy.ops.object.light_add(type="AREA", location=(X + 40, -80, 60)); L = bpy.context.object; L.data.energy = 90000; L.data.size = 60; L.data.color = (0.5, 0.6, 1.0)
    _sec(-1500)
    # Brücke innen x=3660
    X = 3660
    B("g_br_boden", [((X, 0, 0), (6, 4, 0.05))], M["g_cockpit"]); B("g_br_wand", [((X, 1.8, 0.5), (6, 0.1, 1.0)), ((X, 1.8, 2.6), (6, 0.1, 0.4))], M["g_cockpit"])
    B("g_br_konsole", [((X, 1.25, 0.5), (3.6, 0.6, 1.0))], M["g_server"], 0.03)
    B("g_br_disp", [((X - 0.8, 0.95, 1.25), (1.2, 0.06, 0.75)), ((X + 0.8, 0.95, 1.25), (1.2, 0.06, 0.75))], M["g_disp"])
    ANCH["br_disp"] = [Vector((X - 1.37, 0.915, 1.6)), Vector((X - 0.23, 0.915, 1.6)), Vector((X - 0.23, 0.915, 0.9)), Vector((X - 1.37, 0.915, 0.9))]
    ANCH["br_disp2"] = [Vector((X + 0.23, 0.915, 1.6)), Vector((X + 1.37, 0.915, 1.6)), Vector((X + 1.37, 0.915, 0.9)), Vector((X + 0.23, 0.915, 0.9))]
    ppl = []; person(ppl, X + 2.0, -0.2, 0.02, "stand", math.pi, 1.78); B("g_br_kapitaen", ppl, [M["g_hemd"], M["g_haar"], M["g_hose"]], 0.03)
    B("g_br_meer", [((X, 120, -3), (400, 200, 0.1))], M["g_wasser"]); B("g_br_lichter", [((X + rnd.uniform(-150, 150), 200 + rnd.uniform(-5, 5), 0), (0.6, 0.6, 0.6)) for _ in range(200)], M["g_ortlicht"])
    bpy.ops.object.light_add(type="POINT", location=(X, 0, 2.3)); L = bpy.context.object; L.data.energy = 30; L.data.color = (0.55, 0.7, 1.0)

    _sec(0)
    # ================= x=3700 Umspannwerk
    X = 3700
    B("g_uw_boden", [((X, 0, -0.05), (60, 50, 0.1))], M["g_beton"])
    tr = []
    for k in range(3):
        tx = X - 12 + 12 * k; tr += [((tx, 0, 1.6), (4, 3, 3.2)), ((tx, 1.7, 1.6), (3.6, 0.3, 2.8)), ((tx, -1.7, 1.6), (3.6, 0.3, 2.8))]
    B("g_trafos", tr, M["g_trafo"], 0.05)
    cyl("g_isol", [((X - 12 + 12 * k + dx, 0, 4.2), 0.18, 1.8, "z") for k in range(3) for dx in (-1, 0, 1)], M["g_antenne"], 12)
    port = []
    for k in range(5):
        gx = X - 24 + 12 * k; port += [((gx, 8, 6), (0.4, 0.4, 12)), ((gx, 14, 6), (0.4, 0.4, 12)), ((gx, 11, 12), (0.4, 6.4, 0.4))]
    port += [((X, 11 + dy, 11.6), (50, 0.05, 0.05)) for dy in (-2, 0, 2)]
    B("g_portal", port, M["g_mast"])
    for k, lx in enumerate((-20, 0, 20)):
        B(f"g_uwl{k}", [((X + lx, -8, 3.5), (0.15, 0.15, 7))], M["g_mast"]); B(f"g_uwlk{k}", [((X + lx, -8, 7.0), (0.5, 0.5, 0.1))], M["g_lampe"])
        bpy.ops.object.light_add(type="POINT", location=(X + lx, -8.5, 6.6)); L = bpy.context.object; L.data.energy = 2500; L.data.color = (1.0, 0.75, 0.45)
    ST["g_uw_lampen"] = B("g_uw_status", [((X - 12 + 12 * k, -1.52, 2.6), (0.2, 0.05, 0.2)) for k in range(3)], M["g_led"])

    _sec(6000)
    # ================= x=3800 Langwellensender
    X = 3800
    B("g_lw_boden", [((X, 0, -0.05), (300, 300, 0.1))], M["g_gras"])
    for k, (mx, my, mh) in enumerate([(-40, 20, 150), (30, 35, 150), (0, -20, 120), (60, -10, 120)]):
        lattice_mast(f"g_lw_mast{k}", X + mx, my, mh, 1.6, M["g_mast"])
        B(f"g_lw_led{k}", [((X + mx, my, z_), (1.0, 1.0, 1.0)) for z_ in (mh * 0.33, mh * 0.66, mh)], M["g_navrot"])
    B("g_lw_haus", [((X, 0, 3), (14, 9, 6))], M["g_haus"], 0.05); B("g_lw_fen", [((X + dx, -4.53, 3.5), (1.4, 0.05, 1.4)) for dx in (-4, 0, 4)], M["g_win"])
    ANCH["lw_mast"] = [Vector((X - 40, 20, 150))]
    bpy.ops.object.light_add(type="AREA", location=(X, -100, 120)); L = bpy.context.object; L.data.energy = 300000; L.data.size = 120; L.data.color = (0.5, 0.6, 1.0)

    _sec(0)
    # ================= x=3900 Schreibtisch mit Dokument
    X = 3900
    B("g_d_boden", [((X, 0, -0.05), (8, 8, 0.1))], M["g_cockpit"]); B("g_d_wand", [((X, 1.6, 1.5), (8, 0.2, 3))], M["g_haus"])
    B("g_d_tisch", [((X, 0.2, 0.74), (1.8, 0.9, 0.05))] + [((X + sx, 0.2 + sy, 0.36), (0.05, 0.05, 0.72)) for sx in (-0.85, 0.85) for sy in (-0.4, 0.4)], M["g_tisch"], 0.01)
    B("g_d_papier", [((X, 0.05, 0.768), (0.42, 0.594, 0.004))], M["g_papier"])
    ANCH["g_doc"] = [Vector((X - 0.21, 0.347, 0.771)), Vector((X + 0.21, 0.347, 0.771)), Vector((X + 0.21, -0.247, 0.771)), Vector((X - 0.21, -0.247, 0.771))]
    B("g_d_lampe", [((X + 0.65, 0.45, 0.95), (0.04, 0.04, 0.4)), ((X + 0.5, 0.3, 1.15), (0.3, 0.2, 0.08))], M["g_mast"])
    bpy.ops.object.light_add(type="POINT", location=(X + 0.35, 0.2, 1.1)); L = bpy.context.object; L.data.energy = 40; L.data.color = (1.0, 0.75, 0.5)
    B("g_d_stapel", [((X - 0.6, 0.35, 0.77 + 0.012 * k), (0.4, 0.55, 0.01)) for k in range(6)], M["g_papier"])
    B("g_d_radio", [((X + 0.55, 0.2, 0.86), (0.36, 0.14, 0.2))], M["g_server"], 0.02); B("g_d_radio_disp", [((X + 0.5, 0.128, 0.9), (0.14, 0.005, 0.05))], M["g_srvled2"])

    _sec(-6000)
    # ================= x=4000 kleiner Flughafen bei Nacht
    X = 4000
    B("g_fh_boden", [((X, 0, -0.05), (600, 600, 0.1))], M["g_gras"]); B("g_fh_bahn", [((X, 60, 0.0), (45, 1800 / 4, 0.05))], M["g_asphalt"])
    ST["g_fh_rwy"] = B("g_fh_rwylicht", [((X + sx, -160 + 8 * k, 0.25), (0.5, 0.5, 0.3)) for k in range(56) for sx in (-21, 21)], M["g_rwy"])
    B("g_fh_terminal", [((X - 70, 20, 5), (40, 18, 10))], M["g_haus"], 0.1); B("g_fh_term_fen", [((X - 70, 10.97, 5), (36, 0.05, 3))], M["g_win"])
    cyl("g_fh_kmast", [((X - 45, 0, 9), 0.3, 18, "z")], M["g_mast"], 16); B("g_fh_kameras", [((X - 45, 0, 18.3), (1.2, 1.2, 0.6))], M["g_antenne"])
    B("g_fh_vorfeld", [((X - 70, -10, 0.01), (60, 20, 0.04))], M["g_asphalt"])
    bpy.ops.object.light_add(type="AREA", location=(X - 30, -60, 50)); L = bpy.context.object; L.data.energy = 40000; L.data.size = 50; L.data.color = (0.5, 0.6, 1.0)
    ANCH["fh_bahn"] = [Vector((X, -160, 0.3))]

    _sec(0)
    # ================= Karten-Pins
    P = ANCH.get("karte_P")
    if P:
        for nm, ll in {"tartu": (26.73, 58.38), "helsinki": (24.94, 60.17), "kaliningrad": (20.51, 54.71), "berlin": (13.4, 52.5), "moskau": (37.62, 55.75),
                       "frankfurt": (8.68, 50.11), "mainflingen": (9.01, 50.02), "fucino": (13.6, 41.98), "warschau": (21.0, 52.23), "stockholm": (18.07, 59.33),
                       "riga": (24.1, 56.95), "vilnius": (25.28, 54.69), "london": (-0.13, 51.5), "gelendschik": (38.08, 44.56)}.items():
            ANCH[f"pin_{nm}"] = [Vector((*P(*ll), 0.32))]


def state(stadt, st):
    S_ = stadt; ST, emit = S_.STATE_OBJ, S_.emit
    g = st.get
    if "g_sig" not in ST: return
    def vis(key, on):
        v = ST[key]
        for o in (v if isinstance(v, list) else [v]): o.hide_render = not on
    emit("g_signal", 6.0 * g("sig", 1)); vis("g_sig", g("sig", 1) > 0)
    cut = g("sat_cut", 0); vis("g_sat_cutwall", not cut); emit("g_uhr", 5.0 * max(cut, g("uhr", 0))); ST["g_sat_innenlicht"].data.energy = 60 * cut
    vis("g_sats", g("sats", 1)); vis("g_bahn", g("sats", 1))
    ST["g_space_sun"].data.energy = 0.0
    M = S_.M
    if "erde_emit_node" in M: M["erde_emit_node"].inputs[1].default_value = 6.0 * g("erde_licht", 1.0)
    emit("g_rwy", 6.0 * g("rwy", 1)); emit("g_warn", 6.0 * g("cp_warn", 0))
    # Flugzeug: turn 0..1 dreht in eine Umkehrkurve (Querlage + Kurs)
    t = g("turn", 0.0)
    for o in ST["g_plane"]:
        import mathutils
        piv = mathutils.Vector((3100, 3000, 60))
        o.matrix_world = mathutils.Matrix.Translation(piv) @ mathutils.Matrix.Rotation(math.radians(70) * t, 4, "Z") @ mathutils.Matrix.Rotation(math.radians(-28) * math.sin(math.pi * min(t * 1.6, 1)), 4, "Y") @ mathutils.Matrix.Translation(-piv) @ mathutils.Matrix.Translation((0, 3000, 0))
        o.hide_render = not g("plane", 1)
    sc = g("schrank_cut", 0); vis("g_schrank_tuer", not sc); vis("g_schrank_innen", sc); vis("g_schrank_uhr", sc); vis("g_schrank_rot", sc)
    emit("g_uhr", 5.0 * max(cut, sc, g("uhr", 0))); emit("g_ledrot", 8.0 * max(g("drift", 0), g("srv_alarm", 0)))
    ST["g_schrank_licht"].data.energy = 30 * sc
    vis("g_rtw", g("rtw", 1)); emit("g_blau", 15.0 * g("blau", 0)); ST["g_blaulicht"].data.energy = 400 * g("blau", 0)
    emit("g_win_mine", 4.5 * g("mine", 1))
    vis("g_rz_alarm", g("srv_alarm", 0) > 0)
