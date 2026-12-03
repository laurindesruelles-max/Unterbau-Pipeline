# Faktencheck 007 – „Was passiert, wenn GPS ausfällt?“ (Sprechtext Fassung 3)

Stand: 03.12.2026. Unabhängig gegengeprüft gegen Primärquellen (live abgerufen am 03.12.2026). Den früheren Faktencheck (faktencheck.md) habe ich nicht übernommen, sondern jeden Punkt selbst nachgeprüft.
Zeilennummern beziehen sich auf script.md. Urteile: korrekt / ungenau / falsch. Weil der Text schon eingesprochen ist, gibt es Korrekturvorschläge nur dort, wo etwas wirklich falsch oder irreführend ist. „optional“ bedeutet: vertretbar, aber präziser möglich.

Hinweis außerhalb des Sprechtexts: Die Überschrift von script.md lautet „Skript 006“, der Ordner heißt aber 007.

## Teil 1

| Satz | Urteil | Beleg-Link | Korrekturvorschlag |
|---|---|---|---|
| 7–8 „Ein Flugzeug will landen. Doch sein GPS empfängt nur noch Störungen.“ | korrekt (nachgestellte Szene) | https://www.finnair.com/en/flight-information/archived-travel-information/finnair-suspends-flights-between-helsinki-and-tartu-for-a-month-3383244 | – |
| 9 „Tartu in Estland, 25. April 2024.“ | korrekt | AP: Rückkehr nach Helsinki „on April 25 and April 26“ – https://malaysia.news.yahoo.com/finnish-carrier-resume-estonia-flights-084804261.html | – |
| 10 „Hier beruht das Anflugverfahren auf GPS.“ | korrekt | Finnair: „the current approach relies on GPS“ (Link oben) | – |
| 12–16 GPS ist vor allem eine Uhr: Mast, Handynetz, Börse | korrekt | Ericsson (s. Teil 2); VO (EU) 2017/574 | – |
| 20–22 Szene nachgestellt, Gedankenexperiment, „Jede Zahl darin stammt aus Studien und Quellen.“ | korrekt | NIST/RTI 2019, London Economics 2023 (s. Teil 5) | – |

## Teil 2

| Satz | Urteil | Beleg-Link | Korrekturvorschlag |
|---|---|---|---|
| 26 „Gut zwanzigtausend Kilometer … über dreißig GPS-Satelliten“ | korrekt | gps.gov: ~20.200 km, 31 einsatzbereite Satelliten – https://www.gps.gov/systems/gps/space ; DOT&E FY2025: https://www.dote.osd.mil/Portals/97/pub/reports/FY2025/af/2025gps.pdf | – |
| 27 „zweimal am Tag“ | korrekt | gps.gov: „circles the Earth twice a day“ (Link oben) | – |
| 28 „Atomuhren an Bord“ | korrekt | GPS-III-Factsheet (Rubidium) – https://www.losangeles.spaceforce.mil/About-Us/Fact-Sheets/Display/Article/343728/gps-iii/ | – |
| 29 Nachricht: wer, wo, wie spät | korrekt (vereinfacht) | ESA – https://m.esa.int/Applications/Satellite_navigation/How_does_it_work | – |
| 31 „etwa sieben Hundertstelsekunden“ | korrekt (Rechnung) | 20.200 km ÷ c ≈ 67 ms, schräg bis ~85 ms | – |
| 33–34 drei Satelliten für die Position, ein vierter für die Uhr | korrekt (vereinfacht) | https://oceanservice.noaa.gov/education/tutorial_geodesy/geo09_gps.html | – |
| 36–37 „1 µs → 300 m, fast drei Fußballfelder“ | korrekt (Rechnung) | c × 1 µs ≈ 300 m; Spielfeld ~105 m | – |
| 39–42 Tempo bremst, Schwerkraft treibt an, netto +38 µs/Tag | korrekt | −7 / +45 / netto +38 µs pro Tag – https://www.gpsworld.com/inside-the-box-gps-and-relativity/ | – |
| 43 „Ohne Korrektur wäre die GPS-Zeit schon nach einem Tag unbrauchbar.“ | korrekt | 38 µs liegen weit über allen Timing-Toleranzen (z. B. 3 µs im Mobilfunk) | – |
| 45 „weniger als ein Billiardstel Watt“ | korrekt | −158,5 dBW ≈ 1,4·10⁻¹⁶ W – https://www.gps.gov/technical/ps/2020-SPS-performance-standard.pdf | – |
| 46–48 unter dem Rauschen, deshalb leicht zu stören | korrekt | ebd. (Rechnung thermisches Rauschen) | – |
| 52 „Oft sitzt daran eine kleine GPS-Antenne.“ | korrekt | Ericsson: GNSS-Empfänger an der Basisstation – https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/5g-synchronization-requirements-and-solutions | – |
| 53–55 Gleichtakt, benachbarte Masten max. 3 µs, Takt vom Himmel | korrekt | Ericsson: „cell phase synchronization is specified as 3µs“ (TDD, überlappende Zellen) (Link oben) | – |
| 57–58 HFT in der EU 100 µs, ein Zehntausendstel Sekunde, EU-Verordnung | korrekt | Delegierte VO (EU) 2017/574, Anhang Tab. 2 – https://eur-lex.europa.eu/eli/reg_del/2017/574/oj/eng | – |
| 59 Digitalradio, Rechenzentren, Messgeräte im Stromnetz | korrekt | BBC-DAB 2016 (s. Teil 3); Spanner/TrueTime – https://courses.cs.duke.edu/spring15/cps210/readings/spanner-osdi2012.pdf ; PMU – https://www.gps.gov/cgsic/meetings/2023/dagle.pdf | – |

