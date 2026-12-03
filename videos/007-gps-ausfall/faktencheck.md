# Faktencheck Skript 006 – „Was passiert, wenn GPS ausfällt?“ (Fassung 2)

Stand: 30.11.2026. Geprüft gegen /home/claude/unterbau-work/recherche_gps.md und live gegen die Primärquellen (Abruf 30.11.2026).
Nicht live abrufbar: PTB-DCF77-Seite (Freigabe nicht erteilt), NIST-PDF per Download (Proxy); NIST-Werte stattdessen per WebFetch im PDF-Text geprüft.

Legende: korrekt / ungenau / falsch / nicht belegbar. **Fett** = Änderung nötig. *(optional)* = vertretbar, präziser wäre besser.

## Teil 1

| Zeile / Satz | Urteil | Beleg | Korrekturvorschlag |
|---|---|---|---|
| 9 „Tartu in Estland, 25. April 2024.“ | korrekt | AP: Rückkehr nach Helsinki „on April 25 and April 26“ – https://malaysia.news.yahoo.com/finnish-carrier-resume-estonia-flights-084804261.html | – |
| 10 „Hier beruht jeder Anflug auf GPS.“ | korrekt, leichte Zuspitzung *(optional)* | Finnair: „the current approach relies on GPS“ – https://www.finnair.com/en/flight-information/archived-travel-information/finnair-suspends-flights-between-helsinki-and-tartu-for-a-month-3383244 | *(optional)* „Hier beruht das Anflugverfahren auf GPS.“ (Sichtanflüge bei gutem Wetter gibt es trotzdem) |
| 12–16 GPS als Uhr, Mast, Handynetz, Börse | korrekt | Ericsson; VO (EU) 2017/574 (s. Teil 2) | – |
| 20–22 „Jede Zahl darin ist belegt.“ | ungenau | Teil-5-Zahlen sind Expertenschätzungen/Modellrechnungen (NIST/RTI 2019, London Economics) | **„Jede Zahl darin stammt aus Studien und Quellen.“** |

## Teil 2

