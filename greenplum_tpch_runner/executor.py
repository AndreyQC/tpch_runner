from __future__ import annotations

import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List

import pandas as pd
import psycopg2
from loguru import logger


@dataclass
class ScriptResult:
    script_name: str
    status: str
    started_at: float
    finished_at: float
    duration_ms: int
    rows_affected: int | None
    error_message: str | None


def _list_sql_files(scripts_dir: Path) -> List[Path]:
    files = sorted(scripts_dir.glob("*.sql"), key=lambda p: p.name)
    return files


def run_sql_scripts(cfg: Dict[str, Any], stop_on_error: bool = False) -> Path:
    scripts_dir = Path(cfg["scripts_dir"])  # validated in config
    output_dir = Path(cfg["output_dir"])    # validated in config
    output_dir.mkdir(parents=True, exist_ok=True)

    db = cfg["database"]

    results: List[ScriptResult] = []

    conn = psycopg2.connect(
        host=db["host"],
        port=db["port"],
        dbname=db["dbname"],
        user=db["user"],
        password=db["password"],
    )
    try:
        conn.autocommit = True
        cur = conn.cursor()

        for sql_file in _list_sql_files(scripts_dir):
            logger.info(f"Выполняю {sql_file.name}")
            started = time.time()
            status = "success"
            rows_affected: int | None = None
            error_message: str | None = None

            try:
                sql = sql_file.read_text(encoding="utf-8")
                cur.execute(sql)
                try:
                    rows_affected = cur.rowcount if cur.rowcount is not None else None
                except Exception:
                    rows_affected = None
            except Exception as e:  # noqa: BLE001 - фиксируем текст ошибки
                status = "error"
                error_message = str(e)
                logger.exception(f"Ошибка выполнения {sql_file.name}")
                if stop_on_error:
                    finished = time.time()
                    results.append(
                        ScriptResult(
                            script_name=sql_file.name,
                            status=status,
                            started_at=started,
                            finished_at=finished,
                            duration_ms=int((finished - started) * 1000),
                            rows_affected=rows_affected,
                            error_message=error_message,
                        )
                    )
                    break
            finally:
                finished = time.time()
                results.append(
                    ScriptResult(
                        script_name=sql_file.name,
                        status=status,
                        started_at=started,
                        finished_at=finished,
                        duration_ms=int((finished - started) * 1000),
                        rows_affected=rows_affected,
                        error_message=error_message,
                    )
                )

        cur.close()
    finally:
        conn.close()

    # Сохраняем в CSV
    df = pd.DataFrame([
        {
            "script_name": r.script_name,
            "status": r.status,
            "started_at": r.started_at,
            "finished_at": r.finished_at,
            "duration_ms": r.duration_ms,
            "rows_affected": r.rows_affected,
            "error_message": r.error_message,
        }
        for r in results
    ])
    csv_path = output_dir / "results.csv"
    df.to_csv(csv_path, index=False, encoding="utf-8")
    logger.info(f"Отчёт сохранён: {csv_path}")
    return csv_path
