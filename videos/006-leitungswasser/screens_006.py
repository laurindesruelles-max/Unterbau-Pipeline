"""Bildschirm- und Dokument-Texturen für 006 (eigene Gestaltung, keine Logos). python3 screens_006.py OUTDIR"""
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
    d.text((40, 30), title, font=f(40), fill=BL); d.text((40, 82), unit, font=f(26, False), fill=GR)
    x0, x1, y0, y1 = 60, 920, 470, 150; mx = max(p[1] for p in pts) * 1.1
    P = [(x0 + (x1 - x0) * p[0], y0 - (y0 - y1) * p[1] / mx) for p in pts]
    d.line([(x0, y0), (x1, y0)], fill=(60, 80, 110), width=2)
    d.line(P, fill=OR, width=6)
    for (u, v), (x, y) in zip(pts, P):
        if v in hi: d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=OR); d.text((x - 60, y - 52), f"{v:,}".replace(",", "."), font=f(32), fill=BL)
    im.save(os.path.join(O, name))

doc("doc_trinkwv.png", "Trinkwasserverordnung (2023)", ["in Kraft seit 24.06.2023", "Überwachung: Gesundheitsamt", "", "Grenzwerte eingehalten:", "über 99 % der Untersuchungen", "(UBA, 2020–2022)"], hl=[4])
doc("doc_pfas.png", "Trinkwasserverordnung", ["seit 12.01.2026:", "Summe 20 PFAS: 0,1 µg/l", "", "ab 2028:", "PFAS-4: 0,02 µg/l", "", "Bleileitungen: raus bis 12.01.2026"], hl=[1])
doc("doc_whg.png", "§ 50 Wasserhaushaltsgesetz", ["„Die der Allgemeinheit dienende", "Wasserversorgung (öffentliche", "Wasserversorgung) ist eine Aufgabe", "der Daseinsvorsorge.“"], hl=[3])
doc("doc_vertrag.png", "Berlin 1999 (verkürzt)", ["Teilprivatisierung der", "Berliner Wasserbetriebe:", "49,9 % an zwei Konzerne", "", "vertraglich: Gewinngarantie", "Verträge lange geheim"], hl=[4])
doc("doc_volksentscheid.png", "Volksentscheid 13.02.2011", ["Berliner Wassertisch:", "Offenlegung der Verträge", "", "Ja: 98,2 % der Abstimmenden", "= 27,0 % der Berechtigten", "(nötig: 25 %)"], hl=[3, 4])
doc("doc_kartellamt.png", "Bundeskartellamt, 05.06.2012", ["Verfügung gegen die", "Berliner Wasserbetriebe:", "", "Erlöse aus Trinkwasser", "für 2012: minus 18 %", "(Vergleich: Hamburg, München, Köln)"], hl=[4])
doc("doc_r2w.png", "Europäische Bürgerinitiative", ["„Wasser ist ein Menschenrecht“", "(Right2Water)", "", "1.659.543 gültige Unterschriften", "erste erfolgreiche EBI", "eingereicht 20.12.2013"], hl=[3])
doc("doc_konzession.png", "EU-Konzessionsrichtlinie", ["21.06.2013: EU sagt zu,", "Wasser herauszunehmen", "", "Richtlinie 2014/23/EU, Art. 12:", "Ausnahme für Trinkwasser"], hl=[0, 1])
doc("doc_landtag.png", "Landtag Niedersachsen", ["Kleine Anfrage, 15.09.2020", "Drucksache 18/7457", "", "„zeitweise kein Wasser", "aus dem Hahn“"], hl=[3, 4])
chart("scr_spuel.png", "BERLIN · WM-SPIEL 14.06.2026", [(0, 25000), (0.2, 25500), (0.4, 24500), (0.48, 35000), (0.56, 26000), (0.8, 25000), (1.0, 24000)], (35000,), "Wasser pro Stunde in m³ · Spülanalyse BWB (schematisch)")
display("scr_wm.png", [("HALBZEIT", 90, OR), ("Fußball-WM, Juni 2026", 44, GR)])
display("scr_lauenau.png", [("LAUENAU 2020", 46, GR), ("fehlten: 5 m³ / h", 76, OR), ("Berlin, Halbzeit: + knapp 10.000 m³ / h", 38, BL)])
print("ok")
