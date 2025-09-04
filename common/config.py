from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Any, Dict

import yaml
from .crypto import get_decrypted_text


def load_config(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}

    if not isinstance(data, dict):
        raise ValueError("Некорректный формат YAML: ожидается объект верхнего уровня")

    # Валидация обязательных полей
    if "database" not in data or not isinstance(data["database"], dict):
        raise ValueError("Отсутствует секция 'database'")

    db = data["database"]
    for key in ("host", "port", "dbname", "user", "password"):
        data["database"][key] = get_decrypted_text(str(data["database"][key]))
        if key not in db:
            raise ValueError(f"Отсутствует параметр database.{key}")

    # Пути
    scripts_dir = Path(data.get("scripts_dir", "./tpch_scripts")).expanduser().resolve()
    output_dir = Path(data.get("output_dir", "./output")).expanduser().resolve()

    data["scripts_dir"] = str(scripts_dir)
    data["output_dir"] = str(output_dir)

    return data
