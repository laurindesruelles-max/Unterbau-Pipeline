# Faktencheck Bildschirmtexte 008 – „Was passiert, wenn Deutschland im Winter das Gas ausgeht?“

Stand: 7.12.2026 (Veröffentlichung 9.12.2026). Geprüft: `einblendungen.txt` (alle Zeilen) und `screens_008.py` (display/doc/bars-Aufrufe Z. 61–80).
Grundlage: recherche.md, faktencheck.md, script.md. Live nachgeprüft am 7.12.2026: BNetzA-Lagebericht (Füllstand, Alarmstufe), BR-Drs. 652/26 (Füllvorgaben, Reserve), S&P Global 2.12.2026 (EU-Speicherverordnung), ZfK und ZDFheute 30.9.2026 (SEFE), BNetzA-Rückblick 2025 (60 % Industrie), SEFE Storage (Rehden).

**Urteile:** korrekt · präzisieren · falsch. **MUSS** = falsch bzw. irreführend, **SOLLTE** = zugespitzt oder ungenau, **kann** = optional.

## Zu ändern (Kurzliste)

| Prio | Zeit/Ort | alt (exakt) | neu |
|---|---|---|---|
| SOLLTE | 4:20 Tafel (einblendungen + sh_008.py Z. 101) | `FÜLLVORGABEN ENDEN` | `DEUTSCHE FÜLLVORGABEN ENDEN` |
| SOLLTE | 9:30 Einblendung | `Sommer 2027: ohne Füllvorgabe` | `Sommer 2027: ohne deutsche Füllvorgabe` |
| SOLLTE | 6:45/6:48 Tafel (sh_008.py Z. 154) | `BIS JULI 2025` | `BIS JUNI 2025` |
| SOLLTE | 6:36 Einblendung | `Fun Fact: seit März 2022 ununterbrochen` | `Fun Fact: seit März 2022 ununterbrochen im Notfallplan` |
| SOLLTE | 8:30 Einblendung | `unter 50 %: Stillstand droht` | `2022: unter 50 % drohte Stillstand` |
| SOLLTE | 8:39 Einblendung | `unkontrolliert abgekühlt: zerstört` | `unkontrolliert abgekühlt: womöglich zerstört` |
| SOLLTE | 6:08 Grafik grid, caption | `"caption": "des Bedarfs fehlen"` | `"caption": "des Bedarfs fehlen – rechnerisch"` |
| SOLLTE | 6:26 Einblendung | `Fabriken gedrosselt · Haushalte gekürzt` | `Ungarn: Fabriken · Serbien: Haushalte` |
| SOLLTE | 1:27 Grafik flip, sub | `riecht nach Knoblauch – damit du ein Leck bemerkst` | `erinnert an Knoblauch – damit du ein Leck bemerkst` |
| SOLLTE | 1:10 Grafik flow, Knoten 3 | `"label": "Luft im Rohr"` | `"label": "Luft kann eindringen"` |
| SOLLTE | 2:02 Einblendung | `= 300.000 Einfamilienhäuser ein Jahr lang` | `≈ 300.000 Einfamilienhäuser ein Jahr lang` |
| SOLLTE | 5:09 Bildschirm (Gedankenexperiment Mitte Januar) | `scr_fuell.png` (zeigt „Anfang Dezember 2026 ≈ 50 %“) | dort nur `scr_bedarf.png` zeigen, oder Bildschirm ohne Datum/Zahl |
| kann | 0:29 Einblendung | `2 · Warum die Speicher leer sind` | `2 · Warum die Speicher so leer sind` |
| kann | 2:36 Grafik grid, caption | `aller deutschen Speicher: Rehden` | `des deutschen Speicherplatzes: Rehden` |
| kann | 2:45 Grafik flip, sub | `Betreiber: SEFE` | `Betreiber: SEFE Storage` |
| kann | 3:47 doc_haendler (screens Z. 76) | Titel `Wirtschaftsministerium, Sommer 2026`; Zeilen `Befüllung der Speicher:` / `Aufgabe der Händler` | Titel `Wirtschaftsministerium, August 2026`; Zeilen `Wintervorsorge:` / `Sache der Gasfirmen und Händler` |
| kann | 4:13 Grafik flip, front sub | `bis Ende 2025 auf jeder Gasrechnung` | `bis Ende 2025 im Gaspreis` |
| kann | 8:09 Grafik grid, caption | `Industrie – sie trifft es zuerst` | `Industrie (2025) – sie trifft es zuerst` |

