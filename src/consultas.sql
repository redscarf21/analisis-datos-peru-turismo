-- Consultas del análisis. Los accesos a Machu Picchu no entran en los totales.
-- Un sitio es completo si tiene los 12 meses en cada año que se compara.

-- nombre: visitas_por_anio
-- Pregunta 1. Visitas por año en los sitios completos de 2011 a 2025 (15 años x 12 meses = 180)
-- y su porcentaje respecto de 2019.
WITH completos AS (
    SELECT sitio
    FROM visitas
    WHERE acceso_machu_picchu = 0
    GROUP BY sitio
    HAVING COUNT(DISTINCT anio * 100 + mes) = 180
),
anual AS (
    SELECT anio, SUM(total) AS visitas
    FROM visitas
    WHERE sitio IN (SELECT sitio FROM completos)
    GROUP BY anio
)
SELECT anio,
       visitas,
       ROUND(100.0 * visitas / (SELECT visitas FROM anual WHERE anio = 2019), 1) AS pct_de_2019
FROM anual
ORDER BY anio;

-- nombre: visitas_por_mes
-- Pregunta 2. Parte de las visitas de cada procedencia que cae en cada mes,
-- en los sitios completos y sin 2020 ni 2021.
WITH completos AS (
    SELECT sitio
    FROM visitas
    WHERE acceso_machu_picchu = 0
    GROUP BY sitio
    HAVING COUNT(DISTINCT anio * 100 + mes) = 180
)
SELECT mes,
       procedencia,
       SUM(total) AS visitas,
       ROUND(100.0 * SUM(total) / SUM(SUM(total)) OVER (PARTITION BY procedencia), 1) AS pct
FROM visitas
WHERE sitio IN (SELECT sitio FROM completos)
  AND anio NOT IN (2020, 2021)
GROUP BY mes, procedencia
ORDER BY procedencia, mes;

-- nombre: sitios_mas_visitados
-- Pregunta 3. Los diez sitios con más visitas en 2025 y su parte del total.
SELECT sitio,
       SUM(total) AS visitas,
       ROUND(100.0 * SUM(total) / (
           SELECT SUM(total) FROM visitas WHERE anio = 2025 AND acceso_machu_picchu = 0
       ), 1) AS pct
FROM visitas
WHERE anio = 2025 AND acceso_machu_picchu = 0
GROUP BY sitio
ORDER BY visitas DESC, sitio
LIMIT 10;

-- nombre: visitas_por_departamento
-- Pregunta 3. Visitas y sitios por departamento en 2025.
SELECT d.nombre AS departamento,
       COUNT(DISTINCT v.sitio) AS sitios,
       SUM(v.total) AS visitas,
       ROUND(100.0 * SUM(v.total) / (
           SELECT SUM(total) FROM visitas WHERE anio = 2025 AND acceso_machu_picchu = 0
       ), 1) AS pct
FROM visitas AS v
JOIN departamentos AS d ON d.codigo = v.cod_departamento
WHERE v.anio = 2025 AND v.acceso_machu_picchu = 0
GROUP BY d.codigo, d.nombre
ORDER BY visitas DESC, departamento;

-- nombre: extranjeros_por_departamento
-- Pregunta 4. Porcentaje de extranjeros por departamento en 2019 y 2025,
-- en los sitios completos en ambos años. La diferencia está en puntos porcentuales.
WITH completos AS (
    SELECT sitio
    FROM visitas
    WHERE anio IN (2019, 2025) AND acceso_machu_picchu = 0
    GROUP BY sitio
    HAVING COUNT(DISTINCT anio * 100 + mes) = 24
),
partes AS (
    SELECT d.nombre AS departamento,
           SUM(CASE WHEN v.anio = 2019 THEN v.total ELSE 0 END) AS visitas_2019,
           SUM(CASE WHEN v.anio = 2025 THEN v.total ELSE 0 END) AS visitas_2025,
           SUM(CASE WHEN v.anio = 2019 AND v.procedencia = 'Extranjeros' THEN v.total ELSE 0 END) AS extranjeros_2019,
           SUM(CASE WHEN v.anio = 2025 AND v.procedencia = 'Extranjeros' THEN v.total ELSE 0 END) AS extranjeros_2025
    FROM visitas AS v
    JOIN departamentos AS d ON d.codigo = v.cod_departamento
    WHERE v.sitio IN (SELECT sitio FROM completos)
    GROUP BY d.codigo, d.nombre
)
SELECT departamento,
       visitas_2019,
       visitas_2025,
       ROUND(100.0 * extranjeros_2019 / NULLIF(visitas_2019, 0), 1) AS pct_2019,
       ROUND(100.0 * extranjeros_2025 / NULLIF(visitas_2025, 0), 1) AS pct_2025,
       ROUND(100.0 * extranjeros_2025 / NULLIF(visitas_2025, 0)
             - 100.0 * extranjeros_2019 / NULLIF(visitas_2019, 0), 1) AS diferencia
FROM partes
ORDER BY departamento;

-- nombre: meses_en_cero_por_anio
-- Límite. Meses de un sitio sin visitas registradas, por año. Cada mes tiene dos filas,
-- una por procedencia, y por eso se cuenta solo la de nacionales.
SELECT anio,
       COUNT(*) AS meses,
       SUM(mes_en_cero) AS en_cero,
       ROUND(100.0 * SUM(mes_en_cero) / COUNT(*), 1) AS pct
FROM visitas
WHERE procedencia = 'Nacionales' AND acceso_machu_picchu = 0
GROUP BY anio
ORDER BY anio;
