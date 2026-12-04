# Prüfbericht – 007-gps-ausfall (2026-12-03)

## 1. Technik (automatisch, engine/qa.py)
- [x] OK: Länge 10:42 (Minimum 8:00)
- [x] OK: Bild 1920x1080
- [x] OK: Tonspur vorhanden
- [x] OK: Lautheit -15.1 LUFS (Ziel -14 ±2,5)
- [x] OK: Spitzenpegel -2.6 dBFS (max. −0,5)
- [x] OK: Schwarzbilder mitten im Video: keine
- [x] OK: Standbild-Stellen (≥4 s ohne Bewegung): 0 
- [x] OK: Dateigröße 1183 MB (Info – Upload-Kopie muss < 299 MB sein)
- [x] Kontaktbogen `qa_frames.jpg` angesehen: Tippfehler in Einblendungen, abgeschnittener Text, Bildfehler, Ton synchron (Stichproben)

## 2. Fakten (unabhängiger Faktencheck durch separaten Agenten)
Tabelle: Aussage im Skript | Quelle (Link) | Stimmt? (ja / teilweise / nein / unbelegt) | Korrektur
- [x] Jede Zahl, jedes Datum, jeder Name, jedes Zitat geprüft (faktencheck_007.md: Sprechtext 0 falsch, 1 veraltete Kostenzahl → Satz neu eingesprochen „Bezahlt wird es von den US-Steuerzahlern.“; faktencheck_bildschirm_007.md: 1 falsch + 8 ungenau → alle 9 vor dem Schnitt korrigiert)

## 3. Recht (keine Rechtsberatung – Sorgfaltsprüfung)
- [x] Äußerungsrecht: Tatsachen nur mit Beleg; Vorwürfe/laufende Verfahren als „Vorwurf“/„laut …“; Urteile korrekt (Gericht, Jahr); Meinung als Meinung erkennbar; keine Beleidigung, keine Spekulation über Privates
- [x] Personen: keine echten Fotos, keine realistischen KI-Gesichter realer Personen, keine Privatpersonen identifizierbar
- [x] Marken: keine Logos/Markenzeichen im Bild oder Thumbnail; Markennamen nur beschreibend; Hinweis „not affiliated/endorsed“ in der Beschreibung
- [x] Titel und Thumbnail versprechen nichts, was das Video nicht belegt (kein irreführender Vorwurf)

## 4. Lizenzen (Protokoll)
| Material | Quelle | Lizenz |
|---|---|---|
| Sprecherstimme | ElevenLabs v4 Turbo über Higgsfield (Julian) | Higgsfield-Abo (kommerzielle Nutzung laut Plan) |
| KI-Bilder / Thumbnail | Higgsfield gpt_image | Higgsfield-Abo |
| Musik | assets/music (ElevenLabs über Higgsfield) | Higgsfield-Abo |
| Geräusche | assets/sfx (SOUNDS.md) – SFXMint | CC0 |
| Geräusche | assets/sfx (SOUNDS.md) – Unterbau-eigene Effekte (CC0 / Higgsfield mirelo) | Herkunft je Sound in SOUNDS.md |
| 3D-Welt | eigene Blender-Modellwelt (engine/stadt_gps.py) | eigen |
| Geräusche | sound-bibliothek: paper_flip, plane_cabin, fire_electric_hum_39, amb_night (CC0); noiseburst.wav von theplax (CC BY, Nennung in der Beschreibung) | CC0 / CC BY |
| Echte Clips | Pixabay-Videos 242, 255761, 204169, 5377, 37713, 129409, 14900, 58013, 23759, 2165, 250774, 4511, 6056, 40154, 10339, 1110 – ohne Marken/Logos geprüft (Kontaktbogen) | Pixabay Content License |
| Schriften | Anton, Special Elite, Playfair Display, Inter | SIL OFL / Apache |
- [x] Kein fremdes Material (Filmausschnitte, Fotos, Musik) außer den oben gelisteten Quellen

## 5. YouTube
- [ ] (Laurin) Realistisch wirkende KI-Bilder echter Orte/Ereignisse → beim Upload „Veränderte oder synthetische Inhalte: Ja“ setzen (Laurin im Studio, falls die API es nicht kann)
- [x] Beschreibung: Quellenliste, Kapitel, Marken-Hinweis; keine < oder > Zeichen
- [x] Werbefreundlich: keine Gewaltbilder, keine Schimpfwörter, keine reißerischen Schock-Thumbnails mit Verletzungen

## 6. Ton (doku-ohren)
- earshot critique: **launch-grade, 21/23, 0 critical, 1 major** (0,35 s Stille am Ende) → behoben durch Kürzen auf 10:42,0; minor: Mitten 1–4 kHz leicht zurückgenommen (wie bei 006, hingenommen)
- Gemini (gemini-3-flash-preview) hört die ersten 2 Min.: Musik RUHIG (kein Pumpen), Stimme immer klar, keine billigen Sounds, keine Löcher > 2 s, 10/10
- Casting neu: noiseburst (Funkrauschen) PREMIUM, plane_cabin OK (leise als Atmo), airplane_interior_rumble CHEAP → nicht verwendet
- Whooshes: 68 (vorher 147) in 10:42 ≈ 6,4/min, Abstand ≥ 6 s
- Upload-Kopie: −14,2 LUFS, Spitze −1,5 dBFS, 273 MB

## 7. Spracherkennung am fertigen Ton
- Parakeet gegen Skript: **94,1 %** (Zahlen als Ziffern zählen als Abweichung); auffällig nur Verschleifungen („Europa wollte unabhängig“ → „wollig“, schon in der Rohaufnahme), kein falsches Wort

## 8. Bild (engine/bildcheck.py)
- 30 „Sprung-Schnitt“-Meldungen geprüft: alles **Fehlalarme** – dunkle, aber verschiedene Motive (Tafel → Atomuhr, Grafik → Rathausuhr, Tafel → Flugzeug), Bildrauschen-Clip (Jamming) flimmert, Kompass-Clip mit einblendendem Text (Bilder in qa_sprung.jpg)
- Warnungen „dunkel/unscharf“ 605–642 s: Schlusskarte und Fensterblick-Clip, gewollt
- Motion-Grafiken: Remotion renderte mit concurrency 2 einzelne Frames als 2x2-Kacheln → mit MO_CONC=1 neu, `kachelcheck.py` = 0 defekt
- Bild-Drehbuch (engine/bilddrehbuch.py): 0 Fehler, 192 Einstellungen, 17,9 Ereignisse/min; 25 Motion-Clips, 15 echte Clips

## Ergebnis: TECHNIK OK · Fakten/Recht/Lizenzen abgehakt · von Laurin freigegeben (04.12.), geplant 05.12. 19:00: https://www.youtube.com/watch?v=3WOlikay7zA
