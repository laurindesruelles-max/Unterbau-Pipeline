"""Kameras der Weihnachtsbaum-Welt (engine/stadt_baum.py) + Stadt. SETS[name] = (loc, tgt, lens, Grundzustand, Anker)."""
TOWN = ["uhr", "tafel", "markt", "haus"]
PINS = ["pin_" + p for p in "tlugi tiflis daenemark sauerland sachsen bw hessen berlin".split()]
ROUTES = ["rt_saat", "rt_dk_de", "rt_tlugi_de"]
GX, ZX, SX, BX, PX, NX, VX, WX, DX = 6000, 6100, 6150, 6200, 6300, 6400, 6500, 6600, 6700
SETS = {
 # Georgien, Tlugi-Wald
 "ge_spitze":  ((GX - 3.0, -4.2, 29.9), (GX - 0.35, 1.75, 28.9), 30, {}, ["ge_pfluecker", "ge_spitze"]),
 "ge_total":   ((GX - 38, -62, 24), (GX, 5, 19), 30, {}, ["ge_pfluecker", "ge_spitze"]),
 "ge_berge":   ((GX + 10, -95, 12), (GX, 40, 26), 28, {}, ["ge_spitze"]),
 "ge_unten":   ((GX + 6.5, -12.5, 2.4), (GX, -5, 1.0), 30, {}, ["ge_waage", "ge_saecke"]),
 "ge_runter":  ((GX - 0.9, 0.6, 31.0), (GX - 3.0, -3.0, 0.0), 22, {}, ["ge_saecke"]),
 "ge_hoch":    ((GX - 2.5, -4.5, 1.6), (GX - 0.2, 2.0, 26.0), 22, {}, ["ge_pfluecker"]),
 "ge_tal":     ((GX + 18, -36, 5.5), (GX + 32, -23, 1.8), 30, {}, ["ge_lkw"]),
 # Zapfen im Schnitt, Saatgut-Lager, Baumschule
 "zs_nah":     ((ZX - 0.15, -1.7, 1.65), (ZX - 0.05, 0.5, 1.1), 40, {}, ["zs_zapfen", "zs_samen"]),
 "zs_total":   ((ZX + 1.8, -3.0, 2.1), (ZX + 0.1, 0.4, 1.0), 30, {}, ["zs_zapfen", "zs_samen"]),
 "sl_total":   ((SX - 7.0, -5.5, 3.0), (SX, 2.0, 1.2), 26, {}, ["sl_saecke", "sl_maschine"]),
 "bs_total":   ((BX - 12, -12, 4.5), (BX, 0, 0.3), 28, {}, ["bs_beet"]),
 "bs_nah":     ((BX - 2.2, -3.6, 0.7), (BX, -1.2, 0.2), 34, {}, ["bs_beet"]),
 # Plantage Sauerland
 "pl_total":   ((PX - 40, -58, 18), (PX, -5, 0), 30, {}, ["pl_reihe", "pl_arbeiter"]),
 "pl_reihe":   ((PX - 31.5, -21.2, 1.5), (PX, -20.6, 1.0), 26, {}, ["pl_reihe"]),
 "pl_arbeiter": ((PX - 7.6, -23.2, 1.9), (PX - 4.8, -19.0, 1.2), 32, {"jahr": 8}, ["pl_arbeiter"]),
 "pl_duerre":  ((PX - 6.5, -27.5, 1.1), (PX - 3.0, -22.0, 0.2), 30, {}, ["pl_duerre"]),
 # Ernte, Stand, Wohnzimmer, Schreibtisch
 "ne_total":   ((NX - 8.5, -10.5, 4.2), (NX + 1, -1, 1.0), 28, {}, ["ne_trichter", "ne_lkw"]),
 "ne_trichter": ((NX + 2.8, -3.4, 1.9), (NX + 0.6, 0.0, 1.1), 32, {}, ["ne_trichter"]),
 "ne_lkw":     ((NX + 19, -15, 4.0), (NX + 6, -6, 1.8), 30, {}, ["ne_lkw"]),
 "vs_total":   ((VX - 0.5, -11.5, 2.6), (VX, 0.5, 1.3), 28, {}, ["vs_stand", "vs_kunde", "preis"]),
 "vs_preis":   ((VX + 2.6, -4.6, 1.8), (VX + 5.2, -1.6, 1.6), 32, {}, ["preis"]),
 "wz_total":   ((WX + 2.6, -2.9, 1.5), (WX - 2.3, 1.8, 1.1), 28, {}, ["wz_baum", "wz_spitze"]),
 "wz_spitze":  ((WX - 2.35, 0.45, 2.55), (WX - 2.6, 1.9, 2.25), 40, {}, ["wz_spitze"]),
 "doc_nah":    ((DX, -0.42, 1.32), (DX, 0.05, 0.77), 38, {}, ["bm_doc"]),
 "doc_total":  ((DX + 1.4, -1.6, 1.55), (DX, 0.15, 0.8), 30, {}, ["bm_doc"]),
 # Stadt, Leitstand, Karte
 "stadt_total": ((-4, -30, 16), (0, -1, 0), 40, {"lights": 0.8}, TOWN),
 "rathaus_uhr": ((0.6, 4.0, 1.4), (0, 7.5, 2.0), 50, {}, ["uhr"]),
 "bahnhof_tafel": ((-7.4, 4.4, 1.25), (-8, 7.1, 1.25), 42, {}, ["tafel"]),
 "haus_nacht": ((-13.6, -11.2, 1.3), (-12.0, -8.6, 0.8), 40, {"mine": 1, "lights": 0.6}, ["haus"]),
 "haus_aussen_t": ((-15.0, -13.5, 2.4), (-12.0, -8.2, 0.6), 38, {"mine": 1}, ["haus"]),
 "markt_aussen": ((3.6, -14.5, 2.6), (0.0, -8.6, 0.5), 34, {}, ["markt"]),
 "leitstand":   ((1200, -2.8, 1.75), (1200, 2.5, 1.6), 26, {}, ["screen_l", "screen_c", "screen_r"]),
 "karte_eu":    ((16, 160, 46), (16, 196, 0), 32, {}, PINS + ROUTES),
 "karte_ge":    ((33, 168, 16), (33, 186, 0), 34, {}, PINS + ROUTES),
 "karte_dk":    ((0, 190, 20), (-0.5, 204, 0), 34, {}, PINS + ROUTES),
 "karte_de":    ((-1, 189, 14), (-1, 201, 0), 36, {}, PINS + ROUTES),
}
