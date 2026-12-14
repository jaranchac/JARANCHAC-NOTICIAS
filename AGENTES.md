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
