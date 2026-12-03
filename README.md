# Visitantes a sitios arqueológicos del Perú

An analysis of visitors to archaeological sites in Peru using Python, pandas and SQL.
The data is published by the Ministry of Culture as open data.
This is a student project.

## Estado

En preparación. La fuente está verificada y documentada en [data/README.md](data/README.md). La exploración está en [notebooks/01_exploracion.ipynb](notebooks/01_exploracion.ipynb). La limpieza está descrita en el mismo documento de los datos. Las consultas están en [src/consultas.sql](src/consultas.sql) y sus resultados en [notebooks/02_analisis.ipynb](notebooks/02_analisis.ipynb). Los gráficos están en `reports/figuras`. Faltan las conclusiones.

## Preguntas

1. ¿Cómo cambiaron las visitas por año entre 2011 y 2025, y en qué año volvieron al nivel de 2019, si volvieron?
2. ¿Qué meses concentran más visitas, y cambia entre nacionales y extranjeros?
3. ¿Qué parte de las visitas se concentra en pocos sitios y departamentos, y cuánto pesa Machu Picchu?
4. ¿Cómo cambió la proporción de extranjeros por departamento entre 2019 y 2025?

## Preparar el entorno

Necesitas Python 3.13. En PowerShell:

```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m notebook
```

En Windows, clona el proyecto en una carpeta de ruta corta, de menos de 95 caracteres. Con una ruta más larga la instalación puede fallar por el límite de 260 caracteres.

## Limpieza, base de datos y pruebas

```
.venv\Scripts\python src/limpieza.py
.venv\Scripts\python src/cargar_datos.py
.venv\Scripts\python -m unittest discover -s tests
```
