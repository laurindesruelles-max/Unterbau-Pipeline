# Faktencheck Bildschirmtexte 010 – Stand 14.12.2026

Geprüft: alle Einträge in `einblendungen.txt` + alle Texturtexte in `screens_010.py`, gegen `script.md`, `recherche.md`, `faktencheck.md`; live nachgeprüft am 14.12.2026: RTÉ, The Peninsula (Hunan), UBA-PM 60/2020, § 22 1. SprengV, RL 2003/105/EG, LTO (IMK), hamburg.de (IMK-Termine), Senat Berlin PM 1.1.2026, JRC/MINERVA Enschede, DHBW, Wikipedia WECO, ZDFheute (Schweiz), t-online (bvpk), Berliner Zeitung (Importe Jan–Sep 2025).

Urteile: **korrekt** / **präzisieren** / **falsch**.

## Wichtigste Befunde
1. **§-22-Zitate falsch wiedergegeben (284 s, 370 s):** Der Wortlaut ist „Pyrotechnische Gegenstände der Kategorie 2 dürfen dem Verbraucher im Jahr 2021 nicht und in anderen Jahren nur in der Zeit vom 29. bis 31. Dezember überlassen werden“. In der Verordnung steht „Kategorie 2“, nicht „F2“, und „im Jahr 2021 nicht“ steht vor dem Datum. Beide Dokument-Texturen zitieren mit Anführungscharakter falsch.
2. **„bestes Jahr: jeder 8. Euro Gewinn“ (537 s, scr_import):** Nicht belegt, dass 2023/24 Wecos bestes Jahr war. Die eigene Grafik bei 375,8 s zeigt 2022/23 mit 158 Mio. € höherem Umsatz; der Gewinn für 2022/23 ist unbekannt. → „2023/24“ statt „bestes Jahr“. Das betrifft auch den Sprechtext in Teil 6.
3. **Feinstaub-Raster (486,6 s):** count 0 von 50 zeigt optisch 0 %. → n 100, count 1.
4. **MwSt. in doc_aufteilung („Staat 19 %“):** Das widerspricht der Grafik „rund 16 Cent“ (549 s). Vom Bruttopreis sind es 15,97 %.
5. **„Händler-Marge“ (327,9 s / 543,7 s):** Direkt davor heißt Comet „Händler“. Gemeint sind aber die Supermärkte, und „geheim“ ist eine Zuspitzung.
6. **2024-Balken (136,1 s):** 26.100 t ist eine eigene Rückrechnung (42.400 ÷ 1,626 = 26.076). Muss als „≈ / berechnet“ erkennbar sein.

## Tabelle

