# Домашнее задание 6. Статический анализ и CI

Проект содержит Python-клиент, тесты на моках и системные тесты с Java-сервером из задания.

- [Аналитический отчёт](reports/analysis.md) содержит разбор причин, исправления и ссылки на вывод инструментов.
- [GitHub Actions](https://github.com/alextim123/task6-static-analysis/actions/workflows/static-analysis.yml) публикует фактический отчёт в Summary и в артефакте `static-analysis`. В архиве для сдачи его копия лежит в `reports/results.md`.
- [Сценарий CI](.github/workflows/static-analysis.yml) и [порядок проверок](scripts/check.py) одинаковы для push и pull request.

## Запуск

Нужны Python 3.13 и Java 21 в PATH. Команды выполняются из корня проекта.

**macOS и Linux**

```sh
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python scripts/check.py
```

**Windows PowerShell**

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python scripts/check.py
```

Для отдельного запуска тестов достаточно `python -m pytest -q`. По умолчанию pytest сам запускает сервер из `server/` на свободном порту во временной папке. Переменную `SERVER_URL` следует задавать только для отдельного тестового сервера, поскольку тесты создают учётные записи и меняют баланс.

Локальный запуск перезаписывает `reports/results.md`. Сохраните копию исходного отчёта из ZIP, если потребуется сравнение с GitHub.
