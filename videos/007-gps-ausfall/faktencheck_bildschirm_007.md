# Faktencheck Bildschirmtexte – 007 „Was passiert, wenn GPS ausfällt?“

Stand: 03.12.2026. Geprüft: einblendungen.txt gegen script.md (Sprechtext), recherche.md und Primärquellen (Web).
Urteil: **korrekt** / **ungenau** / **falsch**. Reine Stil- oder Strukturtexte ohne Tatsachenbehauptung (Kapitelkarten, Fragen, „Szene nachgestellt“, „Gedankenexperiment“, „Warum?“ usw.) sind zusammengefasst und stimmen mit dem Sprechtext überein.

| Zeit | Text | Urteil | Beleg | Korrekturvorschlag (exakter neuer Bildschirmtext) |
|---|---|---|---|---|
| 2.2 / 51.6 | scr_gps_lost „GPS / SIGNAL VERLOREN“, scr_gps_noise „NAV ?“, „GPS: nur noch Störungen“ | korrekt | Sprechtext Z. 8; Szene als nachgestellt gekennzeichnet | – |
| 4.4 | Tartu, Estland · 25. April 2024 | korrekt | AP (Yahoo): Finnair-Flüge am 25. und 26.04.2024 nicht gelandet, zurück nach Helsinki | – |
| 8.9 | Anflugverfahren: GPS | korrekt | Finnair-Mitteilung 28./29.04.2024: Tartus Anflugverfahren beruhen auf GPS | – |
| 11.9–36.8 | Leitfragen und Hinweise („eine Uhr“, „der Mast in deiner Straße“, „Handynetz · Börse“, „Minuten · Stunden · Tage“, „Szene nachgestellt“, „Gedankenexperiment“) | korrekt | Sprechtext Teil 1 | – |
| 39.7 | doc_quellen: NIST / RTI-Studie 2019 · London Economics (UK) 2023 · ICAO-Rat, Juni 2025 · Traficom (Finnland) 2026 · GPS SPS Standard 2020 · EU-VO 2017/574 | korrekt | NIST-Final-Report (RTI für NIST, Juni 2019); gov.uk: London Economics, veröffentlicht 18.10.2023 (Studie 2021); ICAO C-DEC 235/7; Traficom-Statistik; gps.gov SPS PS 2020; Delegierte VO (EU) 2017/574. Hinweis: London Economics ist die Studie von 2021, veröffentlicht 2023. Die Angabe „2023“ als Veröffentlichungsjahr ist zulässig. | optional: „London Economics (UK) 2021/23“ |
| 55.0 | Counter „> 30 GPS-SATELLITEN · in gut 20.000 km Höhe · 2 Umläufe pro Tag“ | korrekt | DOT&E FY2025: 31 im Betrieb, nach GPS III SV10 (04/2026) 32; gps.gov: ca. 20.200 km, 2 Umläufe pro Tag | – |
| 60.3 / 62.9 / 65.2 | 2 Umläufe pro Tag · Atomuhren an Bord · wer · wo · wie spät | korrekt | gps.gov; Space Force Fact Sheet GPS III | – |
| 72.1 | LAUFZEIT ≈ 0,07 SEKUNDEN | korrekt | 20.200 km / c ≈ 67 ms (Zenit), bis ca. 85 ms zum Horizont | – |
| 77.2 / 80.4 | Laufzeit → Entfernung; „Position aus vier Satelliten · 3 für den Ort · 1 für die Uhr“ | korrekt | ESA „How does it work“; NOAA | – |
| 88.5 | 1 MILLIONSTELSEKUNDE FEHLER → 300 m | korrekt | c × 1 µs = 299,8 m | – |
| 92.8 | ≈ 3 Fußballfelder | korrekt | 3 × 105 m ≈ 315 m. Sprechtext sagt „fast drei“, passt. | – |
| 98.7 / 103.2 | Einstein: Tempo bremst · schwächere Schwerkraft: treibt an | korrekt | GPS World „Inside the Box“: SRT −7 µs/Tag, ART +45 µs/Tag | – |
| 106.1 / 110.5 | + 38 µs pro Tag (Millionstelsekunden), scr_drift, „ohne Korrektur: nach 1 Tag unbrauchbar“ | korrekt | GPS World: netto +38 µs/Tag ≈ 11 km Fehler pro Tag | – |
| 117.6 | Signal am Boden < 1 Billiardstel Watt · leiser als das Rauschen | korrekt | SPS PS 2020: mind. −158,5 dBW ≈ 1,4·10⁻¹⁶ W (auch die Höchstleistung −153 dBW ≈ 5·10⁻¹⁶ W liegt unter 10⁻¹⁵ W) | – |
| 125.4–136.2 | leicht zu stören · nicht nur Navis · GPS-Antenne | korrekt | Sprechtext; Ericsson Technology Review 2021 | – |
| 141.8 | GLEICHTAKT · MAX. 3 µs (Uhr im All → Mast A / Mast B) | korrekt | Ericsson 2021 und ITU-T G.8271: TDD-Zellphase 3 µs zwischen benachbarten Basisstationen (±1,5 µs zur Referenz). Gilt für TDD-Netze, Sprechtext sagt „viele moderne“, passt. | – |
| 146.1 / 148.9 | Takt vom Himmel · Börse | korrekt | Sprechtext | – |
| 152.0 | HOCHFREQUENZHANDEL (EU) 100 µs · höchstens Abweichung | korrekt | Delegierte VO (EU) 2017/574 (RTS 25), Anhang Tab. 2: HFT max. 100 µs Abweichung von UTC | – |
| 156.3 / 158.7 | doc_eu „Delegierte VO (EU) 2017/574 … 100 Mikrosekunden = 0,0001 Sekunden“ | korrekt | legislation.gov.uk/eur/2017/574 | – |
| 161.2–166.2 | Digitalradio · Rechenzentren · Stromnetz | korrekt | BBC-DAB 2016; Spanner/TrueTime (OSDI 2012); PNNL 2023 (PMU) | – |
| 168.7 | scr_zeit_ok „UTC 12:00:00,000000 · Quelle: GPS“ | korrekt | Symbolbild | – |
| 179.8 | Tafel 26. JAN. 2016 \| COLORADO | korrekt | USAF-Statement: Problem am 26.01.2016, 00:49 MST, von 2 SOPS in Schriever AFB (Colorado) bestätigt. Hinweis: SVN 23 wurde schon am 25.01. abgeschaltet. | – |
| 183.5 / 187.7 | in den Ruhestand · SVN 23 · der älteste im Netz | korrekt | USAF-Statement: „when the oldest vehicle, SVN 23, was removed from the constellation“ | – |
| 191.8 | Balken SVN 23: gebaut für 7,5 J. · durchgehalten (über) 25 J. | korrekt | 310th SW / Air Force „2 SOPS bids farewell to miracle satellite“: Start 26.11.1990, Auslegung 7,5 Jahre; bis 01/2016 ≈ 25,2 Jahre im Dienst | – |
| 196.9 / 199.4 | scr_upload „UPLOAD NAVIGATIONSDATEN 26.01.2016 · UTC-KORREKTUR: FEHLERHAFT“ | ungenau | gps.gov „2016 UTC offset anomaly impact“: die fehlerhaften Daten wurden ab 25.01.2016, 23:26 gesendet. Die Uploads zogen sich über ca. 8 h, über den 25. und 26.01. | „25./26.01.2016“ (Zeile 2 von scr_upload) |
| 196.9 / 199.4 | scr_tabelle „SVN 23 außer Dienst“ · scr_sats „15 Satelliten senden falsche Zeit“ | korrekt | NANU 2016008; gps.gov-Analyse: 15 SVs | – |
| 202.0 | Grid „JANUAR 2016“, n = 30 Uhren, 15 hervorgehoben, „15 Satelliten bekommen fehlerhafte Daten hochgeladen“ | ungenau (missverständlich) | RNTF / Lavrakas (ARC): „15 of the 31 GPS satellites“. Ein Raster aus 30 Kacheln stellt die Konstellation falsch dar (15 von 30 = halbe Flotte). | Grid-Props: `"n": 31`; label „JANUAR 2016 · 15 VON 31“ |
| 207.9 | FALSCHE WELTZEIT 13 µs daneben | korrekt | USAF: „13 microseconds“; genauer A0 = −13,7 µs, wirksam ≈ −13,0 µs (gps.gov-Analyse) | – |
| 212.5 / 215.5 | Position: stimmt · Uhr: ein Erdbeben | korrekt | USAF: Navigation nicht betroffen, nur UTC-Zeit | – |
| 218.5 / 222.8 | Großbritannien · Schweden · eigene Uhr übernimmt | korrekt | Chronos/Curry: Telekom UK/Schweden, ca. 40 Netzelemente in Holdover | – |
| 225.5 | ≈ 2.500 Alarme / bei einem Netzbetreiber; scr_alarm „≈ 2.500 Meldungen“; scr_alarm2 „Notbetrieb · eigene Uhr“ | korrekt | Chronos-Bericht: ein Kunde ca. 2.000, ein anderer ca. 2.500 Alarme | – |
| 229.2 | BBC: Digitalradio fällt aus | korrekt | BBC-Statement 02.02.2016 (Inside GNSS, The Register) | – |
| 231.9 | gut 5 Stunden | ungenau | USAF: entdeckt 00:49 MST, behoben 06:10 MST (≈ 5 h 20 min). Die Fehldaten liefen aber insgesamt ≈ 13 h 45 min (gps.gov-Analyse), die Folgen bei Kunden ≈ 12 h bis 2 Tage. Ohne Zusatz liest man den Text als Gesamtdauer. Sprechtext: „nach der Entdeckung“. | „behoben: gut 5 Std. nach Entdeckung“ |
| 235.4 | Tafel TAG 1 \| TAG 2 | korrekt | Chronos: letzte Alarme bis 28.01., 02:00 UTC | – |
| 238.9 / 243.9 | eigene Atomuhr als Reserve · Zeit per Funk vom Boden / Angabe des Anbieters | korrekt | Chronos: Kunden mit Rb/Cs unbetroffen; eLoran-Nutzer laut UrsaNav (Inside GNSS) | – |
| 250.3 | Wer nur am Himmel hängt, braucht eine eigene Uhr. | korrekt | Fazit, deckt sich mit dem Sprechtext | – |
| 254.5 | 13 Millionstelsekunden ↔ Wimpernschlag dauert tausende Male länger | korrekt | Lidschlag 100–400 ms ≈ 7.700- bis 30.000-mal 13 µs | – |
| 259.0 | Ostsee: Absicht | korrekt | ICAO-Rat 13.06.2025; ICAO-Versammlung 03.10.2025 | – |
| 267.9–274.3 | Anflug Tartu · kein Landesystem am Boden · zurück nach Helsinki | korrekt | ERR: Tartu ohne funktionierendes ILS; AP: Rückkehr nach Helsinki | – |
| 277.5 | Karte HELSINKI – TARTU, „1 Monat Strecke eingestellt“ | korrekt | Finnair: Aussetzung 29.04.–31.05.2024 | – |
| 283.5–297.0 | nicht aus dem All – vom Boden · Jamming: Rauschen übertönt das Signal · Spoofing-Flow · Position: falsch | korrekt | Fachlich korrekte Definitionen | – |
| 299.5 | Tafel MOSKAU \| 2016 | korrekt | Moscow Times 21.10.2016, CBS/AP 21.10.2016: Beschwerden „over the past several months“ | – |
| 304.0 | Handy am Kreml → zeigt: Flughafen · rund 30 km entfernt | korrekt | CBS/AP: Wnukowo, „18 miles“ (≈ 29 km); Moscow Times: ca. 30 km | – |
| 308.4 | Taxis · Pokémon-Spieler / „landen“ am Flughafen | korrekt | CBS/AP: Taxifahrer und Pokémon-Go-Spieler betroffen | – |
| 311.6 / 315.2 | Schwarzes Meer · 2017; scr_ship_land | korrekt | MARAD Alert 2017-005A (22.06.2017, „not confirmed“); Inside GNSS: Schiff an Land beim Flughafen Gelendschik angezeigt | – |
| 318.8 | über 20 Schiffe / laut Bericht | korrekt | Inside GNSS: Kapitän meldete „more than 20 ships“; MARAD unbestätigt, deshalb ist „laut Bericht“ angemessen | – |
| 326.2 | FINNLAND · LUFTFAHRT > 2.400 Störungsmeldungen bis Ende Oktober 2026 | korrekt | Traficom-Statistik: 2026 bis Ende Oktober 2.451 Luftfahrtmeldungen | – |
| 330.8 | ≈ 8 pro Tag | korrekt | 2.451 ÷ 304 Tage = 8,06 | – |
| 333.0 | Karte MÄRZ 2024 · Ostsee · nördlich von Berlin | korrekt | aerotelegraph 03/2024 (OSINT, sekundär): Störung 22.–24.03.2024 bis nördlich Berlin | – |
| 343.3 | doc_icao „ICAO-Rat, 13. Juni 2025 · GNSS-Störungen über der Ostsee (Warschau, Vilnius, Riga, Tallinn, Helsinki, Schweden) · Ursprung: Russische Föderation“ | korrekt | ICAO C-DEC 235/7: 7. Sitzung am 13.06.2025 (Dokument vom 20.06.2025). Genannt: FIRs Warszawa, Vilnius, Riga, Tallinn, Helsinki, Sweden; „originating from the Russian Federation“ | – |
| 352.4 / 355.8 | GPS gehört der US-Regierung · Betreiber: US Space Force | korrekt | gps.gov; Space Force | – |
| 359.1 | GPS KOSTET DIE USA ≈ 2 Mrd. $ pro Jahr · für dich gratis | ungenau | gps.gov „Who pays“: FY2022 „über 2 Mrd. $“, FY2023 ≈ 1,94 Mrd. $. Neuere Budgetlinien auf gps.gov liegen deutlich niedriger: FY2024 ≈ 1,4 Mrd. $, FY2026 beantragt ≈ 0,83 Mrd. $ (Teilsummen ohne Betrieb). Im Präsens ist der Wert so nicht mehr belegt. | Label „GPS KOSTETE DIE USA (2023)“; Wert/Caption unverändert („≈ 2 Mrd. $ · pro Jahr · für dich gratis“). Sprechtext dazu passend: „zahlten zuletzt rund zwei Milliarden“ |
| 364.0 / 368.0 | absichtlich ungenauer · bis 2000: zivile Navis ungenauer | korrekt | gps.gov Selective Availability | – |
| 372.7 | Tafel 2. MAI 2000 \| BREMSE AUS | korrekt | Abschaltung kurz nach Mitternacht EDT, Ende des 1. Mai = 2. Mai ca. 04:00 UTC; Sprechtext „Nacht zum 2. Mai“ | – |
| 382.3 / 387.1 | 1983 · vom Kurs ab; 269 Menschen sterben · Abschuss über sowjetischem Gebiet | korrekt | KAL 007, 01.09.1983, 269 Tote, Abschuss bei Sachalin | – |
| 392.2 | 2 Wochen später: GPS für zivile Flugzeuge | ungenau | Reagan Library, 16.09.1983: die USA kündigten an, GPS für Zivilflugzeuge freizugeben, sobald es einsatzbereit ist (IOC erst 1993). Der Text klingt, als sei GPS sofort nutzbar gewesen. Sprechtext: „bieten … an“. | „2 Wochen später: USA versprechen GPS für Zivilflüge“ |
| 397.3 | Europa: Galileo | korrekt | – | – |
| 401.6 | Flip Galileo → „Juli 2019: alles aus · 6 Tage · Fehler am Boden“ | ungenau | EUSPA: Ausfall der Navigations- und Zeitdienste 12.–18.07.2019, Ursache Bodeninfrastruktur. Der Such- und Rettungsdienst lief weiter. Sprechtext: „Navigationssignale komplett aus“ | Rückseite: „Juli 2019: Navigation aus“ (sub unverändert) |
| 409.4 | bisher: ein Ort · ein System | korrekt | Sprechtext | – |
| 421.9–425.5 | MONTAG \| 00:00 · Gedankenexperiment · alle Satellitensysteme aus | korrekt | Annahme der NIST/RTI-Studie (auch GLONASS, Galileo, BeiDou aus) | – |
| 429.9 / 432.6 | doc_nist „US-Studie NIST / RTI, 2019 · Szenario: 30 Tage ohne GPS · auch alle anderen Satellitensysteme aus · Gedankenexperiment: sehr unwahrscheinlich“ | ungenau | Final Report (RTI für NIST, Juni 2019): Annahmen korrekt. Die Studie schreibt aber nur „A 30-day disruption seems unlikely“ (S. 1-4), nicht „sehr unwahrscheinlich“, und nennt das Szenario nicht „Gedankenexperiment“. So zugespitzt erscheint es als Zitat der Studie. | letzte zwei Zeilen: „Studie: 30 Tage Ausfall“ / „„scheint unwahrscheinlich““ |
| 429.9 | Einblendung „sehr unwahrscheinlich“ | korrekt | Eigene Einordnung im Sprechtext (gleichzeitiger Ausfall aller GNSS), nicht als Studienzitat gekennzeichnet | – |
| 435.4–449.1 | Minute 1 · Lieferwagen · Taxis · Schiffe · Landesystem am Boden / Tartu: damals nicht · Rettungsdienste: langsamer | korrekt | NIST: präzise Ortung sofort betroffen; ERR zu Tartu | – |
| 452.2 / 455.1 | Minute 3 · billiger Quarz: gibt auf | korrekt | NIST Tab. 4-6 (nach Curry 2010): TCXO fällt innerhalb von 3 Minuten aus | – |
| 463.3 / 467.4 | Holdover / die Uhr läuft allein weiter · Stunde 3: Uhr läuft weg | korrekt | NIST-Tabellen: TDD-Basisstation (OCXO/Rb hoher Güte) mit Verschlechterung ab 3 h; Ericsson: „up to a few hours“ | – |
| 471.5–479.3 | TAG 1 \| TAG 2 · Handynetz: noch weitgehend normal · Gespräche brechen ab · Mastwechsel scheitert öfter | korrekt | NIST: Dienstqualität „maintained for 24 to 48 hours“, danach „failure of handovers … increased call drops“ | – |
| 481.8 | NACH WOCHEN? Ein Experte: Totalausfall nach ~2 Wochen · Andere: Restbetrieb noch an Tag 30 | korrekt | NIST: „one expert … fail completely after about 2 weeks“; mehrere andere erwarten an Tag 30 noch Sprache/SMS | – |
| 489.3 / 492.3 | eigene Atomuhren: ≈ 1 Monat · TAG 30 | korrekt | NIST: Holdover „sufficient … for a 30-day outage window“ | – |
| 495.7 | TAG 30 · BÖRSEN-UHREN bis 100 µs daneben · genau an der gesetzlichen Grenze | korrekt | NIST: „even the best atomic clocks would start experiencing a drift of around 100 microseconds“ nach etwa 30 Tagen. EU-Grenze 100 µs (VO 2017/574) | – |
| 500.0 / 503.8 | Blackout? · Das Licht bleibt an. | korrekt | PNNL (Dagle, CGSIC 2023): kein „high-consequence reliability event“ zu erwarten; NIST: „impact on the grid would be minimal“ | – |
| 509.1–513.3 | Wer verliert am meisten? / nicht die Börse · nicht das Stromnetz · der Rettungswagen | korrekt | London Economics: Rettungsdienste größter Posten, Finanz 0 £ | – |
| 516.3 | doc_uk „London Economics (2023) · für die britische Regierung · 7 Tage ohne Satellitennavigation (Schätzung) · gesamt ≈ 7,6 Mrd. £ · Rettungsdienste ≈ 3,5 Mrd. £ · Finanzsektor: 0 £“ | korrekt | gov.uk Executive Summary (veröffentlicht 18.10.2023, Studie 2021): 7 Tage £7.644 Mio., Emergency Services £3.533,9 Mio., Finanzsektor kein Verlust (Holdover) | optional Kopf: „London Economics (2021, veröff. 2023)“ |
| 521.0 / 525.6 | Balken „EINE WOCHE OHNE SATELLITENNAVIGATION · Großbritannien · Schätzung (London Economics)“: 7,6 / 3,5 / 0 Mrd. £; „Finanzsektor: 0 £“ | korrekt | wie oben; 3,53 / 7,64 = 46 % = „fast die Hälfte“ | – |
| 530.3–538.0 | Nicht zuerst das Licht. · zuerst: der Weg · dann: der Takt | korrekt | Fazit gemäß Quellen | – |
| 545.3 / 551.9 | Ostsee: längst Alltag · Tartu: Anflug ohne GPS | korrekt | AP: Tartu landet nun mit Funksignalen von Bodenstationen (DME) | – |
| 557.2 | Tafel JUNI 2024 \| TARTU | korrekt | AP: Wiederaufnahme im Juni 2024 | – |
| 559.8 | Plan am Boden | korrekt | – | – |
| 564.9 | E-Loran: Funk vom Boden / Großbritannien | ungenau | gov.uk (19.11.2025) schreibt „eLoran (Enhanced Long-Range Navigation)“, nicht „E-Loran“ | „eLoran: Funk vom Boden / Großbritannien“ |
| 567.6 | E-LORAN · GROSSBRITANNIEN 71 Mio. £ · für den Start (Nov. 2025) | ungenau (nur Schreibweise) | gov.uk 19.11.2025: £71 Mio. „to begin work on a UK National eLoran programme“ (Teil von £155 Mio.). Betrag und Datum korrekt. | Label „eLORAN · GROSSBRITANNIEN“ |
| 571.9 | US-Marineakademie: Sextant seit 2015 | korrekt | US Navy 15.10.2015 | – |
| 576.9 | Karte LANGWELLENSENDER DCF77 · Mainflingen · Frankfurt · „Zeit für Funkuhren“ | korrekt | PTB: DCF77 Mainflingen bei Frankfurt, 77,5 kHz | – |
| 582.2 / 585.0 | zu ungenau fürs Handynetz · Stunden, vielleicht Tage | korrekt | DCF77 im ms-Bereich, TDD braucht µs; NIST: TDD-Ausfall innerhalb von 3 Stunden bis 3 Tagen | – |
| 590.2–613.2 | 3 SZENARIEN · 1 regional, wie heute · ausweichen · vorsichtiger fahren · 2 ein Fehler wie 2016 · Alarme · stumme Radios · 3 alles aus, für Wochen · unwahrscheinlich – Reserven entstehen | korrekt | Zusammenfassung belegter Teile (UK eLoran, EASA SIB usw.) | – |
| 617.2 / 638.2 | Würdest du ohne Navi nach Hause finden? · UNTERBAU | korrekt | – | – |

## Abgleich Bildschirm ↔ Ton
- Alle Zahlen auf dem Bildschirm stimmen mit dem Sprechtext überein. Ausnahmen: „gut 5 Stunden“ (Ton: „nach der Entdeckung“, Bild ohne diesen Bezug) und Galileo „alles aus“ (Ton: „Navigationssignale komplett aus“).
- Der Kopf von script.md heißt „Skript 006“, der Ordner ist aber 007. Kein Bildschirmtext, nur Hinweis.

## Quellenhinweise
- Nicht direkt abrufbar (Berechtigungsanfrage blockiert): https://www.gps.gov/cgsic/meetings/2016/curry.pdf. Ersatzweise belegt über gps.gov „2016-UTC-offset-anomaly-impact.pdf“ und RNTF „15 of 31 GPS satellites had errors“.
- Primärquellen abgerufen: Traficom-Statistik, ICAO C-DEC 235/7, gov.uk London-Economics-Zusammenfassung, gov.uk-Pressemitteilung 19.11.2025, NIST/RTI Final Report, MARAD 2017-005A, Air Force 310th SW (SVN 23), gps.gov „Who pays“, EUSPA (Galileo 2019), CBS/AP und Moscow Times (Kreml).
