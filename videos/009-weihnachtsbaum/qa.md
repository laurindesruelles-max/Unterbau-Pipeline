# QA 009 – Wer an deinem Weihnachtsbaum wirklich verdient (10.12.2026)

| Prüfung | Ergebnis |
| --- | --- |
| Länge | 10:48 (≥ 8:00 ✔) – Stimme 10:16, 1.518 Wörter |
| engine/qa.py | alles OK: 1920×1080, −15,1 LUFS (Upload-Kopie −14 LUFS, Spitze −1,5 dB), keine Schwarzbilder, 0 Standbild-Stellen |
| bildcheck.py | 23 „Fehler“, alle geprüft: 21 × Sprung-Schnitt-Fehlalarm innerhalb desselben Pixabay-Clips (Fortsetzung eines Clips über zwei Sätze, z. B. 221 s Hirsche, 439 s Schneewald) oder beim Einblenden einer Bauchbinde über ruhigem Bild (bekannt aus 005/007); 1 × „pl_arbeiter zweimal“ = gleiche Plantage in anderem Wachstumsjahr (Zeitsprung Jahr 4 → Jahr 8, gewollt); 1 × 487,8 s Baumschule total → nah (echter Schnitt am selben Ort, bewusst gelassen – Maßstabswechsel total → Detail). Dunkel-Warnungen = Nachtwelt. Kontaktbogen qa_frames.jpg angesehen. |
| Bild-Drehbuch | engine/bilddrehbuch.py: 0 Fehler, 193 Einstellungen, 17,9 Ereignisse/Min |
| Motion | 30 Motion-Grafiken (Pflicht ≥ 8 ✔), kachelcheck 0 defekt |
| Echte Clips | 17 Clip-Einstellungen aus 12 Pixabay-Videos (≥ 1/Min ✔) |
| Spracherkennung | 91,9 % Wort-Übereinstimmung am fertigen Ton (Ziffern statt Zahlwörter zählen als Abweichung, z. B. „2019“, „66“); erstes Wort jedes Teils vollständig. Parakeet hört „acht von zehn“ als „8 von 1“ auch nach leiseren Effekten – Gemini hört die Stelle klar („acht von zehn Samen ist klar und deutlich“). Höhepunkt „ein Zwanzigtausendstel“: nach Verschieben des Sub-Drops in die Musikpause wie in der Rohspur erkannt. |
| earshot (Endmix) | launch-grade, 22/23 im Profil, 0 major; minor: Mitten 1–3 kHz etwas zurück (wie 008) |
| Gemini | erste 2 Min. 8/10 (Stimme überall verständlich; Kaltstart-Pumpen → Musik bis zur Titelkarte auf einem Pegel), Höhepunkt ab 8:00 9/10 („Musikpause + tiefer Treffer wirkt stark“) |
| Faktencheck Sprechtext | Agent: 0 falsch, 22 Präzisierungen (Zeitformen 2019, Schätzungen als Schätzung, Szenarien im Konjunktiv, Fair-Trees-Reihenfolge, „dänische Samen wohl vielfach aus Georgien“) – alle vor dem Einsprechen umgesetzt (faktencheck.md). Rest: „Fast zwei von drei Bäumen“ (BUND 14/23 = 61 %) bleibt im Ton, Bildschirm zeigt „14 von 23 · rund 6 von 10“. |
| Faktencheck Bildschirmtexte | Agent: 2 falsch (Statistik-Quelle Guardian → National Geographic 2017), 16 Präzisierungen – alle vor dem Schnitt umgesetzt (faktencheck_bildschirm.md) |
| Kritiker-Agent | kritik.md: Hook 120 → 105 Wörter, Hauptfrage bei 0:13, Antwort ins letzte Drittel verschoben, Fun-Fact-Lücke geschlossen, unbelegter Vergleich ersetzt |
| Nachbesserung | Preisschild-Textur war spiegelverkehrt projiziert → Texturen gespiegelt, 5 Einstellungen per splice.py ersetzt |

## Sound-Casting (Gemini, 10.12.2026)
| Rolle | Sound | Urteil |
| --- | --- | --- |
| Ast bricht | stylized_bone_crack_01 | PREMIUM (branch_or_stick_snapping: CHEAP) |
| Verkaufsstand-Atmo | amb_market | PREMIUM (crowd_hushed: CHEAP) |
| Kaminfeuer | gentle_fire_crackling_01 | PREMIUM (amb_fire: CHEAP) |
| Lkw ins Tal | car_gravel | PREMIUM (car_on_gravel_01: CHEAP) |
| Text-Einblendung | digital_denied (leise) | PREMIUM (whoosh_slow_soft OK, diagram_whoosh als Text-Sound CHEAP) |
Kapitel-Sound ub_hit (Unterbau-exklusiv). ub_klick/ub_daten nicht verwendet. Wind-Atmos (Freesound) als „rauschen“ aussortiert, deshalb keine Wald-Atmo.

## Lizenzen
- Pixabay Content License (keine Marken/Logos): 144223, 178262, 90564, 6949, 10177, 66872, 89769, 3565, 11053, 116918, 7328, 34141. Aussortiert: 20133 (Ladenschilder/Marken), 118593 (Kettensägen-Marke), 179453/187728/143314 (Grafik-/KI-Look), 21841 (Laubbaum-Sämlinge, falsche Art).
- Geräusche: CC0 aus der Sound-Bibliothek.
- Musik: eigene Unterbau-Bibliothek (ub_kaltstart_meer, ub_ausfall_dunkel, ub_system_puls, ub_spannung_aufbau, ub_aufloesung_weit).
- Karte: Natural Earth (Public Domain), Georgien/Armenien/Aserbaidschan neu in assets/geo/europa.json.
- Bilder: Blender-Modellwelt (engine/stadt_baum.py) + eigene Motion-Grafiken; KI nur für 2 Thumbnail-Motive.

## Rechts-Checkliste (KANAL.md)
- [x] KI-Kennzeichnung in der Beschreibung (Stimme, Thumbnail-Motiv); YouTube-Schalter „Veränderte oder synthetische Inhalte“ – vidIQ-Entwurf hat kein Feld → Laurin bitte im YouTube Studio setzen
- [x] „Kletterszene nachgestellt“ in Ton und Einblendung (0:00 und Kapitel 4)
- [x] Keine Namen von Verunglückten, keine Gesichter (Modellfiguren), keine fremden Logos; Discounter ohne Namen
- [x] Eigene Rechnung (Pflücker-Anteil) und Schätzungen in Ton, Bild und Beschreibung gekennzeichnet; Szenarien im Konjunktiv
- [x] Quellen in der Beschreibung, < 5.000 Bytes (4.849)
- [x] Keine Werbung, keine Infrastruktur-Schwachstellen

## Kosten
Stimme ElevenLabs v4 Turbo (6 Teile, 9.851 Zeichen) 30,0 Credits · 2 Thumbnail-Motive 1,5 (0,75 je Bild) → **31,5 Credits** (Ziel 35–45, Grenze 45 ✔). Bilder/Clips/Musik/Geräusche 0. vidIQ: Themen-Recherche 55 vidIQ-Credits (eigenes Konto).
