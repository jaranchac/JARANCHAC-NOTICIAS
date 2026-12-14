# Jaranchac Noticias

Sitio de noticias de Cancún, México y el mundo, con Chac, el ajolote reportero.

## Estructura
- `public/index.html`: el sitio completo.
- `public/imagenes/`: fotos de noticias, portadas y Chac.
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
