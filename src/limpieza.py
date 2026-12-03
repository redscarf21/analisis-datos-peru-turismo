"""Limpia los datos originales y guarda data/processed/visitas.csv."""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = ROOT / "data" / "raw" / "visitantes_sitios_arqueologicos.csv"
CLEAN_PATH = ROOT / "data" / "processed" / "visitas.csv"

FIRST_YEAR = 2011
LAST_YEAR = 2025

COLUMNS = {
    "ANIO": "anio",
    "COD_MES": "mes",
    "COD_DPTO": "cod_departamento",
    "NOM_DPTO": "departamento",
    "NOM_MUSEO": "sitio_original",
    "NOM_TIPO": "procedencia",
    "TOTAL_PAGANTES": "pagantes",
    "TOTAL_NOPAGANTES": "no_pagantes",
    "TOTAL": "total",
}
KEY = ["anio", "mes", "sitio_original", "procedencia"]


def load_raw(path=RAW_PATH):
    """Lee el CSV original. Los códigos quedan como texto para no perder el cero inicial."""
    codes = {"COD_DPTO": str, "COD_MES": str, "COD_TIPO": str}
    return pd.read_csv(path, sep=";", encoding="cp1252", dtype=codes)


def fix_site_name(name):
    """Unifica las grafías de Machu Picchu y corrige «Iinka»."""
    for wrong, right in {"Macchu Picchu": "Machu Picchu", "Machu Pichu": "Machu Picchu", "Iinka": "Inka"}.items():
        name = name.replace(wrong, right)
    return name


def is_machu_picchu_access(site):
    """Indica si es un acceso a Machu Picchu y no el parque."""
    return site.startswith("Parque Arqueológico Machu Picchu (") or site.startswith("Ingreso A Soraypampa")


def select_columns(raw):
    """Deja las columnas del análisis, con nombres en minúsculas."""
    data = raw[list(COLUMNS)].rename(columns=COLUMNS)
    return data.assign(mes=data["mes"].astype(int))


def add_site_columns(data):
    """Agrega el nombre corregido y la marca de acceso. El nombre original se conserva."""
    site = data["sitio_original"].map(fix_site_name)
    return data.assign(sitio=site, acceso_machu_picchu=site.map(is_machu_picchu_access).astype(int))


def mark_zero_months(data):
    """Marca los meses en que un sitio no tiene ni nacionales ni extranjeros. No cambia los ceros."""
    monthly = data.groupby(["anio", "mes", "sitio_original"])["total"].transform("sum")
    return data.assign(mes_en_cero=(monthly == 0).astype(int))


def filter_years(data, first=FIRST_YEAR, last=LAST_YEAR):
    return data[data["anio"].between(first, last)]


def validate(data):
    """Detiene el proceso si los datos limpios no cumplen lo esperado."""
    checks = {
        "hay nulos": data.isna().any().any(),
        "hay claves repetidas": data.duplicated(KEY).any(),
        "hay valores negativos": (data[["pagantes", "no_pagantes", "total"]] < 0).any().any(),
        "hay totales que no cuadran": (data["pagantes"] + data["no_pagantes"] != data["total"]).any(),
        "hay meses fuera de 1 a 12": (~data["mes"].between(1, 12)).any(),
        "la corrección juntó dos sitios": data["sitio"].nunique() != data["sitio_original"].nunique(),
    }
    problems = [name for name, failed in checks.items() if failed]
    if problems:
        raise ValueError("Datos no válidos: " + ", ".join(problems))


def clean(raw):
    data = mark_zero_months(add_site_columns(select_columns(raw)))
    data = filter_years(data).sort_values(KEY).reset_index(drop=True)
    validate(data)
    return data[[
        "anio", "mes", "cod_departamento", "departamento", "sitio", "sitio_original", "procedencia",
        "pagantes", "no_pagantes", "total", "acceso_machu_picchu", "mes_en_cero",
    ]]


def complete_sites(data, years=None):
    """Sitios con los 12 meses en cada año, sin los accesos a Machu Picchu."""
    years = sorted(data["anio"].unique()) if years is None else list(years)
    subset = data[data["anio"].isin(years) & (data["acceso_machu_picchu"] == 0)]
    months = subset.groupby(["sitio", "anio"])["mes"].nunique().unstack(fill_value=0)
    months = months.reindex(columns=years, fill_value=0)
    return sorted(months.index[(months == 12).all(axis=1)])


def main():
    raw = load_raw()
    data = clean(raw)
    CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(CLEAN_PATH, index=False, encoding="utf-8", lineterminator="\n")

    renamed = data.loc[data["sitio"] != data["sitio_original"], "sitio_original"].nunique()
    print(f"Filas antes: {len(raw)}")
    print(f"Filas fuera de {FIRST_YEAR}-{LAST_YEAR}: {len(raw) - len(data)}")
    print(f"Filas después: {len(data)}")
    print(f"Columnas: {raw.shape[1]} antes, {data.shape[1]} después")
    print(f"Sitios: {data['sitio'].nunique()}, con el nombre corregido: {renamed}")
    print(f"Filas de accesos a Machu Picchu: {data['acceso_machu_picchu'].sum()}")
    print(f"Filas en meses en cero: {data['mes_en_cero'].sum()}")
    print(f"Sitios completos en todo el período: {len(complete_sites(data))}")


if __name__ == "__main__":
    main()
