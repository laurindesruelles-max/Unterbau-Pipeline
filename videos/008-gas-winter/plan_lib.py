"""Bausteine für das Bild-Drehbuch (aus plan_006.py). WORK aus Umgebungsvariable UB_WORK."""
import os
WORK = os.environ.get("UB_WORK", "/home/claude/unterbau-work")
V = WORK + "/vid/"; SC = WORK + "/scr/"
DH, CD, LA, QS, TF, MK, ZW, LW, BW = "Dein Haus", "Countdown in der Welt", "Lichter gehen aus", "Querschnitt", "Tilt-Shift-Flug", "Modell-Karte", "Zahl in der Welt", "Leben in der Welt", "Bildschirm in der Welt"
RL, WS = "Regale leeren sich", "Warenstrom"
FZ, AK2, LR, HB, WK, AD = "Fallblatt-Zahl (`motion` counter)", "Ablauf-Kette 2D (`motion` flow)", "Lichter-aus-Raster (`motion` grid)", "Häuserzeilen-Balken (`motion` bars)", "Warenstrom-Karte (`motion` map)", "Anzeigetafel dreht sich (`motion` flip)"
NP, MR, NK, TN, SZ, RF, LT, MW = "Netz-Puls", "Menschen reagieren", "Netzwerk-Karte", "Tag-Nacht-Zeitraffer", "Steuerzentrale", "Rückflug zum Anfang", "Lagerbestand-Turm", "Modellbahn-Warenstrom"
FR = "Fluss in Rohren"

def b(st, zeigt, anim, gen="exakt", inh=("geschehen",), neu="", **kw): return dict(k="b", set=st, zeigt=zeigt, anim=anim, gen=gen, inh=list(inh), neu=neu, **kw)
def mo(comp, props, zeigt, anim, gen="exakt", inh=("zahl",), neu="", **kw): return dict(k="mo", comp=comp, props=props, zeigt=zeigt, anim=anim, gen=gen, inh=list(inh), neu=neu, **kw)
def cl(f, zeigt, ss=0.0, gen="exakt", inh=("geschehen",), neu="", **kw): return dict(k="cl", video=V + f, ss=ss, zeigt=zeigt, anim=BW, gen=gen, inh=list(inh), neu=neu, **kw)
def LB(text, anchor=None, sub=None, t0=0.15): d = {"type": "label", "text": text, "t0": t0}; d.update({"anchor": anchor} if anchor else {"pos": (800, 90)}); d.update({"sub": sub} if sub else {}); return d
def T(*texts, anchor="tafel", **kw): return {"type": "tafel", "anchor": anchor, "texts": list(texts), **kw}
def SCR(img=None, anchor="w_doc", video=None, ss=0.0): return {"type": "screen", "anchor": anchor, **({"video": video, "ss": ss} if video else {"img": SC + img})}
def CLK(a, b_, anchor="uhr", t0=0.05, tl=0.8): return {"type": "clock", "anchor": anchor, "from": a, "to": b_, "t0": t0, "tl": tl}
GREY = {"type": "grey", "amount": 0.85, "t0": 0}
def DOTS(path, n=12, sp=0.05, r=5): return {"type": "dots", "path": path, "n": n, "speed": sp, "r": r}
BLINK = {"type": "blink", "anchors": ["lf"]}
