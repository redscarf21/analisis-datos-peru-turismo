import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import limpieza as lp


def raw_row(year=2015, month="01", site="Sitio A", origin="Nacionales", paying=3, free=2):
    return {
        "ANIO": year, "COD_MES": month, "COD_DPTO": "01", "NOM_DPTO": "Amazonas", "NOM_MUSEO": site,
        "NOM_TIPO": origin, "TOTAL_PAGANTES": paying, "TOTAL_NOPAGANTES": free, "TOTAL": paying + free,
    }


class CleaningTests(unittest.TestCase):
    def test_unifica_las_grafias(self):
        self.assertEqual(lp.fix_site_name("Parque Macchu Picchu (Camino Iinka)"), "Parque Machu Picchu (Camino Inka)")
        self.assertEqual(lp.fix_site_name("Zona de Machu Pichu"), "Zona de Machu Picchu")
        self.assertEqual(lp.fix_site_name("Parque Arqueológico Machu Picchu"), "Parque Arqueológico Machu Picchu")
        self.assertEqual(lp.fix_site_name("Sitio Arqueológico Caral"), "Sitio Arqueológico Caral")

    def test_distingue_el_parque_de_sus_accesos(self):
        self.assertFalse(lp.is_machu_picchu_access("Parque Arqueológico Machu Picchu"))
        self.assertTrue(lp.is_machu_picchu_access("Parque Arqueológico Machu Picchu (Ruta 2: Camino Inka: Km. 88)"))
        self.assertFalse(lp.is_machu_picchu_access("Sitio Arqueológico Caral"))

    def test_filtra_los_anios_con_los_bordes_incluidos(self):
        raw = pd.DataFrame([raw_row(year=y) for y in (2010, 2011, 2025, 2026)])
        self.assertEqual(lp.clean(raw)["anio"].tolist(), [2011, 2025])

    def test_conserva_el_codigo_y_el_nombre_original(self):
        raw = pd.DataFrame([raw_row(site="Parque Arqueológico Macchu Picchu (Ruta 1)")])
        row = lp.clean(raw).iloc[0]
        self.assertEqual(row["cod_departamento"], "01")
        self.assertEqual(row["sitio_original"], "Parque Arqueológico Macchu Picchu (Ruta 1)")
        self.assertEqual(row["sitio"], "Parque Arqueológico Machu Picchu (Ruta 1)")

    def test_marca_el_mes_solo_si_ambas_procedencias_estan_en_cero(self):
        raw = pd.DataFrame([
            raw_row(month="01", origin="Nacionales", paying=0, free=0),
            raw_row(month="01", origin="Extranjeros", paying=0, free=0),
            raw_row(month="02", origin="Nacionales", paying=0, free=0),
            raw_row(month="02", origin="Extranjeros"),
        ])
        data = lp.clean(raw)
        self.assertEqual(data[data["mes"] == 1]["mes_en_cero"].tolist(), [1, 1])
        self.assertEqual(data[data["mes"] == 2]["mes_en_cero"].tolist(), [0, 0])
        self.assertEqual(data["total"].sum(), 5)

    def test_rechaza_claves_repetidas(self):
        with self.assertRaisesRegex(ValueError, "claves repetidas"):
            lp.clean(pd.DataFrame([raw_row(), raw_row()]))

    def test_rechaza_totales_que_no_cuadran(self):
        with self.assertRaisesRegex(ValueError, "no cuadran"):
            lp.clean(pd.DataFrame([raw_row() | {"TOTAL": 99}]))

    def test_rechaza_nulos_y_negativos(self):
        with self.assertRaisesRegex(ValueError, "nulos"):
            lp.clean(pd.DataFrame([raw_row() | {"NOM_DPTO": None}]))
        with self.assertRaisesRegex(ValueError, "negativos"):
            lp.clean(pd.DataFrame([raw_row(paying=-1)]))

    def test_rechaza_nombres_que_se_juntan(self):
        raw = pd.DataFrame([raw_row(site="Machu Picchu"), raw_row(site="Machu Pichu")])
        with self.assertRaisesRegex(ValueError, "juntó dos sitios"):
            lp.clean(raw)

    def test_sitios_completos(self):
        months = [f"{m:02}" for m in range(1, 13)]
        rows = [raw_row(year=y, month=m, site="Completo") for y in (2015, 2016) for m in months]
        rows += [raw_row(year=2015, month=m, site="Un año") for m in months]
        rows += [raw_row(year=y, month=m, site="Falta un mes") for y in (2015, 2016) for m in months[:11]]
        rows += [raw_row(year=y, month=m, site="Parque Arqueológico Machu Picchu (Ruta 1)")
                 for y in (2015, 2016) for m in months]
        data = lp.clean(pd.DataFrame(rows))
        self.assertEqual(lp.complete_sites(data), ["Completo"])
        self.assertEqual(lp.complete_sites(data, [2015]), ["Completo", "Un año"])


class RealDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = lp.load_raw()
        cls.data = lp.clean(cls.raw)

    def test_no_se_pierden_visitas_del_periodo(self):
        expected = self.raw.loc[self.raw["ANIO"].between(2011, 2025), "TOTAL"].sum()
        self.assertEqual(self.data["total"].sum(), expected)

    def test_hay_cinco_accesos_y_un_parque(self):
        access = self.data.loc[self.data["acceso_machu_picchu"] == 1, "sitio"]
        self.assertEqual(access.nunique(), 5)
        self.assertNotIn("Parque Arqueológico Machu Picchu", set(access))

    def test_el_archivo_guardado_es_el_actual(self):
        saved = pd.read_csv(lp.CLEAN_PATH, dtype={"cod_departamento": str})
        pd.testing.assert_frame_equal(saved, self.data, check_dtype=False)


if __name__ == "__main__":
    unittest.main()
