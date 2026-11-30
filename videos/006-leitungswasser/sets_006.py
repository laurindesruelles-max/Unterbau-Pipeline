"""Kameras der Wasser-Welt (engine/stadt_wasser.py) + Stadt. SETS[name] = (loc, tgt, lens, Grundzustand, Anker)."""
TOWN = ["uhr", "tafel", "markt", "haus"]
PINS = ["pin_" + p for p in "lauenau hamburg berlin muenchen ahrtal gruenheide bodensee bremen harz hessen hannover stuttgart badmergentheim".split()]
DAY = {"day": 0.6}
SETS = {
 # Küche x=5000 (Mittag)
 "hahn_makro":  ((5000.25, 0.82, 1.24), (5000.0, 1.13, 1.1), 40, {"fliesst": 0}, ["hahn"]),
 "hahn_nah":    ((5000.5, 0.35, 1.3), (5000.0, 1.15, 1.0), 38, {"fliesst": 0}, ["hahn"]),
 "kueche":      ((5001.6, -1.6, 1.6), (5000.0, 1.2, 1.0), 26, {"fliesst": 0}, ["hahn"]),
 # Dorf x=5100, y+2000 (Mittag)
 "dorf_total":  ((5120, 1960, 16), (5100, 2002, 2), 30, DAY, ["lf", "hb_front"]),
 "dorf_lf":     ((5091, 1991.5, 2.0), (5098, 1996.8, 1.5), 30, DAY, ["lf"]),
 "dorf_hb":     ((5134, 2016, 3.0), (5140, 2030, 2.6), 32, DAY, ["hb_front"]),
 "dorf_strasse": ((5076, 1994, 1.7), (5110, 1997, 2.0), 28, DAY, ["lf"]),
 # Untergrund x=5200
 "unter_total": ((5200, -30, -3), (5200, 0, -4), 34, {}, ["tropfen", "gw_label"]),
 "unter_regen": ((5194, -14, 1.5), (5196, 0, -1.5), 28, {}, ["tropfen"]),
 "unter_brunnen": ((5210, -16, -3), (5206, 0, -3.5), 30, {}, ["tropfen"]),
 # Wasserwerk x=5300
 "ww_halle":    ((5288, -8, 3.5), (5300, 4, 2.2), 24, {}, []),
 "ww_filter":   ((5296, -1.5, 1.6), (5302, 4.5, 2.8), 28, {}, []),
 "ww_kaskade":  ((5300, -6, 2.5), (5304, -1, 1.0), 30, {}, []),
 # Hochbehälter x=5400
 "hb_cut":      ((5392, -16, 6.5), (5399, 3, 4.0), 30, {"hb": 0.85}, ["hb_cut"]),
 "hb_nah":      ((5398, -6, 5.2), (5396, 3, 4.0), 30, {"hb": 0.85}, ["hb_cut"]),
 "wasserturm":  ((5440, -12, 3), (5430, 10, 15), 26, {}, ["wasserturm"]),
 "hb_stadt":    ((5380, -70, 18), (5400, -10, 4), 30, {"hb": 0.85}, ["hb_cut", "wasserturm"]),
 # Straße x=5500
 "rohr_cut":    ((5497, -14, 0.4), (5500, 1, -1.0), 30, {}, ["rohr_fluss", "rohr_label"]),
 "rohr_nah":    ((5503, -5, -0.8), (5504, 1, -1.3), 32, {}, ["rohr_fluss"]),
 # Hamburg x=5600, y-2000
 "hh_fluss":    ((5560, -1955, 12), (5600, -1990, 3), 30, {}, []),
 "hh_filter":   ((5650, -2060, 14), (5634, -2035, 0.5), 30, {}, ["hh_filter"]),
 "hh_grenze":   ((5536, -2040, 1.8), (5580, -2040, 3.5), 28, {}, ["gs_hamburg", "gs_altona"]),
 # Labor x=5700
 "doc_nah":     ((5700.0, -0.42, 1.32), (5700.0, 0.05, 0.77), 38, {}, ["w_doc"]),
 "doc_total":   ((5701.4, -1.6, 1.55), (5700.0, 0.15, 0.8), 30, {}, ["w_doc"]),
 # Pumpwerk x=5800
 "pw_total":    ((5786, -16, 5), (5802, 3, 1.5), 30, {"aggr": 1}, []),
 # Notbrunnen x=5900
 "notbrunnen":  ((5898.2, -1.5, 1.3), (5900, 2, 1.0), 30, {}, ["notbrunnen"]),
 # Fabrik x=6000, y+4000
 "fabrik_total": ((5900, 3800, 60), (6000, 4030, 5), 30, {}, []),
 # Stadt + Leitstand + Karten
 "stadt_total": ((-4, -30, 16), (0, -1, 0), 40, {"lights": 0.8}, TOWN),
 "route_total": ((-14, -18, 11), (-3, 0, 0), 34, {"lights": 0.75}, TOWN),
 "rathaus_uhr": ((0.6, 4.0, 1.4), (0, 7.5, 2.0), 50, {}, ["uhr"]),
 "bahnhof_tafel": ((-7.4, 4.4, 1.25), (-8, 7.1, 1.25), 42, {}, ["tafel"]),
 "leitstand":   ((1200, -2.8, 1.75), (1200, 2.5, 1.6), 26, {}, ["screen_l", "screen_c", "screen_r"]),
 "karte_de":    ((0, 178, 18), (0, 200, 0), 45, {}, PINS),
 "karte_nord":  ((-0.5, 196, 9), (-0.5, 204.5, 0), 42, {}, PINS),
 "karte_sued":  ((1, 180, 10), (1, 190, 0), 42, {}, PINS),
 "karte_eu":    ((-3, 168, 38), (-3, 197, 0), 35, {}, PINS),
}
