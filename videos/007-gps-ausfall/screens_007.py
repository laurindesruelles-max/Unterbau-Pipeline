"""Bildschirm- und Dokument-Texturen für 007 (eigene Gestaltung, keine Logos). python3 screens_006.py OUTDIR"""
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

display("scr_gps_lost.png", [("GPS", 120, OR), ("SIGNAL VERLOREN", 56, BL)], bg=(20, 14, 10))
noise("scr_gps_noise.png", "NAV ?")
display("scr_drift.png", [("GPS-ZEIT", 50, GR), ("+ 38 µs pro Tag", 88, OR), ("ohne Korrektur: unbrauchbar", 40, BL)])
display("scr_zeit_ok.png", [("UTC", 50, GR), ("12:00:00,000000", 96, BL), ("Quelle: GPS", 40, GR)])
display("scr_upload.png", [("UPLOAD NAVIGATIONSDATEN", 46, GR), ("25./26.01.2016", 70, BL), ("UTC-KORREKTUR: FEHLERHAFT", 46, OR)])
display("scr_tabelle.png", [("SVN 23", 80, BL), ("außer Dienst", 50, GR)])
display("scr_sats.png", [("15 Satelliten", 80, OR), ("senden falsche Zeit", 46, BL)])
display("scr_alarm.png", [("ALARM", 120, OR), ("Zeitsynchronisation", 46, BL), ("≈ 2.500 Meldungen", 46, GR)], bg=(40, 12, 8))
display("scr_alarm2.png", [("SYNC", 100, OR), ("Notbetrieb · eigene Uhr", 44, BL)], bg=(36, 14, 10))
ship("scr_ship_land.png")
doc("doc_quellen.png", "Quellen (Auswahl)", ["NIST / RTI-Studie 2019", "London Economics (UK) 2023", "ICAO-Rat, Juni 2025", "Traficom (Finnland) 2026", "GPS SPS Standard 2020", "EU-VO 2017/574"])
doc("doc_eu.png", "Delegierte VO (EU) 2017/574", ["Uhren-Synchronisation", "Hochfrequenzhandel:", "max. Abweichung von UTC", "100 Mikrosekunden", "= 0,0001 Sekunden"], hl=[3])
doc("doc_icao.png", "ICAO-Rat, 13. Juni 2025", ["GNSS-Störungen über der Ostsee", "(Warschau, Vilnius, Riga,", "Tallinn, Helsinki, Schweden)", "", "Ursprung:", "Russische Föderation"], hl=[5])
doc("doc_nist.png", "US-Studie NIST / RTI, 2019", ["Szenario: 30 Tage ohne GPS", "auch alle anderen", "Satellitensysteme aus", "", "Studie: 30 Tage Ausfall", "„scheint unwahrscheinlich“"], hl=[0])
doc("doc_uk.png", "London Economics (2021, veröff. 2023)", ["für die britische Regierung", "7 Tage ohne Satelliten-", "navigation (Schätzung):", "gesamt ≈ 7,6 Mrd. £", "Rettungsdienste ≈ 3,5 Mrd. £", "Finanzsektor: 0 £"], hl=[3, 4])
print("ok")
