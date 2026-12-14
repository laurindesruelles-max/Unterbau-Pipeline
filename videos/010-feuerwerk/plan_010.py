"""Video 010 „Wer an deinem Silvester-Feuerwerk wirklich verdient“: Bild-Drehbuch (sh_010.py) → bilddrehbuch.json, shots.json (engine/stadt.py --extra feuer),
plan.json (engine/stadtcomp.py), motion-Jobs (engine/motion_ub.py). Satzzeiten aus v8/saetze.json (Parakeet-Wortzeiten).
python3 plan_009.py WORK OUTDIR [--build-motion]"""
import json, sys, os, hashlib
sys.path.insert(0, "/home/claude/unterbau-pipeline/engine"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
WORK, OUT = sys.argv[1], sys.argv[2]
os.environ["UB_WORK"] = WORK
from sets_010 import SETS
from plan_lib import *
from sh_010 import SH, Z
os.makedirs(OUT, exist_ok=True)
S = json.load(open(os.path.join(WORK, "v8/saetze.json")))
# ------------------------------------------------------------------ Zeiten
parts = {}
for i, (k, s, e, t) in enumerate(S): parts.setdefault(k, []).append(i)
dur = {}
for k, ids in parts.items():
    for j, i in enumerate(ids):
        dur[i] = (S[ids[j + 1]][1] - S[i][1]) if j + 1 < len(ids) else (S[i][2] - S[i][1] + 0.6)
order = []
CARDS = {3: ("K2", 4.5), 4: ("K3", 4.5), 5: ("K4", 4.5), 6: ("K5", 4.5)}
for k in sorted(parts):
    if k == 2: order.append(("T", 4.6, "Titelkarte")); order.append(("K1", 4.5, "Kapitel 1"))
    elif k in CARDS: order.append((CARDS[k][0], CARDS[k][1], f"Kapitel {k - 1}"))
    for i in parts[k]: order.append((i, dur[i], S[i][3]))
order[-1] = (order[-1][0], order[-1][1] + 2.0, order[-1][2])

rows = []
for key, sek, satz in order:
    if SH.get(key) == "merge":
        rows[-1][1] += sek; rows[-1][2] += " " + satz; rows[-1][3].append(key); continue
    rows.append([key, sek, satz, [key]])

# ------------------------------------------------------------------ Einstellungen erzeugen
import motion_ub as MO
MAXS = 4.4
plan, shots, dreh, t = [], [], [], 0.0
def jitter(sid, v, amt):
    h = int(hashlib.md5(sid.encode()).hexdigest()[:8], 16)
    return tuple(x + ((h >> (4 * i)) % 100 / 100 - 0.5) * amt for i, x in enumerate(v))
n = 0
for key, sek, satz, keys in rows:
    lst = SH[key]
    isg = lambda e: e["k"] == "mo" or e["anim"] == MK
    if len(lst) == 1 and sek > MAXS and isinstance(key, int) and not isg(lst[0]):
        k2 = max(2, int(sek / MAXS + 0.999)); lst = [dict(lst[0], cont=c) for c in range(k2)]
    # 2D-Grafiken bekommen mindestens 4,3 s (Zeit von der Einstellung daneben), Blender-Einstellungen teilen sich den Rest
    nmo = sum(1 for e in lst if isg(e))
    if nmo and len(lst) > nmo:
        tmo = max(4.3, sek / len(lst)); rest = max(1.0, (sek - tmo * nmo) / (len(lst) - nmo)); shares = [tmo if isg(e) else rest for e in lst]
    else:
        shares = [sek / len(lst)] * len(lst)
    for e, share in zip(lst, shares):
        sid = f"s{n:03d}"; n += 1
        zsatz = " ".join(Z.get(k, "") for k in keys if isinstance(k, int)).strip() or satz
        dreh.append({"satz": zsatz if e.get("cont", 0) == 0 else "(Fortsetzung) " + satz[:40], "sek": round(share, 2), "zeigt": e["zeigt"], "animation": e["anim"],
                     "inhalt": e["inh"], "genauigkeit": e["gen"], "neugier": e["neu"] if e.get("cont", 0) == 0 else "", "i": key if isinstance(key, int) else -1, "t0": round(t, 2)})
        c = e.get("cont", 0)
        if e["k"] == "b":
            loc, tgt, lens, A0, anc = SETS[e["set"]]
            A = {**A0, **e.get("A", {})}; B = e.get("B")
            if c > 0 and B: A = {**A, **B}; B = None
            shots.append({"id": sid, "set": e["set"], "cam": {"loc": list(loc), "tgt": list(tgt), "lens": lens}, "A": A, "B": B, "anchors": anc})
            fx = [f for f in e.get("fx", []) if not (c > 0 and f.get("type") in ("label",))]
            tilt = abs(loc[0]) < 150 and abs(loc[1]) < 150 and loc[2] > 2.5
            plan.append({"id": sid, "tilt": tilt, "dur": round(share, 3), "move": e.get("move", "push"), "trans": e.get("trans", "diff"), "t_trans": e.get("t_trans", [0.2, 0.8]),
                         "fx": fx, "anim": e["anim"], "i": key if isinstance(key, int) else -1, "keys": [k for k in keys], "set": e["set"]})
        else:
            if e["k"] == "mo":
                mk = MO.clip(e["comp"], e["props"], len=round(max(share, 2.0) + 0.3, 2)); video = os.path.join(WORK, "motion", mk + ".mp4"); ss = 0.0
            else:
                video = e["video"]; ss = e["ss"] + c * share
            plan.append({"id": sid, "video": video, "ss": round(ss, 3), "kind": "clip" if e["k"] == "cl" else "mo", "dur": round(share, 3), "fx": e.get("fx", []) if c == 0 else [],
                         "anim": e["anim"], "i": key if isinstance(key, int) else -1, "keys": keys, "set": e["k"] + ":" + os.path.basename(video)})
        t += share

# 2D-Grafiken (Motion, Modell-Karte) mindestens 4,1 s: Zeit von der Blender-/Clip-Einstellung daneben nehmen (Ton bleibt synchron)
def _isg(q): return q.get("kind") == "mo" or q["anim"] == MK
for k, q in enumerate(plan):
    need = 4.15 - q["dur"]
    if not _isg(q) or need <= 0: continue
    for j in (k + 1, k - 1, k + 2, k - 2):
        if need <= 0: break
        if 0 <= j < len(plan) and not _isg(plan[j]) and plan[j]["dur"] > 2.2:
            give = min(need, plan[j]["dur"] - 2.2); plan[j]["dur"] = round(plan[j]["dur"] - give, 3); q["dur"] = round(q["dur"] + give, 3); need -= give
            dreh[j]["sek"] = round(plan[j]["dur"], 2); dreh[k]["sek"] = round(q["dur"], 2)
    for j in (k + 2, k - 2, k + 1, k - 1):   # 009: notfalls von einer langen Grafik daneben (bleibt ≥ 4,3 s)
        if need <= 0: break
        if 0 <= j < len(plan) and _isg(plan[j]) and plan[j]["dur"] > 4.6:
            give = min(need, plan[j]["dur"] - 4.3); plan[j]["dur"] = round(plan[j]["dur"] - give, 3); q["dur"] = round(q["dur"] + give, 3); need -= give
            dreh[j]["sek"] = round(plan[j]["dur"], 2); dreh[k]["sek"] = round(q["dur"], 2)
    if q.get("kind") == "mo" and q["dur"] + 0.3 > 2.0:   # Clip-Länge an neue Dauer anpassen
        e = [x for x in MO._JOBS.items() if os.path.basename(q["video"]) == x[0] + ".mp4"]
        if e:
            kk, jb = e[0]; del MO._JOBS[kk]; nk = MO.clip(jb["comp"], jb["props"], len=round(q["dur"] + 0.3, 2)); q["video"] = os.path.join(WORK, "motion", nk + ".mp4"); q["set"] = "mo:" + nk + ".mp4"
tt = 0.0
for k, q in enumerate(plan): dreh[k]["t0"] = round(tt, 2); tt += q["dur"]
sh_by = {s["id"]: s for s in shots}
k = 0
while k < len(plan):
    if "video" in plan[k]: k += 1; continue
    j = k
    while j + 1 < len(plan) and "video" not in plan[j + 1] and plan[j + 1]["set"] == plan[k]["set"]: j += 1
    s0 = sh_by[plan[k]["id"]]
    if s0["set"] not in ("doc_nah", "doc_total", "bahnhof_tafel", "rathaus_uhr", "leitstand", "wb_label", "wb_nah", "sm_schild", "hf_container", "st_batt", "li_tisch"):
        s0["cam"]["loc"] = list(jitter(s0["id"], s0["cam"]["loc"], 0.25 if s0["cam"]["loc"][0] > 250 else 0.6))
    tot = sum(plan[q]["dur"] for q in range(k, j + 1)); acc = 0.0
    mv = plan[k]["move"]
    for q in range(k, j + 1):
        sh_by[plan[q]["id"]]["cam"] = s0["cam"]
        plan[q].update(run_k=q - k, run_len=j - k + 1, run_move=mv, run_dir=1 if (k % 2) else -1, run_u=[acc / tot, (acc + plan[q]["dur"]) / tot]); acc += plan[q]["dur"]
    k = j + 1
json.dump(shots, open(os.path.join(OUT, "shots.json"), "w"), indent=0)
json.dump(plan, open(os.path.join(OUT, "plan.json"), "w"), indent=0, ensure_ascii=False)
json.dump(dreh, open(os.path.join(OUT, "bilddrehbuch.json"), "w"), indent=1, ensure_ascii=False)
json.dump([dict(v, key=k) for k, v in MO._JOBS.items()], open(os.path.join(OUT, "motion_jobs.json"), "w"), ensure_ascii=False)
print(len(plan), "Einstellungen,", len(shots), "Blender,", len(MO._JOBS), "Motion,", round(t, 1), "s")
if "--build-motion" in sys.argv: MO.build(WORK)
