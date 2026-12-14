# Prüfbericht – 010-feuerwerk (2026-12-14)

## 1. Technik (automatisch, engine/qa.py)
- [x] OK: Länge 11:21 (Minimum 8:00)
- [x] OK: Bild 1920x1080
- [x] OK: Tonspur vorhanden
- [x] OK: Lautheit -15.0 LUFS (Ziel -14 ±2,5)
- [x] OK: Spitzenpegel -2.6 dBFS (max. −0,5)
- [x] OK: Schwarzbilder mitten im Video: keine
- [x] OK: Standbild-Stellen (≥4 s ohne Bewegung): 0 
- [x] OK: Dateigröße 932 MB (Info – Upload-Kopie muss < 299 MB sein)
- [ ] Kontaktbogen `qa_frames.jpg` angesehen: Tippfehler in Einblendungen, abgeschnittener Text, Bildfehler, Ton synchron (Stichproben)

## 2. Fakten (unabhängiger Faktencheck durch separaten Agenten)
Tabelle: Aussage im Skript | Quelle (Link) | Stimmt? (ja / teilweise / nein / unbelegt) | Korrektur
- [ ] Jede Zahl, jedes Datum, jeder Name, jedes Zitat geprüft; alles mit „nein“/„unbelegt“ wurde geändert oder gestrichen

## 3. Recht (keine Rechtsberatung – Sorgfaltsprüfung)
- [ ] Äußerungsrecht: Tatsachen nur mit Beleg; Vorwürfe/laufende Verfahren als „Vorwurf“/„laut …“; Urteile korrekt (Gericht, Jahr); Meinung als Meinung erkennbar; keine Beleidigung, keine Spekulation über Privates
- [ ] Personen: keine echten Fotos, keine realistischen KI-Gesichter realer Personen, keine Privatpersonen identifizierbar
- [ ] Marken: keine Logos/Markenzeichen im Bild oder Thumbnail; Markennamen nur beschreibend; Hinweis „not affiliated/endorsed“ in der Beschreibung
- [ ] Titel und Thumbnail versprechen nichts, was das Video nicht belegt (kein irreführender Vorwurf)

## 4. Lizenzen (Protokoll)
| Material | Quelle | Lizenz |
|---|---|---|
| Sprecherstimme | Higgsfield (Preset-Stimme) | Higgsfield-Abo (kommerzielle Nutzung laut Plan) |
| KI-Bilder / Thumbnail | Higgsfield gpt_image | Higgsfield-Abo |
| Musik | assets/music (ElevenLabs über Higgsfield) | Higgsfield-Abo |
| Geräusche | assets/sfx (SOUNDS.md) – SFXMint | CC0 |
| Geräusche | assets/sfx (SOUNDS.md) – Unterbau-eigene Effekte (CC0 / Higgsfield mirelo) | Herkunft je Sound in SOUNDS.md |
| 3D-Texturen/Modelle | Poly Haven | CC0 |
| Schriften | Anton, Special Elite, Playfair Display, Inter | SIL OFL / Apache |
- [ ] Kein fremdes Material (Filmausschnitte, Fotos, Musik) außer den oben gelisteten Quellen

## 5. YouTube
- [ ] Realistisch wirkende KI-Bilder echter Orte/Ereignisse → beim Upload „Veränderte oder synthetische Inhalte: Ja“ setzen (Laurin im Studio, falls die API es nicht kann)
- [ ] Beschreibung: Quellenliste, Kapitel, Marken-Hinweis; keine < oder > Zeichen
- [ ] Werbefreundlich: keine Gewaltbilder, keine Schimpfwörter, keine reißerischen Schock-Thumbnails mit Verletzungen

## Ergebnis: TECHNIK OK · Fakten/Recht/Lizenzen: oben abhaken, erst dann Laurin zur Freigabe schicken

---
## Ausgefüllt 14.12.2026 (Claude)

### Technik + Bild
- [x] Kontaktbogen `qa_frames.jpg` angesehen. Gefunden und behoben: Schild-Text über der Palette lief über den Bildrand (Text in die Mitte, 5 Einstellungen per splice neu), Schwarzbild 480 s (Pixabay-Clip 6587 begann schwarz → Startpunkt 9 s), Container im Hafen hinter einem Kranbein (Container versetzt, 3 Einstellungen neu gerendert), Supermarkt-Boden zu dunkel (zusätzliches Licht, 21 Einstellungen neu gerendert).
- bildcheck.py: 4 „Fehler“, geprüft: 221 s Enschede Feuerwehr → Lager (zwei Kameras am selben Ort) jetzt mit Überblendung (xfade); 92,8 s Batterie-Querschnitt → Feuerwerks-Clip und 343,4 s Zähler → Raster = verschiedene Motive mit ähnlichem dunklem Histogramm (Fehlalarm, bekannt aus 005/007); „karte_de/st_morgen zweimal“ = Planzuordnung verschoben, Folgen sind nicht hintereinander (Fehlalarm). Dunkel-Warnungen = Nachtwelt.
- Motion-Clips: kachelcheck 0 defekt; Balken-Einheiten „Mio. €“ brachen um → Einheit in die Überschrift.
- Länge 11:21 (≥ 8:00 ✔), 202 Einstellungen, 17,8 Bild-Ereignisse/Min, bilddrehbuch.py 0 Fehler.

