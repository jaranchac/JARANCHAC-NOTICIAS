#!/usr/bin/env python3
"""Crea una pagina por noticia (docs/n/<id>.html) con imagen, titular y resumen
para que Facebook y WhatsApp muestren vista previa al pegar el enlace.
Sin dependencias ni claves. Se ejecuta en GitHub Actions cuando cambia docs/noticias.json."""
import json, os, re, html, glob
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DOCS = os.path.join(RAIZ, "docs")
DOM = open(os.path.join(DOCS, "CNAME")).read().strip() if os.path.exists(os.path.join(DOCS, "CNAME")) else "jaranchacnoticias.com"
BASE = "https://" + DOM
e = lambda s: html.escape(str(s or ""), quote=True)

def limpio(s, n):
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"

def imagen(a):
    i = a.get("img") or ""
    if i.startswith("https://"):
        return i.replace(" ", "%20")
    return BASE + "/imagenes/458df4a97ffdc5e3280e53ea5ac4b58c.png"

arts = json.load(open(os.path.join(DOCS, "noticias.json"), encoding="utf-8"))
os.makedirs(os.path.join(DOCS, "n"), exist_ok=True)
vivos = set()
for a in arts:
    id_ = re.sub(r"[^A-Za-z0-9_-]", "", str(a.get("id", "")))
    if not id_ or not a.get("t"):
        continue
    vivos.add(id_ + ".html")
    url = f"{BASE}/n/{id_}.html"
    t, r, img = limpio(a["t"], 110), limpio(a.get("r") or a.get("b"), 200), imagen(a)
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
<meta property="og:image" content="{e(img)}"><meta property="og:image:alt" content="{e(t)}">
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
print(len(vivos), "paginas de vista previa")