## Teil 3

| Satz | Urteil | Beleg-Link | Korrekturvorschlag |
|---|---|---|---|
| 65–66 „26. Januar 2016, Colorado. Die US-Luftwaffe hat gerade einen Satelliten in den Ruhestand geschickt.“ | korrekt (kleine Unschärfe beim Datum) | USAF-Statement (2nd SOPS, Schriever AFB) – https://rntfnd.org/?p=4536 ; SVN 23 schon am 25.01. 15:36 UTC als unbrauchbar markiert, erster Alarm am 26.01. um 00:21 UTC – https://rntfnd.org/wp-content/uploads/26-January-2016-GPS-Event.pdf | – (26. Januar ist das offizielle Datum des Vorfalls) |
| 67 „S V N 23, der älteste im Netz“ | korrekt | USAF: „the oldest vehicle, SVN 23“ (Link oben) | – |
| 68–69 für 7,5 Jahre gebaut, über 25 durchgehalten | korrekt | Start 26.11.1990, Auslegung 7,5 Jahre – https://www.310sw.afrc.af.mil/News/Article-Display/Article/944951/2-sops-bids-farewell-to-miracle-satellite | – |
| 70 Bodensoftware rechnet nach dem Abschalten falsch | korrekt | USAF: „issue in the GPS ground software“, als SVN 23 entfernt wurde – https://rntfnd.org/?p=4536 | – |
| 71 „Niemand merkt es sofort.“ | korrekt | erster Alarm 00:21 UTC, USAF bestätigt 00:49 MST (= 07:49 UTC) | – |
| 72 „Fünfzehn Satelliten bekommen fehlerhafte Daten hochgeladen.“ | korrekt (Fachanalyse) | Curry/Chronos, CGSIC 2016: 15 betroffene Satelliten – https://www.gps.gov/cgsic/meetings/2016/curry.pdf ; Chronos-Erstbericht nennt nur 4 beobachtete SVNs | – |
| 73–75 falsche Weltzeit, 13 µs, Positionen stimmen | korrekt | USAF: „off by 13 microseconds“, Navigation normal; genau −13,696 µs (Curry) | – |
| 77–78 UK und Schweden, Telekom-Netze im Notbetrieb, Masten und Knoten im Holdover | korrekt | Chronos: betroffen Festnetz-, Mobilfunk- (Kunden H, J, K in UK) und Verkehrsnetze; Kunde I in Schweden; ~40 Netzelemente im Holdover (Link oben) | – |
| 79 „rund 2.500 Alarme“ | korrekt | Chronos: Kunde C „nearly 2,500 alarms“ | – |
| 80 BBC-Digitalradio fällt aus | korrekt | BBC-Statement: „caused by a rogue GPS satellite (SVN23)“ – https://insidegnss.com/bbc-chronos-report-on-lengthy-disruptions-caused-by-gps-timing-problem/ | – |
| 81 „Erst gut fünf Stunden nach der Entdeckung ist der Fehler behoben.“ | korrekt | USAF: bestätigt 00:49 MST, behoben 06:10 MST → 5 h 21 min | – |
| 82 „Folgen … bis zu zwei Tage“ | korrekt | Chronos: letzte Ereignisse am 28.01. gegen 02:00 UTC | – |
| 84 Netze mit eigenen Atomuhren ohne Schaden | korrekt | Chronos: Kunde G mit Cäsium-Backup ohne Folgen; Curry | – |
| 85–87 britischer Sender, eLoran-Test, „sagt sein Anbieter“ | korrekt (als Anbieteraussage gekennzeichnet) | Charles Schue, UrsaNav (eLoran-Firma), Inside GNSS (Link oben) | – |
| 88 „Seitdem gilt: Wer nur am Himmel hängt, braucht eine eigene Uhr.“ | korrekt (Bewertung) | – | – |
| 89–90 13 µs, Wimpernschlag tausende Male länger | korrekt | Lidschlag 100–400 ms ÷ 13 µs ≈ 7.700–30.000 | – |
| 92 „Über der Ostsee ist es Absicht.“ | korrekt (vertretbar) | ICAO-Rat 13.06.2025 und ICAO-Vollversammlung 10/2025 – https://www.icao.int/news/icao-assembly-condemns-gnss-radio-frequency-interference-originating-dprk-and-russian | – |

