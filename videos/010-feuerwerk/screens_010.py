"""Bildschirm-, Schild- und Dokument-Texturen für 010 (eigene Gestaltung, keine Logos, keine Markennamen auf Produkten). python3 screens_010.py OUTDIR"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
O = sys.argv[1]; os.makedirs(O, exist_ok=True)
FB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FM = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
def f(s, b=True): return ImageFont.truetype(FB if b else FM, s)
OR = (255, 130, 40); BL = (225, 235, 250); GR = (150, 180, 220)

def center(d, y, txt, sz, col, W=960, bold=True):
    w = d.textlength(txt, font=f(sz, bold)); d.text(((W - w) / 2, y), txt, font=f(sz, bold), fill=col)

def display(name, lines, bg=(14, 28, 52)):
    im = Image.new("RGB", (960, 540), bg); d = ImageDraw.Draw(im)
    y = 270 - sum(l[1] for l in lines) * 0.62
    for txt, sz, col in lines: center(d, y, txt, sz, col); y += sz * 1.25
    im.save(os.path.join(O, name))

def doc(name, title, lines, hl=None, stamp=None, src=None):
    im = Image.new("RGB", (600, 850), (236, 234, 226)); d = ImageDraw.Draw(im)
    d.text((48, 50), title, font=f(30), fill=(25, 25, 30)); d.line([(48, 98), (552, 98)], fill=(60, 60, 70), width=3)
    y = 130
    for i, l in enumerate(lines):
        if hl is not None and i in hl: d.rectangle([40, y - 6, 560, y + 40], fill=(255, 175, 90))
        d.text((48, y), l, font=f(25, False), fill=(30, 30, 35)); y += 48
    for k in range(4): d.rectangle([48, y + 20 + k * 30, 48 + (460 if k % 3 else 380), y + 34 + k * 30], fill=(200, 198, 190))
    if src: d.text((48, 800), src, font=f(19, False), fill=(90, 90, 100))
    if stamp:
        s = Image.new("RGBA", (460, 120), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
        sd.rectangle([4, 4, 456, 116], outline=(190, 40, 30, 255), width=7); sd.text((26, 30), stamp, font=f(44), fill=(190, 40, 30, 255))
        s = s.rotate(8, expand=True); im.paste(s, (70, 560), s)
    im.resize((960, 540)).save(os.path.join(O, name))

def schild(name, l1, l2, col=OR):
    """breites Schild über der Palette (Anker fs_schild ≈ 11,6 : 1)"""
    W, H = 2320, 200; im = Image.new("RGB", (W, H), (10, 10, 14)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, H], outline=col, width=14)
    a, b_ = l1 + "  ·  ", l2; sz = 110
    while d.textlength(a + b_, font=f(sz)) > W * 0.52: sz -= 4   # Kamera schneidet die Schild-Ränder ab → Text in die Mitte
    x = (W - d.textlength(a + b_, font=f(sz))) / 2; d.text((x, H / 2), a, font=f(sz), fill=(245, 240, 230), anchor="lm")
    d.text((x + d.textlength(a, font=f(sz)), H / 2), b_, font=f(sz), fill=col, anchor="lm")
    im.save(os.path.join(O, name))

def raute(name, top, sub):
    im = Image.new("RGB", (960, 540), (220, 216, 206)); d = ImageDraw.Draw(im)
    d.polygon([(480, 30), (730, 270), (480, 510), (230, 270)], fill=(255, 120, 20), outline=(20, 20, 20), width=6)
    center(d, 150, top, 110, (20, 20, 20)); center(d, 300, sub, 54, (20, 20, 20)); center(d, 410, "1", 70, (20, 20, 20))
    im.save(os.path.join(O, name))

def ce(name):
    im = Image.new("RGB", (960, 540), (236, 234, 226)); d = ImageDraw.Draw(im)
    d.text((60, 40), "BEISPIEL-ETIKETT (erfunden)", font=f(50), fill=(190, 40, 30))
    d.text((60, 120), "Kategorie F2 · Batterie · 100 Schuss · ab 18", font=f(34, False), fill=(60, 60, 66))
    d.text((60, 260), "CE", font=f(170), fill=(20, 20, 24)); d.text((420, 300), "0589", font=f(130), fill=(20, 20, 24))
    d.rectangle([400, 290, 790, 450], outline=OR, width=8)
    d.text((60, 470), "CE + Nummer der Prüfstelle", font=f(26, False), fill=(110, 110, 116))
    im.save(os.path.join(O, name))

def etikett(name):
    im = Image.new("RGB", (960, 540), (236, 234, 226)); d = ImageDraw.Draw(im)
    d.text((60, 60), "Etikett:", font=f(50, False), fill=(60, 60, 66)); d.text((300, 40), "1.4G", font=f(110), fill=(20, 20, 24))
    d.text((60, 220), "Inhalt:", font=f(50, False), fill=(60, 60, 66)); d.text((300, 200), "gefährlicher", font=f(90), fill=(190, 40, 30))
    d.line([(290, 110), (590, 110)], fill=(190, 40, 30), width=10)
    d.text((60, 440), "Großteil der Ware passte nicht zur Klasse 1.4 (EU-Fallbericht)", font=f(28, False), fill=(90, 90, 96))
    im.save(os.path.join(O, name))

schild("schild_fw.png", "SILVESTERFEUERWERK", "Verkauf nur 29.–31. Dezember")
schild("schild_18.png", "AB 18 JAHREN", "nur 3 Tage: 29.–31.12.")
schild("schild_verbot.png", "KEIN VERKAUF", "Silvesterfeuerwerk 2020", col=(230, 60, 45))
raute("gefahr_14g.png", "1.4 G", "EXPLOSIVE STOFFE")
ce("ce_label.png"); etikett("etikett.png")
doc("doc_quellen.png", "Quellen (Auswahl)", ["Destatis · Einfuhr Feuerwerk 2025", "VPI · Umsatz Silvester 2025/26", "Provinzregierung Hunan · Liuyang",
    "EU-Kommission JRC · Enschede 2000", "1. SprengV § 22 · OVG 28.12.2020", "UBA · Feinstaub · DOG · DKG", "Alle Links in der Beschreibung"])
doc("doc_kommission.png", "Kommission Oosting (2001)", ["Feuerwerkskatastrophe Enschede", "13. Mai 2000", "", "Verantwortlich:", "– die Firma", "– die Behörden (fehlende Kontrolle)"], hl=[4, 5], src="Quelle: NOS")
doc("doc_seveso.png", "Richtlinie 2003/105/EG", ["Änderung der Seveso-II-Richtlinie", "16. Dezember 2003", "", "Erwägungsgrund 6:", "„Der Unfall mit Feuerwerkskörpern", "im Mai 2000 in Enschede …“"], hl=[4, 5], src="Quelle: EUR-Lex")
doc("doc_sprengv.png", "1. SprengV § 22", ["Pyrotechnische Gegenstände der", "Kategorie 2 dürfen dem Verbraucher", "im Jahr 2021 nicht und in anderen", "Jahren nur in der Zeit vom", "29. bis 31. Dezember überlassen werden"], hl=[4], src="Quelle: gesetze-im-internet.de")
doc("doc_sprengv2021.png", "1. SprengV § 22 (heute)", ["… dürfen dem Verbraucher", "im Jahr 2021 nicht und in anderen", "Jahren nur … vom 29. bis 31. Dezember …", "", "(Corona-Verbot, steht bis heute", "im Verordnungstext)"], hl=[1], src="Quelle: gesetze-im-internet.de")
doc("doc_bilanz.png", "Weco · Jahresabschluss 2018/19", ["Auswertung DHBW (nach Bundesanzeiger)", "", "Handelsspanne: 32,8 %", "EBIT-Marge: 2,6 %", "", "Silvester: ≈ 95 % (Berliner Kurier 2021)"], hl=[3], src="Quellen: DHBW, Berliner Kurier")
doc("doc_uba.png", "Umweltbundesamt (2020)", ["Feinstaub durch Feuerwerk:", "rund 2.050 t PM10 pro Jahr", "früher genannt: 4.500 t", "", "neue Emissionsfaktoren: Messungen", "eines unabhängigen Instituts,", "beauftragt vom Branchenverband VPI", "UBA: Methode valide"], hl=[1, 6], src="Quelle: UBA-Pressemitteilung 60/2020")
doc("doc_aufteilung.png", "Wer bekommt was? (je Batterie)", ["Fabrik in China ........ ?", "Fracht / Zoll .............. ?", "Importeur ................. ?", "Supermarkt ................ ?", "Staat (MwSt.) .. ≈ 16 Cent/€", "", "offizielle Aufteilung: keine"], hl=[4], src="eigene Darstellung")
doc("doc_imk.png", "Innenministerkonferenz", ["Hamburg, 2.–4. Dezember 2026", "", "Antrag Berlin: Länder sollen privates", "Feuerwerk selbst regeln dürfen", "(z. B. Verbotszonen)", "Ergebnis: keine Mehrheit"], hl=[5], src="Quelle: LTO")
display("scr_fabrik.png", [("FABRIK · LIUYANG", 56, GR), ("> 50 Mrd. Yuan", 90, BL), ("Produktionswert · Risiko: Arbeiter", 40, OR)])
display("scr_import.png", [("IMPORTEUR", 56, GR), ("1 von 8 Euro", 90, BL), ("Gewinn 2023/24 · Corona-Jahr: Verlust", 40, OR)])
display("scr_kasse.png", [("KASSE", 56, GR), ("≈ 16 Cent", 90, BL), ("je Euro an den Staat · Handel: ?", 40, OR)])
print("ok", len(os.listdir(O)))
