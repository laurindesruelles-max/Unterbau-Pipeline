"""Zusatz-Welt „Feuerwerk“ für die Unterbau-Modellstadt (Video 010). Laden mit stadt.py --extra feuer.
Orte (Meter, Blaue Stunde/Nacht, orange = echtes Licht):
  x=7000 Feuerwerksfabrik in Liuyang: Hang mit vielen kleinen Werkstätten hinter Erdwällen, eine offene Werkstatt
         mit Arbeitern an Tischen (Papphülsen), Kartonstapel; Zustand explo (Rauchsäule, Glut, Trümmer statt Werkstatt)
  x=7100 Werkbank mit Modell-Batterie (10 x 10 Rohre), Zustand cut (Vorderhälfte weg: Schwarzpulver, Farbsterne rot/grün/blau),
         Seitenfläche fb_label (CE-Etikett, Textur im Compositing)
  x=7200 Containerhafen China: Kai, zwei Containerbrücken, Stapel, Schiff am Kai, Container mit oranger Gefahrgut-Raute (hf_label)
  x=7300 Containerschiff auf offener See bei Nacht
  x=7400 Enschede (Nachmittag, day): Reihenhäuser, Feuerwerkslager mit Bunkern + Containern; Zustände feuer, explo (Ruinen,
         Feuerschein, Rauch), Feuerwehr mit Blaulicht (fw_blau)
  x=7500 Lager in Deutschland: Hochregale mit Kartons, Stapler, Gefahrgut-Schild
  x=7600 Supermarkt: Aktionsfläche mit Feuerwerk (regal 0..1 = Füllung), Kunden (kunden), Schild-Anker fs_schild
  x=7700 Deine Straße in der Silvesternacht: Häuser, Batterie auf dem Bürgersteig mit Zündschnur (zuend), Leute,
         Raketen-Bahnen + Bursts am Himmel (boom), Neujahrsmorgen (morgen: Müll, Kehrmaschine)
  x=7800 Klinik-Notaufnahme mit Rettungswagen + Feuerwehr (Blaulicht-Anker kl_blau)
  x=7900 Schreibtisch mit Dokument (fw_doc)
Figuren sind Modellbau-Figuren ohne Gesicht."""
import math, random
from mathutils import Vector

S = None


def B(name, items, m, bevel=0.0): return S.boxes(name, items, m, bevel)


def cyl(name, items, m, seg=16):
    from stadt_baum import cyl as C_
    import stadt_baum; stadt_baum.S = S
    return C_(name, items, m, seg)


def sphere(name, items, m, seg=10, rings=6, scale=(1, 1, 1)):
    from stadt_baum import sphere as S_
    import stadt_baum; stadt_baum.S = S
    return S_(name, items, m, seg, rings, scale)


def cones(name, items, m, seg=12):
    from stadt_baum import cones as K_
    import stadt_baum; stadt_baum.S = S
    return K_(name, items, m, seg)


def light(kind, loc, energy, col=(1.0, 0.7, 0.45), size=1.0, rot=(0, 0, 0)):
    from stadt_baum import light as L_
    return L_(kind, loc, energy, col, size, rot)


def person(items, x, y, z, pose="stand", ang=0.0, h=1.75):
    from stadt_notruf import person as P
    P(items, x, y, z, pose, ang, h)


def quad(cx, y, cz, w, h):
    """Rechteck in der x-z-Ebene (Blick von -y), Ecken oben-links, oben-rechts, unten-rechts, unten-links"""
    return [Vector((cx - w / 2, y, cz + h / 2)), Vector((cx + w / 2, y, cz + h / 2)), Vector((cx + w / 2, y, cz - h / 2)), Vector((cx - w / 2, y, cz - h / 2))]


