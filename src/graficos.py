"""Gráficos del análisis. Reciben los resultados de las consultas y los guardan como PNG."""

import textwrap

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, PercentFormatter

from limpieza import ROOT

FIGURES = ROOT / "reports" / "figuras"
SOURCE = "Fuente: Ministerio de Cultura del Perú, SISMUS (ODC-BY). Corte: 20/11/2026. Sin accesos a Machu Picchu."

TOTAL, NATIONAL, FOREIGN = "#6250d6", "#2a78d6", "#eb6834"
INK, MUTED, GRID, SURFACE = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
MONTHS = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Set", "Oct", "Nov", "Dic"]
FEW_VISITS = 10_000


def new_figure(title, subtitle, height=4.8):
    figure, axes = plt.subplots(figsize=(9, height), facecolor=SURFACE)
    axes.set_facecolor(SURFACE)
    figure.text(0.015, 1 - 0.22 / height, title, va="top", fontsize=13, fontweight="bold", color=INK)
    figure.text(0.015, 1 - 0.5 / height, subtitle, va="top", fontsize=9.5, color=MUTED)
    for side in ("top", "right", "left"):
        axes.spines[side].set_visible(False)
    axes.spines["bottom"].set_color(MUTED)
    axes.tick_params(colors=MUTED, length=0)
    axes.set_axisbelow(True)
    return figure, axes


def save(figure, name, note=""):
    figure.tight_layout(rect=(0, 0.09 if note else 0.05, 1, 1 - 0.72 / figure.get_figheight()))
    figure.text(0.015, 0.015, f"{note}\n{SOURCE}" if note else SOURCE, fontsize=8, color=MUTED)
    FIGURES.mkdir(parents=True, exist_ok=True)
    figure.savefig(FIGURES / f"{name}.png", dpi=150, facecolor=SURFACE, metadata={"Software": None})
    return figure


def yearly_visits(result):
    millions = result["visitas"] / 1e6
    reference = result.loc[result["anio"] == 2019, "visitas"].item() / 1e6
    figure, axes = new_figure(
        "Las visitas no volvieron al nivel de 2019", "Millones de visitas al año en los 24 sitios completos, 2011-2025")
    axes.axvspan(2019.5, 2021.5, color=GRID, alpha=0.6, linewidth=0)
    axes.text(2020.5, reference * 0.82, "2020-2021:\nmuchos meses\nen cero", ha="center", va="center", fontsize=8.5, color=MUTED)
    axes.axhline(reference, color=MUTED, linewidth=1, linestyle=(0, (4, 3)))
    axes.text(2011, reference + 0.04, "Nivel de 2019", fontsize=8.5, color=MUTED)
    axes.plot(result["anio"], millions, color=TOTAL, linewidth=2, marker="o", markersize=6,
              markeredgecolor=SURFACE, markeredgewidth=1.5)
    for year in (2011, 2019, 2020, 2025):
        value = result.loc[result["anio"] == year, "visitas"].item() / 1e6
        offset = (0, -15) if year in (2020, 2025) else (0, 9)
        axes.annotate(f"{value:.2f}", (year, value), xytext=offset, textcoords="offset points",
                      ha="center", fontsize=9, color=INK)
    axes.set_ylim(0, reference * 1.2)
    axes.set_xticks(result["anio"])
    axes.set_xlabel("Año", color=MUTED)
    axes.set_ylabel("Millones de visitas", color=MUTED)
    axes.grid(axis="y", color=GRID)
    return save(figure, "01_visitas_por_anio")


