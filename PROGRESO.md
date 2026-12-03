# Progreso

## Hecho

- 2026-12-03: repositorio local y archivos iniciales creados.
- 2026-12-03: fase 0. Entorno virtual con Python 3.13.15; `pip check` sin conflictos. Un notebook mínimo con pandas, matplotlib y `sqlite3` se ejecutó completo. Se repitió en un clon limpio: la instalación pasa y Jupyter responde.
- 2026-12-03: fase 1. Tres fuentes verificadas y una elegida por la persona dueña. El CSV guardado tiene la misma huella SHA-256 que el publicado.
- 2026-12-03: fase 2. Notebook de exploración y diccionario de las 29 columnas. Sin nulos ni claves repetidas, y las sumas cuadran. No se cambió ningún dato.
- 2026-12-03: fase 3. Cuatro preguntas aprobadas y datos limpios: 14 848 filas antes y 13 758 después. 13 pruebas pasan.
- 2026-12-03: fase 4. Base con dos tablas y seis consultas; cada resultado coincide con pandas. 18 pruebas pasan.
- 2026-12-03: fase 5. Cuatro gráficos revisados como imagen. El notebook comprueba que los títulos coincidan con los datos.
- 2026-12-03: fase 6. Conclusiones, limitaciones, README y captura.
- 2026-12-03: Pull Requests 1 a 7 fusionados. La persona dueña dio el proyecto por terminado y se creó la etiqueta `v1.0.0` en `acc2747`.

## Pendiente

- Probar en otro sistema operativo.

## Decisiones

- 2026-12-03: trabajar en local hasta elegir la fuente, porque el nombre del repositorio depende del tema.
- 2026-12-03: fijar las versiones en `requirements.txt`, para instalar las mismas librerías directas en otro equipo.
- 2026-12-03: usar `notebook` y no el paquete `jupyter`, que instala componentes que el proyecto no usa.
- 2026-12-03: usar Visitantes a sitios arqueológicos, del Ministerio de Cultura, por su licencia ODC-BY y su código de departamento, que permite una segunda tabla.
- 2026-12-03: subir el CSV original, porque la licencia lo permite y el portal bloquea las descargas por consola.
- 2026-12-03: excluir `data/raw` de la conversión de saltos de línea, para que la huella no cambie.
- 2026-12-03: analizar de 2011 a 2025, porque antes hay muy pocos sitios y 2026 está incompleto.
- 2026-12-03: conservar los ceros y marcar los meses en cero, porque la fuente no dice qué significan.
- 2026-12-03: comparar años solo con sitios completos, porque el número de sitios cambia.
- 2026-12-03: excluir de los totales los accesos a Machu Picchu, para no contar dos veces a la misma persona.
- 2026-12-03: probar con `unittest`, que viene con Python.
- 2026-12-03: agregar `src/cargar_datos.py`, que no estaba en la ficha, para no repetir la carga en el notebook.
- 2026-12-03: el notebook usa una base en memoria, para no depender de que exista `datos.db`.
- 2026-12-03: comparar los porcentajes con una tolerancia de 0.05, porque SQL los redondea a un decimal.
- 2026-12-03: poner los gráficos en `src/graficos.py`, para que el notebook quede más corto.
- 2026-12-03: la captura muestra una consulta y su resultado reales del notebook, pasados a imagen con Edge.
