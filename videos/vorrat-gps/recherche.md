# Recherche: „Was passiert, wenn GPS ausfällt?“ (Unterbau)

Stand: 30.11.2026. Format: Fakt – Zahl/Datum – Link – Sicherheit.
Legende: **belegt** = Primärquelle/amtlich oder Original-Dokument · **belegt (sekundär)** = seriöse Fachpresse, Primärquelle nicht direkt geprüft · **Rechnung** = Physik/eigene Rechnung aus belegten Werten · **Schätzung** · **umstritten**.

---

## 1. Wie GPS funktioniert

- Aktive GPS-Satelliten: 31 im Betrieb – DOT&E-Jahresbericht FY2025 – https://www.dote.osd.mil/Portals/97/pub/reports/FY2025/af/2025gps.pdf – belegt
- Nach Start des letzten GPS-III-Satelliten (SV10, „GPS III-8“-Mission, 21.04.2026, Falcon 9, Cape Canaveral) meldet Space Systems Command: „operational constellation to 32 satellites“ – https://www.executivegov.com/articles/ussf-gps-iii-sv10-launch-spacex-lockheed (Startdaten: https://www.spaceforce.mil/News/Article-Display/Article/4466812/gps-iii-8-launch) – belegt (sekundär für die 32). **Im Video: „rund 31–32 aktive Satelliten“**; Sollkonstellation sind 24 Slots (seit 2011 „Expandable 24“ = effektiv 27).
- Grundkonstellation: 6 Bahnebenen, je 4 Slots = 24; Bahnhöhe ca. 20.200 km (MEO); jeder Satellit umrundet die Erde 2× pro Tag (≈ 12 h, genauer halber Sterntag ≈ 11 h 58 min) – https://www.gps.gov/systems/gps/space (Seite Stand 2017) – belegt
- Atomuhren: GPS III trägt 3 Rubidium-Uhren; Auslegungslebensdauer 15 Jahre – https://www.losangeles.spaceforce.mil/About-Us/Fact-Sheets/Display/Article/343728/gps-iii/ – belegt. (Ältere Blöcke hatten Cäsium + Rubidium; erste Satelliten Ende 1970er mit Cäsiumuhr: https://www.e-education.psu.edu/geog862/node/1714 – belegt sekundär/Lehrbuch)
- Laufzeit des Signals: 20.200 km ÷ 299.792 km/s ≈ **67 ms** (Satellit senkrecht über einem); Richtung Horizont (~25.000+ km) ≈ 85 ms – Rechnung (Formel Distanz = c × Laufzeit: https://oceanservice.noaa.gov/education/tutorial_geodesy/geo09_gps.html)
- Warum mind. 4 Satelliten: 3 für die Position (x, y, z), der 4. um den ungenauen Empfänger-Uhrfehler zu bestimmen – https://m.esa.int/Applications/Satellite_navigation/How_does_it_work ; https://oceanservice.noaa.gov/education/tutorial_geodesy/geo09_gps.html – belegt
- Uhrfehler → Distanzfehler: 1 µs ≈ **300 m**, 1 ns ≈ **30 cm** (Lichtgeschwindigkeit) – Rechnung; bestätigt indirekt: „10 ns ≈ 3 m“ (https://www.gpsworld.com/inside-the-box-gps-and-relativity/) – belegt/Rechnung
- Relativität: Spezielle RT −7 µs/Tag, Allgemeine RT +45 µs/Tag → netto **+38 µs/Tag**; Satellitenuhren werden deshalb auf 10,22999999543 MHz statt 10,23 MHz eingestellt; ohne Korrektur Entfernungsfehler bis ~11 km zwischen den täglichen Uploads – https://www.gpsworld.com/inside-the-box-gps-and-relativity/ – belegt (Fachartikel). (38 µs × c ≈ 11,4 km – Rechnung)
- Signal am Boden: Mindest-Empfangsleistung L1 C/A = **−158,5 dBW** – GPS SPS Performance Standard 2020 – https://www.gps.gov/technical/ps/2020-SPS-performance-standard.pdf – belegt. Das sind ≈ 1,4 × 10⁻¹⁶ Watt (0,00000000000000014 W) – Rechnung. Anschaulicher Vergleich („Glühbirne aus X km“) bitte nur als Bild, nicht als Zahl verkaufen.
- Genauigkeit zivil: gemessen 3 m horizontal / 5 m vertikal (95 %, Daten 2018) – SPS Performance Standard 2020 (Executive Summary), Link wie oben – belegt; GPS III: 0,63 m (Herstellerangabe Space Force) – Fact Sheet oben – belegt
- Betreiber: US Space Force (Space Systems Command, Mission Delta / ehem. 2nd Space Operations Squadron) – https://www.spaceforce.mil/News/Article-Display/Article/4466812/gps-iii-8-launch – belegt
- Wer zahlt: „The American taxpayer pays for the GPS service enjoyed throughout the world“; zivile Nutzung per Gesetz ohne Gebühren – https://www.gps.gov/policy/funding – belegt
- Kosten: FY2023 ≈ **1,94 Mrd. $** (DoD 1,837 Mrd. + DOT 101,8 Mio.) – https://www.gps.gov/policy/funding/2023 – belegt (neuere FY-Zahlen nicht geprüft)
- Selective Availability (künstliche Verschlechterung) abgeschaltet: Anordnung Clinton; Abschaltung „a few minutes after midnight EDT“ am Ende des 1. Mai 2000 → also **in der Nacht zum 2. Mai 2000** (UTC: 2. Mai, ~04:00) – https://gps.gov/selective-availability ; Statement: https://clintonwhitehouse4.archives.gov/textonly/WH/EOP/OSTP/html/0053_2.html – belegt. 2007: GPS III ohne SA-Funktion bestellt – belegt (gps.gov)

## 2. GPS als Uhr

- Mobilfunk: LTE-/5G-TDD braucht Zell-Phasensynchronität von 3 µs zwischen Basisstationen → **±1,5 µs** gegenüber gemeinsamer Referenz; GNSS-Empfänger an Basisstation ist übliche Quelle; lokaler Oszillator hält „up to a few hours“ – Ericsson Technology Review, 13.01.2021 – https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/5g-synchronization-requirements-and-solutions – belegt (Fachquelle Hersteller); Norm: ITU-T G.8271 – https://itu.int/dms_pubrec/itu-t/rec/g/T-REC-G.8271-202003-I!!TOC-HTM-E.htm
- Telekom-Referenzuhren: PRTC-A ≤ 100 ns, PRTC-B ≤ 40 ns zu UTC; ePRTC hält PRTC-Niveau „for weeks“ ohne GNSS – ITU-T-Flyer G.8272/G.8272.1 – https://www.itu.int/en/ITU-T/studygroups/2022-2024/15/Documents/flyers/Flyer_ITU-T_G.8272-.1.pdf – belegt
- Finanzmärkte (MiFID II, RTS 25 = Delegierte VO (EU) 2017/574): Hochfrequenzhandel max. **100 µs** Abweichung von UTC, Zeitstempel-Granularität ≤ 1 µs; Handelsplätze mit Latenz ≤ 1 ms ebenfalls 100 µs; sonstiger algorithmischer Handel 1 ms; Sprachhandel 1 s. Rückführbarkeit auf UTC (Zeitinstitute laut BIPM oder „UTC disseminated by a satellite system“) – https://www.legislation.gov.uk/eur/2017/574/adopted – belegt
- Stromnetz (Synchrophasoren/PMU): Zeitfehler → Phasenwinkelfehler; bei 60 Hz entspricht 1° = 46 µs (bei 50 Hz: 1° ≈ 55,6 µs – Rechnung); Anforderung „tens of microseconds“ (IEEE/IEC 60255-118-1); Wanderwellen-Fehlerortung braucht ~500 ns (1 ns ≈ 0,3 m); Fazit PNNL/US: längerer GPS-Zeitverlust „would not be expected to result in a high-consequence reliability event“ – J. Dagle (PNNL), CGSIC 2023 – https://www.gps.gov/cgsic/meetings/2023/dagle.pdf – belegt
- Rechenzentren: Googles Spanner-Datenbank nutzt „TrueTime“ mit GPS-Empfängern und Atomuhren in den Rechenzentren – Corbett et al., OSDI 2012 – https://courses.cs.duke.edu/spring15/cps210/readings/spanner-osdi2012.pdf – belegt (Originalpaper)
- Rundfunk (DAB-Gleichwellennetze): BBC: DAB-Ausfälle Ende Jan. 2016 verursacht durch „a rogue GPS satellite (SVN23)“ (BBC-Statement 02.02.2016) – https://insidegnss.com/bbc-chronos-report-on-lengthy-disruptions-caused-by-gps-timing-problem/ ; https://www.radioworld.com/trends-1/gps-anomalies-caused-problems-for-dab-around-the-uk – belegt (sekundär, BBC-Zitat)
- **Holdover (wie lange ohne GPS?)** – US-Studie RTI/NIST 2019, Tab. 4-6 bis 4-8 (nach C. Curry 2010) – https://www.nist.gov/system/files/documents/2020/02/06/gps_finalreport618.pdf – belegt (Expertenschätzung in Studie):
  - Einfacher Quarz (TCXO): Ausfall **innerhalb von 3 Minuten**
  - Mobilfunk-TDD-Basisstation mit gutem OCXO oder Rubidium: ok bis 3 min, Verschlechterung ab ~3 h, **Ausfall bis 3 Tage**
  - Mobilfunk-FDD mit Rubidium hoher Güte: Verschlechterung ab ~3 Monaten
  - Festnetz mit Rubidium hoher Güte: kein Effekt bis 3 Wochen; Cäsium hält weit über 30 Tage
  - Mobilfunk insgesamt: ~24–48 h normal, dann mehr Abbrüche/fehlgeschlagene Handover; Experten uneinig, ob nach ~2 Wochen Totalausfall oder an Tag 30 noch Sprache/SMS
  - Finanz: Börsen/große Häuser mit Rubidium/Cäsium ~30 Tage Holdover; ungeregelte Rubidiumuhr erreicht ~1 µs Fehler nach einigen Tagen; nach 30 Tagen bis ~100 µs → MiFID-Grenze gerissen; Erwartung: Regulierer lockern eher Regel als Handel zu stoppen
  - Strom: PMUs halten „several days“; Netzschaden 30 Tage ≈ 275 Mio. $ – gering
- Deutschland – DCF77: Langwellen-Zeitsender in Mainflingen bei Frankfurt, 77,5 kHz, ca. 30 kW (Angabe älterer PTB-Seite), verbreitet die von der PTB (Braunschweig) realisierte gesetzliche Zeit – https://www.ptb.de/cms/en/presseaktuelles/journals-magazines/ptb-news/ptb-news-ausgaben/archivederptb-news/news03-2/ptb-time-service-prolonged.html?type=%2527 – belegt (ältere PTB-Quelle). Reichweite Raumwelle tagsüber ~1.900 km, nachts ~2.100 km – https://www.ptb.de/cms/ptb/fachabteilungen/abt4/fb-44/ag-442/verbreitung-der-gesetzlichen-zeit/dcf77/reichweite.html – belegt. Aktuelle Vertragslaufzeit (PTB-Presseinfo „Die Zeit auf Langwelle gibt es auch weiterhin“) konnte ich nicht abrufen → vor Nennung prüfen.
- Hinweis: DCF77 liefert Zeit auf ms-Niveau für Funkuhren, **ersetzt aber nicht** die µs-Synchronisation für 5G-TDD – Einordnung, keine Quelle für eine Zahl → als Einordnung formulieren.

## 3. Der Vorfall vom 26. Januar 2016

- Auslöser: Außerbetriebnahme des ältesten Satelliten SVN 23 (gestartet 26.11.1990, Auslegung 7,5 Jahre, fast 26 Jahre im Orbit) – https://www.310sw.afrc.af.mil/News/Article-Display/Article/944951/2-sops-bids-farewell-to-miracle-satellite – belegt. SVN 23 wurde am 25.01.2016 aus dem Dienst genommen (NANU 2016008) – Chronos-Bericht unten – belegt
- Offizielles USAF-Statement: Fehler in der Bodensoftware; betroffen nur die Zeit (UTC-Korrektur) der Legacy-L-Band-Signale; UTC-Zeit um **13 Mikrosekunden** falsch; bemerkt 26.01.2016 00:49 MST, behoben 06:10 MST; Nutzer weltweit „may have experienced GPS timing issues for several hours“; Navigation normal, kein Jamming/Spoofing – https://rntfnd.org/?p=4536 (Wortlaut des AF-Statements) ; https://www.gpsworld.com/air-force-determines-cause-of-gps-timing-issue/ – belegt
- Genauer Wert: −13,696 µs (≈ 13,7 µs); laut Curry-Analyse: Fehler ins Upload auf 15 Satelliten – https://www.gps.gov/cgsic/meetings/2016/curry.pdf – belegt (Fachanalyse, Chronos)
- Dauer: offiziell ~5,5 h (USAF); Chronos: Folgen bei Kunden „over the next 12 hours“, letzte Alarmereignisse bis 28.01. 02:00 UTC (~2 Tage) – https://rntfnd.org/wp-content/uploads/26-January-2016-GPS-Event.pdf – belegt; **Quellen widersprechen sich je nach Definition** (Fehler im Signal vs. Folgeschäden)
- Folgen Telekom (UK/Schweden): ein Kunde ~2.000 Alarme, ein anderer ~2.500 Alarme, ~40 Netzelemente in Holdover; Kunden mit Rubidium/Cäsium-Backup unbetroffen; eLoran-Zeitdienst zeigte keine Auswirkung – Chronos/Curry (Links oben) – belegt
- Folgen Rundfunk: BBC-DAB-Ausfälle (BBC-Statement) – https://insidegnss.com/bbc-chronos-report-on-lengthy-disruptions-caused-by-gps-timing-problem/ – belegt (sekundär); ein anderer UK-Sender blieb ungestört, weil er eLoran-Zeit testete (Aussage UrsaNav) – ebd. – belegt (sekundär, Interessensvertreter)

## 4. Jamming/Spoofing seit 2023 – Ostsee und anderswo

**Finnair / Tartu (Estland)**
- 25. und 26.04.2024: zwei Finnair-Flüge Helsinki–Tartu konnten wegen GPS-Störung nicht landen und kehrten nach Helsinki zurück – https://malaysia.news.yahoo.com/finnish-carrier-resume-estonia-flights-084804261.html (AP) – belegt (sekundär)
- Aussetzung **29.04.–31.05.2024** (Wiederaufnahme Juni), Grund: Tartus Anflugverfahren beruhen auf GPS; Lösung ohne GPS-Signal musste erst eingerichtet werden – Finnair-Mitteilung 28./29.04.2024 – https://www.finnair.com/en/flight-information/archived-travel-information/finnair-suspends-flights-between-helsinki-and-tartu-for-a-month-3383244 – belegt
- Hintergrund: Tartu hatte kein funktionierendes ILS, seit 2022 Remote Tower, keine Flugverkehrskontrolle; DME-Ausbau geplant – https://news.err.ee/1609326783/expert-finnair-will-have-to-discontinue-tartu-flights-if-solution-not-found – belegt (sekundär)
- Estlands Außenminister Tsahkna: Russland verantwortlich, „hybrid attack“ – AP (Link oben) – belegt (Zitat)

**Zahlen Ostsee-Staaten**
- Finnland (Traficom, Luftfahrt-Meldungen): 2023: 239 (in Finnland) · 2024: ~2.800 · 2025: 1.704 · 2026 bis Ende Okt.: **2.451**; Schifffahrt 2024: 238, 2025: 231, 2026 (bis Okt., betroffene Schiffe): 406; Stand 12.11.2026; Achtung: Meldekriterien ab 01.05.2024 geändert – https://tieto.traficom.fi/en/statistics/satellite-navigation-service-interferences-finland ; 2023-Werte: https://www.traficom.fi/en/news/situational-picture-disturbances-satellite-navigation-finland-2024 – belegt
- Litauen (Oro Navigacija, Pilotenmeldungen): >300 im März 2025; Sept. 2025: 236, Okt.: 209, Nov.: 128, Dez.: 122, Jan. 2026: 169, Feb. 2026: 118 – https://www.lrt.lt/en/news-in-english/19/2525356/lithuania-records-300-cases-of-gps-jamming-in-one-month ; https://www.lrt.lt/en/news-in-english/19/2862230/gps-jamming-incidents-reported-by-pilots-continue-in-lithuania-regulator-says – belegt (sekundär, Behördenzahlen)
- Schweden (Transportstyrelsen): 2023: 55 · 2024: 495 · 2025 Jan–Aug: 733 – https://www.polskieradio.pl/395/7785/Artykul/3575462,sweden-logs-surge-in-gps-disruptions-over-baltic – belegt (sekundär)
- Ostseeraum gesamt: ~123.000 Flüge mit GNSS-Problemen Jan–Apr 2025 (Bericht der Anrainerstaaten an ICAO, enthüllt von SVT) – https://traveltomorrow.com/russian-gps-interference-disrupts-nearly-123000-flights-in-four-months/ – belegt (sekundär), Original nicht geprüft
- Polen (Nationales Telekommunikationsinstitut): Störungen auf allen GNSS-Bändern an ~70 % der Tage im Mai/Juni 2026; 1.–19.08.2026: 63 % der Tage; Minenjagdboot ORP Albatros am 21.08.2026 gestört (NATO JFC Brunssum) – https://www.euronews.com/my-europe/2026/08/25/phones-drones-and-ships-running-blind-as-gps-malfunctions-across-poland – belegt (sekundär); Alltagsfolgen (Carsharing-Autos „in der Bucht“, Kinder-Smartwatches km daneben, Tachographen) – https://www.gov.pl/web/national-institute-of-telecommunications/when-gps-lies-how-satellite-positioning-interference-is-increasingly-disrupting-our-lives (23.01.2026) – belegt
- Schweiz (BAZL): 2020: 230 Meldungen, 2024: ~4.000; 80 % in Südosteuropa/Nahost – https://www.bazl.admin.ch/de/asr24-gps-stoerung – belegt
- Global: GPS-Signalverlust-Ereignisse +220 % von 2021 bis 2024 (IATA-Flugdaten) – IATA, 18.06.2025 – https://www.iata.org/en/pressroom/2025-releases/2025-06-18-01/ – belegt

**Vermutete Quelle / Zuordnung**
- ICAO-Rat, 13.06.2025: GNSS-Störungen in den FIRs Warschau, Vilnius, Riga, Tallinn, Helsinki, Schweden „originating from the Russian Federation“; Antrag von EE, FI, LV, LT, PL, SE – https://www.icao.int/sites/default/files/about-icao/Council/Council%20Documentation/235/C-DECs/C.235.DEC_.07.EN_.pdf – belegt
- ITU bestätigte anhand der Messdaten: Quelle auf russischem Territorium – lettische Luftfahrtbehörde – https://www.caa.gov.lv/en/article/icao-council-calls-russian-federation-cease-gnss-signal-interference – belegt
- ICAO-Vollversammlung, 03.10.2025: verurteilt GNSS-Störungen aus Russland und Nordkorea als Verstoß gegen Chicagoer Abkommen – https://www.icao.int/news/icao-assembly-condemns-gnss-radio-frequency-interference-originating-dprk-and-russian – belegt
- Kaliningrad (Baltijsk) und Raum St. Petersburg als Ursprung – polnische Forschende (Gdynia Maritime University u. a.), Bericht Juli 2025 – https://www.gpsworld.com/research-exposes-russia-as-jamming-culprit/ – belegt (sekundär). Russland bestreitet/äußert sich nicht.

**Schiffe / Russland-Spoofing**
- Schwarzes Meer, 22.06.2017: Kapitän meldet, GPS zeige Schiff ~25 sm daneben an Land beim Flughafen Gelendschik; >20 Schiffe betroffen – MARAD-Alert 2017-005A: https://www.maritime.dot.gov/msci/2017-005a-black-sea-gps-interference ; Details: https://insidegnss.com/reports-of-mass-gps-spoofing-attack-in-the-black-sea-strengthen-calls-for-pnt-backup/ – belegt (MARAD: „nicht bestätigt“)
- C4ADS „Above Us Only Stars“ (26.03.2019): 9.883 vermutete Spoofing-Fälle seit Feb. 2016 an 10 Orten, 1.311 zivile Schiffssysteme betroffen; Korrelation mit Putins Reisen – https://c4ads.org/reports/above-us-only-stars/ – belegt (Studie NGO)
- Kreml/Moskau, Okt. 2016: Geräte in Kremlnähe zeigen Standort Flughafen Wnukowo (~29–30 km entfernt); betroffen auch Taxifahrer, Pokémon-Go-Spieler; Peskow: kenne Ursache nicht, aber selbst erlebt – https://www.cbsnews.com/news/kremlin-device-blocking-gps-russia-vladimir-putin-residence-programmer-says ; https://www.themoscowtimes.com/2016/10/21/the-kremlin-eats-gps-for-breakfast-a55823 – belegt (sekundär)

**Von der Leyen / Plowdiw**
- Datum: Flug Warschau–Plowdiw am **31.08.2025** (nicht 1.9.; am 1.9. wurde es öffentlich) – https://euronews.com/my-europe/2025/09/09/examining-contradicting-claims-of-russian-gps-jamming-targeting-von-der-leyens-flight – belegt
- Behauptung (FT, EU-Kommission 1.9.): GPS-Störung „durch Russland“, Bulgarien habe dies mitgeteilt; FT: Flugzeug kreiste eine Stunde, Landung mit Papierkarten – ebd. – **umstritten**
- Gegenbefund: Flightradar24: Transponder meldete gute GPS-Signalqualität von Start bis Landung; Flug nur 9 min länger als geplant – ebd. – belegt (FR24-Daten; Achtung: misst nur, was Transponder meldet)
- Bulgarien: Landung per ILS (nicht Papierkarten); Regierungschef Scheljaskow 04.09.2025: „no evidence“ für länger andauernde Störung am Boden, schließt Störung an Bord aber nicht aus – ebd. – belegt
- Deutsche Bundesregierung (StS Lange): keine Belege für russische Täterschaft im Einzelfall, aber vermehrt Störungen im Ostseeraum – https://www.freitag.de/autoren/gerd-meissner/gps-stoeraktionen-die-bundesregierung-hat-keine-belege-fuer-russlands-taeterschaft – belegt (sekundär)

**EASA / Eurocontrol**
- EASA SIB 2022-02 Rev. 4 vom 03.07.2026 (Rev. 3: 05.07.2024; Original 17.03.2022), neue Phraseologie Pilot–Lotse, Trainingsanforderungen, gemeinsame EASA-Eurocontrol-Taskforce – https://www.easa.europa.eu/en/newsroom-and-events/news/easa-updates-safety-information-bulletin-gnss-interference – belegt
- EASA/Eurocontrol Joint Action Plan (März 2026) – https://www.easa.europa.eu/newsroom-and-events/press-releases/easa-and-eurocontrol-publish-joint-action-plan-ensure-safe – belegt (Inhalt nicht im Detail geprüft)
- „>10.000 Vorfälle im Ostseeraum 2024, 2018 <100“ (EASA laut Medienbericht) – https://web.de/magazine/politik/gps-jamming-spoofing-zunehmend-luftfahrt-gefaehrden-41379208 – belegt (sekundär), EASA-Original nicht gefunden

**Deutschland**
- 22.–24.03.2024: großflächige Störung bis Rügen/Usedom, Mecklenburg-Vorpommern, Brandenburg bis nördlich Berlin; >1.600 Flugzeuge in Nordosteuropa betroffen (OSINT-Analyse, Flightradar24-Daten) – https://www.aerotelegraph.com/grosse-gps-stoeraktion-trifft-auch-nordosten-deutschlands – belegt (sekundär/OSINT)
- 447 Fälle bei deutschen Passagierflugzeugen Jan–Aug 2025 (vs. 25 zwei Jahre zuvor), Quelle angeblich DFS via Welt am Sonntag – https://ftnnews.com/travel-news/technology/german-flights-disrupted-by-gps-spoofing-surge-in-2025/ – **nur sekundär, DFS-Original nicht gefunden → vor Nennung bei DFS verifizieren**
- BDL: von „einigen Dutzend“ Fällen 2023 auf „mehrere Tausend“ 2025 – Freitag-Link oben – belegt (sekundär)

## 5. Was kostet ein Ausfall?

- UK, London Economics 2017: 5-Tage-Ausfall = £5,2 Mrd. (£5.153,5 Mio.) – https://londoneconomics.co.uk/wp-content/uploads/2017/10/LE-IUK-Economic-impact-to-UK-of-a-disruption-to-GNSS-SHOWCASE-PUBLISH-S2C190517.pdf – belegt
- UK, London Economics (Studie 2021, veröffentlicht 18.10.2023): 7-Tage-Ausfall = **£7,6 Mrd.**; **24-h-Ausfall = £1,424 Mrd.**; größte Posten 7 Tage: Rettungsdienste £3,53 Mrd., Straße £1,66 Mrd., Schifffahrt £1,50 Mrd.; Finanzsektor: £0 (Holdover) – https://gov.uk/government/publications/report-the-economic-impact-on-the-uk-of-a-disruption-to-gnss/the-economic-impact-on-the-uk-of-a-disruption-to-gnss-executive-summary – belegt. Achtung: „£1,4 Mrd./Tag“ ist die 24-h-Zahl; der Tagesdurchschnitt beim 7-Tage-Szenario wäre ~£1,1 Mrd. (Rechnung)
- UK-Regierung zitiert £1,4 Mrd. für 24 h noch im Nov. 2025 – https://www.gov.uk/government/news/landmark-government-investment-to-safeguard-the-essential-signals-we-all-rely-on – belegt
- USA, RTI/NIST (Juni/Okt. 2019): GPS brachte US-Privatwirtschaft ~1,4 Bio. $ (1984–2017); Ausfall ≈ **1 Mrd. $ pro Tag**, in der Aussaat (April/Mai) bis 50 % mehr (~1,5 Mrd. $/Tag) – https://www.nist.gov/news-events/news/2019/10/economic-benefits-global-positioning-system-us-private-sector-study – belegt. Achtung: Studie nahm an, dass auch GLONASS/Galileo ausfallen und kein eLoran existiert (Final Report, Abschnitt 3.3)
- EU: 6–7 % des BIP in westlichen Ländern (~800 Mrd. € in der EU) „abhängig“ von Satelliten-PNT – EU-Kommissions-Schätzung, zitiert im Royal-Academy-Bericht 2011 – https://insidegnss.com/uk-royal-academy-of-engineering-issue-report-on-gnss-vulnerability/ – Schätzung, alt
- EUSPA: GNSS-Markt 300 Mrd. € (2024) → 580 Mrd. € (2034) – EU Space Market Report, 26.05.2026 – https://www.euspa.europa.eu/pressroom/press-releases/euspa-launches-new-eu-space-market-report – belegt
- GNSS-Geräte weltweit: **~5,6 Mrd. (2023)**, Prognose ~9 Mrd. 2033 (EUSPA Market Report 2024: https://www.euspa.europa.eu/sites/default/files/2024-03/euspa_market_report_2024.pdf); neueste Ausgabe (Mai 2026): „almost 10 billion by 2034“ – Link oben – belegt

## 6. Wer entscheidet, wer verdient, welche Alternativen

- USA kontrolliert GPS (DoD/Space Force, Finanzierung aus US-Steuern) – gps.gov-Links oben – belegt
- **Galileo (EU):** Programm der EU-Kommission; EUSPA = Service-Provider; ESA = Entwicklung/Beschaffung – https://www.esa.int/Applications/Satellite_navigation/Two_new_Galileo_satellites_enter_service (24.07.2026) – belegt. Konstellationsstatus: 27 nutzbar, 5 „not usable“ (32 gelistet) – https://www.gsc-europa.eu/node/20 (abgerufen 30.11.2026) – belegt. Letzter Start 17.12.2025 (Ariane 6, SAT 33/34); noch 4 Satelliten der 1. Generation ausstehend – https://defence-industry-space.ec.europa.eu/galileo-gets-boost-two-new-satellites-successfully-launched-2025-12-17_en – belegt. „Über 5 Mrd. Smartphone-Nutzer“ (ESA) – belegt
- Galileo-Kosten: EU-Investition in Galileo+EGNOS bis Ende 2020 ≈ **12,7 Mrd. €** – Europäischer Rechnungshof, Sonderbericht 07/2021 – https://op.europa.eu/webpub/eca/special-reports/space-programmes-7-2021/en/index.html – belegt
- **Galileo-Ausfall Juli 2019:** NAGU-Warnung 11.07. 14:45; Ausfall aller Satelliten ab 12.07. 01:50 UTC („signals are not to be used“); Wiederherstellung 18.07. 08:20 → ~6 Tage; Ursache offiziell: „equipment malfunction in the Galileo ground infrastructure“ (Berechnung Zeit- und Bahnvorhersage); Kommission: Problem trat während eines Upgrades auf, als die übliche Redundanz zwischen Kontrollzentren fehlte; Such-und-Rettungsdienst lief weiter – https://www.euspa.europa.eu/newsroom-events/news-archive/galileo-initial-services-have-now-been-restored ; https://www.dlr.de/en/latest/news/2019/03/20190719_european-galileo-satellite-navigation-systems-resumes-initial-services ; https://insidegnss.com/brussels-view-lessons-to-be-learned-from-galileo-signal-outage/ – belegt. „Precise Timing Facility in Fucino“ als Ursache: nur Fachpresse – https://techmonitor.ai/?p=330802 – belegt (sekundär)
- **GLONASS:** 26 Satelliten, 24 operativ (Stand 12.02.2024), Roskosmos – https://www.unoosa.org/documents/pdf/icg/2024/Tokyo2024/A04_GLONASS.pdf – belegt (älterer Stand)
- **BeiDou:** 50 operative Satelliten (Aug. 2026), Zeitgenauigkeit ≤ 20 ns, Betreiber China Satellite Navigation Office – https://news.cgtn.com/news/2026-08-01/China-s-BeiDou-Navigation-Satellite-System-completes-in-orbit-upgrade-1PfkEk924Kc/p.html – belegt (chinesische Staatsmedien)
- **eLoran UK:** 19.11.2025: £155 Mio. für PNT-Resilienz, davon £71 Mio. Start nationales eLoran-Programm, £68 Mio. National Timing Centre (NPL), £13 Mio. GNSS-Störungsüberwachung – https://www.gov.uk/government/news/landmark-government-investment-to-safeguard-the-essential-signals-we-all-rely-on – belegt. Betriebsstart/Stationsanzahl nicht genannt. (Ankündigung des Vorhabens 2024 nicht separat geprüft.)
- **eLoran USA:** Loran-C ab Feb. 2010 abgeschaltet – https://www.gps.gov/policy/legislation/loran-c – belegt; kein landesweites eLoran; DOT vergab 2025 fünf „Complementary PNT“-Entwicklungsaufträge – https://rntfnd.org/2025/10/27/u-s-dot-awards-5-complementary-pnt-rapid-development-contracts/ – belegt (sekundär, Lobbyorganisation)
- Flugzeuge ohne GPS: Landung in Plowdiw per ILS (bulg. Behörden) – Euronews oben; Tartu-Lösung: bodengestützte Funknavigation statt GPS – AP oben; EASA SIB empfiehlt Erhalt konventioneller Navigationshilfen (VOR/DME/ILS) – EASA-Link – belegt
- Schiffe/Sextant: US Naval Academy führte 2015 Astronavigation wieder ein (Klasse 2017 erste), Gründe u. a. Cyberbedrohungen, Satellitenstörungen – US Navy, 15.10.2015 – https://www.navy.mil/Press-Office/News-Stories/Article/2264003/charting-a-new-course-celestial-navigation-returns-to-usna/ – belegt
- Deutschland/EU-Strategie: Weltraumsicherheitsstrategie im Kabinett 19.11.2025; KRITIS-Dachgesetz 03.11.2025; Bundesregierung verweigert Details zu Störungen deutscher Satelliten aus Geheimhaltungsgründen – BT-Drs. 21/3011 (01.12.2025) – https://dserver.bundestag.de/btd/21/030/2103011.pdf – belegt. Eine eigene deutsche „PNT-Strategie“ oder BBK-GNSS-Studie habe ich **nicht gefunden** → im Video nicht behaupten. DLR testet seit 2018 R-Mode (terrestrische Backup-Navigation über Mittelwelle/AIS) zwischen Helgoland und Stockholm, 8 Sender – https://www.spektrum.de/news/gps-jamming-und-spoofing-navigationssysteme-ohne-orientierung/2257746 – belegt (sekundär)

## 7. Gedankenexperiment „GPS fällt weltweit aus“

Nur belegte Bausteine; die Abfolge selbst ist eine Zusammenstellung (= Schätzung auf Basis von Studien):
- **Sekunden/Minuten:** Navigation (Handy, Lieferdienste, Rettungsdienst-Ortung, Schiffe, Drohnen) sofort betroffen – NIST/RTI: „industries relying on precision positioning … affected immediately“ – NIST-Report – belegt. Billige Quarz-Zeitgeber fallen innerhalb von ~3 min aus – NIST Tab. 4-6 – belegt (Expertenschätzung)
- **Stunden:** TDD-Basisstationen verschlechtern sich ab ~3 h; Ericsson: lokale Oszillatoren halten „up to a few hours“ – belegt
- **1–2 Tage:** Mobilfunk laut US-Experten 24–48 h normal, danach Verbindungsabbrüche/Handover-Probleme – NIST – Schätzung (Experten)
- **Tage:** Finanz: Rubidium-Uhren ~1 µs Drift nach einigen Tagen; PMUs „several days“ ok – NIST – Schätzung
- **Wochen:** Nach ~30 Tagen bis ~100 µs Drift selbst bei guten Atomuhren → MiFID-Grenze für HFT; Mobilfunk evtl. weitgehend ausgefallen (Experten uneinig) – NIST – Schätzung/umstritten
- **Gegenposition:** Stromnetz-Zuverlässigkeit kaum gefährdet (PNNL 2023; NIST: „impact on the grid would be minimal“); UK-Studie: Finanzsektor £0 Verlust in 7 Tagen – belegt
- Wichtig: Ein „weltweiter Totalausfall“ aller GNSS gleichzeitig ist hypothetisch; Galileo/GLONASS/BeiDou laufen unabhängig (NIST-Studie hat den Ausfall aller Systeme bewusst angenommen) – belegt (Annahme der Studie)

## 8. Weitere Kuriositäten / Geschichte

- KAL 007: am 01.09.1983 abgeschossen, 269 Tote – https://nextgov.com/digital-government/2014/11/how-1983-plane-crash-helped-speed-civilian-use-gps/98000 – belegt (sekundär). Weißes Haus, 16.09.1983: USA bereit, „to make available to civilian aircraft the facilities of its Global Positioning System“ – sobald operativ (damals für 1988 erwartet) – https://www.reaganlibrary.gov/research/speeches/91683c – belegt
- Erster GPS-Satellit: Block-I-Starts ab 1978 (gängiges Datum Navstar 1: 22.02.1978); Prototyp-Technologiesatellit schon 22.06.1977 – https://www.losangeles.spaceforce.mil/News/Article-Display/Article/734791/20th-anniversary-of-initial-operational-capability-of-the-gps-constellation/ ; FAA-Zeitleiste: https://www.faa.gov/sites/faa.gov/files/2022-06/GPS_Timeline_10142021.pdf – belegt (genaues Datum 22.02.1978 aus diesen Quellen nicht wörtlich bestätigt)
- IOC 08.12.1993, FOC **27.04.1995** – Space-Force-Link oben – belegt
- Landwirtschaft: Lenksysteme („guidance“) auf 73 % der größten Mais-Betriebe (2016), 82 % Winterweizen (2017) in den USA – USDA ERS – https://www.ers.usda.gov/data-products/charts-of-note/105914 – belegt (RTK-Zentimeterangabe hier nicht belegt)
- Pokémon-Go-Spieler am Kreml landeten virtuell am Flughafen Wnukowo – CBS (oben) – belegt (sekundär)
- Der „Unglückssatellit“ SVN 23 war für 7,5 Jahre gebaut und lief fast 26 Jahre – Air Force (oben) – belegt

---

## Fun-Facts (belegt)
1. GPS-Satellitenuhren laufen pro Tag 38 µs zu schnell (Einstein) – ohne Korrektur ~11 km Fehler (GPS World).
2. Das Signal kommt mit ~10⁻¹⁶ W an (−158,5 dBW, gps.gov) – deutlich unter dem Rauschen.
3. Die 13-µs-Panne 2016 wurde durch das Abschalten eines 25 Jahre alten Satelliten ausgelöst, der nur für 7,5 Jahre gebaut war.
4. Ein Nutzer, der Zeit per eLoran bezog, merkte 2016 nichts (Curry/Inside GNSS).
5. Am Kreml zeigte das Handy jahrelang den Flughafen Wnukowo (~30 km) an – selbst Kreml-Sprecher Peskow kannte das.
6. Die US Naval Academy lehrt seit 2015 wieder den Sextanten.
7. Finnair stellte 2024 eine ganze Linie für einen Monat ein, weil ein Flughafen nur GPS-Anflüge hatte.
8. Laut UK-Studie wäre der Finanzsektor bei 7 Tagen GPS-Ausfall gar nicht geschädigt – Rettungsdienste dagegen am stärksten (£3,5 Mrd.).
9. In Polen 2025/26: Carsharing-Autos „parkten“ laut App in der Ostsee, Kinder-Smartwatches meldeten Kinder km vom Schulort entfernt.
10. GPS kostet die USA ~2 Mrd. $/Jahr – Nutzung für die Welt gratis.

## Vorsicht (oft falsch erzählt)
- **„13 µs = 4 km Positionsfehler 2016“ – falsch.** Nur die UTC-Zeitkorrektur war falsch, die Navigation lief normal (USAF, Meinberg).
- **„Der Fehler dauerte 12 Stunden“** – USAF: ~5,5 h im Signal; 12 h bzw. ~2 Tage = Folgeprobleme bei Kunden (Chronos). Klar trennen.
- **„£1,4 Mrd. pro Tag“** – ist die UK-Zahl für einen 24-h-Ausfall; beim 7-Tage-Szenario sind es ~£1,1 Mrd./Tag im Schnitt.
- **„1 Mrd. $/Tag (USA)“** setzt voraus, dass auch Galileo/GLONASS/BeiDou ausfallen und es kein Backup gibt.
- **Von der Leyen:** Flug am 31.08.2025, nicht 1.9.; „eine Stunde gekreist“ und „Papierkarten“ sind durch Flightradar24-Daten bzw. bulgarische Behörden bestritten. Russische Täterschaft im Einzelfall nicht bewiesen. Formulieren: „angeblich“ / „umstritten“.
- **Selective Availability**: Abschaltung in der Nacht vom 1. auf den 2. Mai 2000 (US-Ostküstenzeit); beide Daten kursieren.
- **Anzahl Satelliten:** 24 ist die Sollkonstellation, aktiv sind ~31–32; „24 Satelliten“ als aktuelle Zahl ist falsch.
- **„GPS kreist in 20.000 km und braucht 12 Stunden“** – genauer: ~20.200 km, ein halber Sterntag (~11 h 58 min).
- **Zahl „447 Fälle Deutschland“** nicht aus DFS-Primärquelle verifiziert.
- **Kaliningrad als Quelle**: ICAO/ITU sagen „Russische Föderation“; Kaliningrad/St. Petersburg kommen aus Forschungsanalysen – Ebenen nicht vermischen.
- **Galileo-Ausfall 2019**: offizielle Ursache = Bodeninfrastruktur; „Atomuhr in Fucino“ ist Fachpresse-Version.
- **Black Sea 2017**: MARAD-Meldung war „nicht bestätigt“; „20 Schiffe“ stammt vom Kapitänsbericht.
- **KAL 007 → GPS „erfunden/freigegeben“**: zivile Nutzung war bereits geplant; Reagan-Regierung bot sie 16.09.1983 öffentlich an (gratis, sobald einsatzbereit).
- **Stromnetz fällt sofort aus** – Fachquellen (PNNL, NIST) erwarten eher geringe Auswirkungen auf die Netzzuverlässigkeit.
- **DCF77 als vollwertiger GPS-Ersatz** – nein, gut für Funkuhren, nicht für µs-Synchronisation im Mobilfunk.
