"""Kameras der GPS-Welt (engine/stadt_gps.py) + Stadt. SETS[name] = (loc, tgt, lens, Grundzustand, Anker)."""
TOWN = ["uhr", "tafel", "markt", "haus"]
PINS = ["pin_" + p for p in "tartu helsinki kaliningrad berlin moskau frankfurt mainflingen warschau stockholm riga vilnius london".split()]
SETS = {
 # Weltall x=3000
 "all_total":   ((3014, -34, 16), (3000, 4, 4), 30, {}, ["sat_body", "orbit"]),
 "sat_nah":     ((3006.5, -8.5, 15), (3000, 0, 11.6), 34, {"sats": 0}, ["sat_body"]),
 "sat_unten":   ((3003.5, -6, 4.5), (3000, 0, 11.5), 28, {"sats": 0}, ["sat_body"]),
 "sat_innen":   ((3001.4, -4.2, 13.0), (3000, 0, 12.1), 40, {"sats": 0, "sat_cut": 1}, ["sat_uhren"]),
 "erde_bogen":  ((3000, -40, 26), (3000, 30, -2), 26, {}, ["sat_body", "orbit"]),
 # Anflug x=3100
 "flug_total": ((3060.0, 2960.0, 72.0), (3100.0, 3010.0, 58.0), 30, {}, ["plane", "rwy"]),
 "flug_hinten": ((3108.0, 2945.0, 66.0), (3100.0, 3060.0, 40.0), 32, {}, ["plane", "rwy"]),
 "flug_seite": ((3150.0, 3015.0, 62.0), (3100.0, 3005.0, 58.0), 26, {}, ["plane"]),
 "flug_unten": ((3090.0, 3070.0, 8.0), (3100.0, 3000.0, 58.0), 24, {}, ["plane"]),
 # Cockpit x=3200
 "cockpit": ((3200.0, 1498.4, 1.55), (3200.0, 1501.5, 1.1), 24, {}, ["cp_disp_l", "cp_disp_c", "cp_disp_c2", "cp_disp_r"]),
 "cockpit_disp": ((3199.7, 1500.2, 1.25), (3199.7, 1501.0, 0.86), 34, {}, ["cp_disp_l", "cp_disp_c"]),
 # Straße x=3300
 "strasse_total": ((3314, -34, 24), (3300, 4, 5), 28, {}, ["haus_mine", "gps_ant", "rtw"]),
 "mast_unten":  ((3299.0, 0.6, 0.9), (3302, 6, 14), 26, {}, []),
 "mast_schrank": ((3299.2, 0.6, 1.9), (3300.4, 4.4, 1.6), 30, {}, ["gps_ant", "schrank_uhr"]),
 "gps_antenne": ((3301.5, 2.9, 2.75), (3300.9, 4.4, 2.42), 45, {}, ["gps_ant"]),
 "schrank_innen": ((3300.4, 2.3, 1.75), (3300.4, 4.4, 1.45), 30, {"schrank_cut": 1}, ["schrank_uhr"]),
 "dein_haus":   ((3283.5, -7.5, 2.0), (3288, 3, 3.0), 30, {}, ["haus_mine"]),
 "rtw_strasse": ((3283, -12, 2.2), (3294, -5.5, 1.3), 28, {"blau": 1}, ["rtw"]),
 "masten_fern": ((3300, -40, 6), (3300, 40, 16), 30, {}, ["masten_fern"]),
 # Rechenzentrum x=3400
 "rz_gang":     ((3400, -11, 1.6), (3400, 10, 1.5), 22, {}, ["srv_uhr"]),
 "rz_uhr":      ((3400, 6.5, 2.1), (3400, 10.9, 2.3), 30, {}, ["srv_uhr"]),
 "rz_atom":     ((3399.2, -11.3, 1.4), (3401.3, -9.6, 1.2), 30, {"uhr": 1}, ["atomuhr"]),
 # Schiff x=3600
 "schiff_total": ((3560.0, -3110.0, 30.0), (3600.0, -3000.0, 6.0), 28, {}, ["schiff"]),
 "schiff_bug": ((3625.0, -2925.0, 14.0), (3600.0, -3000.0, 8.0), 26, {}, ["schiff"]),
 "bruecke": ((3662.3, -1501.2, 1.9), (3659.4, -1499.0, 1.2), 26, {}, ["br_disp", "br_disp2"]),
 "bruecke_disp": ((3659.2, -1500.7, 1.45), (3659.2, -1499.1, 1.25), 30, {}, ["br_disp"]),
 # Umspannwerk x=3700
 "uw_total":    ((3725, -30, 12), (3700, 4, 3), 30, {}, []),
 # Langwelle x=3800
 "lw_total": ((3790.0, 5850.0, 25.0), (3805.0, 6010.0, 60.0), 30, {}, ["lw_mast"]),
 # Schreibtisch x=3900
 "doc_nah":     ((3900.0, -0.42, 1.32), (3900.0, 0.05, 0.77), 38, {}, ["g_doc"]),
 "doc_total":   ((3901.4, -1.6, 1.55), (3900.0, 0.15, 0.8), 30, {}, ["g_doc"]),
 # Flughafen x=4000
 "fh_total": ((3920.0, -6200.0, 40.0), (4000.0, -6000.0, 0.0), 30, {}, ["fh_bahn"]),
 "fh_bahn": ((4000.0, -6190.0, 4.0), (4000.0, -5900.0, 0.0), 28, {}, ["fh_bahn"]),
 # Stadt + Leitstand + Karten
 "stadt_total": ((-4, -30, 16), (0, -1, 0), 40, {"lights": 0.8}, TOWN),
 "route_total": ((-14, -18, 11), (-3, 0, 0), 34, {"lights": 0.75}, TOWN),
 "rathaus_uhr": ((0.6, 4.0, 1.4), (0, 7.5, 2.0), 50, {}, ["uhr"]),
 "bahnhof_tafel": ((-7.4, 4.4, 1.25), (-8, 7.1, 1.25), 42, {}, ["tafel"]),
 "leitstand":   ((1200, -2.8, 1.75), (1200, 2.5, 1.6), 26, {}, ["screen_l", "screen_c", "screen_r"]),
 "karte_eu":    ((-3, 168, 38), (-3, 197, 0), 35, {}, PINS),
 "karte_ost":   ((14, 196, 22), (16, 212, 0), 36, {}, PINS),
}
