# tpch_runner
# Greenplum TPCH Runner

CLI-инструмент для последовательного выполнения TPCH SQL-скриптов против Greenplum, с логированием и формированием отчёта в CSV.

## Установка с uv

1) Установите `uv` (см. инструкции на сайте проекта `https://github.com/astral-sh/uv`).

2) Создайте виртуальное окружение и установите зависимости:

```bash
uv venv
.venv\Scripts\activate
uv pip install -e .[dev]
```

Если используете PowerShell (Windows):

```powershell
uv venv
uv pip install -e .[dev]
```

Заметка: используется драйвер `psycopg2` (не binary). Для Windows/Greenplum может потребоваться установленный libpq.

## Конфигурация

Скопируйте пример:

```bash
cp config/example_config.yaml ./config.yaml
```

Отредактируйте параметры подключения и пути. Переменные окружения `GP_USER` и `GP_PASS` берутся из окружения.

## Запуск

```bash
uv run greenplum_tpch_runner --config .config/config.yaml

uv run greenplum_tpch_runner --config ".\config\config.yaml"
```


## Структура проекта

См. `PROMPT_for_Cursor.md`.
