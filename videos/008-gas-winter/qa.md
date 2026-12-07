# QA 008 – Was passiert, wenn Deutschland im Winter das Gas ausgeht? (07.12.2026)

| Prüfung | Ergebnis |
| --- | --- |
| Länge | 10:21,8 (≥ 8:00 ✔) – Stimme 9:48, 1.396 Wörter |
| engine/qa.py | alles OK: 1920×1080, −15,1 LUFS (Upload-Kopie −14,1 LUFS, Spitze −1,5 dB), keine Schwarzbilder, 0 Standbild-Stellen |
| bildcheck.py | OK, 0 Fehler, 129 Unschärfe-Warnungen: Makro-Clip Raureif (0:11–0:14, gewollt flache Schärfentiefe), dunkle Modellwelt-Einstellungen (Histogramm-Fehlalarme wie bei 007) – Kontaktbogen qa_frames.jpg angesehen |
| Bild-Drehbuch | engine/bilddrehbuch.py: 0 Fehler, 186 Einstellungen, 17,9 Ereignisse/Min |
| Motion | 31 Motion-Grafiken (Pflicht ≥ 8 ✔), kachelcheck 0 defekt |
| Echte Clips | 17 Clip-Einstellungen aus 14 Pixabay-Videos (≥ 1/Min ✔) |
| Spracherkennung | 95,8 % Übereinstimmung (Ziffern statt Zahlwörter zählen als Abweichung); erstes Wort jedes Teils vollständig |
| earshot (Endmix) | launch-grade, 22/23 im Profil, 0 major (vorher 1 major: 0,4 s Stille am Ende → gekürzt); minor: Mitten 1–3 kHz etwas zurück |
| Gemini (erste 2 Min.) | 8,5/10; Hinweise umgesetzt: Ducking ruhiger (Pausen bis 4 s, Rampen 2,5 s), Türklingel mit Raumhall, Text-Ton tiefpassgefiltert |
| Faktencheck Sprechtext | Agent: 3 Fehler korrigiert (Frost-Datum, „größte Speicher Europas“ → EU, INES-Reserve-Szenario), 6 Präzisierungen (faktencheck.md) |
| Faktencheck Bildschirmtexte | Agent: 0 falsch, 12 Präzisierungen umgesetzt (faktencheck_bildschirm.md) |
| Kritiker-Agent | Fassung 2 (kritik.md): Hook 159 → 105 Wörter, Hauptfrage bei 14 s, 5 zu starke Formulierungen entschärft |

## Sound-Casting (Gemini, 07.12.2026)
| Rolle | Sound | Urteil |
| --- | --- | --- |
| Türklingel | door_bell (+ Raumhall) | PREMIUM (door_doorbell_01, doorbell_ringing_mid: CHEAP; doorbell2: OK) |
| Wasserrohrbruch | fast_running_water_mp3 (Percy Duke, CC BY) | PREMIUM (faucet_01 OK) |
| Heizung zündet | backlog_adapt_fire_burning (kurz) | PREMIUM (als Ofen-Atmo CHEAP → nicht als Atmo) |
| Text-Einblendung | digital_denied (Tiefpass 2,8 kHz) | PREMIUM (whoosh_slow_soft OK) |
| Fabrik-Atmo | amb_factory | PREMIUM |
| Wind | horror_wind_whisper_04 / cave_ambience_01 | uneindeutig → nicht verwendet |
Kapitel-Sound ub_hit (Unterbau-exklusiv). ub_klick/ub_daten nicht verwendet.

## Lizenzen
- Pixabay Content License (keine Marken/Logos, Clip mit „HEEREMA“-Schriftzug aussortiert): 307226, 63970, 11016, 378035, 37009, 7544, 15277, 102076, 350123, 98389, 51919, 3612, 141582, 42014 (+ Kandidaten nicht verwendet: 11945, 12213, 28444, 7338, 43629, 112514).
- Freesound: „Fast Running Water.MP3“ von Percy Duke, CC BY (Nennung in der Beschreibung); übrige Geräusche CC0 aus der Sound-Bibliothek.
- Musik: eigene Unterbau-Bibliothek (ub_kaltstart_meer, ub_system_puls, ub_ausfall_dunkel, ub_spannung_aufbau, ub_aufloesung_weit).
- Bilder: Blender-Modellwelt (engine/stadt_gas.py) + eigene Motion-Grafiken; KI nur für 2 Thumbnail-Motive.

## Rechts-Checkliste (KANAL.md)
- [x] KI-Kennzeichnung: in der Beschreibung (Stimme, Thumbnail-Motive); YouTube-Schalter „Veränderte oder synthetische Inhalte“ – vidIQ-Entwurf hat kein Feld dafür → Laurin bitte im YouTube Studio setzen
- [x] „Szene nachgestellt“ (Sheffield) und „Gedankenexperiment“ (Februar) in Ton und Einblendung
- [x] Keine fremden Logos/Marken, keine Gesichter (Modellfiguren), keine Nachrichten-/YouTube-Ausschnitte
- [x] Keine Vorwürfe ohne Quelle; Ministeriums-Aussage als „sinngemäß“
- [x] Keine konkreten Schwachstellen kritischer Infrastruktur (nur öffentlich bekannte Systemzusammenhänge, keine Orte von Schiebern o. Ä.)
- [x] Quellen in der Beschreibung, < 5.000 Bytes (4.502)
- [x] Keine Werbung

## Kosten
Stimme ElevenLabs v4 Turbo: 11.362 Zeichen ≈ 35,5 Credits · 2 Thumbnail-Motive 0,5 · Bilder/Clips/Musik/Geräusche 0 → **≈ 36 Credits** (Ziel 35–45 ✔). vidIQ: Themen-Recherche ≈ 60 vidIQ-Credits (separates Konto).
