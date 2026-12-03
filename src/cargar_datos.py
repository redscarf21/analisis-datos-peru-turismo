"""Crea datos.db con los datos limpios."""

import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd

from limpieza import CLEAN_PATH, ROOT

DB_PATH = ROOT / "datos.db"
QUERIES_PATH = ROOT / "src" / "consultas.sql"

SCHEMA = """
CREATE TABLE departamentos (
    codigo TEXT PRIMARY KEY CHECK (length(codigo) = 2),
    nombre TEXT NOT NULL UNIQUE
) STRICT;

CREATE TABLE visitas (
    id INTEGER PRIMARY KEY,
    anio INTEGER NOT NULL,
    mes INTEGER NOT NULL CHECK (mes BETWEEN 1 AND 12),
    cod_departamento TEXT NOT NULL REFERENCES departamentos (codigo),
    sitio TEXT NOT NULL,
    procedencia TEXT NOT NULL CHECK (procedencia IN ('Nacionales', 'Extranjeros')),
    pagantes INTEGER NOT NULL CHECK (pagantes >= 0),
    no_pagantes INTEGER NOT NULL CHECK (no_pagantes >= 0),
    total INTEGER NOT NULL CHECK (total = pagantes + no_pagantes),
    acceso_machu_picchu INTEGER NOT NULL CHECK (acceso_machu_picchu IN (0, 1)),
    mes_en_cero INTEGER NOT NULL CHECK (mes_en_cero IN (0, 1)),
    UNIQUE (anio, mes, sitio, procedencia)
) STRICT;
"""

VISIT_COLUMNS = [
    "anio", "mes", "cod_departamento", "sitio", "procedencia", "pagantes", "no_pagantes", "total",
    "acceso_machu_picchu", "mes_en_cero",
]


def read_clean(path=CLEAN_PATH):
    return pd.read_csv(path, dtype={"cod_departamento": str})


def connect(path=DB_PATH):
    connection = sqlite3.connect(path)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def load(connection, data):
    """Crea las tablas y guarda los datos. Si algo falla, no queda nada a medias."""
    departments = data[["cod_departamento", "departamento"]].drop_duplicates()
    visits = data[VISIT_COLUMNS]
    placeholders = ", ".join("?" * len(VISIT_COLUMNS))
    connection.executescript(SCHEMA)
    with connection:
        connection.executemany(
            "INSERT INTO departamentos (codigo, nombre) VALUES (?, ?)", departments.values.tolist())
        connection.executemany(
            f"INSERT INTO visitas ({', '.join(VISIT_COLUMNS)}) VALUES ({placeholders})", visits.values.tolist())


def read_queries(path=QUERIES_PATH):
    """Separa consultas.sql por las líneas «-- nombre: ...»."""
    queries = {}
    for block in Path(path).read_text(encoding="utf-8").split("-- nombre: ")[1:]:
        name, sql = block.split("\n", 1)
        queries[name.strip()] = sql.strip()
    return queries


def main():
    DB_PATH.unlink(missing_ok=True)
    with closing(connect()) as connection:
        load(connection, read_clean())
        for table in ("departamentos", "visitas"):
            count = connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            print(f"{table}: {count} filas")


if __name__ == "__main__":
    main()
