# LESSONS – Unterbau (feste Regeln, Erkenntnisse, Video-Log)

> **Seit 20.11.2026 zuerst lesen:** `HANDWERK.md` (Regeln für alle Kanäle) und `EFFEKTE.md` (Handschrift und erlaubte Effekte dieses Kanals, von Laurin abgenommen). Bei Widerspruch gelten diese beiden Dateien.


Jeder Lauf liest diese Datei vor der Produktion und befolgt sie. Neue Erkenntnisse und Laurins Entscheidungen hier eintragen (mit Datum).

## Feste Regeln (Laurin)
- Videos IMMER über 8 Minuten (Ziel 8:30–10:30, 1.300–1.600 Wörter). Fertiges Video mit ffprobe prüfen; unter 8:00 nicht abgeben, sondern verlängern.
- Skript nach `SKRIPT_BIBEL.md`; vor der Freigabe prüft ein Kritiker-Agent (Agent-Tool) das Drehbuch gegen die Checkliste und jede Behauptung gegen die Quellen.
- Timing NIE schätzen: `engine/wordtimes.py` (Parakeet). Einblendungen exakt auf das Schlüsselwort.
- Mindestdauern: Bild ≥ 2 s, Einblendung ≥ 2,5 s, Kapitelkarte eigene Pause 4,5 s, Titelkarte ≥ 4 s (`python3 engine/unterbau.py <work> check`).
- Einfache Prompts sehen nach KI aus → jeder Bild-Prompt bis ins Detail (Ort, Gegenstände, Material, Lichtquelle und -richtung, Objektiv, Bildausschnitt) + Look-Block + Verbotsliste.
- Per Code erzeugte Geräusche klingen billig → nie selbst synthetisieren.
- Ohne offene Frage im Einstieg wirkt das Video langweilig (Kartenzahlung-Video).
- Shorts brauchen einen eigenen Einstieg ohne Vorwissen.
- Musik ist kanal-eigen: nie Goldsmith-/Meisterwerk-Musik verwenden (Laurin 17.11.2026).
- **Kosten wie Goldsmith/Meisterwerk (Laurin 17.11.2026):** 35–45 Credits pro Video, nie mehr als 45. KEINE KI-Videoclips (auch nicht für den Höhepunkt), KEINE neue Musik pro Video (nur assets/music; neue Tracks nur auf Laurins ausdrücklichen Wunsch), höchstens 60 KI-Bilder (Rest kostenlos über Pixabay/Public Domain), Geräusche kostenlos (gemeinsame Bibliothek → assets/sfx → Hugging Face CC0; mirelo nur letzte Wahl). Unter 45 Credits Guthaben: Laurin bitten aufzuladen und stoppen.
- **Stimme (Laurin 19.11.2026):** Julian nur noch über ElevenLabs v4 Turbo (`elevenlabs_v4_turbo`, Preset-Voice 95429266-…). Gilt für alle Kanäle: nur ElevenLabs-Stimmen, keine Higgsfield-`text2speech_v2`-Stimmen mehr (Aussprache). Eleven v4 (voll) wäre ~4,6 Credits/1.000 Zeichen (~40 pro Video) → Turbo gewählt.
- **Lebendiger Schnitt (Laurin 19.11.2026: „so langweilig“):** Standbilder mit langsamer Fahrt und 8 s pro Bild sind zu ruhig. Schnitt alle 3–5 s (seit 23.11.2026: Text/Zahl/Grafik mindestens 4 s, siehe „Lesbarkeit“ unten), animierte Grafiken (Karten, Zähler, Ablauf-Ketten), echte Pixabay-Clips, mehr Bewegung im Bild und Schnitt-Sounds.
- **Sounds vorher anhören (Laurin 19.11.2026: Grafik-Sound „Müll“):** ub_daten (Quietsch-/Piepton) und ub_klick (Kamera-Auslöser) nicht mehr verwenden. Jeden Effekt vor dem Einbau mit `earshot describe` prüfen und die Effektspur mit `earshot timeline` durchhören. Grafik kommt rein = diagram_whoosh, Zahl landet = reveal_impact_01, Text = whoosh_slow_soft leise.
  - **Klarstellung (Laurin 22.11.2026):** Piep- und Daten-Töne sind nicht grundsätzlich verboten – nur schlechte. Gesperrt sind genau diese zwei Dateien (Sperrliste in sound-bibliothek/profiles.json). Neue Daten-Töne sind erlaubt, wenn sie im earshot-/Gemini-Casting gut abschneiden.
- **Rhythmus (Laurin 17.11.2026):** alle 2 Tage ein Video wie bei Goldsmith und Meisterwerk.

