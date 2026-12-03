# Visitantes a sitios arqueológicos del Perú

An analysis of visitors to archaeological sites in Peru from 2011 to 2025, using Python, pandas and SQL.
The data is published by the Ministry of Culture as open data. Every SQL result is checked against pandas.
This is a student project.

## Qué es

Un análisis de datos abiertos con cuatro preguntas sobre las visitas a sitios arqueológicos. Lo hice para practicar limpieza de datos, SQL y gráficos con datos reales.

## Preguntas

1. ¿Cómo cambiaron las visitas por año entre 2011 y 2025, y en qué año volvieron al nivel de 2019, si volvieron?
2. ¿Qué meses concentran más visitas, y cambia entre nacionales y extranjeros?
3. ¿Qué parte de las visitas se concentra en pocos sitios y departamentos, y cuánto pesa Machu Picchu?
4. ¿Cómo cambió la proporción de extranjeros por departamento entre 2019 y 2025?

## Fuente

[Visitantes a sitios arqueológicos](https://www.datosabiertos.gob.pe/dataset/visitantes-sitios-arqueologicos), del Ministerio de Cultura del Perú. Licencia [ODC-BY](http://opendefinition.org/licenses/odc-by/). Consultado el 3 de diciembre de 2026, con corte al 20 de noviembre de 2026. El archivo original está en `data/raw`. El diccionario y la limpieza están en [data/README.md](data/README.md).

## Metodología

1. [Exploración](notebooks/01_exploracion.ipynb): se revisan los datos sin cambiarlos.
2. Limpieza con `src/limpieza.py`: de 14 848 filas quedan 13 758, de 2011 a 2025.
3. Carga en SQLite con dos tablas y seis [consultas](src/consultas.sql).
4. [Análisis](notebooks/02_analisis.ipynb): cada consulta se compara con el mismo cálculo en pandas. Si no coinciden, el notebook se detiene.

Para comparar años se usan solo los sitios que tienen los 12 meses en cada año. Los accesos a Machu Picchu, como el Camino Inka, no entran en los totales.

![Consulta SQL y su resultado](docs/capturas/consulta_sql.png)

## Conclusiones

Las cifras salen de [notebooks/02_analisis.ipynb](notebooks/02_analisis.ipynb).

**1. Las visitas no volvieron al nivel de 2019.** En los 24 sitios completos pasaron de 1.60 millones en 2011 a 3.19 millones en 2019. En 2020 cayeron al 21.7 % de ese nivel y en 2025 llegaron al 97.5 %.

![Visitas por año](reports/figuras/01_visitas_por_anio.png)

**2. Julio, agosto y octubre son los meses con más visitas en ambos grupos.** Reúnen el 36.3 % de las visitas de nacionales y el 31.6 % de las de extranjeros. De marzo a junio el peso de los extranjeros es mayor que el de los nacionales; en enero, febrero, julio, agosto, octubre y noviembre es al revés.

![Estacionalidad](reports/figuras/02_estacionalidad.png)

**3. Las visitas están muy concentradas.** En 2025, Machu Picchu tuvo el 45.4 % y Moray el 23.7 %. Los sitios de Cusco reúnen el 75.5 %.

![Sitios más visitados](reports/figuras/03_sitios_mas_visitados.png)

**4. El porcentaje de extranjeros cambió de forma distinta según el departamento.** Entre 2019 y 2025 bajó en Puno (58.2 % a 47.0 %), Amazonas (16.9 % a 8.0 %) y La Libertad (18.2 % a 12.9 %). En Cusco casi no cambió (71.3 % a 71.7 %).

![Extranjeros por departamento](reports/figuras/04_extranjeros_por_departamento.png)

## Limitaciones

- La fuente cubre 15 departamentos y no todo el turismo del país.
- La fuente no dice si un cero es falta de visitas o de registro. En 2020 está en cero el 68.9 % de los meses de cada sitio y en 2021 el 37.5 %. Los totales podrían ser mayores.
- Los 24 sitios completos tienen el 94.0 % de las visitas de 2011 a 2025, sin contar los accesos. Quedan fuera sitios como Nazca, que en 2020 solo tiene 3 meses.
- Excluir los accesos a Machu Picchu evita contar dos veces a una persona, pero puede dejar fuera a quienes no se cuentan en el parque.
- Moray pasó de 86 720 visitas en 2014 a 265 455 en 2015. Los datos no dicen si llegó más gente o cambió el registro.
- Una misma persona puede visitar varios sitios. Se cuentan visitas, no personas distintas.
- El porcentaje de extranjeros también depende de las visitas de nacionales. Arequipa y Apurímac tienen pocas visitas, y Lambayeque no se compara porque no tiene visitas registradas en 2019.
- Los datos describen lo que cambió, no por qué.
- Los datos se copiaron una vez y no se actualizan solos. Solo lo probé en Windows.

## Cómo reproducirlo

Necesitas Python 3.13. En PowerShell:

```
git clone https://github.com/redscarf21/analisis-datos-peru-turismo.git
cd analisis-datos-peru-turismo
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python src/limpieza.py
.venv\Scripts\python src/cargar_datos.py
.venv\Scripts\python -m unittest discover -s tests
.venv\Scripts\python -m nbconvert --to notebook --execute --inplace notebooks/01_exploracion.ipynb
.venv\Scripts\python -m nbconvert --to notebook --execute --inplace notebooks/02_analisis.ipynb
```

Para abrir los notebooks: `.venv\Scripts\python -m notebook`.

En Windows, clona el proyecto en una carpeta de ruta corta, de menos de 95 caracteres. Con una ruta más larga la instalación puede fallar por el límite de 260 caracteres.