def seasonality(result):
    figure, axes = new_figure(
        "Julio, agosto y octubre son los meses con más visitas en ambos grupos",
        "Parte de las visitas de cada grupo en cada mes, 24 sitios completos, 2011-2019 y 2022-2025")
    for origin, color in (("Nacionales", NATIONAL), ("Extranjeros", FOREIGN)):
        group = result[result["procedencia"] == origin]
        axes.plot(group["mes"], group["pct"], color=color, linewidth=2, marker="o", markersize=6,
                  markeredgecolor=SURFACE, markeredgewidth=1.5, label=origin)
    axes.axhline(100 / 12, color=MUTED, linewidth=1, linestyle=(0, (4, 3)))
    axes.text(1.6, 100 / 12 + 0.15, "Reparto igual: 8.3 %", ha="left", fontsize=8.5, color=MUTED)
    axes.set_ylim(0, 14)
    axes.set_xticks(range(1, 13), MONTHS)
    axes.set_xlabel("Mes", color=MUTED)
    axes.set_ylabel("% de las visitas del grupo", color=MUTED)
    axes.yaxis.set_major_formatter(PercentFormatter(decimals=0))
    axes.grid(axis="y", color=GRID)
    axes.legend(frameon=False, loc="lower right", labelcolor=INK)
    return save(figure, "02_estacionalidad")


def top_sites(result):
    data = result.iloc[::-1]
    figure, axes = new_figure(
        "Machu Picchu y Moray reúnen más de dos tercios de las visitas",
        "Diez sitios con más visitas en 2025, en miles", height=5.6)
    labels = [textwrap.fill(site, 38) for site in data["sitio"]]
    axes.barh(labels, data["visitas"] / 1e3, color=TOTAL, height=0.62)
    for index, row in enumerate(data.itertuples()):
        axes.annotate(f"{row.visitas / 1e3:,.0f} ({row.pct:.1f} %)".replace(",", " "),
                      (row.visitas / 1e3, index), xytext=(5, 0), textcoords="offset points",
                      va="center", fontsize=9, color=INK)
    axes.set_xlim(0, data["visitas"].max() / 1e3 * 1.2)
    axes.xaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:,.0f}".replace(",", " ")))
    axes.set_xlabel("Miles de visitas", color=MUTED)
    axes.grid(axis="x", color=GRID)
    axes.tick_params(axis="y", labelsize=9, labelcolor=INK)
    return save(figure, "03_sitios_mas_visitados", "El porcentaje es sobre todas las visitas de 2025.")


def foreign_share(result):
    data = result.dropna(subset=["pct_2019", "pct_2025"]).sort_values("pct_2025")
    omitted = result.loc[result["diferencia"].isna(), "departamento"].tolist()
    figure, axes = new_figure(
        "El porcentaje de extranjeros bajó en Puno y Amazonas, y casi no cambió en Cusco",
        "Extranjeros como % de las visitas, sitios completos en 2019 y 2025", height=5.6)
    few = (data[["visitas_2019", "visitas_2025"]].min(axis=1) < FEW_VISITS).tolist()
    labels = [f"{name} *" if small else name for name, small in zip(data["departamento"], few)]
    positions = range(len(data))
    axes.hlines(positions, data["pct_2019"], data["pct_2025"], color=MUTED, linewidth=1.5, alpha=0.6)
    axes.scatter(data["pct_2019"], positions, s=70, facecolor=SURFACE, edgecolor=FOREIGN, linewidth=2, label="2019", zorder=3)
    axes.scatter(data["pct_2025"], positions, s=70, color=FOREIGN, edgecolor=SURFACE, linewidth=1, label="2025", zorder=4)
    axes.set_yticks(positions, labels)
    axes.set_xlim(-2, 100)
    axes.xaxis.set_major_formatter(PercentFormatter(decimals=0))
    axes.set_xlabel("% de extranjeros", color=MUTED)
    axes.grid(axis="x", color=GRID)
    axes.tick_params(axis="y", labelcolor=INK)
    axes.legend(frameon=False, loc="lower right", labelcolor=INK)
    note = f"* Menos de {FEW_VISITS:,} visitas en alguno de los dos años.".replace(",", " ")
    if omitted:
        note += f" Sin visitas en alguno de los años: {', '.join(omitted)}."
    return save(figure, "04_extranjeros_por_departamento", note)
