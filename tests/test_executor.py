from __future__ import annotations

from pathlib import Path
from unittest.mock import MagicMock, patch

from common.config import load_config
from greenplum_tpch_runner.executor import run_sql_scripts


def test_order_and_success(tmp_path: Path, monkeypatch):
    scripts = tmp_path / "tpch_scripts"
    scripts.mkdir()
    (scripts / "01_a.sql").write_text("select 1;", encoding="utf-8")
    (scripts / "02_b.sql").write_text("select 2;", encoding="utf-8")

    output = tmp_path / "output"

    cfg_path = tmp_path / "config.yaml"
    cfg_path.write_text(
        (
            "database:\n"
            "  host: localhost\n  port: 5432\n  dbname: db\n  user: u\n  password: p\n"
            f"scripts_dir: {scripts.as_posix()}\n"
            f"output_dir: {output.as_posix()}\n"
        ),
        encoding="utf-8",
    )

    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_conn.cursor.return_value = mock_cursor

    with patch("psycopg2.connect", return_value=mock_conn):
        cfg = load_config(cfg_path)
        csv_path = run_sql_scripts(cfg)

    assert csv_path.exists()
    text = csv_path.read_text(encoding="utf-8")
    # Проверяем порядок выполнения
    assert "01_a.sql" in text and "02_b.sql" in text
    assert text.index("01_a.sql") < text.index("02_b.sql")
