# Datos

## Fuente

- **Conjunto:** Visitantes a sitios arqueológicos.
- **Entidad:** Ministerio de Cultura del Perú. Los datos vienen del sistema de registro de visitantes SISMUS.
- **Página:** https://www.datosabiertos.gob.pe/dataset/visitantes-sitios-arqueologicos
- **Archivo original:** `base de datos sitios_8.csv`, guardado aquí como `raw/visitantes_sitios_arqueologicos.csv` sin cambiar su contenido.
- **Fecha de acceso:** 2026-12-03.
- **Fecha de corte de los datos:** 2026-11-20.
- **Frecuencia:** mensual, según los metadatos.
- **Licencia:** [Open Data Commons Attribution License (ODC-BY)](http://opendefinition.org/licenses/odc-by/). Permite usar y compartir los datos si se cita la fuente.
- **SHA-256:** `67963828f7333ac7a44da392af116d60f312e7419d85dfd28dc1d6ae248fda24`

Son datos agregados por sitio, mes y procedencia. No hay datos personales.

## Formato

CSV separado por punto y coma, codificado en Windows-1252, con 14 848 filas y 29 columnas. El diccionario publicado es de julio de 2024 y sus columnas coinciden con las del archivo.

## Límites conocidos

- Cubre 15 departamentos y 45 sitios. No representa todo el turismo del país.
- De 2007 a 2010 solo hay entre 3 y 6 sitios por año. Desde 2011 hay entre 34 y 43, así que los totales de ambos períodos no se comparan directamente.
- 2026 llega hasta octubre.
- Entre abril y setiembre de 2020, 37 de los 38 sitios están en cero.
- Los accesos a Machu Picchu figuran aparte del parque. La fuente no aclara si sus visitantes se cuentan en ambos.
- Hay 3 406 filas con total 0. La fuente no aclara si significan que no hubo visitas o que no se registraron.

## Diccionario de datos

Se genera en `notebooks/01_exploracion.ipynb`. Las descripciones siguen el diccionario publicado por la fuente.

| Columna | Tipo | Descripción | Nulos | Ejemplo |
|---|---|---|---|---|
| FECHA_CORTE | entero | Fecha de corte (AAAAMMDD) | 0.0% | 20261120 |
| ANIO | entero | Año de la visita | 0.0% | 2007 |
| COD_DPTO | texto | Código de departamento (ubigeo) | 0.0% | 01 |
| NOM_DPTO | texto | Departamento | 0.0% | Amazonas |
| NOM_MUSEO | texto | Sitio arqueológico | 0.0% | Zona Arqueológica Monumental Kuélap |
| COD_MES | texto | Número de mes | 0.0% | 01 |
| NOM_MES | texto | Mes | 0.0% | Enero |
| COD_TIPO | texto | Código de procedencia | 0.0% | 0 |
| NOM_TIPO | texto | Procedencia del visitante | 0.0% | Nacionales |
| ADU_BOLESPPAGANTES | entero | Adultos con boleto especial, pagantes | 0.0% | 0 |
| EST_BOLESPPAGANTES | entero | Estudiantes con boleto especial, pagantes | 0.0% | 0 |
| NIN_BOLESPPAGANTES | entero | Niños con boleto especial, pagantes | 0.0% | 0 |
| MIL_BOLESPPAGANTES | entero | Militares con boleto especial, pagantes | 0.0% | 0 |
| ADM_BOLESPPAGANTES | entero | Adultos mayores con boleto especial, pagantes | 0.0% | 0 |
| ADU_PAGANTES | entero | Adultos pagantes | 0.0% | 224 |
| EST_PAGANTES | entero | Estudiantes pagantes | 0.0% | 162 |
| NIN_PAGANTES | entero | Niños pagantes | 0.0% | 101 |
| TOTAL_PAGANTES | entero | Total de visitantes pagantes | 0.0% | 487 |
| ADU_BOLESPNOPAGANTES | entero | Adultos con boleto especial, no pagantes | 0.0% | 0 |
| EST_BOLESPNOPAGANTES | entero | Estudiantes con boleto especial, no pagantes | 0.0% | 0 |
| NIN_BOLESPNOPAGANTES | entero | Niños con boleto especial, no pagantes | 0.0% | 0 |
| MIL_BOLESPNOPAGANTES | entero | Militares con boleto especial, no pagantes | 0.0% | 0 |
| ADM_BOLESPNOPAGANTES | entero | Adultos mayores con boleto especial, no pagantes | 0.0% | 0 |
| ADU_NOPAGANTES | entero | Adultos no pagantes | 0.0% | 0 |
| EST_NOPAGANTES | entero | Estudiantes no pagantes | 0.0% | 0 |
| NIN_NOPAGANTES | entero | Niños no pagantes | 0.0% | 0 |
| TOTAL_NOPAGANTES | entero | Total de visitantes no pagantes | 0.0% | 0 |
| TOTAL | entero | Total de visitantes | 0.0% | 487 |
| TIPO_cat_cod | texto | Tipo de categoría recodificado | 0.0% | Sitio Arqueológico |

## Limpieza

`python src/limpieza.py` lee el archivo original y genera `processed/visitas.csv`, en UTF-8 y separado por comas.

| | Antes | Después |
|---|---|---|
| Filas | 14 848 | 13 758 |
| Columnas | 29 | 12 |

Las 1 090 filas que salen son de 2007 a 2010 y de 2026. No se quita ninguna otra.

| Problema | Qué se hizo |
|---|---|
| Codificación Windows-1252 | Se lee con esa codificación y se guarda en UTF-8 |
| Códigos que pierden el cero inicial | Se leen como texto |
| Primeros años con muy pocos sitios y 2026 incompleto | Se usa de 2011 a 2025 |
| Tres grafías de Machu Picchu y «Iinka» | Se unifican en `sitio`; el nombre de la fuente queda en `sitio_original` |
| Accesos a Machu Picchu aparte del parque | Se marcan con `acceso_machu_picchu` para excluirlos de los totales |
| Ceros sin explicación | Se conservan. `mes_en_cero` marca los meses sin nacionales ni extranjeros |
| Número de sitios que cambia | Para comparar años se usan los sitios con los 12 meses en cada año |
| Valores muy altos | Se revisaron y se conservan |
| Nulos, duplicados y totales que no cuadran | No hay. El script se detiene si aparecen |

En todo el período hay 24 sitios completos, que suman el 94,0 % de las visitas sin contar los accesos. La regla deja fuera sitios conocidos como Nazca, que en 2020 solo tiene 3 meses. Excluir los accesos puede dejar fuera a personas que no se cuentan en el parque.

Los dos nombres de Huchuy Qosco no se unieron, porque uno indica un ingreso y la fuente no aclara si es lo mismo.
