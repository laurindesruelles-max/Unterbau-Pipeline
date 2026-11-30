"""Video 006 „Woher dein Leitungswasser wirklich kommt“: Bild-Drehbuch → bilddrehbuch.json, shots.json (engine/stadt.py --extra notruf,wasser),
plan.json (engine/stadtcomp.py), motion-Jobs (engine/motion_ub.py). Satzzeiten aus v6/saetze.json (Parakeet-Wortzeiten).
python3 plan_006.py WORK OUTDIR [--build-motion]"""
import json, sys, os, hashlib
sys.path.insert(0, "/home/claude/unterbau-pipeline/engine"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sets_006 import SETS
WORK, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
S = json.load(open(os.path.join(WORK, "v6/saetze.json")))
V = WORK + "/vid/"; SC = WORK + "/scr/"

DH, CD, LA, QS, TF, MK, ZW, LW, BW = "Dein Haus", "Countdown in der Welt", "Lichter gehen aus", "Querschnitt", "Tilt-Shift-Flug", "Modell-Karte", "Zahl in der Welt", "Leben in der Welt", "Bildschirm in der Welt"
RL, WS = "Regale leeren sich", "Warenstrom"
FZ, AK2, LR, HB, WK, AD = "Fallblatt-Zahl (`motion` counter)", "Ablauf-Kette 2D (`motion` flow)", "Lichter-aus-Raster (`motion` grid)", "Häuserzeilen-Balken (`motion` bars)", "Warenstrom-Karte (`motion` map)", "Anzeigetafel dreht sich (`motion` flip)"
NP, MR, NK, TN, SZ, RF, LT, MW = "Netz-Puls", "Menschen reagieren", "Netzwerk-Karte", "Tag-Nacht-Zeitraffer", "Steuerzentrale", "Rückflug zum Anfang", "Lagerbestand-Turm", "Modellbahn-Warenstrom"
FR = "Fluss in Rohren"

def b(st, zeigt, anim, gen="exakt", inh=("geschehen",), neu="", **kw): return dict(k="b", set=st, zeigt=zeigt, anim=anim, gen=gen, inh=list(inh), neu=neu, **kw)
def mo(comp, props, zeigt, anim, gen="exakt", inh=("zahl",), neu="", **kw): return dict(k="mo", comp=comp, props=props, zeigt=zeigt, anim=anim, gen=gen, inh=list(inh), neu=neu, **kw)
def cl(f, zeigt, ss=0.0, gen="exakt", inh=("geschehen",), neu="", **kw): return dict(k="cl", video=V + f, ss=ss, zeigt=zeigt, anim=BW, gen=gen, inh=list(inh), neu=neu, **kw)
def LB(text, anchor=None, sub=None, t0=0.15): d = {"type": "label", "text": text, "t0": t0}; d.update({"anchor": anchor} if anchor else {"pos": (800, 90)}); d.update({"sub": sub} if sub else {}); return d
def T(*texts, anchor="tafel", **kw): return {"type": "tafel", "anchor": anchor, "texts": list(texts), **kw}
def SCR(img=None, anchor="w_doc", video=None, ss=0.0): return {"type": "screen", "anchor": anchor, **({"video": video, "ss": ss} if video else {"img": SC + img})}
def CLK(a, b_, anchor="uhr", t0=0.05, tl=0.8): return {"type": "clock", "anchor": anchor, "from": a, "to": b_, "t0": t0, "tl": tl}
GREY = {"type": "grey", "amount": 0.85, "t0": 0}
def DOTS(path, n=12, sp=0.05, r=5): return {"type": "dots", "path": path, "n": n, "speed": sp, "r": r}
BLINK = {"type": "blink", "anchors": ["lf"]}
Z = {}
DRY = {"fliesst": 0}; WET = {"fliesst": 1}

SH = {
 0: [b("hahn_makro", "Makro: der Wasserhahn in einer Küche in Niedersachsen, Mittagslicht", LW, A=DRY)],
 1: [b("hahn_nah", "Der Hebel ist aufgedreht", LW, A=DRY)],
 2: [b("hahn_makro", "Kein Tropfen kommt aus dem Hahn", LW, A=DRY, neu="frage:trocken", fx=[LB("Kein Tropfen", None, None, 0.3)])],
 3: [b("karte_de", "Modellkarte: Lauenau in Niedersachsen leuchtet auf, Samstag 8. August 2020", MK, inh=("ort", "zeit"), fx=[LB("Lauenau · Sa., 8. August 2020", "pin_lauenau")])],
 4: [b("dorf_total", "Das Dorf am heißen Mittag von oben – Frage: Wie kann ein Hahn trocken bleiben?", TF, inh=("ort",), fx=[LB("Wie kann ein Hahn trocken bleiben?", None, None, 0.2)])],
 5: "merge",
 6: [b("kueche", "Die Küche: auch beim Nachbarn kommt nichts", MR, A=DRY)],
 7: [b("dorf_strasse", "Dorfstraße, Einblendung fast 4.000 Menschen ohne Wasser", MR, inh=("zahl",), fx=[LB("fast 4.000 Menschen", None, "ohne Wasser aus dem Hahn", 0.15)])],
 8: [cl("px7012.mp4", "Echter Clip: Blaulicht auf einem Feuerwehrfahrzeug", 0.5), b("dorf_lf", "Tanklöschfahrzeug im Ort, Menschen stehen mit Kanistern an", MR, fx=[BLINK])],
 9: [b("dorf_hb", "Der Hochbehälter am Hang, die Tür zu – wie lange?", LW, inh=("zeit",), neu="frage:dauer", fx=[LB("Wie lange?", None, None, 0.2)])],
 10: [mo("flow", {"label": "HINTER DEINEM HAHN", "nodes": [{"icon": "water", "label": "Brunnen"}, {"icon": "factory", "label": "Wasserwerk"}, {"icon": "tower", "label": "Hochbehälter"}, {"icon": "pipe", "label": "Rohre"}, {"icon": "house", "label": "dein Hahn"}], "packet": "water"},
        "Ablauf-Kette: Brunnen → Wasserwerk → Hochbehälter → Rohre → dein Hahn", AK2, gen="schema", inh=("erklaerung",))],
 11: [b("hb_stadt", "Die Stadt bei Nacht mit Hochbehälter und Wasserturm: woher, wer verdient, wie nah", TF, gen="schema", inh=("erklaerung",), fx=[LB("Woher · Wer verdient · Wie nah", None, None, 0.2)])],
 12: [b("hahn_nah", "Der trockene Hahn, Einblendung Szene nachgestellt", LW, A=DRY, inh=("erklaerung",), fx=[LB("Szene nachgestellt", None, None, 0.05)])],
 13: "merge", 14: "merge",
 "T": [b("stadt_total", "Titelkarte UNTERBAU über der Modellstadt", TF, inh=("erklaerung",), fx=[{"type": "card", "top": "WOHER DEIN LEITUNGSWASSER WIRKLICH KOMMT", "title": "UNTERBAU", "sub": "Verstehen, wie die Welt funktioniert"}])],
 "K1": [b("unter_total", "Kapitelkarte 1 über dem Querschnitt durch den Boden", TF, inh=("erklaerung",), fx=[{"type": "card", "top": "KAPITEL 1", "title": "Der Weg zum Hahn"}])],
 15: [b("unter_regen", "Querschnitt: ein orangener Tropfen fällt in den Boden", QS, gen="schema", inh=("erklaerung",), fx=[DOTS("tropfen", 1, 0.05, 9)])],
 16: [b("hb_cut", "Kurz angedeutet: ein Behälter im Hügel, halb im Dunkeln – das Bauteil aus Lauenau", LW, gen="schema", inh=("erklaerung",), neu="frage:bauteil", A={"hb": 0.85, "w_licht": 0.3})],
 17: [mo("bars", {"label": "WOHER DAS TRINKWASSER KOMMT", "title": "Deutschland 2022 · UBA", "unit": " %", "bars": [["Grundwasser", 62.5, True], ["See + Talsperre", 12.3, False], ["Quelle", 8.1, False], ["Uferfiltrat", 8.0, False]]},
        "Häuserzeilen-Balken: Grundwasser 62,5 %, See/Talsperre 12,3 %, Quelle 8,1 %, Uferfiltrat 8,0 %", HB, inh=("zahl", "vergleich"))],
 18: [cl("px17013.mp4", "Echter Clip: Regentropfen fallen in eine Pfütze", 1.0, gen="schema", inh=("erklaerung",)), b("unter_total", "Querschnitt: Erde, Sand, Kies – der Tropfen sickert nach unten", QS, gen="schema", inh=("erklaerung",), fx=[DOTS("tropfen", 6, 0.04, 7), LB("Erde · Sand · Kies", None, None, 0.2)])],
 19: "merge",
 20: [b("unter_brunnen", "Querschnitt: der Brunnen zieht das Grundwasser hoch, Pumpenhaus oben", QS, gen="schema", inh=("erklaerung",), fx=[DOTS("tropfen", 10, 0.06, 7)])],
 21: [cl("px203928.mp4", "Echter Clip: eine Talsperre mit Staumauer", 1.0, inh=("ort",), fx=[LB("Quellen · Talsperren · Seen · Ufer", None, None, 0.1)])],
 22: [mo("map", {"label": "BODENSEE-WASSERVERSORGUNG", "view": [9.4, 48.5, 9000], "pins": [{"lonlat": [9.1, 47.76], "label": "Sipplingen"}, {"lonlat": [9.18, 48.78], "label": "Stuttgart"}, {"lonlat": [9.77, 49.49], "label": "Bad Mergentheim"}],
                 "counter": {"value": 4, "prefix": "≈ ", "suffix": " Mio.", "label": "Menschen hängen am See"}}, "Karte Baden-Württemberg: Leitung vom Bodensee bis Bad Mergentheim, Zähler 4 Mio. Menschen", WK, inh=("zahl", "ort"))],
 23: "merge",
 24: [b("rohr_cut", "Querschnitt: Wasser fließt durch die Leitung, Einblendung bis zu 7 Tage unterwegs", FR, gen="schema", inh=("zahl", "zeit"), fx=[DOTS("rohr_fluss", 14, 0.03, 6), LB("bis zu 7 Tage unterwegs", None, None, 0.15)])],
 25: [mo("map", {"label": "AUS DEM HARZ NACH BREMEN", "view": [9.6, 52.6, 7000], "pins": [{"lonlat": [10.3, 51.75], "label": "Sösetalsperre"}, {"lonlat": [8.8, 53.08], "label": "Bremen"}],
                 "counter": {"value": 199, "prefix": "≈ ", "suffix": " km", "label": "Fernleitung seit 1934"}}, "Karte: Leitung von der Sösetalsperre im Harz nach Bremen, fast 200 km, seit 1934", WK, inh=("zahl", "ort", "zeit"))],
 26: "merge", 27: "merge",
 28: [b("ww_halle", "Wasserwerk innen: Filterkessel, Rohre, Belüftung", NP, gen="schema", inh=("erklaerung",), fx=[LB("Wasserwerk", None, "belüften · filtern", 0.2)])],
 29: [b("ww_filter", "Filterkessel nah: Eisen und Mangan bleiben im Filter", NP, gen="schema", inh=("erklaerung",), fx=[LB("Eisen + Mangan raus", None, None, 0.15)])],
 30: [b("ww_kaskade", "Belüftungskaskade: Wasser rieselt über Stufen – in Berlin normalerweise ohne Chlor", FR, gen="schema", inh=("erklaerung",), fx=[LB("Berlin: normalerweise ohne Chlor", None, None, 0.15)])],
 31: [b("hb_stadt", "Die Stadt bei Nacht: Hügel mit Hochbehälter und Wasserturm über den Häusern", TF, gen="schema", inh=("erklaerung",), fx=[LB("Der Trick: Höhe", None, None, 0.2)])],
 32: [b("wasserturm", "Wasserturm von unten, Fenster erleuchtet", LW, gen="schema", inh=("erklaerung",))],
 33: [b("hb_cut", "Querschnitt: der Hochbehälter im Hügel ist voll, das Gewicht drückt das Wasser durch die Leitung nach unten", QS, gen="schema", inh=("erklaerung",), A={"hb": 0.9})],
 34: [cl("px190323.mp4", "Echter Clip: Wasser schießt aus einem Rohr – Druck", 1.0, gen="schema", inh=("erklaerung",), fx=[LB("je höher, desto mehr Druck", None, None, 0.15)])],
 35: [mo("map", {"label": "WIEN", "view": [15.8, 47.9, 14000], "pins": [{"lonlat": [15.97, 47.75], "label": "Quellen in den Alpen"}, {"lonlat": [16.37, 48.21], "label": "Wien"}],
                 "title": "seit 1873 · ohne Pumpe, nur Gefälle"}, "Karte: Wiener Hochquellenleitung aus den Alpen nach Wien, seit 1873 ohne Pumpe", WK, inh=("ort", "zeit"))],
 36: "merge", 37: "merge",
 38: [b("hb_nah", "Querschnitt Hochbehälter nah: der Wasserspiegel als Puffer der Stadt", QS, gen="schema", inh=("erklaerung",), A={"hb": 0.85}, fx=[LB("Puffer: etwa ein Tagesbedarf", "hb_cut", None, 0.2)])],
 39: "merge",
 40: [b("hb_cut", "Der Hochbehälter wird orange markiert: das Bauteil aus Lauenau", QS, gen="schema", inh=("erklaerung",), neu="antwort:bauteil", A={"hb": 0.85}, fx=[{"type": "frame", "anchor": "hb_cut"}, LB("Das Bauteil aus Lauenau", None, None, 0.1)])],
 41: "merge",
 42: [b("rohr_cut", "Querschnitt unter der Straße: Trinkwasserleitung und Abwasserrohr", FR, gen="schema", inh=("erklaerung",), fx=[DOTS("rohr_fluss", 16, 0.04, 6)])],
 43: [mo("counter", {"label": "TRINKWASSERLEITUNGEN", "value": 544000, "prefix": "≈ ", "suffix": " km", "caption": "in Deutschland · mehr als 13-mal um die Erde (BDEW)"}, "Fallblatt-Zahl 544.000 km, mehr als 13-mal um die Erde", FZ)],
 44: "merge",
 45: [b("rohr_nah", "Rohr nah: ein paar Tropfen sickern ins Erdreich", FR, gen="schema", inh=("erklaerung",), A={"leck": 1})],
 46: [mo("bars", {"label": "WASSERVERLUSTE IM NETZ", "unit": " %", "bars": [["Deutschland 2022", 6.5, True], ["England 2025/26", 18.6, False], ["Italien 2022", 42.4, False]]},
        "Häuserzeilen-Balken: Deutschland 6,5 %, England 18,6 %, Italien 42,4 %", HB, inh=("zahl", "vergleich"))],
 47: "merge", 48: "merge",
 49: [cl("px95.mp4", "Echter Clip: Wasser wird in ein Glas gegossen, Einblendung rund 120 Liter pro Tag", 1.0, inh=("zahl",), fx=[LB("rund 120 Liter pro Tag", None, "pro Kopf", 0.1)])],
 50: [mo("grid", {"label": "VON 100 LITERN IM HAUSHALT", "n": 100, "icon": "water", "value": 27, "suffix": " Liter", "caption": "gehen in die Toilettenspülung (BDEW 2023)", "count": 27},
        "Raster aus 100 Tropfen, 27 dunkel: Toilettenspülung", LR)],
 51: [b("stadt_total", "Die Stadt bei Nacht, alles läuft ruhig", TF, gen="stimmung", inh=("gefuehl",))],
 52: [b("hh_fluss", "Rückblende in Grau: Backsteinhäuser an einem Fluss – Tausende Tote", LW, inh=("zeit",), neu="frage:hamburg", fx=[GREY])],
 53: "merge",
 "K2": [b("hh_fluss", "Kapitelkarte 2 über dem grauen Hafen", LW, inh=("erklaerung",), fx=[GREY, {"type": "card", "top": "KAPITEL 2", "title": "Hamburg 1892"}])],
 54: [b("bahnhof_tafel", "Tafel klappt auf AUGUST 1892 – HAMBURG", CD, inh=("zeit", "ort"), fx=[GREY, T("AUG. 1892", "HAMBURG")])],
 55: [cl("px3138.mp4", "Echter Clip: dunkler Fluss in einer Stadt – das Wasser kommt ungefiltert aus der Elbe", 1.0, inh=("ort",), fx=[GREY, LB("Elbwasser – ungefiltert", None, None, 0.1)])],
 56: "merge",
 57: [b("hh_grenze", "Graue Straße: in den Häusern gehen Lichter aus – die Cholera", LA, inh=("geschehen",), A={"grenz": 0}, B={"grenz": 1}, trans="lights", t_trans=[0.2, 0.8], fx=[GREY])],
 58: [mo("counter", {"label": "HAMBURG 1892", "value": 8000, "prefix": "> ", "caption": "Tote durch Cholera"}, "Fallblatt-Zahl über 8.000 Tote", FZ)],
 59: "merge",
 60: [b("karte_nord", "Modellkarte: Hamburg und daneben Altona", MK, inh=("ort",), fx=[LB("Hamburg · Altona", "pin_hamburg")])],
 61: "merge",
 62: [b("hh_fluss", "Grau: der Fluss unterhalb der Stadt – Altonas Wasser mit dem Abwasser von fast 800.000 Menschen", LW, inh=("zahl",), fx=[GREY, LB("Abwasser von fast 800.000 Menschen", None, None, 0.15)])],
 63: "merge",
 64: [b("hh_filter", "Sandfilterbecken von oben: Altona filtert durch Sand", QS, gen="schema", inh=("erklaerung",), fx=[GREY, LB("Altona: Sandfilter", "hh_filter")])],
 65: "merge",
 66: [b("hh_grenze", "Grenzstraße: links (Hamburg) dunkel, rechts (Altona) hell", LA, gen="schema", inh=("erklaerung",), A={"grenz": 1}, fx=[GREY, LB("Hamburg", "gs_hamburg"), LB("Altona", "gs_altona")])],
 67: "merge", 68: "merge",
 69: [b("hh_filter", "Sandfilterbecken auf der Elbinsel Kaltehofe – Hamburg filtert ab 1893", QS, inh=("ort", "zeit"), fx=[LB("Kaltehofe, ab 1893", None, "fast 100 Jahre in Betrieb", 0.15)])],
 70: "merge", 71: "merge",
 72: [b("doc_total", "Labortisch mit Probenflaschen, Dokument Trinkwasserverordnung", BW, inh=("erklaerung",), fx=[SCR("doc_trinkwv.png")])],
 73: [b("doc_nah", "Dokument: über 99 % der Untersuchungen halten die Grenzwerte ein", BW, inh=("zahl",), fx=[SCR("doc_trinkwv.png"), LB("> 99 % eingehalten", None, "UBA 2020–2022", 0.2)])],
 74: [b("doc_nah", "Dokument: Bleirohre raus bis 12.01.2026, PFAS-Grenzwert seit Januar 2026", BW, inh=("zeit",), fx=[SCR("doc_blei.png")])],
 75: "merge",
 76: [cl("px2805.mp4", "Echter Clip: alter Wasserhahn im eigenen Haus tropft – alte Leitungen", 1.0, inh=("erklaerung",), fx=[LB("zu viel Blei: meist alte Leitungen im Haus", None, None, 0.1)])],
 77: [b("hahn_nah", "Sauberes Wasser fließt aus dem Hahn – aber wem gehört es?", LW, A=WET, neu="frage:wem")],
 78: "merge", 79: "merge",
 "K3": [b("route_total", "Kapitelkarte 3: Flug über die Stadt", TF, inh=("erklaerung",), fx=[{"type": "card", "top": "KAPITEL 3", "title": "Wem das Wasser gehört"}])],
 80: [mo("counter", {"label": "WASSERVERSORGER", "value": 5600, "prefix": "≈ ", "caption": "in Deutschland (Destatis 2022) · meist kommunal"}, "Fallblatt-Zahl rund 5.600 Wasserversorger", FZ)],
 81: [b("rathaus_uhr", "Das Rathaus der Modellstadt: die allermeisten gehören Städten und Gemeinden", LW, gen="schema", inh=("erklaerung",), fx=[LB("meist: Städte und Gemeinden", None, None, 0.15)])],
 82: [b("doc_nah", "Gesetz: § 50 WHG – Daseinsvorsorge", BW, inh=("erklaerung",), fx=[SCR("doc_whg.png")])],
 83: "merge",
 84: [b("hahn_makro", "Wasser fließt: ein Liter kostet etwa einen Viertel Cent", LW, inh=("zahl",), A=WET, fx=[LB("≈ 0,24 Cent pro Liter", None, "Ø inkl. Grundpreis (BDEW)", 0.15)])],
 85: "merge",
 86: [mo("bars", {"label": "PREIS PRO KUBIKMETER · HESSEN 2025", "title": "ohne Grundgebühr", "unit": " €", "bars": [["günstigste Gemeinde", 0.96, False], ["Durchschnitt", 2.59, False], ["teuerste Gemeinde", 6.69, True]]},
        "Häuserzeilen-Balken: 0,96 € gegen 6,69 € pro Kubikmeter", HB, inh=("zahl", "vergleich"))],
 87: "merge", 88: "merge",
 89: [b("rohr_cut", "Querschnitt der Straße: Rohre, Pumpen, Werke kosten immer", FR, gen="schema", inh=("erklaerung",), fx=[DOTS("rohr_fluss", 10, 0.03, 6), LB("Fixkosten: Rohre · Pumpen · Werke", None, None, 0.15)])],
 90: "merge",
 91: [b("karte_de", "Modellkarte: Berlin leuchtet auf", MK, inh=("ort",), neu="frage:privat", fx=[LB("Berlin", "pin_berlin")])],
 92: "merge",
 93: [mo("flow", {"label": "BERLIN 1999", "nodes": [{"icon": "house", "label": "Land Berlin"}, {"icon": "money", "label": "49,9 % an zwei Konzerne"}, {"icon": "lock", "label": "geheime Gewinngarantie"}], "packet": "money"},
        "Ablauf-Kette: Land Berlin → 49,9 % an zwei Konzerne → geheime Gewinngarantie", AK2, gen="schema", inh=("erklaerung", "zeit"))],
 94: "merge",
 95: [b("doc_total", "Stimmzettel auf dem Tisch: Volksentscheid 13. Februar 2011", BW, inh=("zeit",), fx=[SCR("doc_volksentscheid.png")])],
 96: [mo("flip", {"front": {"icon": "doc", "title": "98,2 % Ja"}, "back": {"title": "27 % der Berechtigten", "sub": "nötig waren 25 %"}, "at": 2.2},
        "Tafel dreht sich: 98,2 % Ja der Abstimmenden – aber nur 27 % der Berechtigten, nötig 25 %", AD, inh=("zahl", "vergleich"))],
 97: "merge", 98: "merge", 99: "merge",
 100: [b("doc_nah", "Dokument: Bundeskartellamt, Juni 2012, Verfügung gegen die Berliner Wasserbetriebe", BW, inh=("zeit",), fx=[SCR("doc_kartellamt.png")])],
 101: "merge",
 102: [mo("counter", {"label": "EINNAHMEN AUS TRINKWASSER", "value": 18, "prefix": "− ", "suffix": " %", "caption": "Verfügung des Bundeskartellamts für 2012"}, "Fallblatt-Zahl minus 18 Prozent", FZ)],
 103: [b("stadt_total", "Flug über die Stadt: Berlin kauft zurück, rund 1,2 Mrd. Euro", TF, inh=("zahl",), fx=[LB("Rückkauf: rund 1,2 Mrd. €", None, "2012 + 2013", 0.15)])],
 104: "merge",
 105: [b("karte_eu", "Modellkarte Europa: auch hier Streit ums Wasser", MK, inh=("ort",), fx=[LB("Europa", None, None, 0.2)])],
 106: [mo("counter", {"label": "„WASSER IST EIN MENSCHENRECHT“", "value": 1.66, "dec": 2, "suffix": " Mio.", "caption": "gültige Unterschriften · erste erfolgreiche EU-Bürgerinitiative"}, "Fallblatt-Zahl 1,66 Mio. gültige Unterschriften", FZ)],
 107: "merge", 108: "merge",
 109: [b("doc_nah", "Dokument: Wasser aus der Konzessionsrichtlinie ausgenommen (2013/2014)", BW, inh=("zeit", "erklaerung"), fx=[SCR("doc_konzession.png")])],
 110: "merge",
 111: [b("fabrik_total", "Eine riesige Fabrikhalle im Kiefernwald bei Nacht", LW, inh=("ort",), neu="frage:vorrang")],
 112: [b("karte_de", "Modellkarte: Grünheide bei Berlin, 2021", MK, inh=("ort", "zeit"), fx=[LB("Grünheide · 2021", "pin_gruenheide")])],
 113: [mo("bars", {"label": "AUTOFABRIK GRÜNHEIDE", "title": "Wasser pro Jahr", "unit": " Mio. m³", "bars": [["2021 vertraglich gesichert", 1.8, True], ["2025 verbraucht (Tesla-Angabe)", 0.3, False]]},
         "Häuserzeilen-Balken: 1,8 Mio. m³ gesichert, 2025 rund 0,3 Mio. m³ verbraucht", HB, inh=("zahl", "vergleich"))],
 114: [b("fabrik_total", "Fabrik und Wald: der Wasserverband stoppt Zusagen für Wohngebiete – jahrelang", LW, gen="schema", inh=("erklaerung",), fx=[LB("Stopp für neue Wohngebiete", None, "2022 bis 2025", 0.15)])],
 115: "merge",
 116: "merge",
 117: [b("unter_total", "Querschnitt: das Grundwasser unter Wald und Fabrik – wer bekommt es zuerst?", QS, gen="schema", inh=("erklaerung",), fx=[LB("Wer bekommt es zuerst?", None, None, 0.15)])],
 118: [b("hahn_makro", "Rückkehr zum Hahn: er tropft nicht mehr", RF, A=DRY)],
 "K4": [b("dorf_total", "Kapitelkarte 4 über dem Dorf am Mittag", TF, inh=("erklaerung",), fx=[{"type": "card", "top": "KAPITEL 4", "title": "Der leere Speicher"}])],
 119: [b("dorf_strasse", "Zurück in Lauenau: Samstagmittag, die Straße in der Hitze", MR, inh=("ort", "zeit"), fx=[LB("Lauenau · Samstagmittag", None, None, 0.1)])],
 120: "merge",
 121: [b("hahn_makro", "Der Hahn bleibt trocken", LW, A=DRY)],
 122: [b("unter_total", "Querschnitt: Regen? Quellen? Das Grundwasser ist noch da", QS, gen="schema", inh=("erklaerung",))],
 123: "merge", 124: "merge",
 125: [mo("bars", {"label": "LAUENAU, PRO STUNDE", "unit": " m³", "bars": [["Quellen liefern", 25, False], ["Verbrauch", 30, True]]}, "Häuserzeilen-Balken: Quellen 25 m³ pro Stunde, Verbrauch 30 m³", HB, inh=("zahl", "vergleich"), neu="antwort:dauer")],
 126: "merge",
 127: [b("dorf_total", "Das Dorf im Corona-Sommer: alle sind zu Hause", MR, inh=("erklaerung",), fx=[LB("Sommer 2020: viele zu Hause", None, None, 0.15)])],
 128: "merge", 129: "merge",
 130: [b("dorf_strasse", "Straße: der Verbrauch steigt", MR, inh=("zahl",), fx=[LB("30 m³ pro Stunde", None, "Quellen: 25", 0.15)])],
 131: [b("hb_cut", "Querschnitt Hochbehälter: jede Stunde fehlen 5.000 Liter, der Wasserspiegel sinkt", LT, gen="schema", inh=("zahl",), A={"hb": 0.6}, B={"hb": 0.2}, trans="diff", t_trans=[0.1, 0.9], fx=[LB("− 5.000 Liter pro Stunde", None, "rechnerisch", 0.1)])],
 132: [b("hb_nah", "Über Nacht füllt sich der Speicher nicht mehr ganz", LT, gen="schema", inh=("zeit",), A={"hb": 0.2}, B={"hb": 0.05}, trans="diff", t_trans=[0.1, 0.9])],
 133: "merge",
 134: [b("dorf_hb", "Am Samstagmittag ist der Hochbehälter leer", LW, inh=("zeit",), fx=[LB("leer", "hb_front")])],
 135: [b("hb_cut", "Der leere Behälter im Querschnitt – das Wasser war da, nur nicht schnell genug", QS, gen="schema", inh=("erklaerung",), A={"hb": 0.03})],
 136: "merge",
 137: [b("stadt_total", "Flug über die Großstadt: nicht nur Dörfer", TF, inh=("ort",))],
 138: [b("karte_de", "Modellkarte: Berlin, Juni 2026, Fußball-WM", MK, inh=("ort", "zeit"), fx=[LB("Berlin · Juni 2026 · WM", "pin_berlin")])],
 139: [mo("bars", {"label": "BERLIN, WASSER PRO STUNDE", "title": "Spülanalyse der Wasserbetriebe", "unit": " Tsd. m³", "bars": [["während des Spiels", 25, False], ["Halbzeit", 35, True]]}, "Häuserzeilen-Balken: 25.000 m³ pro Stunde, zur Halbzeit 35.000", HB, inh=("zahl", "vergleich")),
       cl("px6772.mp4", "Echter Clip: eine Toilette wird gespült – die Spülanalyse", 0.5, inh=("erklaerung",))],
 140: "merge",
 141: [b("leitstand", "Leitstand der Wasserbetriebe: Kurve springt in der Halbzeit, 10.000 m³ mehr, in Lauenau fehlten 5", SZ, inh=("zahl",), fx=[SCR("scr_wm.png", "screen_l"), SCR("scr_spuel.png", "screen_c"), SCR("scr_lauenau.png", "screen_r")])],
 142: "merge",
 143: [b("karte_sued", "Modellkarte: München, Juli 2026", MK, inh=("ort", "zeit"), fx=[LB("München · Juli 2026", "pin_muenchen")])],
 144: [mo("counter", {"label": "MÜNCHEN, WASSER PRO TAG", "value": 360, "prefix": "> ", "suffix": " Mio. l", "caption": "normal: rund 300 Mio. Liter · Stadtwerke München"}, "Fallblatt-Zahl über 360 Mio. Liter am Tag", FZ)],
 145: "merge",
 146: [cl("px37471.mp4", "Echter Clip: ein Rasensprenger – in München verboten", 1.0, inh=("erklaerung",), fx=[LB("verboten: Rasensprengen, Pools füllen", None, "bis 50.000 € Bußgeld", 0.1)])],
 147: "merge",
 148: [b("stadt_total", "Die Stadt: Lichter gehen Straße für Straße aus – Pumpen brauchen Strom", LA, inh=("geschehen",), A={"lights": 0.9}, B={"lights": 0.1}, trans="lights", t_trans=[0.2, 0.8])],
 149: "merge",
 150: [b("bahnhof_tafel", "Tafel klappt auf JAN. 2026 – BERLIN – STROMAUSFALL", CD, inh=("zeit", "ort"), fx=[T("JAN. 2026", "BERLIN", "STROMAUSFALL")])],
 151: [mo("grid", {"label": "BERLINER SÜDWESTEN", "n": 100, "icon": "house", "value": 45400, "suffix": " Haushalte", "caption": "ohne Strom · Brandanschlag Januar 2026", "count": 100}, "Lichter-aus-Raster: über 45.000 Haushalte ohne Strom", LR)],
 152: "merge",
 153: [b("ww_halle", "Wasserwerk auf Notstrom: das Trinkwasser fließt weiter", NP, gen="schema", inh=("erklaerung",), fx=[LB("Wasserwerk: Notstrom", None, "Trinkwasser fließt", 0.15)])],
 154: "merge",
 155: [cl("px208788.mp4", "Echter Clip: Klärbecken von oben – das andere Ende: Abwasser", 1.0, inh=("erklaerung",), fx=[LB("das Problem: Abwasser", None, None, 0.1)])],
 156: [b("pw_total", "Abwasserpumpwerk im dunklen Viertel, mobiles Notstromaggregat mit oranger Lampe", MR, inh=("erklaerung",), fx=[LB("mobile Generatoren", None, None, 0.15)])],
 157: [b("rohr_cut", "Querschnitt: das Rohr unter der Straße ist zerstört, Schlamm", QS, inh=("geschehen",), A={"zerstoert": 1})],
 158: [cl("px14324.mp4", "Echter Clip: Hochwasser reißt durch einen Ort", 1.0, inh=("ort", "zeit"), fx=[LB("Ahrtal · Juli 2021", None, None, 0.1)])],
 159: [mo("grid", {"label": "AHRTAL 2021 · EIN VERSORGER", "n": 100, "icon": "house", "value": 5000, "prefix": "≈ ", "suffix": " Haushalte", "caption": "ohne Trinkwasser · fast jeder zweite", "count": 46}, "Raster: fast jeder zweite Haushalt ohne Trinkwasser", LR)],
 160: "merge",
 161: [b("rathaus_uhr", "Rathausuhr dreht Monate weiter: knapp ein halbes Jahr", CD, inh=("zeit",), fx=[CLK(0, 1440), LB("knapp ein halbes Jahr", None, "bis alle Abkochgebote aufgehoben sind", 0.15)])],
 162: [b("notbrunnen", "Grüne Schwengelpumpe am Gehweg: ein Notbrunnen", LW, inh=("erklaerung",), fx=[LB("> 5.200 Notbrunnen", None, "für den Verteidigungsfall", 0.15)])],
 163: [mo("bars", {"label": "LITER PRO PERSON UND TAG", "unit": " l", "bars": [["heute (Haushalt)", 122, False], ["Notbrunnen", 15, True]]}, "Häuserzeilen-Balken: heute 122 Liter, Notbrunnen 15 Liter", HB, inh=("zahl", "vergleich"))],
 164: "merge", 165: "merge",
 166: [b("notbrunnen", "Die Pumpe: in Berlin über 500 nicht betriebsbereit", LW, inh=("zahl",), fx=[LB("Berlin: 553 von 2.091", None, "nicht betriebsbereit (Juli 2025)", 0.15)])],
 167: "merge",
 168: [b("unter_total", "Querschnitt Boden: ganz langsam", QS, gen="schema", inh=("erklaerung",))],
 169: [b("unter_total", "Querschnitt: der Grundwasserspiegel sinkt seit den Dürrejahren", QS, gen="schema", inh=("zeit",), A={"gw": 1.0}, B={"gw": 0.45}, trans="diff", t_trans=[0.1, 0.9], fx=[LB("seit 2018: Grundwasser vielerorts gesunken", "gw_label")])],
 170: [mo("flow", {"label": "WER HAT VORRANG?", "nodes": [{"icon": "water", "label": "Grundwasser"}, {"icon": "house", "label": "Haushalte?"}], "packet": "water",
                  "branch": {"after": 0, "icon": "factory", "label": "Landwirtschaft · Industrie?", "text": "?"}}, "Ablauf-Kette: Grundwasser → Haushalte oder Landwirtschaft/Industrie? Fragezeichen", AK2, gen="schema", inh=("erklaerung",))],
 171: "merge",
 172: [b("hb_cut", "Querschnitt Hochbehälter: Speicher – die Antwort", QS, gen="schema", inh=("erklaerung",), neu="antwort:trocken", A={"hb": 0.1})],
 173: [b("hahn_makro", "Der trockene Hahn", LW, A=DRY)],
 174: [mo("flow", {"label": "WANN DER HAHN TROCKEN BLEIBT", "nodes": [{"icon": "tower", "label": "Speicher"}, {"icon": "power", "label": "Strom"}, {"icon": "pipe", "label": "Rohre"}], "packet": "water"},
         "Ablauf-Kette: Speicher → Strom → Rohre, im falschen Moment", AK2, gen="schema", inh=("erklaerung",))],
 175: [b("dorf_hb", "Der Hochbehälter am Hang: nicht die Menge, sondern der Moment", LW, gen="schema", inh=("erklaerung",), fx=[LB("Nicht die Menge. Der Moment.", None, None, 0.1)])],
 176: "merge",
 "K5": [b("dorf_total", "Kapitelkarte 5 über dem Dorf", TF, inh=("erklaerung",), fx=[{"type": "card", "top": "KAPITEL 5", "title": "Drei Szenarien"}])],
 177: [b("doc_nah", "Kleine Anfrage im Landtag Niedersachsen, September 2020", BW, inh=("zeit",), fx=[SCR("doc_landtag.png")])],
 178: "merge",
 179: [b("bahnhof_tafel", "Tafel klappt: 3 SZENARIEN", ZW, inh=("erklaerung",), fx=[T("3 SZENARIEN")])],
 180: [b("dorf_total", "1 · Das Dorf in der Mittagshitze – Sparverbote", TF, fx=[LB("1 · Hitze + Sparverbote", None, None, 0.1)])],
 181: "merge",
 182: [b("pw_total", "2 · Stromausfall: das Pumpwerk am Generator", MR, fx=[LB("2 · langer Stromausfall", None, None, 0.1)])],
 183: "merge",
 184: [b("rohr_cut", "3 · Rohre zerstört wie im Ahrtal", QS, A={"zerstoert": 1}, fx=[LB("3 · Rohre zerstört", None, None, 0.1)])],
 185: "merge",
 186: [mo("counter", {"label": "VORRAT (BBK)", "value": 2, "suffix": " Liter", "caption": "pro Person und Tag · am besten für 10 Tage"}, "Fallblatt-Zahl 2 Liter pro Person und Tag, 10 Tage", FZ)],
 187: "merge", 188: "merge",
 189: [b("kueche", "Die Küche: hast du einen Vorrat?", DH, inh=("erklaerung",), A=WET, fx=[LB("Hast du einen Vorrat?", None, None, 0.1)])],
 190: "merge", 191: "merge",
 192: [b("hb_stadt", "Flug über die Stadt mit Wasserturm", TF, gen="stimmung", inh=("gefuehl",))],
 193: [b("unter_total", "Querschnitt am Schluss: Brunnen, Pumpe, Leitung – der Tropfen auf dem Weg", QS, gen="schema", inh=("erklaerung",), fx=[DOTS("tropfen", 12, 0.05, 7)]),
       b("hahn_nah", "Rahmen: der Hahn vom Anfang, das Wasser fließt", RF, A=WET)],
 194: [b("hahn_makro", "Der Strahl stoppt: manchmal reicht ein heißer Samstag", RF, A=WET, B=DRY, trans="fade", t_trans=[0.4, 0.6])],
 195: [b("stadt_total", "Schlusskarte: Schriftzug UNTERBAU und Claim", TF, inh=("erklaerung",), fx=[{"type": "card", "title": "UNTERBAU", "sub": "Verstehen, wie die Welt funktioniert", "fade": False}])],
}
# ---- Korrekturen nach bilddrehbuch.py (Lesezeit, max. 4,5 s ohne Ereignis, Musterbruch)
SH[17] = SH[17] + SH[18]; SH[18] = "merge"; SH[19] = "merge"
SH[24][0]["gen"] = "exakt"
SH[26] = "merge"; SH[27] = [b("rohr_nah", "Rohr nah: Wasser fließt fast 200 Kilometer weit", FR, inh=("zahl",), fx=[DOTS("rohr_fluss", 12, 0.05, 6), LB("fast 200 km", None, None, 0.15)])]
SH[36] = "merge"; SH[37] = [b("hb_stadt", "Nacht über der Stadt: unterwegs treibt das Wasser sogar Kraftwerke an", TF, gen="schema", inh=("erklaerung",), fx=[LB("16 Trinkwasserkraftwerke", None, "Wien", 0.15)])]
SH[44] = [b("route_total", "Flug über die Stadt: das Netz reicht mehr als 13-mal um die Erde", TF, inh=("zahl",), fx=[LB("> 13-mal um die Erde", None, None, 0.15)])]
SH[50] = SH[50] + SH[51]; SH[51] = "merge"
SH[61] = [b("hh_fluss", "Grauer Fluss: direkt nebenan liegt Altona, damals eine eigene Stadt", LW, inh=("ort",), fx=[GREY, LB("Altona", None, "damals eigene Stadt", 0.15)])]
SH[88] = [b("rohr_nah", "Rohr nah: fast das Siebenfache für denselben Kubikmeter", FR, inh=("zahl",), fx=[DOTS("rohr_fluss", 8, 0.03, 6), LB("fast das 7-Fache", None, None, 0.15)])]
SH[94] = [b("doc_nah", "Dokument: Vertrag mit Gewinngarantie, lange geheim", BW, inh=("erklaerung",), fx=[SCR("doc_vertrag.png")])]
SH[98] = [b("rathaus_uhr", "Rathaus: nötig war jeder vierte – es reicht knapp", LW, inh=("zahl",), fx=[LB("Quorum: 25 % – knapp erreicht", None, None, 0.15)])]; SH[99] = "merge"
SH[105] = [b("route_total", "Flug über die Stadt: auch in Europa Streit ums Wasser", TF, inh=("ort",), fx=[LB("Europa streitet mit", None, None, 0.2)])]
SH[106] = [b("doc_nah", "Dokument: Europäische Bürgerinitiative „Wasser ist ein Menschenrecht“", BW, inh=("erklaerung",), fx=[SCR("doc_r2w.png")])]
SH[107] = [mo("counter", {"label": "„WASSER IST EIN MENSCHENRECHT“", "value": 1.66, "dec": 2, "suffix": " Mio.", "caption": "gültige Unterschriften · erste erfolgreiche EU-Bürgerinitiative"}, "Fallblatt-Zahl 1,66 Mio. gültige Unterschriften", FZ)]
SH[108] = [b("stadt_total", "Flug über die Stadt: weit mehr als eine Million aus Deutschland", TF, inh=("zahl",), fx=[LB("> 1 Mio. Unterschriften aus Deutschland", None, None, 0.15)])]
SH[112] = [b("bahnhof_tafel", "Tafel klappt auf GRÜNHEIDE 2021", CD, inh=("ort", "zeit"), fx=[T("GRÜNHEIDE", "2021")])]
SH[114][0]["gen"] = "exakt"
SH[138] = [b("bahnhof_tafel", "Tafel klappt auf JUNI 2026 – WM – BERLIN", CD, inh=("ort", "zeit"), fx=[T("JUNI 2026", "WM", "BERLIN")])]
SH[143] = [b("bahnhof_tafel", "Tafel klappt auf JULI 2026 – MÜNCHEN", CD, inh=("ort", "zeit"), fx=[T("JULI 2026", "MÜNCHEN")])]
SH[165] = [b("notbrunnen", "Notbrunnen-Pumpe: für Fluten oder Hitzewellen nicht gedacht", LW, inh=("erklaerung",), fx=[LB("nicht für Fluten oder Hitze", None, None, 0.15)])]
SH[169][0]["gen"] = "exakt"
SH[171] = [b("rathaus_uhr", "Rathaus: Verbände fordern eine Klarstellung im Gesetz", LW, inh=("erklaerung",), fx=[LB("Verbände fordern Klarstellung", None, None, 0.15)])]
SH[173] = [b("hahn_makro", "Der trockene Hahn in der Küche, kein Tropfen kommt", LW, A=DRY)]
SH[187] = [b("kueche", "Küche mit Wasserflasche: schon drei Tage helfen", DH, inh=("zahl",), A=WET, fx=[LB("10 Tage – schon 3 helfen", None, None, 0.15)])]; SH[188] = "merge"
SH[74] = [mo("flip", {"front": {"icon": "pipe", "title": "Bleirohre"}, "back": {"title": "raus bis 12.01.2026", "sub": "PFAS-Grenzwert seit Januar 2026"}, "at": 2.0}, "Tafel dreht sich: Bleirohre raus bis 12.01.2026, PFAS-Grenzwert seit Januar 2026", AD, inh=("zeit",))]

SH[55] = [b("hh_fluss", "Grau: die Elbe an Hamburgs Speichern, das Wasser kommt ungefiltert", LW, inh=("ort",), fx=[GREY, LB("Elbwasser – ungefiltert", None, None, 0.1)], move="pan")]   # statt moderner Brücken-Clip (Anachronismus)
SH[17][1]["gen"] = "exakt"; SH[17][2]["gen"] = "exakt"
SH[36] = [b("rohr_cut", "Querschnitt: das Alpenwasser fließt nur durch Gefälle, ohne Pumpe", FR, inh=("erklaerung",), fx=[DOTS("rohr_fluss", 14, 0.05, 6), LB("nur Gefälle – keine Pumpe", None, None, 0.15)])]
SH[60] = [b("bahnhof_tafel", "Tafel klappt auf HAMBURG – ALTONA", ZW, inh=("ort",), fx=[GREY, T("HAMBURG", "ALTONA")])]
SH[75] = [b("doc_nah", "Dokument: PFAS-Grenzwert 0,1 Mikrogramm pro Liter seit 12.01.2026", BW, inh=("zeit",), fx=[SCR("doc_pfas.png")])]
SH[93][0]["gen"] = "exakt"
SH[107] = SH[107] + SH[108]; SH[108] = "merge"

SH[35] = SH[35] + SH[36]; SH[36] = "merge"
SH[74] = SH[74] + SH[75]; SH[75] = "merge"
SH[64][0]["neu"] = "antwort:hamburg"; SH[81][0]["neu"] = "antwort:wem"; SH[102][0]["neu"] = "antwort:privat"; SH[170][0]["neu"] = "antwort:vorrang"

SH[172][0]["neu"] = "frage:nah"; SH[174][0]["neu"] = "antwort:trocken"; SH[186][0]["neu"] = "antwort:nah"
SH[81][0]["neu"] = ""; SH[82][0]["neu"] = "antwort:wem"

Z.update({3: "8. August 2020.", 7: "4.000 Menschen.", 10: "Eine halbe Million Kilometer.", 17: "2022: 62,5 Prozent.", 23: "4 Millionen Menschen.", 24: "7 Tage.", 26: "1934, 200 Kilometer.",
          36: "1873.", 39: "Ein Tag.", 43: "544.000 Kilometer, 13-mal.", 46: "6 Prozent, 18,6 Prozent, 42,4 Prozent.", 49: "120 Liter.", 50: "27 Liter.", 54: "August 1892.", 58: "8.000 Tote.",
          62: "800.000 Menschen.", 69: "1893.", 71: "100 Jahre.", 73: "99 Prozent.", 74: "12. Januar 2026.", 80: "5.600 Unternehmen.", 84: "0,24 Cent.", 86: "2025: 0,96 Euro, 6,69 Euro.",
          93: "1999 49,9 Prozent.", 95: "13. Februar 2011.", 96: "98,2 Prozent, 27 Prozent, 25 Prozent.", 100: "Juni 2012.", 102: "18 Prozent.", 104: "1,2 Milliarden Euro.", 106: "1,66 Millionen.",
          109: "2013.", 112: "2021.", 113: "1,8 Millionen Kubikmeter, 2025.", 114: "2022 bis 2025.", 125: "25 Kubikmeter, 30 Kubikmeter.", 130: "30 Kubikmeter.", 131: "5.000 Liter.",
          138: "Juni 2026.", 139: "25.000, 35.000, 40 Prozent.", 141: "10.000 Kubikmeter, 5.", 143: "Juli 2026.", 144: "360 Millionen Liter, 300.", 146: "50.000 Euro.", 150: "Januar 2026.",
          151: "45.000 Haushalte.", 158: "Juli 2021.", 159: "5.000 Haushalte.", 161: "6 Monate.", 162: "5.200 Notbrunnen.", 163: "15 Liter, 122 Liter.", 166: "2025: 553 von 2.091.",
          169: "2018.", 177: "September 2020.", 181: "2026.", 186: "2 Liter, 10 Tage."})

# ------------------------------------------------------------------ Zeiten
parts = {}
for i, (k, s, e, t) in enumerate(S): parts.setdefault(k, []).append(i)
dur = {}
for k, ids in parts.items():
    for j, i in enumerate(ids):
        dur[i] = (S[ids[j + 1]][1] - S[i][1]) if j + 1 < len(ids) else (S[i][2] - S[i][1] + 0.6)
order = []
CARDS = {3: ("K2", 4.5), 4: ("K3", 4.5), 5: ("K4", 4.5), 6: ("K5", 4.5)}
for k in sorted(parts):
    if k == 2: order.append(("T", 4.6, "Titelkarte")); order.append(("K1", 4.5, "Kapitel 1"))
    elif k in CARDS: order.append((CARDS[k][0], CARDS[k][1], f"Kapitel {k - 1}"))
    for i in parts[k]: order.append((i, dur[i], S[i][3]))
order[-1] = (order[-1][0], order[-1][1] + 2.0, order[-1][2])

rows = []
for key, sek, satz in order:
    if SH.get(key) == "merge":
        rows[-1][1] += sek; rows[-1][2] += " " + satz; rows[-1][3].append(key); continue
    rows.append([key, sek, satz, [key]])

# ------------------------------------------------------------------ Einstellungen erzeugen
import motion_ub as MO
MAXS = 4.4
plan, shots, dreh, t = [], [], [], 0.0
def jitter(sid, v, amt):
    h = int(hashlib.md5(sid.encode()).hexdigest()[:8], 16)
    return tuple(x + ((h >> (4 * i)) % 100 / 100 - 0.5) * amt for i, x in enumerate(v))
n = 0
for key, sek, satz, keys in rows:
    lst = SH[key]
    isg = lambda e: e["k"] == "mo" or e["anim"] == MK
    if len(lst) == 1 and sek > MAXS and isinstance(key, int) and not isg(lst[0]):
        k2 = max(2, int(sek / MAXS + 0.999)); lst = [dict(lst[0], cont=c) for c in range(k2)]
    # 2D-Grafiken bekommen mindestens 4,3 s (Zeit von der Einstellung daneben), Blender-Einstellungen teilen sich den Rest
    nmo = sum(1 for e in lst if isg(e))
    if nmo and len(lst) > nmo:
        tmo = max(4.3, sek / len(lst)); rest = max(1.0, (sek - tmo * nmo) / (len(lst) - nmo)); shares = [tmo if isg(e) else rest for e in lst]
    else:
        shares = [sek / len(lst)] * len(lst)
    for e, share in zip(lst, shares):
        sid = f"s{n:03d}"; n += 1
        zsatz = " ".join(Z.get(k, "") for k in keys if isinstance(k, int)).strip() or satz
        dreh.append({"satz": zsatz if e.get("cont", 0) == 0 else "(Fortsetzung) " + satz[:40], "sek": round(share, 2), "zeigt": e["zeigt"], "animation": e["anim"],
                     "inhalt": e["inh"], "genauigkeit": e["gen"], "neugier": e["neu"] if e.get("cont", 0) == 0 else "", "i": key if isinstance(key, int) else -1, "t0": round(t, 2)})
        c = e.get("cont", 0)
        if e["k"] == "b":
            loc, tgt, lens, A0, anc = SETS[e["set"]]
            A = {**A0, **e.get("A", {})}; B = e.get("B")
            if c > 0 and B: A = {**A, **B}; B = None
            shots.append({"id": sid, "set": e["set"], "cam": {"loc": list(loc), "tgt": list(tgt), "lens": lens}, "A": A, "B": B, "anchors": anc})
            fx = [f for f in e.get("fx", []) if not (c > 0 and f.get("type") in ("label",))]
            tilt = abs(loc[0]) < 150 and abs(loc[1]) < 150 and loc[2] > 2.5
            plan.append({"id": sid, "tilt": tilt, "dur": round(share, 3), "move": e.get("move", "push"), "trans": e.get("trans", "diff"), "t_trans": e.get("t_trans", [0.2, 0.8]),
                         "fx": fx, "anim": e["anim"], "i": key if isinstance(key, int) else -1, "keys": [k for k in keys], "set": e["set"]})
        else:
            if e["k"] == "mo":
                mk = MO.clip(e["comp"], e["props"], len=round(max(share, 2.0) + 0.3, 2)); video = os.path.join(WORK, "motion", mk + ".mp4"); ss = 0.0
            else:
                video = e["video"]; ss = e["ss"] + c * share
            plan.append({"id": sid, "video": video, "ss": round(ss, 3), "kind": "clip" if e["k"] == "cl" else "mo", "dur": round(share, 3), "fx": e.get("fx", []) if c == 0 else [],
                         "anim": e["anim"], "i": key if isinstance(key, int) else -1, "keys": keys, "set": e["k"] + ":" + os.path.basename(video)})
        t += share

sh_by = {s["id"]: s for s in shots}
k = 0
while k < len(plan):
    if "video" in plan[k]: k += 1; continue
    j = k
    while j + 1 < len(plan) and "video" not in plan[j + 1] and plan[j + 1]["set"] == plan[k]["set"]: j += 1
    s0 = sh_by[plan[k]["id"]]
    if s0["set"] not in ("hahn_makro", "hahn_nah", "doc_nah", "bahnhof_tafel", "rathaus_uhr", "leitstand", "notbrunnen", "rohr_nah", "hb_nah", "ww_filter"):
        s0["cam"]["loc"] = list(jitter(s0["id"], s0["cam"]["loc"], 0.25 if s0["cam"]["loc"][0] > 250 else 0.6))
    tot = sum(plan[q]["dur"] for q in range(k, j + 1)); acc = 0.0
    mv = plan[k]["move"]
    for q in range(k, j + 1):
        sh_by[plan[q]["id"]]["cam"] = s0["cam"]
        plan[q].update(run_k=q - k, run_len=j - k + 1, run_move=mv, run_dir=1 if (k % 2) else -1, run_u=[acc / tot, (acc + plan[q]["dur"]) / tot]); acc += plan[q]["dur"]
    k = j + 1
json.dump(shots, open(os.path.join(OUT, "shots.json"), "w"), indent=0)
json.dump(plan, open(os.path.join(OUT, "plan.json"), "w"), indent=0, ensure_ascii=False)
json.dump(dreh, open(os.path.join(OUT, "bilddrehbuch.json"), "w"), indent=1, ensure_ascii=False)
json.dump([dict(v, key=k) for k, v in MO._JOBS.items()], open(os.path.join(OUT, "motion_jobs.json"), "w"), ensure_ascii=False)
print(len(plan), "Einstellungen,", len(shots), "Blender,", len(MO._JOBS), "Motion,", round(t, 1), "s")
if "--build-motion" in sys.argv: MO.build(WORK)
