import sqlite3
import sys
import unittest
from contextlib import closing
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import cargar_datos as cd


class LoadTests(unittest.TestCase):
    def setUp(self):
        self.connection = cd.connect(":memory:")
        self.addCleanup(self.connection.close)
        self.data = cd.read_clean()

    def test_carga_todas_las_filas_y_departamentos(self):
        cd.load(self.connection, self.data)
        visits, total = self.connection.execute("SELECT COUNT(*), SUM(total) FROM visitas").fetchone()
        self.assertEqual((visits, total), (len(self.data), self.data["total"].sum()))
        departments = self.connection.execute("SELECT COUNT(*) FROM departamentos").fetchone()[0]
        self.assertEqual(departments, 15)
        self.assertEqual(self.connection.execute("PRAGMA foreign_key_check").fetchall(), [])

    def test_conserva_el_cero_del_codigo(self):
        cd.load(self.connection, self.data)
        name = self.connection.execute("SELECT nombre FROM departamentos WHERE codigo = '01'").fetchone()[0]
        self.assertEqual(name, "Amazonas")

    def test_rechaza_filas_invalidas(self):
        cd.load(self.connection, self.data)
        base = [2024, 1, "01", "Sitio X", "Nacionales", 1, 1, 2, 0, 0]
        cases = {2: "99", 1: 13, 4: "Otros", 5: -1, 7: 5, 8: 2}
        sql = f"INSERT INTO visitas ({', '.join(cd.VISIT_COLUMNS)}) VALUES (?,?,?,?,?,?,?,?,?,?)"
        for index, value in cases.items():
            row = list(base)
            row[index] = value
            with self.subTest(columna=cd.VISIT_COLUMNS[index]), self.assertRaises(sqlite3.IntegrityError):
                self.connection.execute(sql, row)
        self.connection.execute(sql, base)
        with self.assertRaises(sqlite3.IntegrityError):
            self.connection.execute(sql, base)

    def test_si_una_fila_falla_no_queda_ninguna(self):
        broken = self.data.head(10).copy()
        broken.loc[9, "total"] = -5
        with self.assertRaises(sqlite3.IntegrityError):
            cd.load(self.connection, broken)
        for table in ("visitas", "departamentos"):
            self.assertEqual(self.connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0], 0)

    def test_hay_seis_consultas_y_todas_devuelven_filas(self):
        cd.load(self.connection, self.data)
        queries = cd.read_queries()
        self.assertEqual(len(queries), 6)
        for name, sql in queries.items():
            with self.subTest(consulta=name), closing(self.connection.execute(sql)) as cursor:
                self.assertTrue(cursor.fetchall())


if __name__ == "__main__":
    unittest.main()
