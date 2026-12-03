"""Nach Änderungen am Bild-Drehbuch: fertige Blender-Bilder per Inhalt (Kamera+Zustand) den neuen Einstellungs-IDs zuordnen,
Fehlendes löschen, damit stadt.py nur das Neue rendert. python3 remap.py ALT_shots.json NEU_shots.json RENDERDIR"""
import json, sys, os, shutil
old, new, R = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3]
key = lambda s: json.dumps([s["cam"], s.get("A", {}), s.get("B"), sorted(s.get("anchors", []))], sort_keys=True)
ok = {}
for s in old:
    if os.path.exists(f"{R}/{s['id']}.json"): ok.setdefault(key(s), s["id"])
tmp = R + "/_tmp"; os.makedirs(tmp, exist_ok=True)
for s in old:
    for suf in ("_A.png", "_B.png", ".json"):
        if os.path.exists(f"{R}/{s['id']}{suf}"): shutil.move(f"{R}/{s['id']}{suf}", f"{tmp}/{s['id']}{suf}")
neu = 0
for s in new:
    src = ok.get(key(s))
    if src:
        for suf in ("_A.png", "_B.png", ".json"):
            if os.path.exists(f"{tmp}/{src}{suf}"): shutil.copy(f"{tmp}/{src}{suf}", f"{R}/{s['id']}{suf}")
    else: neu += 1; print("neu zu rendern:", s["id"], s["set"])
shutil.rmtree(tmp); print(neu, "neu")