| Zeit | Text | Urteil | Beleg | Korrekturvorschlag |
|---|---|---|---|---|
| 0.0 | Silvesterfeuerwerk · in 3 Tagen ausverkauft | präzisieren | Skript: „in drei Tagen leer“; leer, weil der Verkauf endet (§ 22), „ausverkauft“ ist nicht belegt | „Silvesterfeuerwerk · nur 3 Tage im Verkauf“ |
| 4.1 | schild_fw: SILVESTERFEUERWERK · Verkauf nur 29.–31. Dezember | korrekt | § 22 1. SprengV (2026 kein Sonntag) | – |
| 7.4 | 192 Mio. €, letztes Silvester 2025/26, VPI | korrekt | VPI-PM 15.05.2026 | – |
| 12.4 | Wer verdient daran wirklich? | korrekt | – | – |
| 14.6 | Einfuhren 2025: 98 % aus China (Gewicht, Destatis) | korrekt | Destatis 24.11.2026 (50.100/51.100 t) | – |
| 18.8 | Liuyang, China · 4. Mai 2026 | korrekt | faktencheck.md (AP, Caixin) | – |
| 24.0 | 37 Tote | korrekt | Stand 8.5.2026 (AP/WTOP, The Star) | optional „37 Tote (Stand 8. Mai)“ |
| 26.0 | Einfuhr Jan–Sep: 2025 42.400 t / 2026 18.400 t | korrekt | Berliner Zeitung/dpa („mehr als 42.400 t“); bvpk-PM 24.11.2026 (−57 %) | optional Quelle „Destatis“; Grafik folgt direkt auf „37 Tote“ → kein Kausal-Label ergänzen |
| 30.3 | Branche: Es kommt nur später | korrekt | bvpk-PM | – |
| 33.1–37.5 | Kapitel-Vorschau 1–3 | korrekt | – | – |
| 40.0 | Szenen mit unserer Batterie: nachgestellt | korrekt | – | – |
| 43.0 | doc_quellen (Destatis, VPI, Hunan, JRC, SprengV/OVG, UBA/DOG/DKG) | korrekt | alle in recherche.md | – |
| 45.2/49.8 | Titel-/Kapitelkarte | korrekt | – | – |
| 54.3 | LIUYANG / APRIL 2026 | korrekt | „ein paar Wochen vor der Explosion“ | – |
| 57.9 | 100 Schuss in einem Karton | korrekt (fiktive Batterie) | – | – |
| 62.3 | > 400 Feuerwerksfabriken | korrekt | Hunan-Regierung: 431 (Feb. 2025) | – |
| 65.7 | Raster 7/10, „fast 70 %“ aus Liuyang | korrekt | Hunan-Regierung, China Daily | – |
| 70.6 | Li Tian, Tang-Zeit, > 1000 Jahre, Legende | korrekt | People's Daily | – |
| 77.4/80.9 | gegen böse Geister / Tempel für Li Tian | korrekt | ebd. | – |
| 84.2/86.4 | Schwarzpulver: Holzkohle, Schwefel, Salpeter | korrekt | TÜV Nord | – |
| 92.5 | Strontium rot · Barium grün · Kupfer blau | korrekt | TÜV Nord (Metallsalze) | – |
| 96.5 | Flip: „Blau braucht große Hitze + Perchlorate“ | präzisieren | Laut LMU gilt das nur für **klassisches** Blau; Sprechtext sagt „klassisches“ | „Klassisches Blau: große Hitze + Perchlorate“ |
| 103.6 | bis 1998: vor allem Heimarbeit | korrekt | China Daily 11.03.2026 | – |
| 108.0 | > 66.000 Kameras im Warnsystem | korrekt | China Daily | – |
| 112.9/115.3 | 4. MAI 2026 / 37 Tote · Dutzende Verletzte | korrekt | AP/The Star | – |
| 119.6 | Firmenleitung festgenommen | korrekt | RTÉ: „Police had apprehended the company's management“ (CCTV) | optional „(laut CCTV)“ |
| 121.7 | Raster 40/40 „Provinz Hunan: 100 % aller Feuerwerksfabriken: Stopp für Prüfungen“ | korrekt | The Peninsula: Hunan-Notfallamt: „suspend production at all fireworks factories in the province“ (für Sicherheitsüberholung) | optional „vorübergehend“ |
| 125.9/128.0 | strengere Kontrollen / Produktion dauert länger (Branche) | korrekt | Caixin; bvpk | – |
| 130.7 | Flow „Warum es 2026 später kommt“: Stopp nach Explosion → Kontrollen → Trockenheit → womöglich knappe Container | präzisieren | Der bvpk nennt Sicherheitsstandards, Dürre und Container, aber **nicht** die Explosion; „Stopp nach Explosion“ ist eine eigene Verknüpfung | Titel: „WARUM ES SPÄTER KOMMEN SOLL (Branche)“; Knoten 1: „strengere Sicherheitsregeln“ |
| 136.1 | Balken Jan–Sep: 2024 26.100 / 2025 42.400 / 2026 18.400 | präzisieren | 2024 = eigene Rückrechnung aus +62,6 % (42.400/1,626 ≈ 26.076); keine Destatis-Zahl | Label „2024 (≈, berechnet)“; Wert gerundet „≈ 26.000“ |
| 142.4 | Raute 1.4 G / Gefahrgut Klasse 1 | korrekt | DSLV-Leitfaden; ADR-Großzettel (F2 je nach Produkt auch 1.3G) | – |
| 145.9/150.1/154.1 | Unglück NL / Kapitel 2 / Containerhafen China | korrekt | – | – |
| 166.0 | Ein Händler in Bremerhaven: 500 Container, ein Silvester (2023) | korrekt | nord24 07.12.2023 | – |
| 171.0 | ≈ 1 Monat auf See, oft länger | korrekt | asia-logistics (30–40 Tage) | – |
| 177.1/180.4 | 2016 Reederei pleite / Ware des Marktführers auf 3 Schiffen | korrekt | WiWo 30.12.2016 (Hanjin) | – |
| 183.9 | Raster 1/5 „bis 20 % der Ware kam nicht an (laut Weco)“ | korrekt | WiWo: 10–20 % nicht geliefert | – |
| 188.3 | Hamburg: kein Zwischenlager für Feuerwerk im Hafen | präzisieren | GGBVOHH: Abstellen von Klasse 1 nicht zugelassen, Ausnahmen mit Genehmigung bzw. für 1.4S; Sprechtext: „nicht einfach“ | „Hamburg: Feuerwerk darf im Hafen nicht einfach abgestellt werden“ |
| 196.9–212.0 | Enschede 13.5.2000; Lager im Wohnviertel; 14:45; 15:34; 15:35 | korrekt | JRC/MINERVA | – |
| 214.9 | 23 Tote, darunter 4 Feuerwehrleute | korrekt | JRC | – |
| 219.1/221.1 | 947 Verletzte / 200 Häuser völlig zerstört | korrekt | JRC; DutchNews | – |
| 223.7 | Balken erlaubt 158,5 t / gelagert 177 t | korrekt | JRC: Genehmigung 158.500 kg, gelagert 177.000 kg | – |
| 230.0 | Ware aus China | präzisieren | Gemeint ist SE Fireworks (seit 1985 in China produziert); ohne Kontext klingt das wie die heutige Ware | „SE Fireworks: Ware aus China (seit 1985)“ |
| 233.0 | etikett: 1.4G durchgestrichen, „gefährlicher“, „Großteil passte nicht zur Klasse 1.4 (EU-Fallbericht)“ | korrekt | JRC: „Most of the firework wasn't category 1.4“, Etiketten falsch | – |
| 236.1 | doc_kommission: Kommission Oosting (2001), Firma + Behörden | korrekt | NOS | – |
| 240.0 | NL: keine Lager mehr in Wohngebieten | korrekt | JRC | – |
| 244.2/246.4 | doc_seveso: RL 2003/105/EG, 16.12.2003, Erwägungsgrund 6, Zitat | korrekt | umwelt-online/EUR-Lex: „Der Unfall mit Feuerwerkskörpern im Mai 2000 in Enschede (Niederlande) …“ | – |
| 248.8 | Fun Fact: dreh deine Batterie um | korrekt | – | – |
| 251.3/258.9 | ce_label: „Kategorie F2 · Batterie · 100 Schuss“, CE 0589, Fußzeile „Registriernummer · Prüfstelle · Hersteller (Beispiel, erfunden)“ | präzisieren | Fußzeile ist klein und grau, der Beispiel-Charakter ist kaum lesbar. Sie nennt außerdem Registriernummer und Hersteller, die auf dem Etikett gar nicht zu sehen sind | Kopfzeile groß: „BEISPIEL-ETIKETT (erfunden)“; Fußzeile: „CE + Nummer der Prüfstelle“ |
| 254.0 | Flip: 0589 = BAM, „Bundesanstalt für Materialforschung“ | präzisieren | Eigenname: „… für Materialforschung und -prüfung“ (Merkblatt Gewerbeaufsicht NI) | „Bundesanstalt für Materialforschung und -prüfung“ |
| 258.9 | andere Nummern = andere EU-Prüfstellen | korrekt | ebd. | – |
| 262.2–273.3 | Ankunft; 29./30./31.12.; Kapitel 3; 29. Dez. 8:00 | korrekt | § 22 | – |
| 278.1 | schild_18: AB 18 JAHREN · nur 3 Tage: 29.–31.12. | korrekt | § 22/§ 23 | – |
| 281.9 | TAG 1 / TAG 2 / TAG 3 / SCHLUSS | korrekt | – | – |
| 284.1 | doc_sprengv: „… Kategorie F2 dürfen dem Verbraucher nur in der Zeit vom 29. bis 31. Dezember überlassen werden …“ | **falsch** (Zitat) | gesetze-im-internet.de: „Kategorie 2 dürfen dem Verbraucher im Jahr 2021 nicht und in anderen Jahren nur in der Zeit vom 29. bis 31. Dezember überlassen werden“ | Zeilen: „Pyrotechnische Gegenstände der / Kategorie 2 dürfen dem Verbraucher / im Jahr 2021 nicht und in anderen / Jahren nur in der Zeit vom / 29. bis 31. Dezember überlassen werden“ (hl Zeile 4) |
| 286.4/292.0 | Balken 2019: 122 / 2025/26: 192 Mio. € (VPI) | korrekt | VPI | – |
| 294.2 | Raster 5/10 „> 50 % Batterien und Verbundfeuerwerk“ | korrekt | VPI-PM 15.05.2026 | – |
| 298.3 | Weco · Eitorf (NRW) | korrekt | taz | – |
| 302.6 | Raster 2/3 „> 65 % Marktanteil, nach eigenen Angaben“ | korrekt | Markt und Mittelstand | – |
| 306.8 | Weco-Ware: rund 85 % aus China | korrekt | taz/Berliner Kurier | – |
| 310.9 | GJ bis April 2024: 136 Mio. € Umsatz | korrekt | taz/dpa | – |
| 317.2 | Raster 1/8 „Gewinn 2023/24: 17 Mio. € – jeder 8. Euro“ | korrekt | 17/136 = 12,5 % | – |
| 321.4 | Comet · Bremerhaven / chinesischer Handelskonzern | korrekt | taz/dpa; nord24 (Li & Fung, Hongkong) | – |
| 327.9 | Händler-Marge: nicht öffentlich | präzisieren | Gemeint sind laut Sprechtext die Supermärkte; Comet wurde gerade „Händler“ genannt | „Supermarkt-Marge: nicht öffentlich“ |
| 331.2 | 19 % MwSt. in jedem Kassenpreis (§ 12 UStG) | korrekt | § 12 UStG | – |
| 335.3 | doc_bilanz „Weco · Jahresabschluss 2018/19“ … „Silvester: rund 95 % des Umsatzes“ | präzisieren | 32,8 % und 2,6 % stammen aus GJ 2018/19 (DHBW). Die 95 % stehen nicht im Abschluss, sondern im Berliner Kurier 2021 | Zeile: „Silvester: ≈ 95 % (Berliner Kurier 2021)“ oder streichen |
| 338.5 | 2,6 Cent Betriebsgewinn pro Euro, Weco 2018/19 | korrekt | DHBW: EBIT-Marge 2,6 % GJ 2018/19 (nach Bundesanzeiger) | – |
| 343.4 | Raster 19/20 „95 % hängt an Silvester“ | korrekt | Berliner Kurier 2021 | – |
| 351.2/354.1 | Dez. 2020 Corona / KEIN VERKAUF 2020 | korrekt | OVG BB | – |
| 357.9 | Eilanträge abgelehnt 28.12.2020, OVG Berlin-Brandenburg | korrekt | OVG-PM | – |
| 362.5/365.0 | Krankenhäuser entlasten / Ware zurück ins Lager | korrekt | OVG; IG BCE | – |
| 367.6 | Dez. 2021 wieder Verbot | korrekt | § 22 | – |
| 370.3/373.2 | doc_sprengv2021: „… vom 29. bis 31. Dezember, im Jahr 2021 nicht …“ | **falsch** (Zitat) | Wortstellung im Original: „… dem Verbraucher im Jahr 2021 nicht und in anderen Jahren nur in der Zeit vom 29. bis 31. Dezember …“ | Zeilen: „… dürfen dem Verbraucher / im Jahr 2021 nicht und in anderen / Jahren nur … vom 29. bis 31. Dezember …“ (hl Zeile 2) |
| 375.8 | Balken Weco-Umsatz: 2022/23 158 / Corona-Jahre je < 20 | präzisieren | 158,3 Mio. € (GJ 5/2022–4/2023) und < 20 Mio. € laut Wikipedia nach Konzernabschluss (Sekundärquelle). 158 wird nicht gesprochen; der Corona-Balken steht genau auf 20 | Label „2022/23 (nach Corona): 158“; Corona-Balken auf 19 setzen; Quelle „Konzernabschluss“ |
| 380.1 | Ein Corona-Jahr: −25 Mio. € Verlust (Konzernabschluss) | präzisieren | Wikipedia: GJ 2020/21 | Label „WECO · GJ 2020/21“ |
| 384.3 | Freiberg: Werk zu · rund 100 Jobs | korrekt | Berliner Kurier 2021 | – |
| 388.4 | Staatliche Hilfen 2020 ≈ 27 Mio. € | korrekt | IG BCE (BMWi) | – |
| 395.7/404.2 | Neujahr 2021: 32 / 2025: 100 stationär (DKG) | korrekt | Ärzteblatt/DKG | – |
| 409.4 | 2021: auch Kontaktbeschränkungen | korrekt | – | – |
| 416.1–432.2 | Kapitel 4; 31.12.; 23:59/00:00; Raketen bis 100 m | korrekt | TÜV Nord | – |
| 435.0/438.1 | Silvester 2025/26 · Berlin: 1.830 Einsätze | korrekt | Senat Berlin 1.1.2026 | optional „Feuerwehr Berlin: 1.830 Einsätze“ |
| 442.6 | 1.830 Einsätze 19–6 Uhr · fast 3 pro Minute | korrekt | 1.830/660 = 2,8 | – |
| 447.3 | Raster 10/20 „> 220.000 Stück Pyrotechnik · davon > 109.000 Kategorie 4“, „aus dem Verkehr gezogen“ | korrekt | Senat: „mehr als 220.000 Stück Pyrotechnik, darunter mehr als 109.000 … Kategorie 4“ | – |
| 452.3/457.0 | Kat. 4 für Profis / nur mit Erlaubnis | korrekt | § 22 Abs. 2 | – |
| 461.9 | 775 Augenverletzungen 2025/26 (DOG) | korrekt | epd 09.12.2026 | – |
| 467.1 | Raster 5/10 „> 50 % hatten nicht selbst gezündet (DOG)“ | präzisieren | DOG: Zuschauer, Passanten **oder unklare Situation**; „nicht selbst gezündet“ ist für die unklaren Fälle nicht belegt | „> 50 %: Zuschauer, Passanten oder unklar (DOG)“ |
| 471.8 | Zuschauer · Passanten · unklar | korrekt | ebd. | – |
| 476.2 | rund 4 von 10 minderjährig (2016–2025) | korrekt | ebd. | – |
| 481.9 | 2.050 t PM10 pro Jahr (UBA) | korrekt | UBA | – |
| 486.6 | Raster n 50, count 0, „knapp 1 %“ | präzisieren (Rechenfehler) | 1 % von 50 = 0,5 Kacheln → es wird keine markiert, die Grafik zeigt also 0 % | n 100, count 1 |
| 491.0 | UBA-Schätzung: bis 2020 4.500 t / seit 2020 2.050 t | korrekt | UBA-PM 60/2020 | – |
| 495.2–500.3 | doc_uba: 2.050 t, früher 4.500 t, Messungen eines unabhängigen Instituts, beauftragt vom VPI, „UBA: Methode valide“, PM 60/2020 | korrekt | UBA-PM 60/2020 (03.12.2020): VPI ließ „von einem unabhängigen Prüfinstitut Emissionsmessungen“ durchführen; Verfahren „valide und fachlich korrekt“ | optional Titel „UBA-Pressemitteilung (3.12.2020)“ |
| 505.0 | Berlin: 500 Leute ab 3 Uhr | korrekt | Berliner Zeitung (BSR) | optional „BSR:“ |
| 507.5 | 513 m³ Silvestermüll Berlin, vorläufig | korrekt | ZfK | – |
| 511.7/513.9 | Karton / Kapitel 5 | korrekt | – | – |
| 518.4 | scr_fabrik: > 50 Mrd. Yuan Produktionswert · Risiko: Arbeiter | korrekt | Hunan-Regierung (jährlich) | optional „pro Jahr“ |
| 518.4 | scr_import: „1 von 8 Euro – Gewinn im besten Jahr · schlechte Jahre: Verlust“ | präzisieren | Dass 2023/24 das beste Jahr war, ist nicht belegt; 2022/23 hatte mehr Umsatz | „Gewinn 2023/24 · Corona-Jahr: Verlust“ |
| 518.4 | scr_kasse: ≈ 16 Cent je Euro an den Staat | korrekt | 19/119 | – |
| 521.3 | doc_aufteilung: „Staat (MwSt.) ……. 19 %“ (je Batterie) | präzisieren | Als Anteil am Preis sind es 15,97 %; das widerspricht „rund 16 Cent“ | „Staat (MwSt.) …… ≈ 16 %“ |
| 524.8 | Flow Liuyang → Container → Lager → Supermarkt → Straße | korrekt | – | – |
| 528.9 | Liuyang: > 50 Mrd. Yuan Produktionswert | korrekt | Hunan-Regierung | optional „pro Jahr“ |
| 532.1/535.0 | Risiko Arbeiter / Importeure wie Weco | korrekt | – | – |
| 537.5 | bestes Jahr: jeder 8. Euro Gewinn | präzisieren | nicht belegt (s. o.); gilt auch für den Sprechtext Teil 6 | „2023/24: jeder 8. Euro Gewinn“ |
| 540.7 | schlechte Jahre: fast kein Umsatz | präzisieren | < 20 Mio. statt 136–158 Mio. = rund −87 %, „fast kein“ ist zugespitzt | „Corona-Jahre: Umsatz unter 20 Mio. €“ |
| 543.7 | Händler-Marge: geheim | präzisieren | nicht veröffentlicht; „Händler“ mehrdeutig | „Supermarkt-Marge: nicht öffentlich“ |
| 546.8/549.3 | fester Anteil Staat / Raster 8/50 „rund 16 Cent“ | korrekt | 8/50 = 16 % | – |
| 554–565 | Verbot-Schild; 3 Tage Geld; Flow Kliniken/Feuerwehr/Stadtreinigung/Unbeteiligte | korrekt | – | – |
| 571.3/575.5 | Karte NL: privates Feuerwerk verboten ab 2026/27 | korrekt | business.gov.nl (F1/Profi bleiben) | – |
| 579.6 | NL Entschädigung bis 100 Mio. € | korrekt | NL Times 09.05.2026 | – |
| 583.9 | NL letztes Silvester 129 Mio. € Umsatz | korrekt | ZDFheute 01.01.2026 | – |
| 589.6 | Schweiz · 29.11.2026: 59,8 % dafür | präzisieren | ZDFheute: 59,8 % Ja zum Verbot **lauten** Feuerwerks für Private; „dafür“ bleibt unklar | „Schweiz · 29.11.2026: 59,8 % für Verbot lauten Feuerwerks“ |
| 595.3 | Petition GdP Berlin: 3,4 Mio. | korrekt | taz 01.12.2026 | – |
| 600.8 | Umfrage im Auftrag der GdP: 69 % (7/10) | korrekt | taz (YouGov, GdP Berlin + innn.it) | optional „GdP Berlin/innn.it“ |
| 605.0 | Umfrage der Branche: 84 % Tradition (8/10) | korrekt | VPI-PM | – |
| 612.3 | doc_imk: Hamburg 2.–4.12.2026; „Antrag: Länder sollen eigene Feuerwerks-Verbotszonen festlegen“; keine Mehrheit | präzisieren | Datum stimmt (hamburg.de: Herbstsitzung 02.–04.12.2026). Laut LTO beantragte Berlin aber eine Länderöffnungsklausel: Die Länder sollen privates Feuerwerk selbst regeln dürfen, Verbotszonen sind nur ein Beispiel | „Antrag Berlin: Länder sollen privates / Feuerwerk selbst regeln dürfen / (z. B. Verbotszonen)“ |
| 616.4 | Union: kein neues Bundesrecht | korrekt | LTO (Paraphrase) | optional „Unions-Innenminister:“ |
| 622.1/624.3 | Tafel 8. MÄRZ / 1. MAI / 3. OKTOBER | präzisieren | Das ist die Forderung des bvpk (t-online 02.12.2026), auf dem Bild aber nicht zugeordnet; Verwechslungsgefahr mit dem VPI | Einblendung dazu: „bvpk fordert zusätzliche Feuerwerkstage“ |
| 626.6 | Silvester 2026/27: alles wie bisher | präzisieren | Das Bundesrecht bleibt gleich, lokale Verbotszonen können sich ändern (taz, LTO) | „Silvester 2026/27: Bundesrecht unverändert“ |
| 629.1–656.3 | Drei Szenarien, Mittelweg, Geld zu Veranstaltern | korrekt (als Szenarien) | – | – |
| 660.5/667.1 | CTA | – | – | – |
| 670.8 | in gut zwei Wochen | korrekt | 16.12. → 31.12. = 15 Tage | – |