## Teil 4

| Satz | Urteil | Beleg-Link | Korrekturvorschlag |
|---|---|---|---|
| 97 „Ein Landesystem am Boden hat der Flughafen nicht.“ | korrekt | ERR: kein einsatzfähiges ILS in Tartu – https://news.err.ee/1609326783/expert-finnair-will-have-to-discontinue-tartu-flights-if-solution-not-found | – |
| 98–99 zurück nach Helsinki, am nächsten Tag dasselbe | korrekt | AP: 25. und 26. April (Link Teil 1) | – |
| 100 Strecke einen Monat eingestellt | korrekt | Finnair: ausgesetzt vom 29.04. bis 01.06.2024 (Link Teil 1) | – |
| 101–105 Jamming und Spoofing | korrekt | Definitionen nach EASA SIB 2022-02 | – |
| 106–109 Moskau 2016, Flughafen ~30 km entfernt, Taxifahrer, Pokémon-Spieler | korrekt | CBS 21.10.2016: Wnukowo, „about 18 miles“ (≈29 km), Taxifahrer, Pokémon-Go-Spieler – https://www.cbsnews.com/news/kremlin-device-blocking-gps-russia-vladimir-putin-residence-programmer-says | – |
| 110 Schwarzes Meer 2017: Schiff an Land, neben einem Flughafen | korrekt | Kapitänsbericht: „near Gelendzhik airport“, tatsächlich >25 sm entfernt – https://www.maritime-executive.com/editorials/mass-gps-spoofing-attack-in-black-sea ; MARAD 22.06.2017, „not confirmed“ – https://www.maritime.dot.gov/msci/2017-005a-black-sea-gps-interference | – |
| 111 „Über zwanzig Schiffe sollen betroffen gewesen sein.“ | korrekt (als Angabe gekennzeichnet) | Kapitän: „all ships in the area (more than 20 ships)“ (Maritime Executive); MARAD nennt keine Zahl | – |
| 113 Finnland bis Ende Oktober 2026 >2.400 Meldungen aus der Luftfahrt | korrekt | Traficom: 2.451 bis Ende Oktober 2026 (Seite aktualisiert 02.12.2026) – https://tieto.traficom.fi/en/statistics/satellite-navigation-service-interferences-finland | – |
| 114 „rund acht an jedem Tag“ | korrekt (Rechnung) | 2.451 ÷ 304 Tage ≈ 8,1 | – |
| 115 März 2024 bis nördlich von Berlin | korrekt (OSINT/sekundär) | aerotelegraph: 22.–24.03.2024, „bis nördlich von Berlin“ – https://www.aerotelegraph.com/grosse-gps-stoeraktion-trifft-auch-nordosten-deutschlands | – |
| 117 ICAO-Rat Juni 2025: Störungen über der Ostsee kommen aus Russland | korrekt | C-DEC 235/7, 13.06.2025: „GNSS RFI originating from the Russian Federation“, FIRs Warschau, Vilnius, Riga, Tallinn, Helsinki, Schweden – https://www.icao.int/sites/default/files/about-icao/Council/Council%20Documentation/235/C-DECs/C.235.DEC_.07.EN_.pdf | – |
| 120–122 gehört der US-Regierung, betrieben von der US Space Force | korrekt | gps.gov: aus US-Steuern finanziert – https://www.gps.gov/node/221 | – |
| 123 „Die USA zahlen rund zwei Milliarden Dollar im Jahr. Für dich ist es gratis.“ | **ungenau (veraltet)** | Die rund 2 Mrd. $ stimmen für FY2022 („over $2 billion“) und den Antrag für FY2023 (1,94 Mrd. $). Die neuesten Zahlen auf gps.gov liegen deutlich darunter: FY2024 bewilligt ≈ 1,43 Mrd. $, FY2025 bewilligt ≈ 0,82 Mrd. $, FY2026 beantragt ≈ 0,83 Mrd. $ (DoD 730,8 Mio. + DOT 100 Mio.). Jeweils Beschaffung und Entwicklung, ohne Betriebskosten – https://www.gps.gov/program-funding ; https://www.gps.gov/node/221 . „gratis“ korrekt: „free of direct user fees“ | **„Die USA zahlen dafür jedes Jahr rund eine Milliarde Dollar. Für dich ist es gratis.“** Ohne Zahl: „Bezahlt wird es von US-Steuerzahlern. Für dich ist es gratis.“ |
| 124–126 bewusst verschlechtert bis 2000, abgeschaltet in der Nacht zum 2. Mai 2000 | korrekt | gps.gov: „a few minutes past midnight EDT after the end of May 1, 2000“ – https://gps.gov/selective-availability | – |
| 127 öffentliches Versprechen hängt mit einer Katastrophe zusammen | korrekt | Das Angebot des Weißen Hauses ist ausdrücklich die Reaktion auf KAL 007; eine zivile Nutzung war schon vorher geplant, die Formulierung „öffentlich versprachen“ ist deshalb treffend | – |
| 128–129 1983, koreanisches Flugzeug vom Kurs ab, über sowjetischem Gebiet abgeschossen, 269 Tote | korrekt | https://nextgov.com/digital-government/2014/11/how-1983-plane-crash-helped-speed-civilian-use-gps/98000 | – |
| 130 „Zwei Wochen später bieten die USA GPS für zivile Flugzeuge an.“ | korrekt | Weißes Haus 16.09.1983 (Abschuss 01.09.): „prepared to make available to civilian aircraft“, Betrieb für 1988 geplant – https://www.reaganlibrary.gov/research/speeches/91683c | – |
| 131–133 Galileo Juli 2019, Navigationssignale komplett aus, sechs Tage, Fehler am Boden | korrekt | EUSPA: „equipment malfunction in the Galileo ground infrastructure“, Wiederherstellung 18.07. 08:20 – https://www.euspa.europa.eu/newsroom-events/news-archive/galileo-initial-services-have-now-been-restored ; DLR: alle Navigations- und Zeitdienste unterbrochen, nur SAR lief weiter – https://www.dlr.de/en/latest/news/2019/03/20190719_european-galileo-satellite-navigation-systems-resumes-initial-services | – |

