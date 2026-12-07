"""Kameras der Gas-Welt (engine/stadt_gas.py) + Stadt. SETS[name] = (loc, tgt, lens, Grundzustand, Anker)."""
TOWN = ["uhr", "tafel", "markt", "haus"]
PINS = ["pin_" + p for p in "norwegen nordsee emden rehden wilhelmshaven brunsbuettel mukran bonn ludwigshafen sheffield sofia breitbrunn berlin niederlande belgien".split()]
ROUTES = ["rt_norwegen", "rt_nl", "rt_be", "rt_lng", "rt_ukraine"]
TX = 4999.45; VX = TX - 6.8; GX = 5003.5
SETS = {
 # Sheffield x=5000
 "sh_total":   ((4988.0, -12.0, 15.0), (4998.5, 0.0, 0.5), 30, {}, ["sh_tuer", "sh_grube", "sh_van"]),
 "sh_tuer":    ((TX - 1.7, -1.4, 1.7), (TX, 1.9, 1.25), 32, {}, ["sh_tuer"]),
 "sh_tuer_nah": ((TX - 0.7, 0.1, 1.55), (TX + 0.05, 1.95, 1.3), 34, {}, ["sh_tuer"]),
 "sh_grube":   ((GX - 3.2, -4.8, 2.6), (GX, -1.0, -0.2), 30, {}, ["sh_grube"]),
 "sh_van":     ((VX + 5.0, -3.9, 1.5), (VX, -1.2, 1.2), 30, {}, ["sh_van"]),
 "sh_strasse": ((5013.0, -1.6, 0.7), (4990.0, -0.6, 1.6), 26, {}, ["sh_tuer"]),
 # Querschnitt Straße x=5050
 "qs_total":   ((5050.0, -13.0, 0.4), (5050.0, 0.6, -0.5), 40, {}, ["qs_gasrohr", "qs_rohr_quad", "qs_riss"]),
 "qs_riss":    ((5053.2, -5.5, -1.2), (5052.6, 0.6, -1.5), 36, {}, ["qs_gasrohr", "qs_riss"]),
 # Dein Haus x=5100
 "haus_aussen": ((5093.0, -11.5, 3.0), (5100.0, -1.0, 1.6), 32, {}, ["haus_druck"]),
 "haus_cut":    ((5100.0, -9.5, 1.2), (5100.0, 0.0, 0.9), 30, {"haus_cut": 1}, ["dh_rohr", "zaehler", "therme"]),
 "therme_nah":  ((5100.35, -0.7, 1.05), (5100.8, 1.4, 0.85), 30, {}, ["therme"]),
 "zaehler_nah": ((5099.5, -1.5, 0.45), (5099.0, 0.1, 0.0), 30, {}, ["zaehler"]),
 # Fernleitung x=5200
 "fern_total":   ((5168.0, 970.0, 4.0), (5200.0, 1000.0, 1.0), 30, {}, ["fern_route", "verdichter"]),
 "fern_station": ((5194.0, 990.0, 3.0), (5210.0, 1010.0, 3.0), 28, {}, ["verdichter", "fern_route"]),
 # Speicher x=5300
 "sp_oben":    ((5286.0, -14.0, 6.0), (5300.0, 4.0, 0.0), 30, {}, []),
 "sp_cut":     ((5300.0, -44.0, -5.5), (5300.0, 0.0, -6.5), 35, {}, ["kaverne", "poren", "sp_steig_k", "sp_steig_p"]),
 "sp_kaverne": ((5291.2, -17.0, -8.3), (5291.2, 0.0, -8.6), 40, {}, ["kaverne", "kav_quad", "turm", "sp_steig_k"]),
 "sp_poren":   ((5310.0, -19.0, -8.3), (5310.0, 0.0, -8.6), 40, {}, ["poren", "poren_quad", "sp_steig_p"]),
 # Flüssiggas x=5400
 "lng_total": ((5310.0, -1080.0, 30.0), (5400.0, -980.0, 5.0), 30, {}, ["lng_schiff", "lng_route"]),
 "lng_nah":   ((5422.0, -1002.0, 6.0), (5390.0, -978.0, 8.0), 28, {}, ["lng_schiff", "lng_route"]),
 # Glashütte x=5500, Chemie x=5600
 "glas_wanne": ((5505.0, -4.0, 2.8), (5499.0, 1.5, 1.8), 28, {}, ["glas"]),
 "glas_total": ((5510.0, -9.0, 4.0), (5500.0, 2.0, 2.0), 26, {}, ["glas"]),
 "chemie_total": ((5550.0, 1940.0, 15.0), (5600.0, 2005.0, 10.0), 30, {}, ["chemie"]),
 # Dokument x=5700, Schule x=5800
 "doc_nah":   ((5700.0, -0.42, 1.32), (5700.0, 0.05, 0.77), 38, {}, ["gas_doc"]),
 "doc_total": ((5701.4, -1.6, 1.55), (5700.0, 0.15, 0.8), 30, {}, ["gas_doc"]),
 "schule_total": ((5794.0, -16.0, 3.0), (5800.0, 4.0, 3.0), 30, {}, ["schule"]),
 # Stadt, Leitstand, Karte
 "stadt_total": ((-4, -30, 16), (0, -1, 0), 40, {"lights": 0.8}, TOWN),
 "rathaus_uhr": ((0.6, 4.0, 1.4), (0, 7.5, 2.0), 50, {}, ["uhr"]),
 "bahnhof_tafel": ((-7.4, 4.4, 1.25), (-8, 7.1, 1.25), 42, {}, ["tafel"]),
 "haus_nacht": ((-13.6, -11.2, 1.3), (-12.0, -8.6, 0.8), 40, {"mine": 1, "lights": 0.6}, ["haus"]),
 "haus_aussen_t": ((-15.0, -13.5, 2.4), (-12.0, -8.2, 0.6), 38, {"mine": 1}, ["haus"]),
 "leitstand":   ((1200, -2.8, 1.75), (1200, 2.5, 1.6), 26, {}, ["screen_l", "screen_c", "screen_r"]),
 "karte_eu":    ((-3, 168, 38), (-3, 197, 0), 35, {}, PINS + ROUTES),
 "karte_nord":  ((-1, 192, 22), (-1, 206, 0), 36, {}, PINS + ROUTES),
 "karte_de":    ((-1, 189, 14), (-1, 201, 0), 36, {}, PINS + ROUTES),
 "karte_sued":  ((8, 172, 26), (10, 190, 0), 36, {}, PINS + ROUTES),
}
