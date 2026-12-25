# -*- coding: utf-8 -*-
"""Экспорт данных справки в tidy CSV для датасета DataLens.

Схема: chart, series, x, x_order, value, unit.

Запуск из корня репозитория:
    python scripts/export_datalens_csv.py
"""

import csv
from pathlib import Path

import energy_data as D

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "germany_energy.csv"

# Базовая точка для графика выбросов: значение 1990 года,
# которое используется в scripts/make_charts.py.
CLIMATE_1990 = 1251.0

rows = []


def add(chart, series, x, x_order, value, unit):
    rows.append(
        {
            "chart": chart,
            "series": series,
            "x": str(x),
            "x_order": x_order,
            "value": float(value),
            "unit": unit,
        }
    )


# 1. Структура валовой генерации, 2021-2025, ТВт·ч
for series, values in D.GROSS_MIX.items():
    for year, value in zip(D.YEARS, values):
        add("mix", series, year, year, value, "ТВт·ч")

# 2. Мощности солнечной и ветровой генерации: 2025 и цель 2030, ГВт
capacity_rows = [
    ("Солнце", D.CAPACITY["solar_gw"], D.CAPACITY["solar_target_2030"]),
    ("Ветер на суше", D.CAPACITY["wind_onshore_gw"], D.CAPACITY["onshore_target_2030"]),
    ("Ветер на море", D.CAPACITY["wind_offshore_gw"], D.CAPACITY["offshore_target_2030"]),
]
for order, (technology, actual, target) in enumerate(capacity_rows, start=1):
    add("capacity", "2025 (факт)", technology, order, actual, "ГВт")
    add("capacity", "2030 (цель)", technology, order, target, "ГВт")

# 3. Цены для домохозяйств, 2023-2026, ц/кВт·ч
for year, value in D.PRICES["household"].items():
    add("prices_household", "Домохозяйства", year, year, value, "ц/кВт·ч")

# 4. Оптовые цены: 2022-2025, III кв. 2026 и форвард 2027, €/МВт·ч
wholesale = [
    ("2022", D.PRICES["wholesale"][2022]),
    ("2023", D.PRICES["wholesale"][2023]),
    ("2024", D.PRICES["wholesale"][2024]),
    ("2025", D.PRICES["wholesale"][2025]),
    ("III кв. 2026", D.PRICES["wholesale_q3_2026"]),
    ("2027 форв.", D.PRICES["wholesale_2027_forward"]),
]
for order, (label, value) in enumerate(wholesale, start=1):
    add("prices_wholesale", "Оптовый рынок", label, order, value, "€/МВт·ч")

# 5. Выбросы парниковых газов: факт/цель и прогноз до 2045, млн т CO₂-экв.
add("climate", "Факт / цель", 1990, 1990, CLIMATE_1990, "млн т CO₂-экв.")
for year, value in [
    (2025, D.CLIMATE["actual_2025"]),
    (2030, D.CLIMATE["target_2030"]),
    (2040, D.CLIMATE["target_2040"]),
    (2045, D.CLIMATE["target_2045"]),
]:
    add("climate", "Факт / цель", year, year, value, "млн т CO₂-экв.")

for year, value in [
    (2030, D.CLIMATE["proj_2030"]),
    (2040, D.CLIMATE["proj_2040"]),
    (2045, D.CLIMATE["proj_2045"]),
]:
    add("climate", "Прогноз (данные 2026)", year, year, value, "млн т CO₂-экв.")

# 6. Спрос на электроэнергию: факт 2025 и диапазон 2030-2045, ТВт·ч
add("demand", "Факт 2025", 2025, 2025, D.DEMAND["actual_2025"], "ТВт·ч")
for year, low, high in [
    (2030, D.DEMAND["2030_low"], D.DEMAND["2030_high"]),
    (2037, D.DEMAND["2037_low"], D.DEMAND["2037_high"]),
    (2045, D.DEMAND["2045_low"], D.DEMAND["2045_high"]),
]:
    add("demand", "Нижняя оценка", year, year, low, "ТВт·ч")
    add("demand", "Верхняя оценка", year, year, high, "ТВт·ч")

# Проверки перед записью.
expected_charts = {
    "mix",
    "capacity",
    "prices_household",
    "prices_wholesale",
    "climate",
    "demand",
}
assert {row["chart"] for row in rows} == expected_charts
assert all(row["x"] and row["unit"] for row in rows)
assert len({(row["chart"], row["series"], row["x"]) for row in rows}) == len(rows)

OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["chart", "series", "x", "x_order", "value", "unit"],
        lineterminator="\n",
    )
    writer.writeheader()
    writer.writerows(rows)

counts = {}
for row in rows:
    counts[row["chart"]] = counts.get(row["chart"], 0) + 1

print(f"Wrote {len(rows)} rows to {OUT}")
for chart, count in sorted(counts.items()):
    print(f"  {chart}: {count}")