## Vollständige Tabelle

| Zeit/Ort | Text | Urteil | Beleg | neuer Text |
|---|---|---|---|---|
| 0:00 | über 3.000 Häuser ohne Gas | korrekt | Cadent/Yorkshire Post: „more than 3,000 properties“ | – |
| 0:03 | Sheffield · 2. Dezember 2022 | korrekt | The Star: Rohrbruch 2.12.2022, abends | – |
| 0:07 | über 1 Mio. Liter Wasser im Gasnetz | korrekt | Cadent 16.12.2022: „over 1 million litres removed“ | – |
| 0:15 | Was, wenn bei uns das Gas knapp wird? | korrekt (Frage) | – | – |
| 0:18 grid | HEIZEN MIT GAS 56 % der Wohnungen in Deutschland | korrekt | BDEW Beheizungsstruktur 2025: 56,1 % | optional „… in Deutschland (2025)“ |
| 0:22 | Speicher Anfang Dezember: ≈ 50 % | korrekt | BNetzA 4.12.2026: 50,4 % (124,5 TWh); AGSI 5.12.: 47,95 %. Bis 9.12. eher ~46 %, „Anfang Dezember“ deckt es | – |
| 0:26–0:31 | 1 · Der Weg …, 2 · Warum die Speicher leer sind, 3 · Wer zuerst friert | präzisieren (2) | Die Speicher sind halb voll, nicht leer; im Sprechtext steht „so leer“ | `2 · Warum die Speicher so leer sind` |
| 0:33 / 0:36 | Szene nachgestellt / Gedankenexperiment | korrekt (Kennzeichnung) | – | – |
| 0:39 doc_quellen | BNetzA Lagebericht 4.12.2026; INES 10.11.2026; FNB Gas 2026; BDEW; GasSpFüllstV · EnWG · GasSV; Cadent / BBC | korrekt | alle in recherche.md belegt | optional Zeile „BR-Drs. 652/26 (Gasreserve)“ |
| 0:41 / 0:46 | Titel- und Kapitelkarten | korrekt | – | – |
| 0:54–1:07 | Druck · Fernleitung: hoher Druck · vor deinem Haus: nur ein Hauch · Druck zu niedrig: Gas gesperrt | korrekt | bis 84 bar vs. 22–100 mbar (Stadtwerke Ellwangen); Gasmangelsicherung (haustec 2022) | – |
| 1:10 flow | Druck fällt → Sicherung sperrt → Luft im Rohr → Fachmann prüft jede Anlage | präzisieren | haustec: Gas-Luft-Gemisch „kann“ entstehen; Skript: „kann Luft eindringen“ | Knoten 3: `Luft kann eindringen` |
| 1:15–1:21 | niemand darf einfach aufdrehen · Sheffield: Wasser statt Luft · in jedes einzelne Haus | korrekt | TRGI-Prüfung (haustec); Sheffield | – |
| 1:25 | Fun Fact: Erdgas ist geruchlos | korrekt | DVGW: für Laien nicht riechbar | – |
| 1:27 flip | Der Gasgeruch? → künstlich beigemischt / riecht nach Knoblauch … | präzisieren | DVGW: THT „erinnert an Knoblauch“ | `erinnert an Knoblauch – damit du ein Leck bemerkst` |
| 1:38–1:47 | knapp die Hälfte: Norwegen · Pipelines am Meeresgrund · rund ein Drittel: über Nachbarländer · Flüssiggas per Schiff | korrekt (Stand 2025) | BDEW: Norwegen knapp die Hälfte, ~1/3 über NL/BE/FR/DK, größtenteils LNG | – |
| 1:48 counter | ≈ 600.000 km, rechnerisch ≈ 15-mal um die Erde | korrekt | BMWE: ~40.000 km Fernleitung + knapp 560.000 km Verteilnetz; 600.000/40.075 = 15,0 | – |
| 1:53 / 1:56 | Sommer: Import reicht · Winter: nicht | korrekt | FNB Gas | – |
| 1:57 counter | EIN EISKALTER TAG – bis 6 TWh Gasbedarf | korrekt | FNB Gas VSB 2026; FNB/INES-Impuls Okt. 2026 | – |
| 2:02 | = 300.000 Einfamilienhäuser ein Jahr lang | präzisieren | 6 TWh / 20.000 kWh (BDEW-Musterhaus) = 300.000; Rechenwert, kein Gleichheitszeichen | `≈ 300.000 Einfamilienhäuser ein Jahr lang` |
| 2:07 bars | Bedarf 6 / Import max. 3 TWh | korrekt | FNB: Importe unter realistischen Bedingungen max. ~3 TWh/Tag | – |
| 2:11 / 2:14 | die andere Hälfte: aus dem Boden · Speicher tief unter dir | korrekt | FNB: Speicher > Hälfte an Spitzentagen | – |
| 2:16 counter | ≈ 250 TWh Platz – die größten Speicher der EU | korrekt | BDEW 247,5 TWh, BMWE „rund 250 TWh“; EU statt Europa korrekt (Ukraine größer) | – |
| 2:20 / 2:25 | Kaverne: Hohlraum im Salz · bis 500 m hoch · Fernsehturm 368 m | korrekt | BVEG „bis zu 500 Metern Höhe“; visitBerlin 368 m | – |
| 2:30 | Porenspeicher: Gas im Gestein | korrekt | FNB/INES | – |
| 2:36 grid | EIN SPEICHER ≈ 20 % aller deutschen Speicher: Rehden (2 von 10) | präzisieren (kann) | SEFE Storage: „around a fifth of the total storage capacity“; eigene Rechnung 4 Mrd. m³ ≈ 44 TWh / 247,5 ≈ 18 %. „aller Speicher“ klingt nach Anzahl | caption `des deutschen Speicherplatzes: Rehden` |
| 2:40 | Rehden · Niedersachsen | korrekt | SEFE Storage | – |
| 2:45 flip | bis 2022: Gazprom-Konzern → heute: Bund / Betreiber: SEFE | korrekt (kann präziser) | BNetzA-Treuhand: Gazprom Germania 4.4.2022 Treuhand, 14.11.2022 Bund Eigentümer der SEFE; Betreiber laut Website: SEFE Storage GmbH | sub `Betreiber: SEFE Storage` |
| 2:51 | Sommer füllen · Winter leeren | korrekt | – | – |
| 3:03 scr_handel/sommer/winter | GASHANDEL · SOMMER ↔ WINTER · Preis je Megawattstunde / SOMMER kaufen / WINTER verkaufen | korrekt | Gaspreise in €/MWh | – |
| 3:05 Tafel | NICHT DER STAAT · HÄNDLER | korrekt | BMWE (ZDFheute 21.8.2026): Wintervorsorge bei Gasunternehmen und Händlern | – |
| 3:08 flow | Sommer: billig kaufen → einlagern → Winter: teuer verkaufen | korrekt (Schema) | ZDFheute 8.9.2026 | – |
| 3:16 scr_spread_pos | „Das Geschäft (Schema)“ Sommer 20 / Winter 30 | korrekt | als Schema gekennzeichnet, ohne Einheit | – |
| 3:16 | Differenz = Gewinn | korrekt (vereinfacht) | streng: vor Speicherkosten | – |
| 3:18 flip | 2026 umgekehrt – Sommergas teurer als Wintergas | korrekt | ZDFheute 8.9.; ZfK 7.7. (INES: negativer Spread); ZfK 30.9. | – |
| 3:25 scr_spread_neg | „2026: umgekehrt (Schema)“ Sommer 30 / Winter 25 | korrekt | als Schema gekennzeichnet | – |
| 3:25 | Einlagern: oft Verlust | korrekt | INES: Beschaffungskosten oft über erzielbaren Winterpreisen; „unrentabel“. Keine Zuspitzung bei negativem Spread | – |
| 3:28 | wenig eingelagert | korrekt | – | – |
| 3:30 bars | 1. NOVEMBER 2026: Vorgabe (Schnitt) 70 / tatsächlich 61 | korrekt | BMWE: „durchschnittlich rund 70 %“ (je Anlage 80 % bzw. 45 %); INES 10.11.2026: 61 % | – |
| 3:34 Tafel | 1. NOVEMBER · 61 % STATT 70 % | korrekt | ebd. | – |
| 3:39 / 3:43 | Porenspeicher im Süden · Gestein nimmt das Gas nur langsam auf | korrekt | hib 703/2026 (Wolfersberg, Frankenthal, Inzenham-West, Breitbrunn) | – |
| 3:47/3:50 doc_haendler | „Wirtschaftsministerium, Sommer 2026“ · Befüllung der Speicher: Aufgabe der Händler (sinngemäß) · Ende September: Anweisung an SEFE | korrekt (sinngemäß gekennzeichnet), kann präziser | ZDFheute 21.8.2026, BMWE: „Die Wintervorsorge liegt grundsätzlich bei den Gasunternehmen und Händlern.“ Näher am Wortlaut wäre besser; der Titel „Sommer“ passt nicht zur Zeile „Ende September“ | Titel `Wirtschaftsministerium, August 2026`; Zeilen `Wintervorsorge:` / `Sache der Gasfirmen und Händler` (Zeile `(sinngemäß)` behalten) |
| 3:53 doc_sefe | Anweisung an SEFE, 30.9.2026 · zusätzlich einspeichern: 8 Terawattstunden · ≈ 3 % des Speicherplatzes · Frist: 15. Dezember 2026 | korrekt | ZDFheute 30.9.2026: SEFE bestätigt Anweisung, „bis zum 15. Dezember acht Terawattstunden Gas zu beschaffen und einzuspeichern“; ZfK 30.9.: „rund drei Prozent“ von 248 TWh. Genaues Datum der Anweisung nicht genannt, Bekanntgabe 30.9. | optional Titel `Anweisung an SEFE, gemeldet 30.9.2026` |
| 3:58 grid | ANWEISUNG ENDE SEPTEMBER ≈ 3 % des Speicherplatzes | korrekt | 8 / 247,5 = 3,2 % | – |
| 4:02 bars | FÜLLSTAND ANFANG DEZEMBER: 2022 96 / 2025 65 / 2026 50 | korrekt (gerundet) | 2022: 96,3 % (5.12.); 2025: 66,3 % (2.12.) bzw. 64,5–64,9 % (5.12.); 2026: 50,4 % (BNetzA 4.12.), 47,95 % (5.12.). Alle Werte liegen für 2.–5.12. in der Rundung | – (Stichtag 5.12. hieße 96/65/48) |
| 4:11 | Wer bezahlt? | korrekt | – | – |
| 4:13 flip | Gasspeicherumlage, bis Ende 2025 auf jeder Gasrechnung → seit 1. Januar 2026: weg, die Kosten trägt der Bund | korrekt (vorne kann präziser) | Bundesregierung: Umlage zum 1.1.2026 abgeschafft, Bund übernimmt Kosten. Die Umlage steckte im Gaspreis und war nicht auf jeder Rechnung einzeln ausgewiesen | front sub `bis Ende 2025 im Gaspreis` |
| 4:20 Tafel | 31. MÄRZ 2027 · FÜLLVORGABEN ENDEN | präzisieren | GasSpFüllstV § 2 und §§ 35a–h EnWG enden mit dem 31.3.2027 (BR-Drs. 652/26: keine Verlängerung). Die EU-Speicherverordnung mit dem flexiblen 90-%-Ziel gilt aber bis Ende 2027 (S&P Global 2.12.2026). „Füllvorgaben enden“ ohne Zusatz ist zu absolut | `DEUTSCHE FÜLLVORGABEN ENDEN` |
| 4:23 counter | GEPLANTE STAATLICHE RESERVE ≈ 24 TWh – rechnerisch: Bedarf von 4 eiskalten Tagen | korrekt | BR-Drs. 652/26: „gegenwärtig“ 24 TWh (nicht gesetzlich fix); 24/6 = 4 | – |
| 4:30 | für diesen Winter zu spät | korrekt | BR-Drs. 652/26: Aufbau ab Winter 2027/28 über bis zu 3 Jahre | – |
| 4:33/4:36 scr_lage | LAGE GASVERSORGUNG · stabil · Risiko einer angespannten Lage: gering | korrekt | BNetzA 4.12.2026: „stabil“, Gefahr einer angespannten Versorgung „gering“ | optional Zeile „Bundesnetzagentur, 4.12.2026“ |
| 4:33/4:36 scr_fuell | SPEICHER DEUTSCHLAND ≈ 50 % Anfang Dezember 2026 | korrekt | BNetzA 50,4 % | – |
| 4:38/4:40 scr_winterende + Einblendung | WINTERENDE · Füllstand wohl niedrig | korrekt | BNetzA: niedriger Füllstand am Winterende „wahrscheinlich“ | – |
| 4:42 / 4:48 | Also alles gut? · KAPITEL 3 Ein Februar | korrekt | – | – |
| 4:53/4:55 Tafel | GEDANKENEXPERIMENT · WINTER WIE 2010 | korrekt | INES-Referenzjahr 2010 | – |
| 4:57 doc_ines | INES – Gas-Szenarien, 10.11.2026 · Extremwinter (Temperaturen wie 2010) · Unterdeckung Januar–März 2027 · bis 6,6 TWh pro Monat · bis 1,7 TWh an einzelnen Tagen | korrekt | INES 10.11.2026 (1,7 TWh „an einzelnen Januartagen“) | – |
| 5:01–5:07 | Mitte Januar · 6:00 Uhr · strenger Frost · Millionen Heizungen gleichzeitig | korrekt (fiktiv, als Gedankenexperiment gerahmt) | – | – |
| 5:09 scr_bedarf | GASBEDARF HEUTE → 6 TWh · Import max. ≈ 3 TWh | korrekt (Szenario) | FNB Gas | – |
| 5:09 scr_fuell | SPEICHER DEUTSCHLAND ≈ 50 % Anfang Dezember 2026 | präzisieren (Kontext) | Echter Dezemberwert mitten in der fiktiven Szene „Mitte Januar“: wirkt wie ein Januar-Stand | an dieser Stelle weglassen oder neutralen Bildschirm ohne Datum zeigen |
| 5:12–5:16 | Norwegen: am Limit · Terminals: am Limit · mehr geht nicht | korrekt (Szenario) | INES: LNG im Modell voll ausgelastet (max. 0,8 TWh/Tag). Real derzeit ~46 % Auslastung, deshalb nur im Gedankenexperiment | – |
| 5:20 | Speicher: über 3 TWh pro Tag | korrekt | FNB: Januar 2026 Ausspeicherung > 3 TWh/d | – |
| 5:28 flip | Speicher = Tank? → Nein, je leerer, desto weniger Gas pro Tag | korrekt | FNB/INES-Impulspapier | – |
| 5:35 | Druck fällt · Gas fließt langsamer | korrekt | ebd. | – |
| 5:40 doc_fnb | FNB Gas / INES, Oktober 2026 · Empfehlung für den 1. Februar: Speicher noch ≈ 35 % voll · Grund: je leerer, desto weniger Gas pro Tag | korrekt | Impulspapier Okt. 2026: am 1.2. „noch zu etwa 35 % gefüllt“ | – |
| 5:43 counter | AM 1. FEBRUAR GEWÜNSCHT ≈ 35 % – wegen des Tempos, nicht der Menge | korrekt | ebd. | – |
| 5:48 | Wie schnell schmilzt der Vorrat? | korrekt | – | – |
| 5:50/5:54 Tafel | TAG 1 · 4 · 8 · 11 · 14 · UNTERGRENZE 30 % | korrekt (rechnerisch) | 50 % → 30 % = ~50 TWh; bei 3 TWh/Tag ~17, bei 3,5 TWh/Tag ~14 Tage; ab 48 % ~15 Tage. Sprechtext „rund zwei Wochen“ | – (strenger: `TAG 16`) |
| 5:58 | Januar · Februar · März: Lücke | korrekt | INES 10.11.2026 | – |
| 6:03 counter | INES · EXTREMWINTER bis 1,7 TWh fehlen an einzelnen Tagen | korrekt | ebd. | – |
| 6:08 grid | EIN EISKALTER TAG > 25 % des Bedarfs fehlen (28 von 100) | präzisieren | 1,7 / 6 = 28 % ist eigene Rechnung mit dem Spitzenbedarf; INES nennt keinen Prozentwert | caption `des Bedarfs fehlen – rechnerisch` |
| 6:12 | Was passiert dann? | korrekt | – | – |
| 6:13 map | JANUAR 2009 · Gasstreit Russland – Ukraine · Ukraine, Bulgarien | korrekt | RFE/RL 7.1.2009 | – |
| 6:19 / 6:24 | Bulgarien: abgeschnitten · Schulen geschlossen | korrekt | RFE/RL: Bulgarien schloss Schulen | – |
| 6:26 | Fabriken gedrosselt · Haushalte gekürzt | präzisieren | Fabriken: Ungarn; Haushalte: Serbien. Im Bulgarien-Bild wirkt es wie Bulgarien | `Ungarn: Fabriken · Serbien: Haushalte` |
| 6:30 stack | NOTFALLPLAN GAS: Frühwarn-, Alarm-, Notfallstufe | korrekt | BMWE/BNetzA | – |
| 6:36/6:40 scr_stufe1 | NOTFALLPLAN GAS · FRÜHWARNSTUFE · Stufe 1 von 3 | korrekt | BNetzA: seit 1.7.2025 Frühwarnstufe | – |
| 6:36 | Fun Fact: seit März 2022 ununterbrochen | präzisieren | Über dem Bildschirm „FRÜHWARNSTUFE“ liest es sich als „seit 2022 in der Frühwarnstufe“; dazwischen lag die Alarmstufe. Ununterbrochen gilt für den Notfallplan insgesamt (30.3.2022) | `Fun Fact: seit März 2022 ununterbrochen im Notfallplan` |
| 6:45/6:48 Tafel | JUNI 2022 · ALARMSTUFE · BIS JULI 2025 | präzisieren | BNetzA: Alarmstufe „seit dem 23. Juni 2022“, „seit dem 1. Juli 2025 gilt die Frühwarnstufe“, also bis 30.6.2025 | `BIS JUNI 2025` |
| 6:51 flip | Stufe 3: Notfallstufe → noch nie ausgerufen | korrekt | keine Ausrufung bekannt (Chronologie BNetzA) | optional sub `in Deutschland` |
| 6:55/6:57 scr_stufe3 / scr_stufe3b | NOTFALLPLAN GAS · NOTFALLSTUFE · Gedankenexperiment / STUFE 3 | korrekt | gekennzeichnet; 3b läuft zusammen mit „Gedankenexperiment: zum ersten Mal“ | – |
| 6:55 | Gedankenexperiment: zum ersten Mal | korrekt | – | – |
| 7:00 / 7:05 | Bonn · Bundesnetzagentur · BUNDES- LASTVERTEILER | korrekt | BNetzA-FAQ Bundeslastverteilung | – |
| 7:06 flow | knappes Gas → Bundesnetzagentur → wer bekommt noch Gas? | korrekt | RolleBNetzA.pdf | – |
| 7:10 scr_krisen + Einblendung | KRISENRAUM · rund um die Uhr · eigene Strom- und Wasserversorgung / Krisenraum · 24 Stunden · eigene Versorgung | korrekt (Stand 2022) | RolleBNetzA.pdf 30.3.2022: 24-Stunden-Betrieb, eigene Strom- und Wasserversorgung | – |
| 7:14 / 7:20 / 7:24 / 7:28 | Wer wird zuerst abgeschaltet? · Kapitel 4 · Sheffield · erst prüfen, dann Gas | korrekt | – | – |
| 7:32 | rund 200 Techniker · fast 2 Wochen | korrekt | Cadent 8.12.2022 „around 200“; 2.–15.12. | – |
| 7:37 | über 3.000 Häuser – jedes einzeln | korrekt | Cadent | – |
| 7:39 counter | ≈ 21 Mio. Haushalte am Gasnetz – 7.000-mal so viele | korrekt | BDEW: „ca. 21 Millionen Haushalte“; 21 Mio./3.000 = 7.000 (Häuser vs. Haushalte, als grober Vergleich vertretbar) | – |
| 7:45 | nicht Tage – womöglich Wochen | korrekt | haustec: „nicht binnen Tagen … sondern möglicherweise Wochen“ | – |
| 7:54 | nur ganze Leitungsstränge | korrekt | Stadtwerke Ellwangen FAQ | – |
| 7:59 stack | GESCHÜTZTE KUNDEN: Haushalte/EU-Recht · Krankenhäuser/Pflegeheime · Feuerwehr/Polizei – zuletzt abgeschaltet | korrekt | VO 2017/1938 Art. 2 Nr. 5; § 53a EnWG (BDEW); BNetzA: Industrie vor geschützten Kunden | – |
| 8:04 | Haushalte: geschützt | korrekt | ebd. | – |
| 8:09 grid | WER VERBRAUCHT DAS GAS? 60 % Industrie – sie trifft es zuerst | korrekt (Jahr fehlt) | BNetzA-Rückblick 2025: „auf den Verbrauch der Industrie entfielen 60 Prozent“. „zuerst“ deckt sich mit BNetzA (Industrie vor geschützten Kunden), feste Reihenfolge folgt in 8:14 | caption `Industrie (2025) – sie trifft es zuerst` |
| 8:14/8:17 scr_einzelfall + Einblendung | ZUTEILUNG · im Einzelfall · keine feste Reihenfolge | korrekt | BNetzA: „keine abstrakten Abschalte-Reihenfolgen“ | – |
| 8:21 | Ludwigshafen | korrekt | – | – |
| 8:26 counter | EIN EINZIGES WERK (2022) ≈ 4 % des deutschen Gases – BASF Ludwigshafen | korrekt | ICIS 27.7.2022 | – |
| 8:30 | unter 50 %: Stillstand droht | präzisieren | Aussage von 2022 (ICIS); BASF hat seitdem in Ludwigshafen gasintensive Anlagen stillgelegt, Präsens für 2026 unbelegt. Sprechtext sagt „drohte“ | `2022: unter 50 % drohte Stillstand` |
| 8:33 / 8:35 | Glas braucht enorme Hitze · ≈ 1.500 °C · Tag und Nacht | korrekt | DHZ 10.8.2022 (Saint-Gobain) | – |
| 8:39 | unkontrolliert abgekühlt: zerstört | präzisieren | Quelle: Wanne „kann“ unwiederbringlich zerstört werden; Sprechtext „kann“ | `unkontrolliert abgekühlt: womöglich zerstört` |
| 8:42 counter | BIS DIE WANNE WIEDER LÄUFT ≥ 1 Jahr – Fun Fact: so lange dauert der Neustart | korrekt | DHZ: „mindestens ein Jahr“ | – |
| 8:46–8:54 | Die Antwort · Menschen: nicht zuerst · zuerst: die Fabriken · damit der Druck nicht fällt | korrekt | BNetzA (Industrie vor geschützten Kunden) | – |
| 9:01 / 9:06 | KAPITEL 5 · UNSER FEBRUAR · GEDANKENEXPERIMENT | korrekt | – | – |
| 9:08 | normaler Winter: Gas reicht | korrekt | INES 10.11.: normal/warm gesichert | – |
| 9:13 | der Puffer: dünn wie lange nicht | korrekt | 10-Jahres-Tief Anfang Dez. (AGSI) | – |
| 9:16 doc_ines2 | INES – nächstes Update · 12. Januar 2027 · normaler oder warmer Winter: Versorgung gesichert | korrekt | INES 10.11.2026 | – |
| 9:19 / 9:21 stack | das Wetter · DREI SZENARIEN: milder Winter / Winter wie 2010 / Norwegen fällt aus | korrekt | Szenario 3: INES 90 Tage ohne norwegische Pipelines (ZfK 7.7.2026) | optional `Norwegen fällt 3 Monate aus` |
| 9:25 / 9:28 | 1 · milder Winter · Speicher: niedrig aus dem Winter | korrekt | BNetzA | – |
| 9:30 | Sommer 2027: ohne Füllvorgabe | präzisieren | Nationale Vorgaben enden 31.3.2027 (BR-Drs. 652/26). EU-Ziel (90 %, flexibel zwischen 1.10. und 1.12.) gilt laut S&P bis Ende 2027; die Kommission will es danach ersetzen | `Sommer 2027: ohne deutsche Füllvorgabe` |
| 9:35 / 9:38 | 2 · Winter wie 2010 · Notfallstufe droht · Fabriken drosseln | korrekt (Szenario) | INES; BNetzA | – |
| 9:44 | 3 · drei Monate ohne Norwegen | korrekt | ZfK 7.7.2026 (90 Tage) | – |
| 9:49 bars | GASRESERVE: Wunsch INES 78 / geplant 24 TWh | korrekt | ZfK 7.7.2026 (Resilienzreserve 78 TWh); BR-Drs. 652/26 (24 TWh) | – |
| 9:53 | geplant: knapp ein Drittel | korrekt | 24/78 = 31 % | – |
| 9:57 / 10:01 | Hast du die Heizung heruntergedreht? · Schreib es in die Kommentare | korrekt | – | – |

## Hinweise
- In `screens_008.py` sind `chart()`, `ship()` („FLUGHAFEN“, „EIGENE POSITION ?“) und `noise()` definiert, werden aber nicht aufgerufen. `ship()` stammt offenbar aus einem anderen Video. Kein Fehler im Bild, aber nicht versehentlich verwenden.
- Die Tafeltexte stehen doppelt: in `einblendungen.txt` und in `sh_008.py` (`T(...)`, z. B. Z. 101 und Z. 154). Änderungen müssen in `sh_008.py` gemacht werden, Grafik-Props (flip/grid/flow) ebenfalls dort.
- Die Dokument-Texturen tragen echte Absender (Ministerium, INES, FNB) im Titel und sind eigene Gestaltung ohne Logos. Mit „(sinngemäß)“ bzw. Quellendatum ist das vertretbar; keine Zeile ist als wörtliches Zitat formatiert.
