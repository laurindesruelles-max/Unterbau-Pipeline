"""Bildschirm- und Dokument-Texturen für 009 (eigene Gestaltung, keine Logos). python3 screens_008.py OUTDIR"""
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


def schild(name, lines):
    im = Image.new("RGB", (900, 600), (232, 226, 210)); d = ImageDraw.Draw(im)
    d.rectangle([12, 12, 888, 588], outline=(60, 40, 25), width=10)
    y = 300 - sum(l[1] for l in lines) * 0.62
    for txt, sz, col in lines:
        w = d.textlength(txt, font=f(sz)); d.text(((900 - w) / 2, y), txt, font=f(sz), fill=col); y += sz * 1.25
    im.save(os.path.join(O, name))

RED = (170, 40, 25); INK = (35, 30, 28)
schild("scr_preis66.png", [("NORDMANNTANNE", 58, INK), ("2 m", 70, INK), ("bis 66 €", 130, RED)])
schild("scr_vergleich.png", [("Stand 2026 (2 m): bis 66 €", 60, RED), ("Erzeuger DK:", 54, INK), ("≈ 12 € pro Baum", 66, INK), ("(2024, alle Größen)", 36, INK)])
schild("scr_erzeuger.png", [("DIREKT VOM", 64, INK), ("ERZEUGER", 96, RED), ("ohne Zwischenhandel", 42, INK)])
display("scr_aufteilung.png", [("WER BEKOMMT WAS?", 50, GR), ("?", 200, OR), ("keine offizielle Aufteilung", 36, GR)])
display("scr_feld.png", [("FELD", 70, BL), ("Erzeuger", 46, GR)])
display("scr_stand.png", [("STAND", 70, BL), ("Händler", 46, GR)])
display("scr_rechnen.png", [("DER PFLÜCKER-ANTEIL", 46, GR), ("= ?", 150, OR), ("eigene, grobe Rechnung", 34, GR)])
display("scr_kilo.png", [("1 kg SAMEN", 64, BL), ("Pflücker: 2–8 €", 46, OR)])
display("scr_baeume.png", [("≈ 2.500", 90, BL), ("verkaufte Bäume (grobe Rechnung)", 40, GR)])
display("scr_pfluecker.png", [("PFLÜCKER", 64, BL), ("0,1–0,3 Cent", 64, OR), ("pro Baum (Schätzung)", 32, GR)])
display("scr_bauer.png", [("ERZEUGER", 64, BL), ("≈ 12 €", 80, OR), ("pro Baum (Ø Dänemark 2024)", 32, GR)])
display("scr_handel.png", [("DAZWISCHEN", 64, BL), ("Rest bis 66 €", 60, OR), ("Transport · Handel · Steuern", 32, GR)])
doc("doc_quellen.png", "Quellen (Auswahl)", ["Guardian 23.12.2019 · Le Temps 2019", "Destatis 26.11.2026 · Land NRW 2026", "ZDFheute 23.10.2026 · epd 2018/2026", "L&F Danske Juletræer · LWL 2015", "BUND 2020 · LWF aktuell 79/2010", "waldwissen.net · Spiegel 2010"])
doc("doc_statistik.png", "Unglücke der Zapfenpflücker", ["Tote: 1990er Jahre", "weitere: 2001 und 2011", "", "Offizielle Statistik:", "keine (National Geographic 2017)"], hl=[4])
doc("doc_lwl.png", "Studie Westfalen (LWL 2015)", ["Chemie-Einsatz pro Hektar:", "Weihnachtsbäume ≈ 1/5", "von Getreide", "(Expertenaussage)"], hl=[1])
doc("doc_planb.png", "LWF aktuell 79 · 2010", ["Vorschlag:", "Samenplantagen", "in Deutschland", "Blüte erst nach 8–10 Jahren"], hl=[1, 3])
doc("doc_1521.png", "Schlettstadt, 21.12.1521", ["Stadtrechnung:", "Lohn für Förster,", "die Tannen zu bewachen", "(älteste Erwähnung)"], hl=[1, 2])
from PIL import ImageOps
for _f in ("scr_preis66.png", "scr_vergleich.png", "scr_erzeuger.png"):   # preis-Anker wird gespiegelt projiziert
    ImageOps.mirror(Image.open(os.path.join(O, _f))).save(os.path.join(O, _f))
print("ok")
