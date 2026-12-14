"""Kameras der Feuerwerk-Welt (engine/stadt_feuer.py) + Stadt. SETS[name] = (loc, tgt, lens, Grundzustand, Anker)."""
TOWN = ["uhr", "tafel", "markt", "haus"]
PINS = ["pin_" + p for p in "enschede bremerhaven hamburg eitorf berlin freiberg bern amsterdam".split()]
LX, WX, HX, SX, EX, GX, MX, TX, KX, DX = 7000, 7100, 7200, 7300, 7400, 7500, 7600, 7700, 7800, 7900
SETS = {
 # Liuyang
 "li_total":   ((LX - 32, -46, 19), (LX, 14, 1.5), 30, {}, ["fab_werk", "fab_explo"]),
 "li_werk":    ((LX - 3.2, -4.6, 2.0), (LX - 5, 2, 1.1), 30, {}, ["fab_werk"]),
 "li_tisch":   ((LX - 6.85, 0.5, 1.5), (LX - 5.9, 2.2, 0.88), 28, {}, ["fab_werk"]),
 "li_kartons": ((LX + 0.5, -7.5, 2.0), (LX + 4, -2.5, 0.8), 30, {}, ["fab_kartons"]),
 "li_explo":   ((LX + 4, -34, 9), (LX + 5, 20, 9), 26, {"explo": 1, "fab_licht": 0.3}, ["fab_explo"]),
 # Werkbank Batterie
 "wb_total":   ((WX + 1.0, -1.7, 1.45), (WX, 0, 0.92), 32, {}, ["fb_batt", "fb_label"]),
 "wb_nah":     ((WX + 0.35, -1.0, 1.25), (WX, 0, 0.92), 36, {"cut": 1}, ["fb_innen"]),
 "wb_label":   ((WX + 0.12, -1.45, 1.05), (WX, 0, 0.93), 40, {}, ["fb_label"]),
 # Hafen China, See
 "hf_total":   ((HX - 75, -75, 34), (HX, 2, 4), 30, {}, ["hf_schiff", "hf_gefahr"]),
 "hf_container": ((HX + 20.5, 0.8, 2.3), (HX + 24.5, 8.0, 1.5), 30, {}, ["hf_label", "hf_gefahr"]),
 "hf_kran":    ((HX - 34, -46, 7), (HX - 14, -4, 20), 24, {}, ["hf_schiff"]),
 "see_total":  ((SX - 95, -70, 22), (SX, 0, 4), 30, {}, ["see_schiff"]),
 "see_nah":    ((SX - 70, -24, 5), (SX - 25, 0, 8), 28, {}, ["see_schiff"]),
 # Enschede (Nachmittag)
 "en_total":   ((EX - 70, -95, 55), (EX, 0, 0), 30, {"day": 0.7}, ["en_lager", "en_viertel"]),
 "en_lager":   ((EX - 26, -38, 12), (EX - 3, 0, 3), 30, {"day": 0.7}, ["en_lager", "fw_blau"]),
 "en_fw":      ((EX - 22, -26, 4.2), (EX - 4, -8, 2.5), 28, {"day": 0.7, "enschede": 1}, ["fw_blau", "en_lager"]),
 # Lager Deutschland
 "la_total":   ((GX + 12, -11.5, 4.5), (GX - 4, 0, 4), 26, {}, ["la_regal", "la_schild"]),
 # Supermarkt
 "sm_total":   ((MX, -7.5, 2.3), (MX, 1.5, 1.0), 28, {}, ["fs_regal", "fs_schild", "fs_kunden"]),
 "sm_nah":     ((MX + 1.4, -2.4, 1.55), (MX, 1.4, 0.9), 32, {}, ["fs_regal"]),
 "sm_schild":  ((MX - 0.2, -3.2, 2.2), (MX, 2.6, 2.6), 36, {}, ["fs_schild"]),
 # Straße Silvesternacht
 "st_total":   ((TX - 22, -2.6, 1.8), (TX + 10, 4, 9), 22, {"zuend": 1}, ["st_batt", "st_himmel"]),
 "st_batt":    ((TX - 1.0, -5.7, 0.75), (TX + 1.0, -4.0, 0.35), 32, {"zuend": 1}, ["st_batt"]),
 "st_himmel":  ((TX - 2, -1.5, 1.6), (TX, 18, 26), 20, {"boom": 1}, ["st_himmel"]),
 "st_morgen":  ((TX - 20, -2.2, 2.4), (TX + 2, 0, 0.3), 26, {"morgen": 1, "day": 0.35}, ["st_muell", "st_kehr"]),
 # Klinik
 "kl_total":   ((KX + 7, -19, 4.2), (KX, 3, 3), 28, {}, ["kl_blau", "kl_tor"]),
 # Schreibtisch
 "doc_nah":    ((DX, -0.42, 1.32), (DX, 0.05, 0.77), 38, {}, ["fw_doc"]),
 "doc_total":  ((DX + 1.4, -1.6, 1.55), (DX, 0.15, 0.8), 30, {}, ["fw_doc"]),
 # Stadt, Leitstand, Karte
 "stadt_total": ((-4, -30, 16), (0, -1, 0), 40, {"lights": 0.8}, TOWN),
 "rathaus_uhr": ((0.6, 4.0, 1.4), (0, 7.5, 2.0), 50, {}, ["uhr"]),
 "bahnhof_tafel": ((-7.4, 4.4, 1.25), (-8, 7.1, 1.25), 42, {}, ["tafel"]),
 "haus_nacht": ((-13.6, -11.2, 1.3), (-12.0, -8.6, 0.8), 40, {"mine": 1, "lights": 0.6}, ["haus"]),
 "leitstand":   ((1200, -2.8, 1.75), (1200, 2.5, 1.6), 26, {}, ["screen_l", "screen_c", "screen_r"]),
 "karte_eu":    ((6, 166, 40), (6, 198, 0), 32, {}, PINS),
 "karte_nl":    ((-3, 191, 16), (-2.5, 202, 0), 34, {}, PINS),
 "karte_de":    ((-1, 189, 14), (-1, 201, 0), 36, {}, PINS),
 "karte_ch":    ((-2, 183, 16), (-2.5, 195, 0), 34, {}, PINS),
}
