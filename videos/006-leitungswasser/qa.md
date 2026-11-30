# Prüfbericht – 006-leitungswasser (30.11.2026)

## 1. Technik (engine/qa.py, ffprobe)
- [x] Länge **10:56** (Minimum 8:00), Sprechzeit 10:24
- [x] 1920x1080, Tonspur, −14,8 LUFS, Spitze −2,8 dBFS (Upload-Kopie: loudnorm −14 LUFS / TP −1,5)
- [x] keine Schwarzbilder, keine Standbilder ≥ 4 s
- [x] Kontaktbogen `qa_frames.jpg` angesehen → 2 Fehler gefunden und behoben: Einblendung „Berlin: normalerweise ohne Chlor“ am rechten Rand abgeschnitten, Unterzeilen auf hellem Tageshimmel unlesbar. Engine-Fix in `stadtcomp.label()` (Kasten bleibt in den inneren 88 %, Unterzeile im Kasten), 28 Einstellungen per splice neu.
- [x] Bild-Drehbuch (`engine/bilddrehbuch.py`): 0 Fehler, 187 Einstellungen, 17,1 Bild-Ereignisse/Min
- [x] `engine/bildcheck.py`: 2 Meldungen „Sprung-Schnitt“ (69,8 s Regen-Clip → Boden-Querschnitt; 388,6 s Fabrik → Tafel „Grünheide“) – Frames angesehen: **Fehlalarme**, jeweils völlig andere Schauplätze (dunkle Histogramme ähnlich). Warnungen am Ende = bewusste Abblende der Schlusskarte.
- [x] Anachronismus entfernt: Hamburg 1892 zeigte einen modernen Brücken-Clip (Pixabay 3138) → ersetzt durch graue Modell-Szene (splice).
- [x] Spracherkennung am fertigen Ton (Parakeet): 94,7 % Übereinstimmung. Abweichungen („fast 10 Jahre“, „für 1 Tage“) per Gemini am Ausschnitt geprüft: Julian sagt deutlich „hundert“ / „zehn“, nichts verdeckt → Erkennungsfehler. Effekte unter Sprache trotzdem −6 dB (ton_006.py).

## 2. Ton (Skill doku-ohren)
- Sound-Casting Gemini (gemini-3-flash-preview): faucet_01 PREMIUM, water_pour_10 PREMIUM, air_hiss_01 PREMIUM (trockener Hahn), plane_cabin PREMIUM (Notstromaggregat/Wasserwerk-Brummen); water_swirl_36 und river_ambience_05 nur OK → nicht verwendet; ambience_rain_03 CHEAP → nicht verwendet. Text-Einblendung whoosh_slow_soft (PREMIUM seit 23.11.), Kapitel ub_hit.
- earshot critique (Profil fern/Simplicissimus/Our Planet): 1. Mix launch-grade 21/23 mit 1 major (0,4 s Stille am Ende) → Ende gekürzt → **launch-grade 22/23, 0 major**.
- Gemini hört die ersten 2 Minuten: 8,5/10, Stimme immer klar, Musik pumpt nicht. Fundstelle: Balken-Whoosh 1:02–1:10 „britzelig“ → diagram_whoosh in Grafiken halbiert. Wunsch nach Hitze-Atmo im Kaltstart: kein passender Sound in der Bibliothek, offen.
- 57 Whooshes in 10:56 (≈ 5,2/Min), Musik ≥ 16 dB unter der Stimme (Decke wie 005, kein Pumpen).

## 3. Fakten
- Kritiker-Agent (Skript-Bibel): 30 Änderungen (Hook 103 Wörter, Frage bei ≈ 10 s, Antwort nur einmal, Tesla-Block, Kaltehofe-Wendepunkt, Vergleiche).
- Faktencheck Sprechtext (faktencheck.md): 1 Fehler (EU-Konzessionsrichtlinie: „kurz darauf“ → „noch während gesammelt wird“) + 16 Präzisierungen.
- Faktencheck Bildschirmtexte (faktencheck_bildschirm.md, separater Agent): 10 Korrekturen, u. a. Wasserverluste „Deutschland 2022 · 6,5 %“ statt Stichprobenwert 2024, „Berliner Wassertisch“ statt „Unser Wasser“, EU-Zusage 21.06.2013.
- Vor Upload erneut prüfen: nichts Gerichtliches im Video.

## 4. Recht (keine Rechtsberatung – Sorgfaltsprüfung)
- [x] Keine Namen Beschuldigter/Verurteilter. Brandanschlag Berlin ohne Täterzuschreibung.
- [x] Unternehmen nur beschreibend (Tesla als Fakt mit Quelle, Tesla-Angabe gekennzeichnet), keine Logos im Bild (Fabrik ohne Schrift), Pixabay-Clips ohne Marken geprüft (Clip mit Autos/Marken verworfen).
- [x] Keine Gesichter (Modellfiguren; Thumbnail B: Menschen nur winzig von hinten/fern, ohne erkennbare Gesichter).
- [x] Szene nachgestellt (Ton + Einblendung am Anfang).
- [x] KI-Kennzeichnung: Beschreibung + beim Upload „Veränderte oder synthetische Inhalte: Ja“ (YouTube-Studio).
- [x] Keine Anleitung zu Schwachstellen der Wasserversorgung.

## 5. Lizenzen
| Material | Quelle | Lizenz |
|---|---|---|
| Stimme | Higgsfield ElevenLabs v4 Turbo (Preset Julian) | Higgsfield-Abo |
| 3D-Welt | eigene Blender-Szenen (engine/stadt.py + stadt_notruf.py + stadt_wasser.py) | eigen |
| 2D-Grafiken | engine/motion2d (Remotion), Karten Natural Earth / world-atlas | eigen / Public Domain |
| Thumbnails | Higgsfield gpt_image_2_6 (2 Bilder) + engine/thumbnail.py | Higgsfield-Abo |
| Musik | assets/music (Unterbau-Bibliothek) | Higgsfield-Abo |
| Geräusche | sound-bibliothek: faucet_01, water_pour_10, air_hiss_01, plane_cabin, amb_night, sub_drop, tick, paper_flip, ub_hit, ub_riser, whoosh_slow_soft, diagram_whoosh, reveal_impact_01, fire_electric_hum_39 | CC0 / eigen |
| Pixabay-Videos | 7012, 17013, 203928, 190323, 95, 2805, 6772, 37471, 208788, 14324 | Pixabay Content License (ohne Marken/Logos geprüft) |

## Kosten
Stimme ≈ 32 Credits (10.038 Zeichen, Turbo ≈ 3,2/1.000) + 2 Thumbnail-Bilder 0,5 = **≈ 32,5 Credits** (Bilder Blender, Clips Pixabay, Musik/Geräusche 0). Guthaben fiel in dieser Zeit von 1.856,23 auf 1.790,23 – die Differenz über 32,5 stammt von parallelen Läufen anderer Kanäle (geteiltes Konto).
