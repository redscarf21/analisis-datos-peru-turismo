# Visitantes a sitios arqueológicos del Perú

An analysis of visitors to archaeological sites in Peru using Python, pandas and SQL.
The data is published by the Ministry of Culture as open data.
This is a student project.

## Estado

En preparación. La fuente está verificada y documentada en [data/README.md](data/README.md). La exploración está en [notebooks/01_exploracion.ipynb](notebooks/01_exploracion.ipynb). Faltan la limpieza y el análisis.

## Preparar el entorno

Necesitas Python 3.13. En PowerShell:

```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m notebook
```

En Windows, clona el proyecto en una carpeta de ruta corta, de menos de 95 caracteres. Con una ruta más larga la instalación puede fallar por el límite de 260 caracteres.
