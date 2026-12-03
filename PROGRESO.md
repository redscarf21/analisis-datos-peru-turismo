# Progreso

## Hecho

- 2026-12-03: repositorio local y archivos iniciales creados.
- 2026-12-03: fase 0. Entorno virtual con Python 3.13.15; `pip check` sin conflictos. Un notebook mínimo con pandas, matplotlib y `sqlite3` se ejecutó completo. Se repitió en un clon limpio: la instalación pasa y Jupyter responde.
- 2026-12-03: fase 1. Tres fuentes verificadas y una elegida por la persona dueña. El CSV guardado tiene la misma huella SHA-256 que el publicado.
- 2026-12-03: fase 2. Notebook de exploración y diccionario de las 29 columnas. Sin nulos ni claves repetidas, y las sumas cuadran. No se cambió ningún dato.

## Pendiente

- Fase 3: aprobar las preguntas de análisis y limpiar los datos.

## Decisiones

- 2026-12-03: trabajar en local hasta elegir la fuente, porque el nombre del repositorio depende del tema.
- 2026-12-03: fijar las versiones en `requirements.txt`, para instalar las mismas librerías directas en otro equipo.
- 2026-12-03: usar `notebook` y no el paquete `jupyter`, que instala componentes que el proyecto no usa.
- 2026-12-03: usar Visitantes a sitios arqueológicos, del Ministerio de Cultura, por su licencia ODC-BY y su código de departamento, que permite una segunda tabla.
- 2026-12-03: subir el CSV original, porque la licencia lo permite y el portal bloquea las descargas por consola.
- 2026-12-03: excluir `data/raw` de la conversión de saltos de línea, para que la huella no cambie.