### Ton (doku-ohren)
- Casting Gemini (gemini-3-flash-preview, 14.12.): Explosion boom_drop_medium PREMIUM (explosionbombblastdistantmuffl OK, boom_drop_strong CHEAP „wie ein Schuss“); Feuerwerk-Atmo whistlingrocketsbox PREMIUM, fireworks_2009_distant OK, fireworks_crackle_a CHEAP; Zündschnur match_sizzle_03 PREMIUM. Martinshorn: kein deutsches in CC0/CC BY gefunden → keine Sirene. Text-Sound digital_denied (PREMIUM 10.12.).
- Gemini-Durchhören Anfang/Mitte/Höhepunkt: 6–7/10 (hart, wie bei Referenzen). Umgesetzt: Ticks nur noch beim Fallblatt-Zähler (414 → 281 Effekte), Whooshes −6 dB und ≥ 8 s Abstand (79 → 35), Text-Sound seltener (≥ 9 s) und leiser, Grafik-Effekte leiser, Musik-Präsenz −4 dB bei 3 kHz, Musikpause nach „37 Menschen sterben“, Explosionen mit Sub-Drop unterlegt, Höhepunkt-Atmo fernes Feuerwerk (fireworks_2009_distant, CC BY matucha → Beschreibung). „Ducking pumpt“ meldet Gemini bei jedem Unterbau-Video; Musik bleibt auf einem Pegel-Plateau (Pausen < 4 s zählen als Sprache).
- earshot critique gegen doku_profil.json: **launch-grade, 22/23, 0 critical, 0 major**. Lautheit Master −15,0 LUFS / TP −2,6 dB; Upload-Kopie loudnorm −14 LUFS / −1,5 dB.
- Spracherkennung am fertigen Ton (Parakeet): 93,0 % Wort-Treffer; alle Abweichungen sind Zahlen als Ziffern (192, 98 %, 2016 …) oder Namen (Liuyang, Weco → „Weko“, Comet → „Komet“, Enschede). Kein verschlucktes Wort gefunden.

### Fakten
- [x] Sprechtext: Kritiker-Agent (kritik.md) + unabhängiger Faktencheck (faktencheck.md): 3 Fehler (4. statt 5. Mai, 37 statt 26 Tote, 2×) + 18 Präzisierungen vor dem Einsprechen eingearbeitet.
- [x] Bildschirmtexte: separater Agent (faktencheck_bildschirm.md): 2 Fehler (Gesetzeszitat § 22 1. SprengV wörtlich korrigiert) + 21 Präzisierungen eingearbeitet (splice, 27 Einstellungen). Daraus auch 1 Sprechsatz neu eingesprochen: „Im besten Jahr …“ → „Zuletzt blieb jeder achte Euro als Gewinn.“ (bestes Jahr nicht belegt).
- Liuyang-Totenzahl am 14.12. erneut geprüft: 37 Tote bestätigt (China Daily 08.05.2026, AP/Anadolu); Explosion 4. Mai, erste Meldungen nannten 26.

### Recht
- [x] Keine echten Personen in Szenen, Modellfiguren ohne Gesicht; Pixabay-Clips ohne erkennbare Gesichter (Kehrmaschine 31509: Passanten klein von hinten).
- [x] Firmennamen (Weco, Comet) nur beschreibend mit Quelle, Firmenangaben als „nach eigenen Angaben“; keine Logos; Hinweis „Keine Verbindung zu genannten Firmen“ in der Beschreibung.
- [x] Politisches Thema (Böllerverbot) ausgewogen: beide Umfragen mit Auftraggeber, Argument der Union, Forderung der Branche; keine Wertung des Kanals.
- [x] Nachstellung gekennzeichnet („Die Szenen mit unserer Batterie sind nachgestellt“, Einblendung bei 0:38); erfundenes Beispiel-Etikett als „BEISPIEL-ETIKETT (erfunden)“ beschriftet.
- [x] Keine Anleitung zu gefährlichem Tun (keine Mengen/Rezepturen, nur Grundbestandteile Schwarzpulver).
- [x] KI-Kennzeichnung: YouTube „Veränderte oder synthetische Inhalte“ = ja (KI-Stimme, KI-Thumbnail); Hinweis in der Beschreibung.

### Lizenzen (dieses Video)
| Material | Quelle | Lizenz |
|---|---|---|
| Stimme Julian | Higgsfield ElevenLabs v4 Turbo | Higgsfield-Abo |
| Thumbnail-Motive (2) | Higgsfield gpt_image_2_6 | Higgsfield-Abo |
| 3D-Welt, Grafiken, Dokument-Texturen | selbst gebaut (Blender, Remotion, PIL) | eigen |
| Musik | assets/music (Unterbau-Bibliothek) | Higgsfield-Abo |
| Pixabay-Videos | 691, 365, 1346, 32052, 129181, 7012, 264433, 41865, 53822, 6587, 326677, 8872, 554, 31509, 7122, 134017 | Pixabay Content License (keine Marken/Logos im Bild geprüft) |
| Aussortiert | 59757 (Grafik-/KI-Look), 23759/41865-Flaggen-Kontext nicht genutzt | – |
| Geräusche | boom_drop_medium, whistlingrocketsbox, match_sizzle_03, digital_denied, tick, paper_flip, sub_drop, ub_* (Sound-Bibliothek) | CC0 |
| Geräusch | fireworks_2009_distant.wav von matucha (freesound 115546) | CC BY → Beschreibung |