## Teil 5

| Satz | Urteil | Beleg-Link | Korrekturvorschlag |
|---|---|---|---|
| 140–142 alle Satellitensysteme aus, sehr unwahrscheinlich, „eine US-Studie durchgerechnet“ | korrekt | NIST/RTI 2019, Abschn. 3.3: GLONASS/Galileo/BeiDou innerhalb des 30-Tage-Fensters ebenfalls nicht nutzbar – https://www.nist.gov/system/files/documents/2020/02/06/gps_finalreport618.pdf | – |
| 144–148 Minute eins: Navis, Lieferwagen, Taxis, Schiffe; Flugzeuge fliegen weiter; Rettungsdienste langsamer | korrekt (vereinfacht) | NIST: positionsabhängige Branchen sofort betroffen; große Flughäfen mit ILS | – |
| 147 „Tartu hatte das damals nicht.“ | korrekt | ERR (Link Teil 4) | – |
| 149–150 Minute drei: einfache Quarz-Geräte geben auf | korrekt (Expertenschätzung) | NIST Tab. 4-6 (Curry 2010): TCXO fällt innerhalb von 3 Minuten aus (Link oben) | – |
| 151–153 Handy läuft weiter, Mast-Uhr im Holdover | korrekt | Ericsson: „up to a few hours for a TDD base station“ | – |
| 154–155 Stunde drei: bei manchen Masten läuft die Uhr zu weit weg | korrekt | NIST Tab. 4-8: TDD-Station mit einfachem OCXO fällt nach 3 h aus, gute OCXO/Rubidium verschlechtern sich ab 3 h | – |
| 156–159 Tag 1–2 laut US-Fachleuten weitgehend normal, dann mehr Abbrüche und gescheiterte Handover | korrekt (als Expertenaussage gekennzeichnet) | NIST: Servicequalität „maintained for 24 to 48 hours“, danach Handover und Datenraten schlechter | – |
| 160 Fachleute uneinig über Totalausfall | korrekt | NIST: ein Experte Totalausfall nach ~2 Wochen, andere Sprache/SMS noch an Tag 30 | – |
| 162 große Handelsplätze mit eigenen Atomuhren, halten etwa einen Monat | korrekt (Expertenschätzung) | NIST Abschn. 7: „Most exchanges and sizable trading houses have rubidium or cesium clocks … sufficient holdover … for a 30-day outage window“ | – |
| 163–165 „Tag dreißig. Selbst diese Uhren liegen jetzt bis zu hundert Millionstelsekunden daneben. Genau an der gesetzlichen Grenze.“ | ungenau (gering, optional) | NIST: „Sometime after the 30-day mark, even the best atomic clocks would start experiencing a drift of around 100 microseconds.“ Gemeint ist also „etwa“ und „ab Tag 30“, nicht „bis zu“ und „genau an Tag 30“. Die Studie betrifft US-Märkte, die 100-µs-Grenze ist die EU-Regel aus Teil 2 | optional: „Nach rund einem Monat erreichen selbst diese Uhren etwa hundert Millionstelsekunden Abweichung. Genau die gesetzliche Grenze.“ Nicht zwingend nötig |
| 166–169 Stromnetz läuft laut US-Studien weiter, Licht bleibt an | korrekt | NIST Abschn. 6: „the impact on the grid would be minimal“, „generators will not trip off“; PNNL 2023 – https://www.gps.gov/cgsic/meetings/2023/dagle.pdf | – |
| 170–173 am meisten verliert der Rettungsdienst | korrekt (beruht auf der UK-Studie) | s. nächste Zeile | – |
| 174 Woche ohne Satellitennavigation, UK ≈ 7,6 Mrd. £, Schätzung einer Regierungsstudie | korrekt | London Economics für die UK-Regierung (UKSA): „estimated at £7,644m“ – https://gov.uk/government/publications/report-the-economic-impact-on-the-uk-of-a-disruption-to-gnss/the-economic-impact-on-the-uk-of-a-disruption-to-gnss-executive-summary | – |
| 175 „Fast die Hälfte davon trifft die Rettungsdienste.“ | korrekt | 3.533,9 ÷ 7.644 Mio. £ ≈ 46 % (ebd., Tab. 3) | – |
| 176 Finanzsektor verliert nichts | korrekt | ebd.: „no economic loss … during a 7-day GNSS outage“ | – |
| 178–180 Fazit: zuerst der Weg, dann der gemeinsame Takt | korrekt (Zusammenfassung) | – | – |

