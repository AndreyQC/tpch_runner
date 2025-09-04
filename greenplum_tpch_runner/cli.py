from __future__ import annotations

from pathlib import Path
from typing import Optional

import typer

from .logger import setup_logging
from .executor import run_sql_scripts
from common.config import load_config


app = typer.Typer(help="Greenplum TPCH Runner")


@app.command("run")
def run(
    config: Path = typer.Option(..., exists=True, file_okay=True, dir_okay=False, readable=True),
    scripts_dir: Optional[Path] = typer.Option(
        None, exists=True, file_okay=False, dir_okay=True, help="Каталог с SQL-скриптами"
    ),
    output_dir: Optional[Path] = typer.Option(
        None, exists=False, file_okay=False, dir_okay=True, help="Каталог для вывода CSV"
    ),
    stop_on_error: bool = typer.Option(
        False, help="Останавливать выполнение при первой ошибке"
    ),
):
    """Запустить выполнение SQL-скриптов по конфигурации."""
    setup_logging()
    cfg = load_config(config)

    if scripts_dir is not None:
        cfg["scripts_dir"] = str(scripts_dir)
    if output_dir is not None:
        cfg["output_dir"] = str(output_dir)

    run_sql_scripts(cfg, stop_on_error=stop_on_error)


if __name__ == "__main__":
    app()
