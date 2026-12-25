# -*- coding: utf-8 -*-
"""Базовая сборка дашборда из шести Editor-чартов.

Запуск из корня репозитория с загруженным .env:
    python scripts/build_dashboard.py
"""

import json
from pathlib import Path

from datalens_sdk import DashboardTab, DataLensClientYC, EntryLocation

import energy_data as D

ROOT = Path(__file__).resolve().parents[1]
IDS_PATH = ROOT / "config" / "ids.json"


def fmt(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


def source_url(source_id):
    return D.SRC_BY_ID[source_id]["urls"][0]


def main() -> None:
    ids = json.loads(IDS_PATH.read_text(encoding="utf-8"))
    workbook_id = ids["workbook_id"]

    if ids.get("dashboard_id"):
        raise SystemExit(
            "В config/ids.json уже есть dashboard_id. "
            "Для изменения существующего дашборда нужен отдельный update-сценарий."
        )

    with DataLensClientYC() as client:
        workbook = client.get.workbook(by_id=workbook_id)

        existing = [
            entry
            for entry in workbook.list_entries(scope="dash", name="Энергетика Германии 2026 — дашборд")
            if entry.name.rsplit("/", 1)[-1] == "Энергетика Германии 2026 — дашборд"
        ]
        if existing:
            raise SystemExit(f"Дашборд с таким именем уже существует: {existing[0].id}")

        charts = {
            key: client.get.editor_chart(
                by_id=chart_id,
                workbook_id=workbook_id,
            )
            for key, chart_id in ids["charts"].items()
        }

        brief = (
            "**Коротко:** валовая генерация в 2025 году — "
            f"{fmt(D.BALANCE['gross_2025'])} ТВт·ч; доля ВИЭ — "
            f"{fmt(D.GROSS_SHARES_2025['ВИЭ'])} %; цена для домохозяйств в 2026 году — "
            f"{fmt(D.PRICES['household'][2026])} ц/кВт·ч; выбросы в 2025 году — "
            f"{fmt(D.CLIMATE['actual_2025'])} млн т CO₂-экв. Данные — на 21.12.2026."
        )

        overview = (
            DashboardTab("Обзор", tab_id="overview")
            .add_title("Энергетика Германии — 2026", item_id="overview_title")
            .add_text(brief, item_id="overview_lead", size=(36, 4))
            .add_chart(charts["mix"], item_id="mix_chart", size=(18, 12), show_title=False)
            .add_chart(charts["capacity"], item_id="capacity_chart", size=(18, 12), show_title=False)
        )

        prices = (
            DashboardTab("Цены", tab_id="prices")
            .add_text(
                "**Единицы:** розничные цены — ц/кВт·ч, оптовые — €/МВт·ч. "
                "Значение 2027 года — форвардная оценка на сентябрь 2026 года, а не факт.",
                item_id="prices_note",
                size=(36, 4),
            )
            .add_chart(
                charts["prices_household"],
                item_id="prices_household_chart",
                size=(18, 12),
                show_title=False,
            )
            .add_chart(
                charts["prices_wholesale"],
                item_id="prices_wholesale_chart",
                size=(18, 12),
                show_title=False,
            )
        )

        climate_demand = (
            DashboardTab("Климат и спрос", tab_id="climate_demand")
            .add_chart(charts["climate"], item_id="climate_chart", size=(18, 12), show_title=False)
            .add_chart(charts["demand"], item_id="demand_chart", size=(18, 12), show_title=False)
        )

        method = (
            "Дашборд построен на одном датасете `germany_energy`: 61 строка и поля "
            "`chart`, `series`, `x`, `x_order`, "
            "`value`, `unit`. Одна строка — значение для конкретного сюжета, "
            "серии и категории. Поле `x` хранит подпись категории (год или технологию), "
            "`x_order` — порядок сортировки, `value` — число.\n\n"
            "**Как читать:** `mix` — доли источников в валовой генерации; "
            "`capacity` — факт 2025 года и цель 2030 года; `prices_*` — "
            "розница и опт (разные единицы); `climate` — факт, цели и прогноз выбросов; "
            "`demand` — факт 2025 года и диапазон сценариев спроса. "
            "Прогнозные значения не являются фактом."
        )

        sources = (
            "**Основные источники:** "
            + " · ".join(
                f"[{label}]({source_url(source_id)})"
                for source_id, label in [
                    (1, "Destatis"),
                    (4, "BNetzA"),
                    (6, "BDEW"),
                    (9, "Umweltbundesamt"),
                    (10, "BMUKN / UBA"),
                    (12, "BNetzA: мониторинг безопасности"),
                ]
            )
            + "."
        )

        methodology = (
            DashboardTab("Методика", tab_id="methodology")
            .add_title("Как читать дашборд", item_id="methodology_title")
            .add_text(method, item_id="methodology_text", size=(36, 10))
            .add_title("Источники", item_id="sources_title")
            .add_text(sources, item_id="sources_text", size=(36, 4))
        )

        dashboard = (
            client.create.dashboard(
                name="Энергетика Германии 2026 — дашборд",
                location=EntryLocation.workbook(workbook_id),
            )
            .description("Учебный дашборд по энергетике Германии")
            .settings(hide_tabs=False, hide_dash_title=True)
            .add_tab(overview)
            .add_tab(prices)
            .add_tab(climate_demand)
            .add_tab(methodology)
            .build()
        )

        print("dashboard:", dashboard.id)
        print("name:", dashboard.name)
        print("tabs:", [tab.title for tab in dashboard.tabs])
        issues = dashboard.validate()
        print("validation issues:", issues)

        ids["dashboard_id"] = dashboard.id
        IDS_PATH.write_text(json.dumps(ids, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
