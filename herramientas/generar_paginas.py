#!/usr/bin/env python3
"""Crea una pagina por noticia (docs/n/<id>.html) con imagen, titular y resumen
para que Facebook y WhatsApp muestren vista previa al pegar el enlace.
Sin dependencias ni claves. Se ejecuta en GitHub Actions cuando cambia docs/noticias.json."""
import json, os, re, html, glob, io, urllib.request
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DOCS = os.path.join(RAIZ, "docs")
DOM = open(os.path.join(DOCS, "CNAME")).read().strip() if os.path.exists(os.path.join(DOCS, "CNAME")) else "jaranchacnoticias.com"
BASE = "https://" + DOM
e = lambda s: html.escape(str(s or ""), quote=True)

def limpio(s, n):
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"

try:
    from PIL import Image
except Exception:
    Image = None
OGD = os.path.join(DOCS, "og")
os.makedirs(OGD, exist_ok=True)
og_vivos = set()
DEF = BASE + "/imagenes/458df4a97ffdc5e3280e53ea5ac4b58c.png"

def descargar(url):
    rq = urllib.request.Request(url.replace(" ", "%20"), headers={"User-Agent": "Mozilla/5.0 (JaranchacBot)"})
    with urllib.request.urlopen(rq, timeout=30) as r:
        return r.read()

def tarjeta(id_, url):
    """Foto 1200x630 JPEG liviana (<200 KB) alojada en el propio sitio. Devuelve (url, ancho, alto) o None."""
    if Image is None or not url.startswith("https://"):
        return None
    f = os.path.join(OGD, id_ + ".jpg")
    og_vivos.add(id_ + ".jpg")
    if not os.path.exists(f):
        try:
            im = Image.open(io.BytesIO(descargar(url))).convert("RGB")
            W, H = 1200, 630
            esc_ = max(W / im.width, H / im.height)
            im = im.resize((max(W, round(im.width * esc_)), max(H, round(im.height * esc_))), Image.LANCZOS)
            x, y = (im.width - W) // 2, (im.height - H) // 3
            im = im.crop((x, y, x + W, y + H))
            for q in (84, 76, 68, 60):
                b = io.BytesIO(); im.save(b, "JPEG", quality=q, optimize=True, progressive=True)
                if b.tell() <= 200_000:
                    break
            open(f, "wb").write(b.getvalue())
        except Exception as ex:
            print("sin tarjeta", id_, ex)
            og_vivos.discard(id_ + ".jpg")
            return None
    return f"{BASE}/og/{id_}.jpg", 1200, 630

def imagen(a, id_):
    t = tarjeta(id_, a.get("img") or "")
    if t:
        return t
    i = a.get("img") or ""
    return (i.replace(" ", "%20") if i.startswith("https://") else DEF), None, None

arts = json.load(open(os.path.join(DOCS, "noticias.json"), encoding="utf-8"))
os.makedirs(os.path.join(DOCS, "n"), exist_ok=True)
vivos = set()
for a in arts:
    id_ = re.sub(r"[^A-Za-z0-9_-]", "", str(a.get("id", "")))
    if not id_ or not a.get("t"):
        continue
    vivos.add(id_ + ".html")
    url = f"{BASE}/n/{id_}.html"
    t, r = limpio(a["t"], 110), limpio(a.get("r") or a.get("b"), 150)
    img, iw, ih = imagen(a, id_)
    dim = f'<meta property="og:image:width" content="{iw}"><meta property="og:image:height" content="{ih}"><meta property="og:image:type" content="image/jpeg">' if iw else ""
    cr = a.get("cr", "")
    pag = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t)} · Jaranchac Noticias</title>
<meta name="description" content="{e(r)}">
<link rel="canonical" href="{e(url)}">
<meta property="og:type" content="article"><meta property="og:site_name" content="Jaranchac Noticias">
<meta property="og:locale" content="es_MX"><meta property="og:url" content="{e(url)}">
<meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(r)}">
<meta property="og:image" content="{e(img)}"><meta property="og:image:alt" content="{e(t)}">{dim}
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(t)}">
<meta name="twitter:description" content="{e(r)}"><meta name="twitter:image" content="{e(img)}">
<meta name="robots" content="index,follow">
<style>body{{margin:0;font:16px/1.5 system-ui,Arial,sans-serif;background:#f7f5fb;color:#17112b}}main{{max-width:640px;margin:0 auto;padding:16px}}img{{width:100%;border-radius:14px;display:block}}h1{{font-size:24px;line-height:1.2;margin:14px 0 8px}}p{{margin:0 0 14px}}small{{color:#6b6485}}a.b{{display:inline-block;background:linear-gradient(120deg,#e8223c,#e0289e 50%,#9b2fae);color:#fff;text-decoration:none;font-weight:700;padding:12px 20px;border-radius:999px}}</style>
</head><body><main>
<img src="{e(img)}" alt="" referrerpolicy="no-referrer">
<h1>{e(a['t'])}</h1><p>{e(a.get('r') or '')}</p>
<p><a class="b" href="{e(BASE)}/#nota-{e(id_)}">Leer la nota completa</a></p>
<small>Jaranchac Noticias{(' · Foto: ' + e(cr)) if cr else ''}</small>
</main>
<script>if(!/bot|crawl|spider|facebookexternalhit|whatsapp|preview/i.test(navigator.userAgent))location.replace("{e(BASE)}/#nota-{e(id_)}")</script>
</body></html>
"""
    open(os.path.join(DOCS, "n", id_ + ".html"), "w", encoding="utf-8").write(pag)

# borra paginas de notas que ya no estan en el sitio
for f in glob.glob(os.path.join(DOCS, "n", "*.html")):
    if os.path.basename(f) not in vivos:
        os.remove(f)
for f in glob.glob(os.path.join(OGD, "*.jpg")):
    if os.path.basename(f) not in og_vivos:
        os.remove(f)
print(len(vivos), "paginas;", len(og_vivos), "tarjetas de imagen")
