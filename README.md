# Jaranchac Noticias

Sitio de noticias de Cancún, México y el mundo, con Chac, el ajolote reportero.

## Estructura
- `docs/index.html`: el sitio completo.
- `docs/imagenes/`: fotos de noticias, portadas y Chac.
- `firebase.json`: configuración de Firebase Hosting (con cabeceras de seguridad).

## Publicar en Firebase Hosting
1. Instalar la herramienta: `npm install -g firebase-tools`
2. Entrar: `firebase login`
3. Crear o elegir el proyecto: `firebase use --add`
4. Publicar: `firebase deploy --only hosting`
5. Dominio propio: en la consola de Firebase, Hosting, "Agregar dominio personalizado".

## Nota
Esta versión es de solo lectura: el panel de administración y el chat con IA dependen de la Etapa 2 (Firebase con base de datos y usuarios).
No guardar contraseñas ni llaves en este repositorio.

## Publicar con GitHub Pages (opción sin terminal)
Settings → Pages → Source: "Deploy from a branch" → Branch: `main`, carpeta `/docs` → Save.
Dominio propio: archivo `docs/CNAME` y registros DNS en el registrador (GoDaddy).