| Zeile / Satz | Urteil | Beleg | Korrekturvorschlag |
|---|---|---|---|
| 26 „Gut zwanzigtausend Kilometer … über dreißig GPS-Satelliten“ | korrekt | 20.200 km: https://www.gps.gov/systems/gps/space ; 31 aktiv: DOT&E FY2025 https://www.dote.osd.mil/Portals/97/pub/reports/FY2025/af/2025gps.pdf ; 32 nach SV10 (sekundär) | – |
| 27 „zweimal am Tag“ | korrekt | gps.gov: „circles the Earth twice a day“ | – |
| 28 „Atomuhren an Bord“ | korrekt | GPS III: 3 Rubidiumuhren – https://www.losangeles.spaceforce.mil/About-Us/Fact-Sheets/Display/Article/343728/gps-iii/ | – |
| 31 „etwa sieben Hundertstelsekunden“ | korrekt (Rechnung) | 20.200 km / c ≈ 67 ms, schräg bis ~85 ms | – |
| 33–34 drei Satelliten + vierter für Uhr | korrekt | https://oceanservice.noaa.gov/education/tutorial_geodesy/geo09_gps.html | – |
| 36–37 „1 µs → 300 m, fast drei Fußballfelder“ | korrekt (Rechnung) | c × 1 µs = 300 m; Feld ≈ 105 m → 2,9 | – |
| 39–42 „fliegen sehr schnell … Schwerkraft schwächer. Deshalb gehen ihre Uhren … 38 µs vor.“ | ungenau (falsche Kausalität) | GPS World: Tempo → Uhr −7 µs/Tag (langsamer), schwächere Schwerkraft +45 µs/Tag, netto +38 – https://www.gpsworld.com/inside-the-box-gps-and-relativity/ | **40: „Ihr Tempo bremst die Uhren ein wenig.“ 41: „Die schwächere Schwerkraft treibt sie stärker an.“ 42: „Unterm Strich gehen sie jeden Tag achtunddreißig Millionstelsekunden vor.“** |
| 43 „nach einem Tag rund elf Kilometer daneben“ | ungenau / populärer Mythos | Dieselbe Quelle: Entfernungen wären um bis zu ~11 km zu kurz, aber gemeinsamer Fehler wird über den Empfängeruhrfehler herausgerechnet – die Position bliebe unberührt, betroffen ist die Zeit | **„Ohne Korrektur wäre die GPS-Zeit schon nach einem Tag unbrauchbar.“** |
| 45 „weniger als ein Billiardstel Watt“ | korrekt | Mindestpegel −158,5 dBW ≈ 1,4·10⁻¹⁶ W – https://www.gps.gov/technical/ps/2020-SPS-performance-standard.pdf | – |
| 46 „leiser als das Rauschen“ | korrekt | Signal liegt unter dem thermischen Rauschen der Bandbreite (Rechnung) | – |
| 52 „Oft sitzt daran eine kleine GPS-Antenne.“ | korrekt | Ericsson: GNSS-Empfänger an der Basisstation als kosteneffiziente Lösung – https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/5g-synchronization-requirements-and-solutions | – |
| 53–54 „im Gleichtakt … drei Millionstelsekunden“ | korrekt | Ericsson: 3 µs Zell-Phasensynchronität (LTE/NR-TDD); ITU-T G.8271 | – |
| 57 „muss in der EU jede Uhr auf 100 µs genau gehen“ | ungenau *(optional)* | Pflicht gilt für Geschäftsuhren der Handelsplatz-Mitglieder mit HFT – Delegierte VO (EU) 2017/574, Tab. 2 – https://www.legislation.gov.uk/eur/2017/574/adopted | *(optional)* „Im Hochfrequenzhandel müssen die Uhren der Händler in der EU auf hundert Millionstelsekunden genau gehen.“ |
| 58 „Ein Zehntausendstel einer Sekunde. So steht es im Gesetz.“ | korrekt in der Sache, „Gesetz“ umgangssprachlich | Delegierte Verordnung der EU-Kommission (unmittelbar verbindliches Recht, kein Parlamentsgesetz) | *(optional)* „Das ist ein Zehntausendstel einer Sekunde. So schreibt es eine EU-Verordnung vor.“ |
| 59 Digitalradio, Rechenzentren, Messgeräte im Stromnetz | korrekt | BBC-DAB (Inside GNSS); Spanner/TrueTime (OSDI 2012); PMUs (PNNL 2023 https://www.gps.gov/cgsic/meetings/2023/dagle.pdf) | – |

## Teil 3

| Zeile / Satz | Urteil | Beleg | Korrekturvorschlag |
|---|---|---|---|
| 65 „26. Januar 2016, Colorado.“ | korrekt | USAF: 2nd SOPS, Schriever AFB, Colo., 26.01.2016 – https://rntfnd.org/?p=4536 | – |
| 66 „US-Luftwaffe … in den Ruhestand geschickt“ | korrekt | SVN 23 am 25.01.2016 (22:00 UTC) außer Dienst – Chronos https://rntfnd.org/wp-content/uploads/26-January-2016-GPS-Event.pdf | – |
| 67 „ältester im Netz“ | korrekt | USAF: „the oldest vehicle, SVN 23“ | – |
| 68 „für siebeneinhalb Jahre gebaut“ | korrekt | https://www.310sw.afrc.af.mil/News/Article-Display/Article/944951/2-sops-bids-farewell-to-miracle-satellite | – |
| 69 „Er hat fast sechsundzwanzig durchgehalten.“ | ungenau | Start 26.11.1990 → im Januar 2016 gut 25 Jahre; „almost 26 years“ bezieht sich auf die endgültige Entsorgung am 26.08.2016 | **„Er hat über fünfundzwanzig durchgehalten.“** |
| 70 „nach dem Abschalten rechnet die Software am Boden falsch“ | korrekt | USAF: „issue in the GPS ground software“, ausgelöst, als SVN 23 entfernt wurde | – |
| 71 „Niemand merkt es sofort.“ | korrekt | erster Alarm 00:21 UTC, USAF-Bestätigung 07:49 UTC (Curry) | – |
| 72 „Fünfzehn Satelliten …“ | korrekt (Fachanalyse) | Curry/CGSIC 2016: „15 satellites infected by bad upload“ – https://www.gps.gov/cgsic/meetings/2016/curry.pdf ; Chronos-Erstbericht nennt nur 4 beobachtete SVNs | – (bei Rückfrage: Quelle Curry/Chronos) |
| 73–75 falsche Weltzeit, Positionen stimmen | korrekt | USAF: nur UTC-Zeit, Navigation normal | – |
| 74 / 89 „dreizehn Millionstelsekunden“ | korrekt | USAF „13 microseconds“; genau −13,696 µs | – |
| 77–78 „Großbritannien und Schweden … Notbetrieb“ | korrekt | Chronos: UK-Kunden + Kunde I Schweden; Holdover | – |
| 79 „rund 2.500 Alarme“ | korrekt | Chronos: Kunde C „nearly 2,500 alarms“ | – |
| 80 „Bei der BBC fällt Digitalradio aus.“ | korrekt | BBC: „The outages were caused by a rogue GPS satellite (SVN23)“ – https://insidegnss.com/bbc-chronos-report-on-lengthy-disruptions-caused-by-gps-timing-problem/ | – |
| 81 „Erst nach gut fünf Stunden ist das Signal wieder richtig.“ | **falsch/ungenau** | 5 h 21 min sind die Zeit von der USAF-Bestätigung (07:49 UTC) bis zur Behebung (13:10 UTC). Fehlerhaft war das Signal schon ab ca. 00:21 UTC, also rund 13 Stunden | **„Erst gut fünf Stunden nach der Entdeckung ist der Fehler behoben.“** |
| 82 „bis zu zwei Tage“ | korrekt | Chronos: letzte Ereignisse 28.01., 02:00 UTC | – |
| 84 „Netze mit eigenen Atomuhren als Reserve“ | korrekt | Chronos: Kunden mit Rubidium/Cäsium ohne Folgen | – |
| 85–87 britischer Sender, eLoran testweise, „sagt sein Anbieter“ | korrekt (als Anbieteraussage markiert) | Inside GNSS: Quelle Charles Schue, UrsaNav (eLoran-Firma); Curry: „No Impact on eLoran“ | – |
| 90 „Ein Wimpernschlag dauert tausende Male länger.“ | korrekt | Lidschlag ~100–400 ms ÷ 13 µs ≈ 7.700–30.000 | – |
| 92 „Über der Ostsee ist es Absicht.“ | vertretbar | ICAO-Rat 2025 und ICAO-Vollversammlung 10/2025 verurteilen Störungen aus Russland | – |

## Teil 4

| Zeile / Satz | Urteil | Beleg | Korrekturvorschlag |
|---|---|---|---|
| 97 „Ein Landesystem am Boden hat der Flughafen nicht.“ | korrekt | ERR: kein funktionierendes ILS, Remote Tower seit 2022 – https://news.err.ee/1609326783/expert-finnair-will-have-to-discontinue-tartu-flights-if-solution-not-found | – |
| 98 „zurück nach Helsinki“ | korrekt | AP/ERR | – |
| 99 „Am nächsten Tag passiert dasselbe.“ | korrekt | AP: 25. und 26. April | – |
| 100 „Einen Monat lang.“ | korrekt | Finnair: Aussetzung ab 29.04., Wiederaufnahme Juni | – |
| 101–105 Jamming/Spoofing | korrekt | Allgemeinwissen/EASA SIB | – |
| 107–109 Kreml 2016, Flughafen ~30 km, Taxifahrer/Pokémon-Spieler | korrekt | CBS 21.10.2016: Wnukowo, „18 miles“ (≈29 km), Taxifahrer, Pokémon-Go-Spieler – https://www.cbsnews.com/news/kremlin-device-blocking-gps-russia-vladimir-putin-residence-programmer-says | – |
| 110 „Ein Jahr später … an Land, auf einem Flughafen“ | ungenau *(optional)* | Kapitän: Position „inland (near Gelendzhik airport)“ – https://insidegnss.com/reports-of-mass-gps-spoofing-attack-in-the-black-sea-strengthen-calls-for-pnt-backup/ ; MARAD 22.06.2017 „not confirmed“ – https://www.maritime.dot.gov/msci/2017-005a-black-sea-gps-interference | *(optional)* „… Sein GPS zeigt sein Schiff an Land, neben einem Flughafen.“ |
| 111 „Über zwanzig Schiffe sollen betroffen gewesen sein.“ | korrekt (als Angabe markiert) | Kapitän: „more than 20 ships“ | – |
| 113 „bis Ende Oktober 2026 über 2.400 Störungsmeldungen“ | korrekt | Traficom: 2026 bis Ende Oktober 2.451 (Stand 12.11.2026) – https://tieto.traficom.fi/en/statistics/satellite-navigation-service-interferences-finland | – |
| 114 „rund acht an jedem Tag“ | korrekt (Rechnung) | 2.451 / 304 Tage = 8,1 | – |
| 115 „März 2024 bis nördlich von Berlin“ | korrekt (sekundär/OSINT) | aerotelegraph, 22.–24.03.2024 – https://www.aerotelegraph.com/grosse-gps-stoeraktion-trifft-auch-nordosten-deutschlands | – |
| 117 „stellt der Rat der ICAO fest: Die Störungen kommen aus Russland.“ | ungenau (zu pauschal) | C-DEC 235/7, 13.06.2025: „noted, with serious concern, the recurring incidents of GNSS RFI originating from the Russian Federation“ – nur für die FIRs Warschau, Vilnius, Riga, Tallinn, Helsinki, Schweden – https://www.icao.int/sites/default/files/about-icao/Council/Council%20Documentation/235/C-DECs/C.235.DEC_.07.EN_.pdf | **„Im Juni zweitausendfünfundzwanzig hält der Rat der Internationalen Zivilluftfahrtorganisation fest: Die Störungen über der Ostsee kommen aus Russland.“** |
| 120–121 „Es gehört dem US-Militär.“ | ungenau (Zuspitzung) | gps.gov: GPS ist ein Dienst im Besitz der USA, finanziert aus US-Steuern; das Militär betreibt es – https://www.gps.gov/policy/funding | **„Es gehört der US-Regierung.“** (Zeile 122 „Betrieben wird es von der US Space Force“ bleibt) |
| 122 US Space Force | korrekt | https://www.spaceforce.mil/News/Article-Display/Article/4466812/gps-iii-8-launch | – |
| 123 „rund zwei Milliarden Dollar im Jahr. Für dich ist es gratis.“ | korrekt | FY2023 ≈ 1,94 Mrd. $ – https://www.gps.gov/policy/funding/2023 ; „free of direct user fees“ | – |
| 125–126 Selective Availability, Nacht zum 2. Mai 2000 | korrekt | „a few minutes past midnight EDT after the end of May 1, 2000“ – https://gps.gov/selective-availability | – |
| 128–129 KAL 007 1983, vom Kurs ab, über sowjetischem Gebiet abgeschossen, 269 Tote | korrekt | 01.09.1983, nahe Sachalin; 269 Tote – https://nextgov.com/digital-government/2014/11/how-1983-plane-crash-helped-speed-civilian-use-gps/98000 | – |
| 130 „Zwei Wochen später bieten die USA GPS für zivile Flugzeuge an.“ | korrekt | Weißes Haus 16.09.1983 – https://www.reaganlibrary.gov/research/speeches/91683c | – |
| 132–133 Galileo Juli 2019, komplett aus, sechs Tage, Fehler am Boden | korrekt, leichte Zuspitzung *(optional)* | 12.07.–18.07.2019; „equipment malfunction in the Galileo ground infrastructure“; Navigation und Zeit betroffen, Such- und Rettungsdienst lief weiter – https://www.euspa.europa.eu/newsroom-events/news-archive/galileo-initial-services-have-now-been-restored | *(optional)* „Doch im Juli zweitausendneunzehn fallen Galileos Navigationssignale komplett aus. Sechs Tage lang.“ |

## Teil 5

| Zeile / Satz | Urteil | Beleg | Korrekturvorschlag |
|---|---|---|---|
| 140–142 alle Systeme aus, „eine US-Studie durchgerechnet“ | korrekt | NIST/RTI 2019, Abschn. 3.3/ES.4: 30 Tage, GLONASS/Galileo/BeiDou und eLoran ebenfalls nicht verfügbar – https://www.nist.gov/system/files/documents/2020/02/06/gps_finalreport618.pdf | – |
| 147 „Große Flughäfen haben Landesysteme am Boden. Tartu hatte das damals nicht.“ | korrekt | ERR (Experte Kukemelk) | – |
| 150 Minute drei, billiger Quarz | korrekt (Expertenschätzung) | NIST Tab. 4-6–4-8: TCXO „X“ bei 3 Minuten | – |
| 152–153 Holdover | korrekt | Ericsson „up to a few hours for a TDD base station“ | – |
| 155 „Stunde drei. Bei manchen Masten beginnen die Uhren zu driften.“ | ungenau | Drift beginnt sofort; bei 3 h laut NIST Ausfall (einfacher OCXO) bzw. Verschlechterung (guter OCXO) bei TDD-Stationen | **„Bei manchen Masten läuft die Uhr jetzt zu weit weg.“** |
| 157–159 Tag 1–2 normal, dann Abbrüche, Handover | korrekt (als Expertenaussage markiert) | NIST: „24 to 48 hours“, danach „failure of handovers … increased call drops“ | – |
| 160 Experten uneinig | korrekt | NIST: ein Experte Totalausfall nach ~2 Wochen, andere Restbetrieb an Tag 30 | – |
| 162 Börsen-Atomuhren ~1 Monat | korrekt (Expertenschätzung) | NIST Abschn. 7: „sufficient holdover … for a 30-day outage window“ | – |
| 164–165 Tag 30, bis 100 µs, „genau an der gesetzlichen Grenze“ | korrekt (Schätzung) | NIST 7.5: nach 30 Tagen Drift „around 100 microseconds“; EU-Grenze 100 µs (die US-Studie betrifft US-Märkte, der Bezug zur EU-Grenze ist eine Übertragung) | – |
| 168–169 Stromnetz läuft weiter, „laut US-Studien“ | korrekt | NIST 6.4: „the impact on the grid would be minimal“; PNNL 2023 | – |
| 174 „Eine Woche ohne Satellitennavigation kostet allein Großbritannien rund 7,6 Mrd. Pfund.“ | ungenau (Schätzung klingt wie Tatsache) | London Economics für die UK-Regierung: 7-Tage-Szenario „estimated at £7,644m“ – https://gov.uk/government/publications/report-the-economic-impact-on-the-uk-of-a-disruption-to-gnss/the-economic-impact-on-the-uk-of-a-disruption-to-gnss-executive-summary | **„Eine Woche ohne Satellitennavigation würde allein Großbritannien rund sieben Komma sechs Milliarden Pfund kosten, schätzt eine Regierungsstudie.“** |
| 175 „Fast die Hälfte … Rettungsdienste“ | korrekt | 3.533,9 / 7.644 Mio. £ = 46 % | – |
| 176 Finanzsektor: nichts | korrekt | ebd., Tab. 4: kein Verlust (Holdover) | – |

## Teil 6

| Zeile / Satz | Urteil | Beleg | Korrekturvorschlag |
|---|---|---|---|
| 186 „Erst als es eine Lösung ohne GPS gibt, fliegt die Linie wieder. Im Juni 2024.“ | korrekt | AP: Wiederaufnahme im Juni, Tartu nutzt nun „radio signals sent from ground stations instead of GPS“ | – |
| 188–189 UK eLoran, 71 Mio. £ für den Start | korrekt | gov.uk 19.11.2025: „£71 million to begin work on a UK National eLoran programme“ – https://www.gov.uk/government/news/landmark-government-investment-to-safeguard-the-essential-signals-we-all-rely-on | – |
| 190 US Naval Academy, Sextant seit 2015 | korrekt | US Navy: Wiedereinführung im Sommer 2015 – https://www.navy.mil/Press-Office/News-Stories/Article/2264003/charting-a-new-course-celestial-navigation-returns-to-usna/ | – |
| 191 DCF77 seit Jahrzehnten, Langwelle bei Frankfurt, Funkuhren | korrekt | Mainflingen bei Frankfurt, Normalfrequenz seit 1959, Zeitcode seit 1973 – https://www.ptb.de/cms/en/presseaktuelles/journals-magazines/ptb-news/ptb-news-ausgaben/archivederptb-news/news03-2/ptb-time-service-prolonged.html?type=%2527 (PTB-Hauptseite live nicht abrufbar) | – |
| 192 reicht nicht für Takt im Handynetz | korrekt (Einordnung) | DCF77 ms-Niveau vs. 3 µs für TDD | – |
| 193 „Stunden, vielleicht Tage“ | korrekt | NIST Tab. 4-8 (3 h bis 3 Tage); Ericsson | – |
| 197–198 2016: „ein paar Stunden falsche Zeit“ | korrekt | rund 13 h fehlerhaftes Signal | – |
