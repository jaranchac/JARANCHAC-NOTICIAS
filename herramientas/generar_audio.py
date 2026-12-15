#!/usr/bin/env python3
"""Genera el audio (voz de ElevenLabs) del TITULAR de cada nota y de los saludos de Chac.

Lee docs/noticias.json y guarda mp3 en docs/audio/, mas docs/audio/index.json.
La llave NUNCA va en el codigo: se lee de las variables de entorno
ELEVENLABS_API_KEY y ELEVENLABS_VOICE_ID (secretos de GitHub Actions).
Si faltan, no hace nada (el sitio usa la voz del navegador como respaldo).
"""
import hashlib, json, os, re, sys, time, urllib.error, urllib.request

KEY = os.environ.get("ELEVENLABS_API_KEY", "").strip()
VOICE = os.environ.get("ELEVENLABS_VOICE_ID", "").strip()
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(RAIZ, "docs")
AUDIO = os.path.join(DOCS, "audio")
MAX_NUEVOS = 30  # tope de audios nuevos por corrida (control de costo)
SALUDOS = ["Buenos días", "Buenas tardes", "Buenas noches"]

if not KEY or not VOICE:
    print("Sin llave o sin voz configurada: no se genera audio.")
    sys.exit(0)


def tts(texto):
    url = "https://api.elevenlabs.io/v1/text-to-speech/%s?output_format=mp3_44100_64" % VOICE
    cuerpo = json.dumps({"text": texto, "model_id": "eleven_multilingual_v2"}).encode("utf-8")
    cab = {"xi-api-key": KEY, "Content-Type": "application/json", "Accept": "audio/mpeg"}
    for intento in range(3):
        try:
            req = urllib.request.Request(url, data=cuerpo, headers=cab, method="POST")
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (401, 402, 403, 404, 422):
                print("ElevenLabs rechazo la peticion (codigo %d). Revisa la llave, el plan o el Voice ID." % e.code)
                sys.exit(1)
            time.sleep(3 * (intento + 1))
        except Exception:
            time.sleep(3 * (intento + 1))
    return None


def limpio(t):
    return re.sub(r"\s+", " ", (t or "")).strip()


os.makedirs(AUDIO, exist_ok=True)
ruta_idx = os.path.join(AUDIO, "index.json")
try:
    idx = json.load(open(ruta_idx, encoding="utf-8"))
except Exception:
    idx = {}
idx.setdefault("n", {})
idx.setdefault("i", {})
nuevos = 0

# 1) Saludos de Chac (se generan una sola vez)
for s in SALUDOS:
    f = idx["i"].get(s)
    if f and os.path.exists(os.path.join(AUDIO, f)):
        continue
    texto = "%s. Soy Chac y esto es lo más importante de hoy en Jaranchac." % s
    a = tts(texto)
    if a:
        f = "saludo-%s.mp3" % hashlib.md5(s.encode()).hexdigest()[:8]
        open(os.path.join(AUDIO, f), "wb").write(a)
        idx["i"][s] = f
        nuevos += 1

# 2) Titulares de las notas actuales
notas = json.load(open(os.path.join(DOCS, "noticias.json"), encoding="utf-8"))
if isinstance(notas, dict):
    notas = notas.get("noticias", [])
notas = sorted(notas, key=lambda a: a.get("ts", 0), reverse=True)
vigentes = {}
for a in notas:
    nid, t = str(a.get("id", "")), limpio(a.get("t"))
    if not nid or not t:
        continue
    f = "%s-%s.mp3" % (re.sub(r"[^a-zA-Z0-9_-]", "", nid)[:40], hashlib.md5(t.encode()).hexdigest()[:8])
    vigentes[nid] = {"f": f, "t": t}
    if os.path.exists(os.path.join(AUDIO, f)):
        continue
    if nuevos >= MAX_NUEVOS:
        continue
    a_mp3 = tts(t + ".")
    if a_mp3:
        open(os.path.join(AUDIO, f), "wb").write(a_mp3)
        nuevos += 1

# Solo se anuncian las notas cuyo mp3 existe
idx["n"] = {k: v for k, v in vigentes.items() if os.path.exists(os.path.join(AUDIO, v["f"]))}

# 3) Limpieza: borrar audios que ya no se usan
usados = set(v["f"] for v in idx["n"].values()) | set(idx["i"].values()) | {"index.json"}
for nombre in os.listdir(AUDIO):
    if nombre.endswith(".mp3") and nombre not in usados:
        os.remove(os.path.join(AUDIO, nombre))

json.dump(idx, open(ruta_idx, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("Audios nuevos: %d. Titulares con audio: %d." % (nuevos, len(idx["n"])))
