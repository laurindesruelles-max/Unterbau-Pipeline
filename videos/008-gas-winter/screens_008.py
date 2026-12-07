"""Bildschirm- und Dokument-Texturen für 008 (eigene Gestaltung, keine Logos). python3 screens_008.py OUTDIR"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
O = sys.argv[1]; os.makedirs(O, exist_ok=True)
FB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FM = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
def f(s, b=True): return ImageFont.truetype(FB if b else FM, s)
OR = (255, 130, 40); BL = (225, 235, 250); GR = (150, 180, 220)

def display(name, lines, bg=(14, 28, 52)):
    im = Image.new("RGB", (960, 540), bg); d = ImageDraw.Draw(im)
    y = 270 - sum(l[1] for l in lines) * 0.6
    for txt, sz, col in lines:
        w = d.textlength(txt, font=f(sz)); d.text(((960 - w) / 2, y), txt, font=f(sz), fill=col); y += sz * 1.25
    im.save(os.path.join(O, name))

def doc(name, title, lines, hl=None, stamp=None):
    im = Image.new("RGB", (600, 850), (236, 234, 226)); d = ImageDraw.Draw(im)
    d.text((48, 50), title, font=f(30), fill=(25, 25, 30)); d.line([(48, 98), (552, 98)], fill=(60, 60, 70), width=3)
    y = 130
    for i, l in enumerate(lines):
        if hl is not None and i in hl: d.rectangle([40, y - 6, 560, y + 40], fill=(255, 175, 90))
        d.text((48, y), l, font=f(25, False), fill=(30, 30, 35)); y += 48
    for k in range(6): d.rectangle([48, y + 20 + k * 30, 48 + (460 if k % 3 else 380), y + 34 + k * 30], fill=(200, 198, 190))
    if stamp:
        s = Image.new("RGBA", (440, 120), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
        sd.rectangle([4, 4, 436, 116], outline=(190, 40, 30, 255), width=7); sd.text((26, 30), stamp, font=f(44), fill=(190, 40, 30, 255))
        s = s.rotate(8, expand=True); im.paste(s, (80, 600), s)
    im.resize((960, 540)).save(os.path.join(O, name))

def chart(name, title, pts, hi, unit, bg=(10, 18, 30)):
    """Verlaufskurve (eigene Darstellung nach Angaben der Quelle, nicht maßstäblich)"""
    im = Image.new("RGB", (960, 540), bg); d = ImageDraw.Draw(im)

def noise(name, txt):
    import numpy as np
    a = (np.random.default_rng(3).random((540, 960)) * 120).astype("uint8"); im = Image.fromarray(np.dstack([a * 0.5, a * 0.6, a * 0.8]).astype("uint8")); d = ImageDraw.Draw(im)
    w = d.textlength(txt, font=f(70)); d.text(((960 - w) / 2, 220), txt, font=f(70), fill=OR); im.save(os.path.join(O, name))

def ship(name):
    im = Image.new("RGB", (960, 540), (12, 30, 60)); d = ImageDraw.Draw(im)
    d.polygon([(0, 0), (960, 0), (960, 230), (700, 260), (520, 210), (300, 250), (0, 220)], fill=(48, 52, 46))   # Küste oben = Land
    d.rectangle([600, 90, 840, 110], fill=(120, 120, 110)); d.text((600, 50), "FLUGHAFEN", font=f(30), fill=GR)
    d.polygon([(470, 150), (500, 120), (530, 150), (515, 190), (485, 190)], fill=OR)                               # Schiff an Land
    d.text((380, 200), "EIGENE POSITION ?", font=f(34), fill=OR)
    d.polygon([(470, 430), (500, 400), (530, 430), (515, 470), (485, 470)], outline=BL, width=3); d.text((545, 425), "tatsächlich", font=f(28, False), fill=BL)
    im.save(os.path.join(O, name))


def bars(name, title, items, unit="", bg=(10, 18, 30)):
    """Balken (eigene Darstellung nach Angaben der Quelle)"""
    im = Image.new("RGB", (960, 540), bg); d = ImageDraw.Draw(im)
    w = d.textlength(title, font=f(40)); d.text(((960 - w) / 2, 40), title, font=f(40), fill=GR)
    mx = max(v for _, v, _ in items); x0 = 140; bw = (960 - 2 * x0) // len(items)
    for k, (lab, v, hot) in enumerate(items):
        h = int(330 * v / mx); x = x0 + k * bw + 30
        d.rectangle([x, 470 - h, x + bw - 60, 470], fill=OR if hot else (90, 110, 140))
        s = f"{v}{unit}"; ww = d.textlength(s, font=f(40)); d.text((x + (bw - 60 - ww) / 2, 470 - h - 52), s, font=f(40), fill=BL)
        ww = d.textlength(lab, font=f(30, False)); d.text((x + (bw - 60 - ww) / 2, 482), lab, font=f(30, False), fill=GR)
    im.save(os.path.join(O, name))

display("scr_handel.png", [("GASHANDEL", 50, GR), ("SOMMER  ↔  WINTER", 70, BL), ("Preis je Megawattstunde", 36, GR)])
display("scr_sommer.png", [("SOMMER", 70, BL), ("kaufen", 50, GR)])
display("scr_winter.png", [("WINTER", 70, BL), ("verkaufen", 50, GR)])
bars("scr_spread_pos.png", "Das Geschäft (Schema)", [("Sommer", 20, False), ("Winter", 30, True)])
bars("scr_spread_neg.png", "2026: umgekehrt (Schema)", [("Sommer", 30, True), ("Winter", 25, False)])
display("scr_lage.png", [("LAGE GASVERSORGUNG", 46, GR), ("stabil", 100, BL), ("Risiko einer angespannten Lage: gering", 34, GR)])
display("scr_fuell.png", [("SPEICHER DEUTSCHLAND", 44, GR), ("≈ 50 %", 120, OR), ("Anfang Dezember 2026", 36, GR)])
display("scr_winterende.png", [("WINTERENDE", 50, GR), ("Füllstand", 60, BL), ("wohl niedrig", 70, OR)])
display("scr_bedarf.png", [("GASBEDARF HEUTE", 44, GR), ("→ 6 TWh", 120, OR), ("Import max. ≈ 3 TWh", 44, BL)], bg=(30, 16, 10))
display("scr_stufe1.png", [("NOTFALLPLAN GAS", 44, GR), ("FRÜHWARNSTUFE", 84, BL), ("Stufe 1 von 3", 40, GR)])
display("scr_stufe3.png", [("NOTFALLPLAN GAS", 44, BL), ("NOTFALLSTUFE", 96, OR), ("Gedankenexperiment", 40, BL)], bg=(46, 12, 8))
display("scr_stufe3b.png", [("STUFE 3", 110, OR)], bg=(46, 12, 8))
display("scr_krisen.png", [("KRISENRAUM", 70, BL), ("rund um die Uhr", 50, GR), ("eigene Strom- und Wasserversorgung", 34, GR)])
display("scr_einzelfall.png", [("ZUTEILUNG", 60, GR), ("im Einzelfall", 80, OR), ("keine feste Reihenfolge", 40, BL)])
doc("doc_quellen.png", "Quellen (Auswahl)", ["Bundesnetzagentur, Lagebericht 4.12.2026", "INES, Gas-Szenarien 10.11.2026", "FNB Gas, Versorgungssicherheit 2026", "BDEW, Gasspeicher / Wohnungen", "GasSpFüllstV · EnWG · GasSV", "Cadent / BBC: Sheffield 2022"])
doc("doc_haendler.png", "Wirtschaftsministerium, Sept. 2026", ["Befüllung der Speicher:", "Aufgabe der Händler", "(sinngemäß)", "", "Ende September:", "Anweisung an SEFE"], hl=[1])
doc("doc_sefe.png", "Anweisung an SEFE, 30.9.2026", ["zusätzlich einspeichern:", "8 Terawattstunden", "≈ 3 % des Speicherplatzes", "Frist: 15. Dezember 2026"], hl=[1, 2])
doc("doc_ines.png", "INES – Gas-Szenarien, 10.11.2026", ["Szenario: Extremwinter", "(Temperaturen wie 2010)", "Unterdeckung Januar–März 2027", "bis 6,6 TWh pro Monat", "bis 1,7 TWh an einzelnen Tagen"], hl=[2])
doc("doc_ines2.png", "INES – nächstes Update", ["12. Januar 2027", "", "normaler oder warmer Winter:", "Versorgung gesichert"], hl=[0])
doc("doc_fnb.png", "FNB Gas / INES, Oktober 2026", ["Empfehlung für den 1. Februar:", "Speicher noch ≈ 35 % voll", "", "Grund: je leerer,", "desto weniger Gas pro Tag"], hl=[1])
print("ok")
