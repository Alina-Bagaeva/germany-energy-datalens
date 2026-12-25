# -*- coding: utf-8 -*-
"""Создание и обновление Editor-чартов из файлов вкладок.

Запуск из корня репозитория с загруженным .env:
    python scripts/build_charts.py
    python scripts/build_charts.py --only mix
    python scripts/build_charts.py --publish
"""

import argparse
import json
from pathlib import Path

from datalens_sdk import DataLensClientYC, EntryLocation

ROOT = Path(__file__).resolve().parents[1]
IDS_PATH = ROOT / "config" / "ids.json"
CHARTS_DIR = ROOT / "datalens" / "charts"
EMPTY = "module.exports = {};\n"

CHARTS = {
    "mix": "Энергетика — Структура генерации",
    "capacity": "Энергетика — Мощности ВИЭ",
    "prices_household": "Энергетика — Цены домохозяйств",
    "prices_wholesale": "Энергетика — Оптовые цены",
    "climate": "Энергетика — Выбросы",
    "demand": "Энергетика — Спрос",
}


def read_tab(chart_dir: Path, name: str) -> str:
    path = chart_dir / f"{name}.js"
    return path.read_text(encoding="utf-8") if path.exists() else EMPTY


def display_name(entry) -> str:
    return entry.name.rsplit("/", 1)[-1]


def find_chart(workbook, chart_name: str):
    matches = [
        entry
        for entry in workbook.list_entries(scope="widget", name=chart_name)
        if display_name(entry) == chart_name
    ]
    if len(matches) > 1:
        raise RuntimeError(f"Несколько чартов с именем {chart_name!r}")
    return matches[0] if matches else None


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", action="append", choices=sorted(CHARTS), help="Собрать только указанный чарт; можно повторять.")
    parser.add_argument("--publish", action="store_true", help="Для обновляемых чартов использовать режим publish.")
    args = parser.parse_args()

    keys = args.only or list(CHARTS)
    ids = json.loads(IDS_PATH.read_text(encoding="utf-8"))
    workbook_id = ids["workbook_id"]
    dataset_id = ids["dataset_id"]
    meta = json.dumps(
        {"links": {"energyDataset": dataset_id}},
        ensure_ascii=False,
    )

    with DataLensClientYC() as client:
        workbook = client.get.workbook(by_id=workbook_id)

        for key in keys:
            chart_name = CHARTS[key]
            chart_dir = CHARTS_DIR / key
            tabs = {
                "sources": read_tab(chart_dir, "sources"),
                "prepare": read_tab(chart_dir, "prepare"),
                "config": read_tab(chart_dir, "config"),
                "params": read_tab(chart_dir, "params"),
                "controls": read_tab(chart_dir, "controls"),
            }

            existing = find_chart(workbook, chart_name)
            if existing is None:
                chart = (
                    client.create.editor_chart.gravity_charts(
                        name=chart_name,
                        location=EntryLocation.workbook(workbook_id),
                    )
                    .meta(meta)
                    .sources(tabs["sources"])
                    .prepare(tabs["prepare"])
                    .config(tabs["config"])
                    .params(tabs["params"])
                    .controls(tabs["controls"])
                    .build()
                )
                action = "created"
            else:
                chart = client.get.editor_chart(
                    by_id=existing.id,
                    workbook_id=workbook_id,
                )
                mode = "publish" if args.publish else "save"
                chart = (
                    chart.update
                    .meta(meta)
                    .sources(tabs["sources"])
                    .prepare(tabs["prepare"])
                    .config(tabs["config"])
                    .params(tabs["params"])
                    .controls(tabs["controls"])
                    .mode(mode)
                    .execute()
                )
                action = f"updated ({mode})"

            ids["charts"][key] = chart.id
            print(f"{key}: {action} {chart.id}")

    ids["charts"] = ids.get("charts", {})
    IDS_PATH.write_text(json.dumps(ids, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