## Umstellung 17.11.2026 (Laurin): GitHub statt Claude-Projekt, günstig statt Kling
- Alles liegt in diesem Repo; ein neues Video geht aus jedem Chat mit dem Skill `unterbau-video`.
- Laurin: „die Videos werden komplett animiert bei Higgsfield und kosten mega viel Geld“ → Bewegung jetzt kostenlos mit der Goldsmith-Technik (2.5D-Tiefenfahrt + Leben im Bild + Querschnitt-Effekt). Kling seit 17.11.2026 gar nicht mehr (Kosten wie die anderen Kanäle).
- Bilder mit gpt_image_2_6 Standard (0,25 Credits), nicht mehr „high“ (1,5 Credits).
- Pilot-Intro (Seekabel-Kaltstart, 75 s) als Look-Test gebaut: `videos/001-seekabel-pilot/spec.json`. Kosten 27,6 Credits (Stimme 66 s, 17 Bilder, 1 Musikstück 100 s, 4 Geräusche). Laurins Urteil: (offen).

## Technik-Erkenntnisse
- Querschnitt-Moment: Innenbild mit `medias: [{value: <job_id Oberflächenbild>, role: image_references}]` und „exactly the same camera position, framing and composition“ erzeugen; Komposition passt nicht 100 %, die Enthüllung von oben nach unten (xsection) kaschiert das.
- Parakeet erkennt zusammengezogene Sätze („Durchs All tun sie …“) – der Abgleich mit dem Skripttext (difflib) fängt das ab.
- Rendern: Pilot (75 s, 1.880 Frames) brauchte ~11 Min. mit 3 Prozessen auf 2 Kernen → ein 10-Min.-Video ≈ 1,5 h. In 3 Abschnitten parallel rendern (`--from/--to`, nohup), Fortschritt pollen, dann zusammenfügen.

## Offen / nächste Schritte
- Musik-Bibliothek: 17.11.2026 auf Laurins Wunsch 4 Tracks erzeugt (87 Credits einmalig, siehe assets/music/MUSIK.md), alle 4 von Laurin abgenommen. NICHT mehr pro Video Stücke erzeugen; je Kapitel passenden Track aus der Bibliothek wählen, Musikpausen bewusst einsetzen.
- Shorts-Pipeline als Skript ins Repo (bisher pro Video mit ffmpeg gebaut).
- Profilbild (vom YouTube-Kanal zurückgeholt) und Banner liegen seit 17.11.2026 in assets/brand/ (Banner neu, seit 17.11.2026 auf YouTube aktiv, 0 Credits: `python3 engine/banner.py assets/brand/profilbild.png assets/brand/banner.png`).

