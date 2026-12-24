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

## Regla editorial (obligatoria): la nota es de Jaranchac Noticias
- Cada noticia se escribe como NOTA PROPIA de Jaranchac Noticias: se toma la información de varias fuentes, pero se redacta de nuevo, con estructura, titular y palabras propias. Nunca se copia ni se parafrasea de cerca una sola nota original.
- La nota NO muestra ni enlaza la nota original. El sitio ya no muestra "Leer nota original" ni el medio en la nota.
- La fuente se cita solo para la IMAGEN (campos cr, cu, cp, ar). Los campos src y url pueden guardarse como registro interno, pero no se muestran al público.

## Agenda deportiva (docs/deportes.json)
Formato: {"actualizado": epoch ms, "fuente": "...", "agenda": [ {"f":"AAAA-MM-DD","h":"HH:MM" (hora de Cancún, o "" si no se sabe),"dep":"Fútbol|Béisbol|Básquetbol|Box|Fórmula 1|Tenis|Futbol americano|Lucha libre|...","comp":"competencia","e":"Equipo A vs Equipo B o evento","lugar":"estadio, ciudad","tv":"canal (opcional)","nota":"dato breve (opcional)"} ], "resultados": [ {"f","dep","comp","e":"Equipo A 2-1 Equipo B","nota"} ] }
Reglas: solo datos verificados en al menos una fuente confiable; nunca inventar horarios ni marcadores; agenda de hoy a 14 días (más grandes citas próximas); resultados de los últimos 3 días; máximo 80 en agenda y 40 en resultados. Deben aparecer TODOS los deportes con actividad (no solo fútbol); usa en "dep" el nombre del deporte en español (Fútbol, Béisbol, Básquetbol, Futbol americano, Hockey, Box, MMA, Fórmula 1, MotoGP, Tenis, Golf, Ciclismo, Atletismo, Natación, Voleibol, Lucha libre, Esports, Surf, Pesca, etc.).

## Audio de titulares (ElevenLabs)

- No es un agente de Claude: lo hace un proceso de GitHub Actions (`.github/workflows/audio.yml`) con `herramientas/generar_audio.py`.
- Se ejecuta cada vez que cambia `docs/noticias.json`. Genera el audio SOLO del titular de cada nota y 3 saludos de Chac, y los guarda en `docs/audio/` con un `index.json`.
- Necesita dos secretos de GitHub (Settings, Secrets and variables, Actions): `ELEVENLABS_API_KEY` y `ELEVENLABS_VOICE_ID`. Nunca se escriben en el codigo ni en el chat.
- Si faltan los secretos, no hace nada y el sitio usa la voz del navegador.
- Los agentes de noticias NO deben tocar `docs/audio/`.

## Paginas para compartir (Facebook y WhatsApp)
`herramientas/generar_paginas.py` crea `docs/n/<id>.html` por noticia (imagen, titular y resumen en etiquetas Open Graph) para que Facebook y WhatsApp muestren vista previa. Lo ejecuta el workflow `paginas.yml` cada vez que cambia `docs/noticias.json`; los agentes de noticias NO deben tocar `docs/n/`. La pagina `docs/compartir.html` lista las notas con botones de WhatsApp, Facebook y copiar.
