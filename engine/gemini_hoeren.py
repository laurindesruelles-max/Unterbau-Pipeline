"""Gemini hört zu (direkter API-Aufruf, Stand 14.12.2026 zuverlässiger als `earshot llm`): Audio/Video inline an generateContent.
Schlüssel NUR zur Laufzeit: GEMINI_API_KEY=… python3 engine/gemini_hoeren.py datei.mp3 "Frage"   (Modelle: 3-flash-preview → 3.8 → 3.5;
bei 503 einfach in einer Schleife mit Pause wiederholen, z. B. 8 Versuche à 60 s).
Casting-Datei bauen: python3 engine/gemini_hoeren.py --casting out.mp3 STIMME.mp3 MUSIK.mp3 a.wav@0.6 b.wav@0.5 c.wav@0.5
(Varianten bei 0,5 s / 8,5 s / 16,5 s über Stimme + leise Musik; höchstens 3–4 je Datei, siehe LESSONS 008)."""
import sys, os, json, base64, subprocess, urllib.request
import numpy as np
SR = 44100

def load(p):
    return np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]), np.float32).copy()

def casting(out, voice, music, cands, voice_ss=0.0):
    n = int((len(cands) * 8 + 2) * SR)
    v = load(voice)[int(voice_ss * SR):][:n]; v = np.pad(v, (0, max(0, n - len(v))))
    m = load(music)[:n]; m = np.pad(m, (0, max(0, n - len(m)))); m = m / (np.sqrt(np.mean(m ** 2)) + 1e-9) * 10 ** (-30 / 20)
    b = v * 0.8 + m
    for i, c in enumerate(cands):
        f, g = (c.split("@") + ["0.5"])[:2]; a = load(f)[:int(7 * SR)]; a = a / (np.abs(a).max() + 1e-9) * float(g)
        j = int((i * 8 + 0.5) * SR); b[j:j + len(a)] += a[:n - j]
    b = b / np.abs(b).max() * 0.9
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "128k", out], input=b.astype(np.float32).tobytes(), check=True)

def ask(f, prompt):
    mime = "audio/mp3" if f.endswith(".mp3") else "video/mp4"
    body = {"contents": [{"parts": [{"inline_data": {"mime_type": mime, "data": base64.b64encode(open(f, "rb").read()).decode()}}, {"text": prompt}]}]}
    for m in ("gemini-3-flash-preview", "gemini-3.8-flash", "gemini-3.5-flash"):
        try:
            req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={os.environ['GEMINI_API_KEY']}",
                                         data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
            r = json.load(urllib.request.urlopen(req, timeout=180)); return m + "\n" + r["candidates"][0]["content"]["parts"][0]["text"]
        except Exception as e:
            print("ERR", m, e, file=sys.stderr)
    return None

if __name__ == "__main__":
    if sys.argv[1] == "--casting": casting(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5:])
    else:
        r = ask(sys.argv[1], sys.argv[2]); print(r or "keine Antwort (503?) – später erneut")