## Video-Log
| Nr. | Titel | Status | Erkenntnisse |
|---|---|---|---|
| 001 | Das Kabel am Meeresgrund, an dem dein Internet hängt | fertig + abgenommen (09.11.2026), 9:07 Min., 7 Shorts, ~215 Credits | mehr echte Bewegung statt Standbilder; Timing per Spracherkennung messen; Shorts mit eigenem Einstieg. Recherche: https://claude.ai/artifact/2YiRjq3QSPVMRZYjD9HfQV · Skript: https://claude.ai/artifact/D1k4smGrysZTUVJmhkKNDH |
| 002 | Was passiert, wenn deine Karte plötzlich nicht mehr geht | produziert (v2, 6 Shorts), Laurin: zu langweilig | daraus Kino-Stil + Skript-Bibel. Recherche: https://claude.ai/artifact/6sdhBxRn5mGdb1KuTEnWn3 · Skript: https://claude.ai/artifact/RtwMUcB9KcvoginUC1C2oP · Kino-Test-Drehbuch: https://claude.ai/artifact/1uAWKoP8jVQ7PySScZo2j2 |
| 003 | Warum dein Supermarkt nach 3 Tagen leer wäre | produziert 19.11.2026, 9:53 Min., 6 Shorts, YouTube-Entwurf für 21.11. 19:00 (wartet auf Laurins „ja“) | **44,0 Credits** (Stimme 26,4 + 2 Korrektursätze 0,5 + Shorts-Sätze 2,85 + 58 Bilder 14,5; Musik/Geräusche 0). Thema von Laurin gewählt (Nr. 2). Kritiker-Agent: 28 Änderungen; Faktencheck: Spanien-Satz korrigiert (neu eingesprochen, gleiche Länge eingepasst). Drehbuch: https://claude.ai/artifact/B5673NgjsEXn2Juv8TPSGT |
| 004 | Was wirklich passiert, wenn du 112 wählst | produziert 23.11.2026, 10:24, 6 Shorts, von Laurin freigegeben, Original-Schnitt + 14 Grafiken/Tafeln verlängert (plan_grafik.json), geplant 25.11.2026 19:00 (https://www.youtube.com/watch?v=XFm04TkThNE (Ton korrigiert 24.11.); 7jNaiufXt6w privat; Fassungen bHlYhxJx4qM und 8adkQ9326Xg = ruhiger Schnitt privat, ohne Termin) | **≈ 30 Credits** (Stimme 29,3 + 3 Thumbnail-Bilder 0,75; Bilder Blender, Clips Pixabay, Musik/Geräusche 0). Thema von Laurin gewählt (Nr. 2). Neue Notruf-Welt (engine/stadt_notruf.py), 140 Blender-Einstellungen + 45 2D-Grafiken + 11 Pixabay-Clips. Kritiker 15 Änderungen, Faktencheck 1 Fehler; Endkontrolle fand 3 Grafikfehler (Grid zählte per Modulo, Karten-Schwarm über ganz Europa) → behoben. earshot launch-grade 21/23, Gemini 8/10. Drehbuch: https://claude.ai/artifact/7QEEkQMpe9XwYhmFqT4xJ6 |
| 005 | Wer an deiner Pfandflasche verdient | produziert 26.11.2026 (geplanter Lauf Do), 11:04, 6 Shorts, von Laurin freigegeben, geplant Sa 28.11.2026 19:00: https://www.youtube.com/watch?v=MdV4uWybQWM (Tonfassung v2; alte h4qaagII1kY privat) | **≈ 32,6 Credits** (Stimme ≈ 32,3 + 1 Thumbnail-Bild 0,25; Bilder Blender, Clips Pixabay, Musik/Geräusche 0). Thema 1 per 2-h-Fallback (Laurin schrieb danach „Ja“). Neue Pfand-Welt `engine/stadt_pfand.py` (Bahnsteig, Automat mit Querschnitt, Kasse, Abfüllerei, Zählzentrum, Mehrweg, Grenzladen, Gericht, Schreibtisch-Dokument), 150 Blender-Einstellungen + 28 2D-Grafiken + 14 Pixabay-Clips. Kritiker 30 Änderungen, Faktencheck Skript 2 Fehler + 18 Präzisierungen, Faktencheck Bildschirmtexte 12 Präzisierungen (per splice nachgerendert). earshot launch-grade 23/23, Gemini 7,5/10 → Maschinen-Atmo + Sub unter Presse ergänzt. Drehbuch: https://claude.ai/artifact/5iJUgU8herFcnVY7Yg95c7 |
| 006 | Woher dein Leitungswasser wirklich kommt | produziert 30.11.2026 (geplanter Lauf Mo), 10:56, 7 Shorts, von Laurin freigegeben, geplant Mi 02.12.2026 19:00: https://www.youtube.com/watch?v=64RjYG0tF5w | **≈ 32,5 Credits** (Stimme Turbo ≈ 32 für 10.038 Zeichen + 2 Thumbnail-Bilder 0,5; Bilder Blender, Clips Pixabay, Musik/Geräusche 0). Thema 2, von Laurin gewählt (kam erst nach dem 2-h-Fallback → umgeschwenkt). Neue Wasser-Welt `engine/stadt_wasser.py` (Küche mit Hahn, Dorf mit Tankwagen, Boden-Querschnitt, Wasserwerk, Hochbehälter im Schnitt, Leitungsschnitt, Hamburg 1892, Labor, Pumpwerk mit Aggregat, Notbrunnen, Fabrik im Wald), 187 Einstellungen, 10 Pixabay-Clips. Kritiker 30 Änderungen, Faktencheck Skript 1 Fehler + 16 Präzisierungen, Bildschirmtexte 10 Korrekturen. earshot launch-grade 22/23 0 major, Gemini 8,5/10, ASR 94,7 %. **Gelernt:** (1) `stadtcomp.label()` hielt Kästen nicht im Bild und Unterzeilen standen frei auf hellem Himmel → Kasten jetzt in inneren 88 %, Unterzeile im Kasten. (2) Historische Szenen auf Anachronismen prüfen: Pixabay-Clip mit moderner Brücke stand bei Hamburg 1892 → bei Geschichte lieber Modell-Szene. (3) Turbo-Stimme ≈ 3,2 Credits/1.000 Zeichen; Higgsfield-Konto wird von anderen Kanälen parallel genutzt → Kosten per Angebot, nicht per Kontostand-Differenz rechnen. (4) Faktencheck Sprechtext und Bildschirmtexte als zwei parallele Agenten spart Zeit. Vorrat: GPS-Skript fertig in `videos/vorrat-gps` (+ `engine/stadt_gps.py`). Drehbuch: https://claude.ai/artifact/HF1dxxhsv5aF3FiwsWRPon |
| 007 | Was passiert, wenn GPS ausfällt? | produziert 03.12.2026 (geplanter Lauf Do), 10:42, 7 Shorts, von Laurin freigegeben, geplant Sa 05.12.2026 19:00: https://www.youtube.com/watch?v=3WOlikay7zA | **≈ 30 Credits** (Stimme Turbo ≈ 29,4 für 9.892 Zeichen + 1 Korrektursatz 0,1 + 2 Thumbnail-Bilder 0,5; Bilder Blender, Clips Pixabay, Musik/Geräusche 0). Thema 1 per 2-h-Fallback (Skript aus dem Vorrat). GPS-Welt `engine/stadt_gps.py`, 149 Blender-Einstellungen + 25 Motion-Grafiken + 15 Pixabay-Clips. Faktencheck neu: Sprechtext 1 veraltete Zahl (GPS-Kosten) → Satz neu eingesprochen und eingepasst; Bildschirmtexte 9 Korrekturen vor dem Schnitt. earshot launch-grade 21/23 (Stille am Ende gekürzt), Gemini 10/10, ASR 94,1 %. **Gelernt:** (1) Remotion mit concurrency 2 rendert einzelne Frames als 2x2-Kacheln (Skalierungsfehler, auch bei MO_SCALE=1) → `render.mjs` jetzt concurrency 1 (MO_CONC), Prüfung `engine/kachelcheck.py MOTIONDIR` vor dem Schnitt. (2) Nach Drehbuch-Änderungen fertige Blender-Bilder per Inhalt umhängen: `engine/remap.py alt_shots.json neu_shots.json render` (nur Neues rendern). (3) Pixabay-Suche liefert auch Grafik-Animationen (z. B. „cell tower“ = Icon-Animation) und Anachronismen (Segelschiff) → jeden Clip im Kontaktbogen ansehen, bevor er ins Drehbuch kommt. (4) Kamera in einem Objekt (dein_haus im Rettungswagen) = Schwarzbild → Vorschau aller Kameras bleibt Pflicht. (5) bildcheck meldet bei der dunklen Unterbau-Welt viele Sprung-Schnitt-Fehlalarme (Histogramm ähnlich) → Stellen ansehen und in qa.md begründen. Drehbuch: https://claude.ai/artifact/Acryc1C6TgQKvuGkDYtPvY |
| Pilot | Seekabel-Kaltstart im neuen Look (ohne Kling) | 17.11.2026 Look-Test | siehe oben |

## Ton & Musik mit audiokit (Laurin 18.11.2026)
Problem: Soundeffekte oft unpassend/billig, Musik zu gleichförmig – Laurin schaut die eigenen Videos nicht zu Ende. vidIQ-Auswertung 18.11.: größter Absprung in den ersten ~30 s; Musik läuft 1,5–3 Min. gleich durch, kein Spannungsaufbau vor Enthüllungen; Passagen von 25–60 s ohne neuen Reiz.
- `setup.sh` lädt audiokit (Repo sound-mediathek) nach /home/claude/audiokit. Die Engine nutzt es automatisch und schreibt `ton_bericht.txt` – Bericht in qa.md übernehmen.
- Sounds werden vor dem Mischen aufgeräumt: gleiche Lautheit, Einblendungs-Sounds nicht im Dauerfeuer, max. 2 Sounds gleichzeitig, keine Endlos-Schleifen, defekte Dateien fliegen raus. Geräusche zu sichtbarer Bewegung bleiben.
- Musik nach Spannungskurve: Wechsel der Stelle/des Tracks spätestens alle ~60–80 s, Anschwellen vor Enthüllungen/Zahlen, Bogen pro Kapitel, Pegel automatisch unter der Stimme. Weiterhin nur die eigene Musik-Bibliothek, keine neuen Tracks.
- Im Skript Enthüllungen klar formulieren (Zahl, „aber“, „doch“, Frage → Antwort): daraus baut die Spannungskurve.
- Bericht meldet Lücken > 22 s ohne neuen Reiz → dort Bild/Effekt/Schnitt ergänzen, bevor gerendert wird.

## Hook-Regeln (Laurin 19.11.2026 – gilt ab dem nächsten Video)
Grundlage: Auswertung erfolgreicher Ausreißer-Videos in allen 5 Nischen (vidIQ), Hook-Studie mit über 4.000 Hooks aus Videos mit über 1 Mio. Aufrufen, Aprilynne Alters Intro-Formel. Es gibt keinen einzelnen besten Hook-Typ – aber alle erfolgreichen Hooks haben diesen Aufbau:
1. **Thema in 0–5 s gesagt UND gezeigt** – genau das, was Titel und Thumbnail versprechen; das Thumbnail-Motiv ist im ersten Bild zu sehen. Kein Datum, kein Logo, keine Vorrede als erster Satz.
2. **Offene Frage / Rätsel spätestens bei 10–15 s.** Die Antwort kommt frühestens im letzten Drittel.
3. **Konkretes Versprechen vor Hook-Ende** (was man am Ende weiß, wie viele Punkte, wer dahintersteckt).
4. **Bestes Material zuerst:** die stärkste Animation / das stärkste Bild gehört in den Hook.
5. **Kurz:** Hook-Länge siehe Kanal-Regel unten. Kontext erst danach, nicht vorne stapeln.
6. **Rehook:** Jedes Kapitel endet mit einer neuen offenen Frage.

**Prüfung vor dem Rendern** (in qa.md eintragen): Sekunde, ab der das Thema klar ist (≤ 5), Sekunde der offenen Frage (≤ 15), Versprechen ja/nein, Hook-Länge (Wörter ÷ 2,4 = Sekunden).
**Nach 48 h:** Retention bei 30 s per vidIQ (audience_retention) ins Video-Log. Ziel ≥ 70 %. Unter 50 % → beim nächsten Video den Alternativ-Typ unten nehmen.
**Unterbau-Hook:** Die Hook-Formel der SKRIPT_BIBEL.md bleibt verbindlich (Kaltstart, Neugier-Lücke, Selbstbezug, kein Erwartungsbruch). Ergänzung: Das Rätsel steht im ersten Satz und ist ohne Vorwissen verständlich (Vorbild: „Jede Minute zuckt das Stromnetz.“). **Länge bis zur Titelkarte ≤ 45 s.**

## Sound-Bibliothek aus Laurins Sammlung (19.11.2026)
- setup.sh lädt `bibliothek/unterbau/` (NUR die Effekte dieses Kanals) + `bibliothek/gemeinsam/` (Foley, Atmos, Waffen) nach /home/claude/sfx-bibliothek/bibliothek. Liste: `bibliothek/unterbau/LISTE.md` im Repo sound-mediathek.
- **Reihenfolge bei der Sound-Wahl:** 1. eigene assets/sfx (abgenommen) → 2. Bibliothek (`import bibliothek as BIB; BIB.pick("unterbau", "whoosh", seed=<video-ordner>)`, `BIB.suche("auto")`) → 3. Hugging Face/SFXMint nur, wenn nichts passt.
- `seed` = Video-Ordner: so wechseln die Sounds von Video zu Video, ohne dass es zufällig klingt. Alle Bibliotheks-Sounds sind geprüft (audit.py), Memes/geschützte/kommerzielle Sounds sind aussortiert.
- Nie Effekte aus fremden Kanal-Ordnern nehmen; `reserve/` nur nach Rückfrage bei Laurin.

## Erkenntnisse Video 003 (19.11.2026)
- Kosten real: Julian ≈ 3 Credits pro 1.000 Zeichen (8.750 Zeichen = 26,4). Mit 58 Bildern und 6 Shorts liegt ein 10-Min.-Video bei ~44 Credits – mehr Bilder oder neu eingesprochene Kapitel sprengen die Grenze. Shorts-Sätze kurz halten (~2,9 Credits für 12 Sätze).
- Higgsfield-Guthaben wird von mehreren Kanälen geteilt: am 19.11. gingen parallel 65 Credits für Musik eines anderen Laufs ab. Vor großen Schritten `balance` + `transactions` prüfen.
- gpt_image_2_6 liefert 1344×752; mit „gentle vignette“ malt es oft einen dunklen, abgerundeten Bildrand → alle Bilder vor dem Rendern 3 % beschneiden und auf 1920×1080 skalieren (in script.md beschrieben). Rate-Limit: höchstens 8 Bilder pro Batch.
- Einzelne Sätze nachträglich korrigieren, ohne neu zu rendern: neuen Satz einsprechen, in die alte Lücke mit Stille einpassen (gleiche Länge), Wortzeiten neu, `dur` der alten words-Datei behalten, Ton neu mischen, mit dem fertigen Bild neu muxen.
- Spracherkennung am fertigen Ton fand „Deutschland häldöl“ (verschluckt) → Satz umformuliert („lagert Erdöl“). Verbindungen wie „hält Erdöl“ vermeiden.
- Rendern: 3 Abschnitte parallel auf 2 Kernen ≈ 45–57 Min. für 9:53. `--to` über das Ende hinaus rendert Leerlauf → beim Zusammenfügen mit `-t <Länge>` kappen.
- Neues Werkzeug `engine/shorts.py` (Shorts aus dem fertigen Video: neuer Einstieg/Schluss, Wortzeit-Untertitel, Blur-Hintergrund, Schlusskarte).
- mcp.vidiq.com ist vom Sandbox-Proxy gesperrt → Thumbnail erst per Higgsfield `media_upload` hochladen und die öffentliche URL an `vidiq_upload_image` geben.
- Pixabay-Schlüssel war nicht verfügbar → alles über KI-Bilder (58) gelöst.

## Ohren (19.11.2026, Laurin: „du hast keine Ohren … weit entfernt von Netflix“)
- **Referenzprofil:** `assets/doku_profil.json` = earshot-Profil aus fern (NATO), Simplicissimus (Kanzler, Nord Stream) und Netflix „Our Planet“ (je 10 Min., nur gemessen, nicht verwendet). Pflicht vor jeder Abgabe: `earshot critique <video> --profile assets/doku_profil.json` → Ziel „launch-grade“, 0 major.
- **Gemini hört mit:** `GEMINI_API_KEY=… earshot llm <datei> --yes-upload [--prompt …]` (Schlüssel nur zur Laufzeit; kostenlose Stufe = nur Flash-Modelle, Pro ist gesperrt). Gemini hört 16 kbps mono: Sub-Bass und Stereo hört es nicht, Zischlaute der Stimme hält es für „Glockenspiel“. Die Gesamtnote ist hart und schwankt (fern bekommt auch 5/10) → Gemini für **Casting** (Kandidaten vergleichen) und Fundstellen nutzen, das Profil für die Messung.
- **Sound-Casting mit Gemini (19.11.):** Grafik kommt rein = `ub_whoosh` (PREMIUM), Alternative `whoosh_slow_soft` (PREMIUM); Zahl/Enthüllung landet = `sub_drop` oder `ub_hit` (PREMIUM); Zähler = `tick`-Folge wie Goldsmith (PREMIUM). CHEAP: transform_grow/morph, data_countup_long, click_mouse_soft-Folge, ub_drop als Zahl-Sound, cinematic_boom_01.
- **Musik:** Gemini einzeln: ub_kaltstart_meer 9/10 („wie Max Richter, passt zu fern/Simplicissimus“), ub_spannung_aufbau 6–7.5, ub_system_puls = Akustikgitarre/Folk, passt nicht zu Technik-Spannung → nur noch für ruhige Momente.
- **Mix-Fehler gefunden und behoben:** audiokit-Musik wechselte alle 60–80 s Track/Stelle mit 19 Stopps/Min. (Profis 4–8) → neuer Modus `music: {"mode": "kapitel"}` (ein Stück pro Kapitel, Musik trägt unter Kapitelkarten +7 dB, Anschwellen vor Enthüllungen, Stopps nur bewusst). Einstufiges `loudnorm` quetschte die Dynamik → `master()`: EQ (Sub, 2,5 kHz, Präsenz), lineare Verstärkung + Spitzenbegrenzer (−3 dBFS, sonst AAC-Überschwinger). Bewusste Höhepunkte als `hits` (werden vom Aufräumen nicht leiser gemacht).
- Ergebnis Vorschau 003: earshot-Profilvergleich 17/23 → **22/23 (launch-grade, 0 major)**.

## Erzähl-Bausteine + echte Clips nach Wissenswert-Vorbild (Laurin 22.11.2026, gilt ab dem nächsten Video)
Referenz: Wissenswert „Wie eine Spionin den größten CEO der Welt ruinierte“ (372 Tsd. Aufrufe in 2 Tagen). Laurin: „hat richtig Spaß gemacht, viele echte Clips“ – echte Clips und Fun-Facts sollen auch bei Unterbau rein.
- **Echte Clips: mindestens 1 pro Minute**, schnell geschnitten (2–4 s), immer in der Unterbau-Welt eingebettet: Bildschirme im Modell-Leitstand, Übergang Miniatur → echter Clip → zurück in die Miniatur (Match-Cut auf gleiche Bewegung), Split-Screen Modell/Realität. Quellen nur Pixabay (`engine/stock.py`, ohne Marken/Logos) und Public Domain/Wikimedia (`engine/sources.py`). Nie Nachrichten- oder fremde YouTube-Ausschnitte. Lizenz je Clip in `qa.md`.
- **Fun-Facts:** alle 2–3 Min. ein überraschendes, belegtes Detail zum System (Zahl, Kuriosität, Herkunft eines Namens) – als kurze Einblendung mit Zähler/Grafik.
- **Kaltstart als Szene mit Datum + Ort** („Es ist der 3. März 2021, 6:40 Uhr, Hafen von …“), dann Eskalationstreppe (3–4 Stufen, jede größer) und ein 3-teiliges Versprechen.
- **Rahmen:** Das erste Bild des Videos kommt am Ende verändert zurück.
- **Schluss mit 3 Szenarien** (was passiert, wenn …) + Kommentar-Frage.

- **2D-Motion-Graphics (23.11.2026):** Laurin will das Handwerk der ANOM-Stilprobe (viel 2D-Animation, Bildwechsel alle 2–4 s) in jedem Kanal – als Erweiterung im eigenen Stil, nichts überschreiben; Unterschied nicht nur in Farben, sondern auch in Symbolen und Formen. Bisheriges (echte Fakten mit Quelle, Effekt-Katalog, Sounds) bleibt.

## Erkenntnisse Video 004 (23.11.2026)
- **Hintergrundprozesse sterben, wenn der Zug endet.** Rendern (Blender, Remotion, Compositing) nur starten, wenn der Zug bis zum Ende weiterläuft (Fortschritt mit sleep-Schleifen abfragen), nicht per send_later „später nachsehen“. stadt.py/MO.build setzen an fertigen Dateien wieder an.
- Rechenzeit auf 2 Kernen: Blender 1280×720, 8 Samples, ohne Tiefen-EXR (`--nodepth`, 2,5D ist abgeschafft) ≈ 30–40 s je Einstellung; Remotion-Grafik mit `MO_SCALE=0.75` (1440×810) ≈ 1–3 Min. je Clip; Compositing ≈ 2 Einstellungen/Min. je Prozess. Gesamt für 10 Min. ≈ 4 h. Nicht Blender und Remotion gleichzeitig laufen lassen, wenn es eilt.
- Nachbesserung ohne alles neu zu rendern: `engine/splice.py` ersetzt einzelne Einstellungen bildgenau im fertigen Bild-Video (Ton bleibt synchron).
- motion2d: `grid` zählte markierte Kacheln per Modulo (`hot`) → neues Prop `count` (die ersten n Kacheln sind „betroffen“ = dunkel); `prefix` wird jetzt angezeigt; Karten-Schwarm mit `swarmIn` nur innerhalb eines Landes (Punkte im Landesumriss). Im Unterbau-Look ist „betroffen“ = dunkel: für „jeder Zehnte überlebt“ 45 von 50 dunkel.
- Bildschirm-Texte zählen zum Faktencheck: separaten Agenten auf die Liste aller Einblendungen/Grafik-Props ansetzen (einblendungen.txt), nicht nur aufs Skript.
- Sound-Casting 23.11. (Gemini): Freizeichen dialing_tone_europe PREMIUM, Martinshorn german_ambulance_passes_by PREMIUM, Rolltor (Garuda1982, CC BY) PREMIUM, Text-Einblendung whoosh_slow_soft PREMIUM; phone_ring, german_ambulance_2 und digital_denied diesmal CHEAP.
- Vorschau-Kamera aller Schauplätze (480×270, 4 Samples, 31 Sets ≈ 2 Min.) vor dem großen Rendern spart Neurender (Leitstelle außen stand im Gebäude).

## Lesbarkeit – Grafiken brauchen Lesezeit, der Takt bleibt (Laurin 23.11.2026, gilt für alle Kanäle)
Laurin zu 004: „Manchmal kamen zu viele Animationen hintereinander bzw. zu kurz, man konnte nicht hinterherkommen mit dem, was da stand.“ Gemessen: Median 2,7 s je Einstellung, 66 Einstellungen mit Text unter 3 s, Fallblatt-Tafeln teils 1,2 s.
- Regel (HANDWERK.md): Text/Zahl/Datum/Grafik mindestens 4 s, jede andere Einstellung mindestens 2,5 s, höchstens eine Einblendung gleichzeitig. Nicht jeder Satz bekommt ein eigenes Bild; eine Zahl darf vor dem Satz erscheinen; Grafiken halten am Ende.
- engine/bilddrehbuch.py meldet: 2D-Grafik unter 4 s, Tafel unter 2,4 s. Schnitt-Takt Unterbau wieder min. 15 Ereignisse/Min, max. 4,5 s ohne Ereignis (Grafiken bis 7,5 s).
- Schon beim Bild-Drehbuch planen: einer 2D-Grafik 4 s geben (Satz davor oder danach mit dazunehmen); nie zwei kurze 2D-Grafiken direkt hintereinander.
- Nachschneiden ohne Ton-Verschiebung: `python3 engine/ruhig.py plan.json plan_ruhig.json` (fasst zusammen, übernimmt Texte weichender Einstellungen als Einblendung), dann stadtcomp mit plan_ruhig.json; ton_004.py nimmt Satzzeiten aus plan.json und Bild-Ereignisse aus plan_ruhig.json. 004 neu geschnitten: 221 → 133 Einstellungen, Median 4,5 s.
- **Korrektur (Laurin, nach dem ruhigen Neuschnitt): „Davor war das Video wesentlich besser, nur 2–3 Folien oder Animationen waren zu schnell – meist 2D-animierte Sequenzen.“** Der Rundum-Neuschnitt (ruhig.py, alles ≥ 4 s, 133 Einstellungen) war zu viel: Er nahm dem Video den Takt. Richtig ist: Original-Schnitt behalten und gezielt nur 2D-Grafiken auf ≥ 4 s und Fallblatt-Tafeln auf ≥ 2,4 s verlängern (`engine/grafik_zeit.py`, Zeit von der Blender-Einstellung daneben), dann `engine/splice2.py` (alte Bilder wiederverwenden, nur verlängerte neu rendern). 004: 14 Stellen verlängert, Rest unverändert. ruhig.py nur noch, wenn Laurin ausdrücklich einen ruhigeren Schnitt will.
- Achtung beim Übernehmen von Texten auf 2D-Grafiken: die Grafik hat oft schon oben eine eigene Überschrift. Übernommene Einblendung auf einer Grafik nur, wenn oben frei ist – sonst weglassen (004: 4 Stellen von Hand entfernt, z. B. „1 · 2 · 3“ über dem Handy, „Kassel“ hinter „Sache der 16 Länder“). Immer Standbilder der Grafik-Einstellungen mit Einblendung ansehen.

## Ton: Musik zu laut, zu viele Whooshes (Laurin 24.11.2026, gilt für alle Kanäle)
Laurin zu Unterbau 004: „Manchmal kommt dieses Whoosh-Geräusch zu oft“ und „Die Musik wird stellenweise viel zu laut, wie bei 2:20“. Gemessen: 116 Whooshes in 10:24 (11/min, 42 mal unter 3 s Abstand); Musik unter Sprache im Mittel nur 7 dB unter der Stimme, bei 2:20 nur 4,6 dB (Kapitel-Stück lauter als die anderen), am Höhepunkt 9:05 sogar 5,7 dB ÜBER der Stimme.
- Fix (ton_004.py): jedes Kapitel-Stück auf −20 dBFS normalisiert; Decke: unter Sprache Musik ≥ 16 dB unter der Stimme (gleitend gemessen, 0,4 s); Whooshes: je Grafik nur der erste, Kamerafahrt-Whoosh weg, ≥ 6 s Abstand, Vorrang Grafik-Start vor Einblendung → 55 statt 116.
- earshot danach: launch-grade; Hinweis „lauteste 3 s nur 1,9 LU über Durchschnitt“ bewusst hingenommen (Laurin will keine lauten Musikspitzen über der Stimme).
- Achtung Rechenzeit: gleitende Mittel über ganze Tonspuren nie mit np.convolve(..., ones(k)) bei großem k (hing > 10 min), sondern cumsum.

## Erkenntnisse Video 005 (26.11.2026)
- **Zusatz-Welten generisch:** `stadt.py --extra <name>` lädt jetzt jedes `engine/stadt_<name>.py` (build/state). Neue Welt pro Thema im Menschen-Maßstab bei eigenem x-Bereich (Pfand: x=2000–2800). Vorschau aller Kameras (480×270, 4 Samples, 41 Sets ≈ 2 Min.) fand 6 Kameras in Wänden/Figuren – immer vorher machen.
- **Figuren nicht in Kamerawege stellen:** Eine verschobene Figur stand später genau in einer Kamera (Schwarzbild) → nach jeder Welt-Änderung Vorschau erneut.
- **Modell-Karte zählt für bilddrehbuch.py als 2D-Grafik (≥ 4 s)** – Karten-Einstellungen nicht automatisch teilen; in plan_005.py behandelt `isg()` Motion und Karten gleich.
- **Bildschirmtexte faktenchecken lohnt sich:** 12 Präzisierungen (Quelle/Jahr an Balken, „rechnerisch“, „sinngemäß“, „Stand Mai 2026“). splice.py tauscht nur die betroffenen Einstellungen (15 Stück ≈ 15 Min.); splice nie parallel zu einem zweiten splice auf dieselbe Datei starten.
- **YouTube-Beschreibung: Grenze sind 5.000 BYTES, nicht Zeichen** (Umlaute/Gedankenstriche zählen doppelt) → vor dem Entwurf `len(text.encode())` prüfen.
- **Sound-Casting 26.11. (Gemini):** Piep `retail_scanner_1` PREMIUM, `digital_denied` als Text-Sound CHEAP, `whoosh_slow_soft` PREMIUM, `crushing_plastic_bottles` PREMIUM, `banknote_counter` PREMIUM, `amb_factory` PREMIUM; Münze/Glas/Zug nur OK.
- **bildcheck-Fehlalarme:** Eine Einblendung, die über einem ruhigen Clip erscheint, meldet „Sprung-Schnitt“ (Frames prüfen, in qa.md als Fehlalarm begründen).
- **Länge:** 1.506 Wörter → 10:32 Sprechzeit + Karten = 11:04. Für 9:30–10:30 eher 1.350–1.450 Wörter.

## Musik pumpte am Anfang (Laurin 27.11.2026 zu 005: „ganz schlimm, dass die Musik am Anfang so komisch laut leise laut leise wird“)
- Ursache 1: Die Decke „Musik ≥ 16 dB unter der Stimme“ folgte der Stimm-Hüllkurve (0,4 s) → in jeder Sprechpause sprang die Musik hoch. Ursache 2: `ub_kaltstart_meer` hat eigene 4-s-Wellen und steigt in 50 s um ~15 dB.
- Fix (ton_005.py, gilt ab jetzt): Pausen < 2,5 s zählen als Sprache (Musik bleibt auf EINEM Pegel), Bezug = mittlerer Stimmpegel, Musikpegel 4 s geglättet, Rampen 1,5 s; jedes Kapitel-Stück vorher mit einem Pegel-Glätter (±10 dB, 2-s-Fenster) eingeebnet. Keine Musikpause im Kaltstart.
- Prüfen: Gemini-Frage „Schwankt die Musik laut-leise (Pumpen)?“ – alte Fassung: PUMPT (6 Stellen), neue: RUHIG; Musik je 1-s-Fenster nur noch ±1,5 dB. earshot weiter launch-grade 23/23.

### Geplantes Video ersetzen (005)
- `vidiq_social_post_draft_update` mit replaceScheduled scheitert, wenn YouTube den Termin behält („kept its video's publish time“). Weg: alte Fassung per `vidiq_update_video` auf privat, dann neuen Entwurf mit neuer uploadId anlegen und veröffentlichen.