def build(stadt):
    global S
    S = stadt; M, mat, ANCH, ST = S.M, S.mat, S.ANCH, S.STATE_OBJ
    rnd = random.Random(10)
    mat("f_erde", (0.11, 0.08, 0.06, 1), rough=1.0); mat("f_wall", (0.16, 0.12, 0.09, 1), rough=1.0); mat("f_putz", (0.42, 0.4, 0.36, 1), rough=0.9)
    mat("f_dach", (0.2, 0.22, 0.25, 1), rough=0.7); mat("f_fenster", (1.0, 0.68, 0.36, 1), 0.0); mat("f_tisch", (0.35, 0.24, 0.14, 1), rough=0.6)
    mat("f_huelse", (0.72, 0.12, 0.08, 1), rough=0.7); mat("f_karton", (0.55, 0.42, 0.28, 1), rough=0.9); mat("f_rauch", (0.12, 0.12, 0.13, 1), rough=1.0)
    mat("f_glut", (1.0, 0.4, 0.08, 1), 0.0); mat("f_jacke", (0.22, 0.3, 0.42, 1)); mat("f_kopf", (0.35, 0.27, 0.22, 1)); mat("f_hose", (0.08, 0.09, 0.11, 1))
    mat("f_jacke_o", (0.9, 0.42, 0.08, 1)); mat("f_berg", (0.07, 0.09, 0.08, 1), rough=1.0)
    mat("f_bat_r", (0.7, 0.06, 0.05, 1), rough=0.5); mat("f_bat_b", (0.08, 0.12, 0.45, 1), rough=0.5); mat("f_bat_g", (0.85, 0.62, 0.15, 1), rough=0.35, metal=0.4)
    mat("f_bat_v", (0.35, 0.08, 0.45, 1), rough=0.5); mat("f_bat_k", (0.04, 0.04, 0.05, 1), rough=0.4); mat("f_rohr", (0.78, 0.7, 0.55, 1), rough=0.8)
    mat("f_pulver", (0.05, 0.05, 0.055, 1), rough=1.0); mat("f_ton", (0.6, 0.52, 0.42, 1), rough=1.0)
    mat("f_stern_r", (1.0, 0.1, 0.05, 1), 4.0); mat("f_stern_g", (0.2, 1.0, 0.25, 1), 4.0); mat("f_stern_b", (0.15, 0.3, 1.0, 1), 4.0)
    mat("f_wasser", (0.01, 0.025, 0.05, 1), rough=0.15); mat("f_kai", (0.15, 0.16, 0.18, 1), rough=0.8); mat("f_kran", (0.75, 0.45, 0.1, 1), rough=0.5)
    mat("f_rumpf", (0.08, 0.1, 0.14, 1), rough=0.5); mat("f_rumpf_r", (0.4, 0.07, 0.05, 1), rough=0.6)
    cols = [(0.55, 0.12, 0.08, 1), (0.1, 0.25, 0.45, 1), (0.15, 0.35, 0.22, 1), (0.6, 0.55, 0.5, 1), (0.5, 0.35, 0.12, 1), (0.25, 0.25, 0.3, 1)]
    for i, c in enumerate(cols): mat(f"f_ct{i}", c, rough=0.6)
    mat("f_raute", (1.0, 0.45, 0.05, 1), 1.5); mat("f_ziegel", (0.38, 0.16, 0.1, 1), rough=0.9); mat("f_ruine", (0.1, 0.08, 0.07, 1), rough=1.0)
    mat("f_beton", (0.4, 0.4, 0.42, 1), rough=0.9); mat("f_fw", (0.75, 0.06, 0.04, 1), rough=0.4); mat("f_blau", (0.15, 0.35, 1.0, 1), 0.0)
    mat("f_regal", (0.55, 0.57, 0.6, 1), rough=0.4, metal=0.5); mat("f_boden", (0.2, 0.21, 0.23, 1), rough=0.3); mat("f_decke", (1, 0.97, 0.92, 1), 6.0)
    mat("f_strasse", (0.03, 0.035, 0.045, 1), rough=0.5); mat("f_gehweg", (0.12, 0.12, 0.13, 1), rough=0.8); mat("f_funke", (1.0, 0.75, 0.35, 1), 0.0)
    for nm, c in (("f_bu_r", (1.0, 0.15, 0.06, 1)), ("f_bu_g", (0.25, 1.0, 0.3, 1)), ("f_bu_y", (1.0, 0.75, 0.3, 1)), ("f_bu_b", (0.3, 0.45, 1.0, 1)), ("f_bu_w", (1.0, 0.95, 0.85, 1))):
        mat(nm, c, 0.0)
    mat("f_weiss", (0.82, 0.83, 0.85, 1), rough=0.35); mat("f_rtw", (0.95, 0.35, 0.05, 1), rough=0.4); mat("f_klinik", (0.7, 0.72, 0.74, 1), rough=0.6)
    mat("f_papier", (0.92, 0.91, 0.87, 1), 0.0); mat("f_lampe", (1.0, 0.8, 0.55, 1), 6.0); mat("f_kehr", (0.95, 0.45, 0.08, 1), rough=0.45)

    # ================= x=7000 Fabrik in Liuyang
    X = 7000
    B("f_li_boden", [((X, 0, -0.5), (160, 120, 1.0))], M["f_erde"])
    bg = []
    for k in range(10):
        bx = X - 80 + k * 18 + rnd.uniform(-5, 5); bg.append(((bx, 70 + rnd.uniform(0, 20), -1), rnd.uniform(28, 40), rnd.uniform(25, 45)))
    cones("f_li_berge", bg, M["f_berg"], 9)
    # Hügel mit Bäumen (dunkel) hinter dem Werk
    tr = [((X - 60 + rnd.uniform(0, 120), rnd.uniform(25, 60), 0), rnd.uniform(1.5, 3), rnd.uniform(5, 9)) for _ in range(90)]
    cones("f_li_baeume", tr, M["b_tanne"] if "b_tanne" in M else M["f_berg"], 8)
    # Werkstätten in Reihen, jede hinter einem U-förmigen Erdwall
    shed, wall, win, roof = [], [], [], []
    SHEDS = []
    for r in range(4):
        for c in range(6):
            x = X - 25 + c * 10; y = 2 + r * 9
            if r == 0 and c == 2: continue    # offene Werkstatt (vorn)
            SHEDS.append((x, y))
            shed.append(((x, y, 1.2), (3.6, 2.6, 2.4))); roof.append(((x, y, 2.5), (4.0, 3.0, 0.2)))
            win.append(((x - 0.8, y - 1.32, 1.3), (0.7, 0.04, 0.6))); win.append(((x + 0.8, y - 1.32, 1.3), (0.7, 0.04, 0.6)))
            wall += [((x, y + 2.6, 1.0), (6.0, 1.2, 2.0)), ((x - 3.2, y + 0.4, 1.0), (1.2, 5.0, 2.0)), ((x + 3.2, y + 0.4, 1.0), (1.2, 5.0, 2.0))]
    B("f_li_werkst", shed, M["f_putz"], 0.03); B("f_li_daecher", roof, M["f_dach"], 0.02); B("f_li_waelle", wall, M["f_wall"], 0.2)
    ST["f_li_win"] = B("f_li_fenster", win, M["f_fenster"])
    # offene Werkstatt vorn (x = X-5, y = 2): drei Wände, Tische, Arbeiter, Hülsen
    OX, OY = X - 5, 2
    B("f_li_offen", [((OX, OY + 1.4, 1.2), (4.4, 0.15, 2.4)), ((OX - 2.2, OY, 1.2), (0.15, 2.8, 2.4)), ((OX + 2.2, OY, 1.2), (0.15, 2.8, 2.4))], M["f_putz"])
    B("f_li_offen_dach", [((OX, OY, 2.5), (4.8, 3.2, 0.2))], M["f_dach"])
    B("f_li_tische", [((OX - 1.0, OY + 0.2, 0.75), (1.4, 0.7, 0.06)), ((OX + 1.0, OY + 0.2, 0.75), (1.4, 0.7, 0.06))] +
      [((OX + dx, OY + 0.2 + dy, 0.37), (0.06, 0.06, 0.74)) for dx in (-1.6, -0.4, 0.4, 1.6) for dy in (-0.3, 0.3)], M["f_tisch"])
    hz = [((OX + dx + 0.07 * i, OY + 0.2 + 0.08 * j, 0.88), 0.03, 0.2, "z") for dx in (-1.5, 0.5) for i in range(8) for j in range(4)]
    cyl("f_li_huelsen", hz, M["f_huelse"], 8)
    pp = []
    person(pp, OX - 1.0, OY - 0.45, 0, "stand", 0.0, 1.65); person(pp, OX + 1.0, OY - 0.45, 0, "stand", 0.0, 1.7); person(pp, OX + 2.9, OY - 1.6, 0, "stand", 1.3, 1.7)
    B("f_li_arbeiter", pp, [M["f_jacke"], M["f_kopf"], M["f_hose"]])
    light("POINT", (OX, OY, 2.1), 120, (1.0, 0.78, 0.5))
    B("f_li_kartons", [((X + 3 + (k % 4) * 0.55, -2.5 + (k // 12) * 0.6, 0.22 + ((k // 4) % 3) * 0.42), (0.5, 0.55, 0.4)) for k in range(24)], M["f_karton"], 0.02)
    ANCH["fab_werk"] = [Vector((OX, OY - 1.0, 1.6))]; ANCH["fab_kartons"] = [Vector((X + 3.8, -2.5, 1.4))]
    # Explosion: eine Werkstatt hinten Mitte (Reihe 2, Spalte 3) -> Trümmer, Glut, Rauchsäule
    EX, EY = X - 25 + 3 * 10, 2 + 2 * 9
    deb = [((EX + rnd.uniform(-4, 4), EY + rnd.uniform(-3, 3), rnd.uniform(0.1, 0.5)), (rnd.uniform(0.3, 1.2), rnd.uniform(0.3, 1.0), rnd.uniform(0.15, 0.6))) for _ in range(40)]
    ST["f_li_truemmer"] = B("f_li_truemmer", deb, M["f_ruine"])
    ST["f_li_glut"] = B("f_li_glut", [((EX + rnd.uniform(-3, 3), EY + rnd.uniform(-2, 2), 0.15), (0.4, 0.4, 0.2)) for _ in range(14)], M["f_glut"])
    sm = [((EX + math.sin(k * 1.7) * (1 + k * 0.15), EY + math.cos(k * 1.3) * (1 + k * 0.12), 2 + k * 1.4), 2.0 + k * 0.32) for k in range(26)]
    ST["f_li_rauch"] = sphere("f_li_rauch", sm, M["f_rauch"], 10, 7)
    ST["f_li_exl"] = light("POINT", (EX, EY, 3), 0, (1.0, 0.45, 0.15)); ST["f_li_exl"].data.shadow_soft_size = 3
    # Werkstatt, die explodiert (Zustand explo=0 sichtbar)
    ST["f_li_ganz"] = B("f_li_ganz", [((EX, EY, 1.2), (3.6, 2.6, 2.4)), ((EX, EY, 2.5), (4.0, 3.0, 0.2))], M["f_putz"], 0.03)
    ANCH["fab_explo"] = [Vector((EX, EY, 4))]
    light("AREA", (X, -30, 25), 6000, (0.55, 0.65, 1.0), 40)

    # ================= x=7100 Werkbank mit Batterie
    X = 7100
    B("f_wb_tisch", [((X, 0, 0.72), (2.6, 1.4, 0.06))], M["f_tisch"])
    B("f_wb_wand", [((X, 1.2, 1.5), (5, 0.1, 3))], M["f_wall"])
    BX, BY, BZ = X, 0.0, 0.75; bw = 0.6
    # Rohre 10x10: hintere Hälfte immer, vordere Hälfte = Zustand cut 0
    back, front, tops = [], [], []
    for i in range(10):
        for j in range(10):
            x = BX - bw / 2 + (i + 0.5) * bw / 10; y = BY - bw / 2 + (j + 0.5) * bw / 10
            (front if j < 5 else back).append(((x, y, BZ + 0.2), 0.026, 0.4, "z"))
            tops.append(((x, y, BZ + 0.401), (0.04, 0.04, 0.002)))
    cyl("f_wb_rohre_h", back, M["f_rohr"], 10); ST["f_wb_front"] = cyl("f_wb_rohre_v", front, M["f_rohr"], 10)
    B("f_wb_loecher", tops, M["f_bat_k"])
    ST["f_wb_huelle"] = B("f_wb_huelle", [((BX, BY - bw / 2 - 0.005, BZ + 0.2), (bw + 0.02, 0.01, 0.4)), ((BX - bw / 2 - 0.005, BY, BZ + 0.2), (0.01, bw, 0.4))], M["f_bat_r"])
    B("f_wb_huelle_h", [((BX, BY + bw / 2 + 0.005, BZ + 0.2), (bw + 0.02, 0.01, 0.4)), ((BX + bw / 2 + 0.005, BY, BZ + 0.2), (0.01, bw, 0.4))], M["f_bat_r"])
    # Innenleben (sichtbar bei cut): Pulver unten, Tonpfropfen, Sterne
    ins = []; st_r, st_g, st_b = [], [], []
    for i in range(10):
        x = BX - bw / 2 + (i + 0.5) * bw / 10; y = BY - bw / 2 + 5.5 * bw / 10
        ins.append(((x, y - 0.03, BZ + 0.06), (0.05, 0.004, 0.1), 0)); ins.append(((x, y - 0.03, BZ + 0.13), (0.05, 0.004, 0.03), 1))
        for k in range(4): [st_r, st_g, st_b][(i + k) % 3].append(((x - 0.012 + 0.024 * (k % 2), y - 0.032, BZ + 0.18 + k * 0.045), 0.013))
    ST["f_wb_innen"] = [B("f_wb_innen", ins, [M["f_pulver"], M["f_ton"]]), sphere("f_wb_st_r", st_r, M["f_stern_r"], 8, 5),
                        sphere("f_wb_st_g", st_g, M["f_stern_g"], 8, 5), sphere("f_wb_st_b", st_b, M["f_stern_b"], 8, 5)]
    B("f_wb_lunte", [((BX + bw / 2 + 0.05, BY - 0.2, BZ + 0.05), (0.1, 0.006, 0.006))], M["f_bat_g"])
    ANCH["fb_label"] = quad(BX, BY - bw / 2 - 0.012, BZ + 0.2, 0.42, 0.26)
    ANCH["fb_batt"] = [Vector((BX, BY, BZ + 0.5))]; ANCH["fb_innen"] = [Vector((BX, BY - 0.05, BZ + 0.2))]
    B("f_wb_mehr", [((X - 0.9, 0.25, 0.75 + 0.15), (0.45, 0.45, 0.3), k % 3) for k in range(1)] + [((X + 0.95, 0.3, 0.75 + 0.12), (0.4, 0.35, 0.24), 1)], [M["f_bat_b"], M["f_bat_v"], M["f_bat_g"]], 0.01)
    light("AREA", (X - 0.6, -1.4, 2.2), 140, (1.0, 0.82, 0.6), 1.2); light("POINT", (X + 1.2, -0.6, 1.4), 25, (0.5, 0.6, 1.0))

    # ================= x=7200 Containerhafen in China
    X = 7200
    B("f_hf_wasser", [((X, -40, -0.6), (300, 80, 1.0))], M["f_wasser"])
    B("f_hf_kai", [((X, 20, -0.1), (300, 40, 1.0))], M["f_kai"])
    stacks = []
    for i in range(14):
        for j in range(5):
            h = rnd.randint(1, 4)
            for k in range(h): stacks.append(((X - 50 + i * 7, 14 + j * 3.2, 1.3 + k * 2.6), (6.0, 2.4, 2.5), rnd.randrange(6)))
    B("f_hf_stapel", stacks, [M[f"f_ct{i}"] for i in range(6)], 0.02)
    # Schiff am Kai (Längsseite parallel zur Kaikante y=0)
    hull = [((X, -7, 2.0), (90, 14, 6.0))]
    B("f_hf_rumpf", hull, M["f_rumpf"], 0.3); B("f_hf_rumpf_u", [((X, -7, -0.4), (90.5, 14.5, 1.4))], M["f_rumpf_r"])
    B("f_hf_bruecke", [((X + 36, -7, 9), (6, 12, 8))], M["f_weiss"], 0.1)
    B("f_hf_bru_fenster", [((X + 33 - 0.02, -7 + dy, 11.5), (0.05, 1.4, 0.8)) for dy in (-4, -1.5, 1.5, 4)], M["f_fenster"])
    sh = []
    for i in range(10):
        for j in range(5):
            for k in range(rnd.randint(2, 4)): sh.append(((X - 40 + i * 7, -12.6 + j * 2.8, 6.3 + k * 2.6), (6.0, 2.4, 2.5), rnd.randrange(6)))
    B("f_hf_ladung", sh, [M[f"f_ct{i}"] for i in range(6)], 0.02)
    # Containerbrücken
    kr = []
    for kx in (X - 14, X + 10):
        kr += [((kx - 7, 6, 14), (1.0, 1.0, 28)), ((kx + 7, 6, 14), (1.0, 1.0, 28)), ((kx - 7, 18, 14), (1.0, 1.0, 28)), ((kx + 7, 18, 14), (1.0, 1.0, 28)),
               ((kx - 7, -4, 28.5), (1.0, 46, 1.6)), ((kx + 7, -4, 28.5), (1.0, 46, 1.6)), ((kx, -4, 29.6), (15, 2, 0.8))]
    B("f_hf_kraene", kr, M["f_kran"], 0.05)
    B("f_hf_kranlicht", [((kx, -20, 27.4), (2.0, 1.0, 0.3)) for kx in (X - 14, X + 10)], M["f_fenster"])
    # Gefahrgut-Container vorn am Kai (Seite zeigt nach -y)
    GX, GY = X + 25, 8.0
    B("f_hf_gefahr", [((GX, GY, 1.3), (6.0, 2.4, 2.5))], M["f_ct3"], 0.02)
    B("f_hf_raute", [((GX + 1.6, GY - 1.21, 1.4), (0.6, 0.02, 0.6))], M["f_raute"])
    light("AREA", (GX - 2, GY - 7, 5), 1500, (1.0, 0.8, 0.55), 4, (math.radians(55), 0, 0))
    ANCH["hf_label"] = quad(GX - 0.9, GY - 1.22, 1.35, 3.0, 1.6); ANCH["hf_gefahr"] = [Vector((GX, GY, 2.8))]
    lamps = [((X - 60 + k * 15, 3, 9), (0.4, 0.4, 18)) for k in range(9)]
    B("f_hf_masten", lamps, M["metal"]); B("f_hf_mastl", [((p[0][0], p[0][1], 18.2), (1.2, 1.2, 0.3)) for p in lamps], M["f_lampe"])
    for k in range(0, 9, 2): light("SPOT", (X - 60 + k * 15, 3, 17.8), 2500, (1.0, 0.75, 0.45), rot=(0, 0, 0))
    light("AREA", (X, -60, 40), 9000, (0.45, 0.55, 0.9), 60)
    ANCH["hf_schiff"] = [Vector((X, -7, 12))]

    # ================= x=7300 Schiff auf offener See
    X = 7300
    B("f_see", [((X, 0, -0.5), (600, 600, 1.0))], M["f_wasser"])
    B("f_see_rumpf", [((X, 0, 1.5), (90, 14, 6.0))], M["f_rumpf"], 0.3)
    B("f_see_bug", [((X - 48, 0, 1.8), (8, 9, 5.4))], M["f_rumpf"], 1.5)
    B("f_see_bruecke", [((X + 36, 0, 8.5), (6, 12, 8))], M["f_weiss"], 0.1)
    B("f_see_fenster", [((X + 33 - 0.02, dy, 11), (0.05, 1.4, 0.8)) for dy in (-4, -1.5, 1.5, 4)], M["f_fenster"])
    sh = []
    for i in range(10):
        for j in range(5):
            for k in range(rnd.randint(2, 4)): sh.append(((X - 40 + i * 7, -5.6 + j * 2.8, 5.8 + k * 2.6), (6.0, 2.4, 2.5), rnd.randrange(6)))
    B("f_see_ladung", sh, [M[f"f_ct{i}"] for i in range(6)], 0.02)
    B("f_see_lichter", [((X - 46, 0, 6), (0.4, 0.4, 0.4)), ((X + 39, 0, 14), (0.4, 0.4, 0.4))], M["f_lampe"])
    B("f_see_gischt", [((X - 52 + rnd.uniform(-2, 2), rnd.uniform(-8, 8), 0.02), (rnd.uniform(1, 4), 0.3, 0.02)) for _ in range(30)], M["f_putz"])
    light("AREA", (X - 80, -120, 60), 30000, (0.55, 0.65, 1.0), 80)
    ANCH["see_schiff"] = [Vector((X, 0, 12))]

    # ================= x=7400 Enschede (Nachmittag)
    X = 7400
    B("f_en_boden", [((X, 0, -0.5), (200, 160, 1.0))], M["grass"] if "grass" in M else M["f_erde"])
    B("f_en_strassen", [((X + dx, 0, 0.01), (2.5, 160, 0.02)) for dx in range(-60, 61, 20)] + [((X, dy, 0.012), (200, 2.5, 0.02)) for dy in range(-60, 61, 20)], M["f_strasse"])
    houses, rf, ruins = [], [], []
    for bx in range(-50, 51, 20):
        for by in range(-50, 51, 20):
            if abs(bx) <= 10 and abs(by) <= 10: continue
            for k in range(5):
                x = X + bx - 7 + k * 3.5; y = by - 4
                near = abs(bx) <= 30 and abs(by) <= 30
                if near and rnd.random() < 0.85:
                    ruins.append(((x, y, 0.5), (3.2, 7, 1.0))); continue
                houses.append(((x, y, 3), (3.2, 7, 6))); rf.append(((x, y, 6.4), (3.4, 7.4, 0.8)))
    B("f_en_haeuser", houses, M["f_ziegel"], 0.05); B("f_en_daecher", rf, M["f_dach"], 0.05)
    # Häuser nah am Lager: ganz (explo=0) oder Ruinen (explo=1)
    nh, nrf = [], []
    for bx in range(-30, 31, 20):
        for by in range(-30, 31, 20):
            if abs(bx) <= 10 and abs(by) <= 10: continue
            for k in range(5):
                x = X + bx - 7 + k * 3.5; y = by - 4; nh.append(((x, y, 3), (3.2, 7, 6))); nrf.append(((x, y, 6.4), (3.4, 7.4, 0.8)))
    ST["f_en_nah"] = [B("f_en_nah", nh, M["f_ziegel"], 0.05), B("f_en_nah_d", nrf, M["f_dach"], 0.05)]
    ST["f_en_ruinen"] = B("f_en_ruinen", ruins + [((X + rnd.uniform(-30, 30), rnd.uniform(-30, 30), 0.2), (rnd.uniform(1, 3), rnd.uniform(1, 3), 0.4)) for _ in range(60)], M["f_ruine"])
    # Lager: Halle, Bunker, Container
    lg = [((X - 4, 4, 2.5), (14, 8, 5))]
    ST["f_en_lager"] = [B("f_en_lager", lg, M["f_beton"], 0.05),
                        B("f_en_bunker", [((X + 4 + 3.2 * k, -4, 1.4), (2.8, 4, 2.8)) for k in range(3)], M["f_beton"], 0.08),
                        B("f_en_cont", [((X - 8 + 3 * k, -5, 1.3), (2.6, 6.0, 2.6), k % 6) for k in range(4)], [M[f"f_ct{i}"] for i in range(6)], 0.02)]
    ST["f_en_krater"] = B("f_en_krater", [((X + rnd.uniform(-10, 10), rnd.uniform(-8, 8), 0.1), (rnd.uniform(0.5, 2), rnd.uniform(0.5, 2), 0.3)) for _ in range(50)], M["f_ruine"])
    sm = [((X - 6 + math.sin(k) * 2, -4 + k * 0.3, 3 + k * 1.6), 2.2 + k * 0.4) for k in range(14)]
    ST["f_en_rauch_k"] = sphere("f_en_rauch_k", sm, M["f_rauch"], 10, 7)
    bigs = [((X + math.sin(k * 1.4) * (2 + k * 0.5), math.cos(k * 1.1) * (2 + k * 0.4), 4 + k * 3.0), 4 + k * 0.9) for k in range(22)]
    ST["f_en_rauch_g"] = sphere("f_en_rauch_g", bigs, M["f_rauch"], 10, 7)
    ST["f_en_feuer"] = B("f_en_feuer", [((X - 8 + 3 * k, -5, 2.8), (2.2, 5.0, 0.6)) for k in range(2)], M["f_glut"])
    ST["f_en_l1"] = light("POINT", (X - 6, -6, 4), 0, (1.0, 0.5, 0.2)); ST["f_en_l2"] = light("POINT", (X, 0, 12), 0, (1.0, 0.55, 0.25))
    ST["f_en_l2"].data.shadow_soft_size = 6
    fw = []
    for k, (x, y) in enumerate(((X - 14, -12.5), (X - 4, -12.5), (X + 9, -12.5))):
        fw.append(((x, y, 1.3), (7.0, 2.4, 2.4)))
    B("f_en_fw", fw, M["f_fw"], 0.1); ST["f_en_fwb"] = B("f_en_fwblau", [((x[0][0] + 2.6, x[0][1], 2.6), (0.6, 1.0, 0.2)) for x in fw], M["f_blau"])
    ANCH["fw_blau"] = [Vector((X - 11.4, -12.5, 2.8)), Vector((X - 1.4, -12.5, 2.8)), Vector((X + 11.6, -12.5, 2.8))]
    ANCH["en_lager"] = [Vector((X - 4, 4, 6))]; ANCH["en_viertel"] = [Vector((X + 25, -25, 8))]
    light("AREA", (X, -80, 70), 40000, (1.0, 0.92, 0.8), 80)

    # ================= x=7500 Lager in Deutschland
    X = 7500
    B("f_la_boden", [((X, 0, -0.05), (30, 24, 0.1))], M["f_boden"]); B("f_la_wand", [((X, 10, 5), (30, 0.3, 10)), ((X - 14, 0, 5), (0.3, 24, 10))], M["f_beton"])
    rg, ka = [], []
    for r in range(4):
        y = -6 + r * 4.5
        for lv in range(5):
            z = 0.1 + lv * 1.7; rg.append(((X, y, z), (22, 1.4, 0.08)))
            for k in range(16):
                if rnd.random() < 0.1: continue
                ka.append(((X - 10.4 + k * 1.38, y, z + 0.55), (1.2, 1.1, 1.0), rnd.randrange(3)))
        rg += [((X - 11 + k * 2.75, y, 4.3), (0.1, 1.4, 8.6)) for k in range(9)]
    B("f_la_regale", rg, M["f_regal"]); B("f_la_kartons", ka, [M["f_karton"], M["f_bat_r"], M["f_karton"]], 0.02)
    B("f_la_lampen", [((X + dx, dy, 9.6), (4, 0.3, 0.1)) for dx in (-8, 0, 8) for dy in (-6, 0, 6)], M["f_decke"])
    B("f_la_stapler", [((X + 2, -9, 0.7), (1.2, 2.2, 1.0)), ((X + 2, -10.4, 1.4), (1.0, 0.1, 2.8))], [M["f_kehr"]], 0.05)
    B("f_la_schild", [((X - 4, 9.83, 6.5), (1.2, 0.05, 1.2))], M["f_raute"])
    ANCH["la_schild"] = [Vector((X - 4, 9.8, 7.2))]; ANCH["la_regal"] = [Vector((X, -6, 7))]
    light("AREA", (X, -2, 9.5), 3000, (1.0, 0.93, 0.85), 18)

    # ================= x=7600 Supermarkt: Aktionsfläche Feuerwerk
    X = 7600
    B("f_sm_boden", [((X, -4, -0.05), (24, 24, 0.1))], M["f_boden"]); B("f_sm_wand", [((X, 5.5, 2), (16, 0.2, 4))], M["f_putz"])
    B("f_sm_licht", [((X + dx, dy, 3.6), (3, 0.25, 0.08)) for dx in (-4, 0, 4) for dy in (-3, 1)], M["f_decke"])
    # Paletten-Aufbau: 3 Paletten, Kartons in Lagen; Füllgrad = Zustand regal
    items = []
    for p, px in enumerate((-2.6, 0, 2.6)):
        for lv in range(5):
            for i in range(4):
                for j in range(3):
                    items.append(dict(c=(X + px - 0.9 + i * 0.6, 1.0 + j * 0.55, 0.25 + lv * 0.36), s=(0.55, 0.5, 0.33), m=(i + j + lv + p) % 5, r=rnd.random()))
    ST["f_sm_items"] = items
    B("f_sm_paletten", [((X + px, 1.55, 0.06), (2.5, 1.7, 0.12)) for px in (-2.6, 0, 2.6)], M["f_tisch"])
    B("f_sm_tafel", [((X, 2.6, 2.75), (6.5, 0.05, 0.6))], M["f_bat_k"]); B("f_sm_tafelrand", [((X, 2.62, 2.75), (6.7, 0.04, 0.7))], M["f_kehr"])
    ANCH["fs_schild"] = quad(X, 2.57, 2.75, 6.4, 0.55); ANCH["fs_regal"] = [Vector((X, 1.5, 1.6))]
    kd = []; person(kd, X - 1.5, -1.6, 0, "stand", 0.2); person(kd, X + 0.8, -2.1, 0, "stand", -0.3); person(kd, X + 2.9, -1.2, 0, "stand", 0.6); person(kd, X - 3.6, -2.4, 0, "stand", 0.1)
    ST["f_sm_kunden"] = B("f_sm_kunden", kd, [M["f_jacke"], M["f_kopf"], M["f_hose"]])
    B("f_sm_wagen", [((X - 0.3, -1.8, 0.5), (0.6, 0.9, 0.45)), ((X + 1.9, -1.4, 0.5), (0.6, 0.9, 0.45))], M["f_regal"], 0.02)
    light("AREA", (X, -1, 3.5), 900, (1.0, 0.95, 0.88), 8); light("AREA", (X, -6, 2.5), 300, (0.9, 0.95, 1.0), 6, (math.radians(70), 0, 0)); light("AREA", (X - 4, -5, 3.4), 500, (1.0, 0.95, 0.88), 6); light("AREA", (X, -9, 3.6), 1400, (1.0, 0.95, 0.88), 14)
    ANCH["fs_kunden"] = [Vector((X - 1.5, -1.6, 1.9))]

    # ================= x=7700 Deine Straße in der Silvesternacht
    X = 7700
    B("f_st_strasse", [((X, 0, 0.0), (80, 7, 0.04))], M["f_strasse"]); B("f_st_gehweg", [((X, -4.5, 0.08), (80, 2.2, 0.16)), ((X, 4.5, 0.08), (80, 2.2, 0.16))], M["f_gehweg"])
    B("f_st_boden", [((X, 0, -0.3), (200, 120, 0.4))], M["f_erde"])
    hs, hw = [], []
    for side in (-1, 1):
        for k in range(12):
            x = X - 33 + k * 6; y = side * 9.5; h = rnd.choice([7, 9, 10, 12])
            hs.append(((x, y, h / 2), (5.6, 7, h)))
            for f in range(int(h / 3)):
                for c in (-1.6, 0, 1.6):
                    if rnd.random() < 0.55: hw.append(((x + c, y - side * 3.52, 1.6 + f * 3), (0.9, 0.04, 1.2)))
    B("f_st_haeuser", hs, M["bld"], 0.05); ST["f_st_fenster"] = B("f_st_fenster", hw, M["win"])
    lam = [((X - 30 + k * 10, -3.4, 2.5), (0.12, 0.12, 5)) for k in range(7)]
    B("f_st_lat", lam, M["metal"]); B("f_st_latl", [((p[0][0], -3.2, 5.0), (0.5, 0.3, 0.12)) for p in lam], M["lamp"])
    # Batterie auf dem Bürgersteig
    SX, SY = X + 1.0, -4.0
    B("f_st_batt", [((SX, SY, 0.33), (0.4, 0.4, 0.34))], M["f_bat_r"], 0.01); B("f_st_batt_top", [((SX, SY, 0.505), (0.36, 0.36, 0.01))], M["f_bat_k"])
    ST["f_st_zuend"] = sphere("f_st_zuend", [((SX + 0.24, SY - 0.1, 0.2), 0.035)], M["f_funke"], 8, 5)
    ST["f_st_zl"] = light("POINT", (SX + 0.24, SY - 0.15, 0.25), 0, (1.0, 0.6, 0.25))
    ANCH["st_batt"] = [Vector((SX, SY, 0.6))]
    pp = []
    for k, (dx, dy, a) in enumerate(((-2.5, -4.6, 0.3), (-3.2, -4.0, 0.1), (-1.6, -5.0, -0.2), (3.5, -4.8, -0.4), (4.2, -4.2, -0.2), (-6, 4.6, 3.0))):
        person(pp, X + dx, dy, 0.16, "stand", a, rnd.uniform(1.6, 1.85))
    ST["f_st_leute"] = B("f_st_leute", pp, [M["f_jacke"], M["f_kopf"], M["f_hose"]])
    # Raketenbahnen + Bursts (Zustand boom)
    trails, bursts = [], {k: [] for k in ("f_bu_r", "f_bu_g", "f_bu_y", "f_bu_b", "f_bu_w")}
    centers = [(X - 14, 14, 34), (X + 2, 20, 40), (X + 16, 12, 31), (X - 4, 28, 46), (X + 26, 26, 38), (X - 26, 22, 36), (X + 8, 8, 28)]
    keys = list(bursts)
    for n, (cx, cy, cz) in enumerate(centers):
        kk = keys[n % 5]
        for a in range(70):
            th = rnd.uniform(0, 2 * math.pi); ph = math.acos(rnd.uniform(-1, 1)); r = rnd.uniform(6.0, 9.0)
            bursts[kk].append(((cx + r * math.sin(ph) * math.cos(th), cy + r * math.sin(ph) * math.sin(th), cz + r * math.cos(ph)), 0.3))
        trails.append(((cx + 0.5, cy - 2, cz / 2), 0.05, cz * 0.9, (0.02, 0.06, 1)))
    ST["f_st_boom"] = [sphere(k, v, M[k], 6, 4) for k, v in bursts.items()] + [cyl("f_st_trails", trails, M["f_funke"], 6)]
    ST["f_st_bl"] = [light("POINT", c, 0, (1.0, 0.7, 0.45)) for c in centers[:4]]
    for L in ST["f_st_bl"]: L.data.shadow_soft_size = 5
    ANCH["st_himmel"] = [Vector((X, 18, 38))]
    # Neujahrsmorgen: Müll, Kehrmaschine
    mu = [((X + rnd.uniform(-30, 30), rnd.uniform(-5, 5), 0.06), (rnd.uniform(0.2, 0.5), rnd.uniform(0.2, 0.5), rnd.uniform(0.08, 0.3)), rnd.randrange(3)) for _ in range(160)]
    st = [((X + rnd.uniform(-30, 30), rnd.uniform(-5, 5), 0.05), 0.015, 1.0, (rnd.uniform(-1, 1), rnd.uniform(-1, 1), 0.05)) for _ in range(60)]
    ST["f_st_muell"] = [B("f_st_muell", mu, [M["f_karton"], M["f_bat_r"], M["f_bat_k"]], 0.01), cyl("f_st_staebe", st, M["f_tisch"], 5)]
    ST["f_st_kehr"] = B("f_st_kehr", [((X - 8, 1.6, 1.2), (5, 2.3, 2.4)), ((X - 10.8, 1.6, 0.4), (0.6, 2.4, 0.5))], M["f_kehr"], 0.1)
    ANCH["st_muell"] = [Vector((X, -2, 0.5))]; ANCH["st_kehr"] = [Vector((X - 8, 1.6, 3))]
    light("AREA", (X, -40, 30), 2500, (0.45, 0.55, 0.9), 40)

    # ================= x=7800 Klinik-Notaufnahme + Feuerwehr
    X = 7800
    B("f_kl_boden", [((X, 0, -0.3), (80, 60, 0.4))], M["f_strasse"])
    B("f_kl_bau", [((X, 10, 6), (30, 10, 12))], M["f_klinik"], 0.1)
    B("f_kl_win", [((X - 13 + c * 2.2, 4.98, 2 + f * 3), (1.3, 0.04, 1.4)) for c in range(13) for f in range(4) if (c + f) % 3], M["win"])
    B("f_kl_dach", [((X, 3.5, 3.6), (12, 4, 0.3))], M["f_weiss"]); B("f_kl_tor", [((X, 4.98, 1.4), (5, 0.05, 2.8))], M["f_decke"])
    B("f_kl_kreuz", [((X + 9, 4.9, 10), (0.4, 0.05, 1.4)), ((X + 9, 4.9, 10), (1.4, 0.05, 0.4))], M["cross"] if "cross" in M else M["f_rtw"])
    B("f_kl_rtw", [((X - 2, -1, 1.4), (2.4, 6, 2.6)), ((X + 4.5, -2, 1.4), (2.4, 6, 2.6))], M["f_weiss"], 0.1)
    B("f_kl_rtw_s", [((X - 2, -1, 1.0), (2.45, 6.05, 0.3)), ((X + 4.5, -2, 1.0), (2.45, 6.05, 0.3))], M["f_rtw"])
    B("f_kl_fw", [((X - 10, -3, 1.6), (2.6, 8, 3.0))], M["f_fw"], 0.1)
    B("f_kl_blau", [((X - 2, -3.8, 2.8), (1.0, 0.3, 0.15)), ((X + 4.5, -4.8, 2.8), (1.0, 0.3, 0.15)), ((X - 10, -6.8, 3.2), (1.2, 0.3, 0.15))], M["f_blau"])
    ANCH["kl_blau"] = [Vector((X - 2, -3.8, 2.9)), Vector((X + 4.5, -4.8, 2.9)), Vector((X - 10, -6.8, 3.3))]
    ANCH["kl_tor"] = [Vector((X, 4.9, 3.2))]
    light("AREA", (X, -2, 3.55), 800, (1.0, 0.95, 0.9), 10); light("AREA", (X, -40, 25), 3000, (0.45, 0.55, 0.9), 40)

    # ================= x=7900 Schreibtisch mit Dokument
    X = 7900
    B("f_doc_tisch", [((X, 0, 0.72), (2.4, 1.3, 0.05))], M["f_tisch"])
    B("f_doc_papier", [((X, 0.05, 0.75), (0.62, 0.86, 0.004))], M["f_papier"])
    ANCH["fw_doc"] = [Vector((X - 0.31, 0.48, 0.753)), Vector((X + 0.31, 0.48, 0.753)), Vector((X + 0.31, -0.38, 0.753)), Vector((X - 0.31, -0.38, 0.753))]
    B("f_doc_lampe", [((X + 0.9, 0.4, 1.1), (0.25, 0.25, 0.1))], M["f_lampe"])
    light("SPOT", (X + 0.3, 0.1, 1.6), 40, (1.0, 0.8, 0.55))
    B("f_doc_batt", [((X - 0.8, -0.15, 0.86), (0.25, 0.25, 0.2))], M["f_bat_r"], 0.01)

    # ================= Karten-Pins (Modell-Karte bei y=200)
    P = ANCH.get("karte_P")
    if P:
        pins = {"enschede": (6.9, 52.22), "bremerhaven": (8.58, 53.55), "hamburg": (9.99, 53.55), "eitorf": (7.45, 50.77), "berlin": (13.4, 52.5),
                "freiberg": (13.34, 50.91), "bern": (7.45, 46.95), "amsterdam": (4.9, 52.37)}
        for nm, ll in pins.items(): ANCH[f"pin_{nm}"] = [Vector((*P(*ll), 0.35))]


def _set_regal(fill):
    import bpy
    o = bpy.data.objects.get("f_sm_ware")
    if o: bpy.data.objects.remove(o)
    keep = [(i["c"], i["s"], i["m"]) for i in S.STATE_OBJ["f_sm_items"] if i["r"] < fill]
    if keep: B("f_sm_ware", keep, [S.M[k] for k in ("f_bat_r", "f_bat_b", "f_bat_g", "f_bat_v", "f_bat_k")], 0.01)


def state(stadt, st):
    global S
    S = stadt; ST, emit = S.STATE_OBJ, S.emit
    if "f_li_rauch" not in ST: return
    g = st.get
    def vis(key, on):
        v = ST[key]
        for o in (v if isinstance(v, list) else [v]): o.hide_render = not on
    ex = g("explo", 0)
    vis("f_li_truemmer", ex); vis("f_li_glut", ex); vis("f_li_rauch", ex); vis("f_li_ganz", not ex)
    emit("f_glut", 9.0); ST["f_li_exl"].data.energy = 9000 * ex
    emit("f_fenster", 6.0 * g("fab_licht", 1)); emit("f_raute", 1.5)
    vis("f_wb_front", not g("cut", 0)); vis("f_wb_huelle", not g("cut", 0)); vis("f_wb_innen", g("cut", 0))
    for k in ("f_stern_r", "f_stern_g", "f_stern_b"): emit(k, 3.0)
    en = g("enschede", 0)   # 0 = ruhig, 1 = Feuer, 2 = Explosion
    vis("f_en_nah", en < 2); vis("f_en_ruinen", en >= 2); vis("f_en_lager", en < 2); vis("f_en_krater", en >= 2)
    vis("f_en_rauch_k", en == 1); vis("f_en_rauch_g", en >= 2); vis("f_en_feuer", en == 1); vis("f_en_fwb", en >= 1)
    ST["f_en_l1"].data.energy = 4000 if en == 1 else 0; ST["f_en_l2"].data.energy = 60000 if en >= 2 else 0
    emit("f_blau", 8.0)
    _set_regal(g("regal", 1.0))
    vis("f_sm_kunden", g("kunden", 1))
    z = g("zuend", 0); vis("f_st_zuend", z); emit("f_funke", 25.0 * max(z, g("boom", 0))); ST["f_st_zl"].data.energy = 15 * z
    b = g("boom", 0); vis("f_st_boom", b)
    for k in ("f_bu_r", "f_bu_g", "f_bu_y", "f_bu_b", "f_bu_w"): emit(k, 5.0 * b)
    for L in ST["f_st_bl"]: L.data.energy = 30000 * b
    mo = g("morgen", 0); vis("f_st_muell", mo); vis("f_st_kehr", mo); vis("f_st_leute", not mo)