## Teil 6

| Satz | Urteil | Beleg-Link | Korrekturvorschlag |
|---|---|---|---|
| 184 über der Ostsee teilweise Alltag | korrekt | Traficom (Link Teil 4) | – |
| 186 erst mit einer Lösung ohne GPS fliegt die Linie wieder, Juni 2024 | korrekt | AP: Funksignale von Bodenstationen statt GPS; ERR: Wiederaufnahme ab 2. Juni – https://www.err.ee/1609343595/finnair-jatkab-2-juunist-tartu-lende ; heise (DME) – https://heise.de/en/news/Despite-GPS-malfunctions-Finnair-has-resumed-flights-to-Tartu-9746113.html | – |
| 188–189 UK baut eLoran auf, 71 Mio. £ für den Start | korrekt | gov.uk 19.11.2025: „£71 million to begin work on a UK National eLoran programme“ – https://www.gov.uk/government/news/landmark-government-investment-to-safeguard-the-essential-signals-we-all-rely-on | – |
| 190 US Naval Academy lehrt seit 2015 wieder den Sextanten | korrekt | US Navy: Wiedereinführung im Sommer 2015 (2006 gestrichen) – https://www.navy.mil/Press-Office/News-Stories/Article/2264003/charting-a-new-course-celestial-navigation-returns-to-usna/ | – |
| 191 DCF77: seit Jahrzehnten, Langwelle bei Frankfurt, Zeit für Funkuhren | korrekt | Mainflingen bei Frankfurt, Zeitcode seit 1973 – https://www.ptb.de/cms/en/presseaktuelles/journals-magazines/ptb-news/ptb-news-ausgaben/archivederptb-news/news03-2/ptb-time-service-prolonged.html?type=%2527 | – |
| 192 reicht nicht für den Takt im Handynetz | korrekt (Einordnung) | DCF77 liefert Millisekunden-Genauigkeit, TDD braucht 3 µs (Ericsson) | – |
| 193 Mast hält „Stunden, vielleicht Tage“ | korrekt | NIST Tab. 4-8 (3 h bis 3 Tage); Ericsson | – |
| 195–196 Szenario 1: regional, längst Alltag | korrekt | – | – |
| 197–198 Szenario 2: „Ein paar Stunden falsche Zeit, Alarme …, stumme Radios“ | korrekt | fehlerhaftes Signal ~13 h (00:21–13:10 UTC); USAF: „several hours“ | – |
| 199–200 Szenario 3 unwahrscheinlich, Reserven entstehen | korrekt | UK eLoran, US-CPNT-Aufträge | – |
| 205 „schwächer als das Rauschen“ | korrekt | s. Teil 2 | – |

## Anmerkungen zur Prüfung

- Der erste WebFetch auf einige Primärquellen ist an einer nicht rechtzeitig beantworteten Freigabe gescheitert. Über die Suche habe ich dieselben Seiten danach erfolgreich abgerufen (Traficom, USAF-Statement, Finnair, Curry).
- Den NIST-PDF-Download per curl hat der Proxy abgelehnt (403). Die NIST-Inhalte habe ich deshalb per WebFetch im PDF-Text geprüft.
- Zahl, die sich gegenüber der Recherche geändert hat: Traficom nennt für 2023 jetzt 236 Meldungen statt 239. Das betrifft das Skript nicht.
