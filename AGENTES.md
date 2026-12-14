# Agentes de noticias – Jaranchac Noticias
Cada día a las 5:00 a.m. (Cancún) un agente actualiza `docs/noticias.json`.
Formato de cada noticia: id (nYYYYMMDDxN), t (título), r (resumen 1-2 frases), b (cuerpo 3-5 párrafos separados por \n\n),
c (categoría), s (cancun|mexico|internacional|deportes), src (fuentes citadas), ts (milisegundos epoch), img (opcional; sin img el sitio dibuja una ilustración).
Reglas: 16 noticias (4 cancun, 4 mexico, 4 internacional, 4 deportes de México: Liga MX, Selección, otros deportes); redacción propia (no copiar texto); citar fuente; nada inventado.

## Fotos
Campo `img`: URL https completa de una foto con licencia abierta (Wikimedia Commons CC/dominio público, Unsplash, Pexels, Pixabay), enlazada directo (no se descarga).
Campos de crédito obligatorios si hay foto: `cr` = "Autor, licencia (ej. CC BY-SA 4.0)" y `cu` = URL https de la página de la foto (fuente).
No usar fotos de medios de noticias ni de agencias (Reuters, AP, Getty) ni de redes sociales: tienen derechos de autor.
Si no hay foto con licencia clara, NO poner `img`: el sitio dibuja una ilustración.


## Fotos: regla actualizada (obligatoria)
- Cada noticia debe llevar foto. Busca primero una foto real del hecho con licencia abierta (Wikimedia Commons con CC o dominio público, Unsplash, Pexels, Pixabay).
- Si no existe foto del hecho, usa una foto de archivo relacionada y verificable (el estadio, el equipo, la persona, el lugar o el tema) con licencia abierta, y marca `"ar": true`.
- Campos de la foto: `img` (URL https directa; en Wikimedia Commons usa https://commons.wikimedia.org/wiki/Special:FilePath/NOMBRE.jpg?width=1280), `cr` (autor y licencia), `cu` (URL https de la página de la foto), `cp` (quién la publicó o dónde está publicada, por ejemplo "Wikimedia Commons" o "Flickr y Wikimedia Commons") y `ar` (true si es imagen de archivo).
- Antes de usar una foto confirma en su página el autor y la licencia. Si no puedes confirmarlo, NO la uses. No inventes autores ni licencias.
- Nunca uses fotos de medios de noticias, agencias (Reuters, AP, Getty, AFP, Mexsport) ni redes sociales.
- Si no hay ninguna foto con licencia verificada, deja sin `img` y el sitio dibuja una ilustración.
